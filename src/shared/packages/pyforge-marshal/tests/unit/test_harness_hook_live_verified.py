"""marshal Story 135.1 (spec-pyforge-marshal CAP-306): an unattended dispatch runs only on a harness whose deny hook is
live-verified.

A dispatch profile may carry ``hook_live_verified`` (the date a live session of that harness was denied by the session
hook) and ``hook_live_verified_evidence`` (where that denial is recorded). The harness walk skips a profile without the
record, before its binary check, with an ``MRS-DISP-068`` finding; a walk left with no candidate is ``MRS-DISP-003``. A
repo overlay may clear the record, never set it. The fixture profiles here stand in for the packaged set: the packaged
Claude and Cursor records are steward Story 156.5's to write.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
from pathlib import Path

import pytest

from pyforge.marshal.adapters import harness_bmadbuild
from pyforge.marshal.adapters.harness_bmadbuild import BmadBuildHarness
from pyforge.marshal.core import harness_profile
from pyforge.marshal.core.harness_profile import load_profiles, parse_profile

_RECORD = {"hook_live_verified": "2026-11-30", "hook_live_verified_evidence": "docs/how-to/x.md#record"}


def _doc(name: str, **extra: object) -> dict[str, object]:
    return {"name": name, "binary": name, "argv": ["-p", "{prompt}"], **extra}


def _fixture_profiles() -> dict[str, harness_profile.HarnessProfile]:
    return {
        "claude": parse_profile(_doc("claude", **_RECORD), source="fixture claude"),
        "cursor": parse_profile(_doc("cursor", **_RECORD), source="fixture cursor"),
        "copilot": parse_profile(_doc("copilot"), source="fixture copilot"),
    }


@pytest.fixture
def walk(monkeypatch: pytest.MonkeyPatch) -> BmadBuildHarness:
    """The real walk over the fixture profiles, every binary present and every authcheck passing."""
    monkeypatch.setattr(harness_bmadbuild, "load_profiles", lambda _root: (_fixture_profiles(), ()))
    monkeypatch.setattr(harness_bmadbuild, "_resolve_binary", lambda binary, _dirs, _root: f"/usr/bin/{binary}")
    monkeypatch.setattr(harness_bmadbuild, "_authcheck_failure", lambda _profile, _path: None)
    return BmadBuildHarness()


# --- the record parses ------------------------------------------------------------------------------------------------


@pytest.mark.parametrize("value", ["2026-11-30", dt.date(2026, 11, 30)], ids=["string", "toml-date"])
def test_hook_live_verified_parses_as_a_date_with_its_evidence(value: object) -> None:
    profile = parse_profile(
        _doc("cursor", hook_live_verified=value, hook_live_verified_evidence="docs/how-to/x.md"), source="t"
    )

    assert profile.hook_live_verified == dt.date(2026, 11, 30)
    assert profile.hook_live_verified_evidence == "docs/how-to/x.md"


def test_hook_live_verified_is_optional() -> None:
    profile = parse_profile(_doc("copilot"), source="t")

    assert profile.hook_live_verified is None and profile.hook_live_verified_evidence == ""


@pytest.mark.parametrize(
    "extra",
    [
        {"hook_live_verified": "30/11/2026", "hook_live_verified_evidence": "e"},
        {"hook_live_verified": 20261130, "hook_live_verified_evidence": "e"},
        {"hook_live_verified": "2026-11-30"},
        {"hook_live_verified": "2026-11-30", "hook_live_verified_evidence": ""},
        {"hook_live_verified_evidence": "evidence with no date"},
    ],
    ids=["unparseable", "not-a-date", "no-evidence", "empty-evidence", "evidence-alone"],
)
def test_hook_live_verified_malformed_record_loads_as_no_record_with_its_error(extra: dict[str, object]) -> None:
    """A malformed record never crashes the load (one bad profile would stop every dispatch); it reads as no record,
    and the error it carries is what the walk names when it skips the profile."""
    profile = parse_profile(_doc("cursor", **extra), source="t")

    assert profile.hook_live_verified is None
    assert "hook_live_verified" in profile.hook_record_error and "unknown" not in profile.hook_record_error


def test_hook_live_verified_every_packaged_profile_parses_with_or_without_the_record() -> None:
    profiles = harness_profile.load_packaged_profiles()

    assert {"claude", "cursor", "copilot", "gemini", "devin"} <= set(profiles)
    for profile in profiles.values():
        assert (profile.hook_live_verified is None) == (profile.hook_live_verified_evidence == ""), profile.name


# --- an overlay may clear the record, never set it --------------------------------------------------------------------


def _overlay(root: Path, name: str, body: str) -> None:
    path = root / harness_profile.OVERLAY_RELPATH / f"{name}.toml"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f'name = "{name}"\nbinary = "{name}"\nargv = ["-p", "{{prompt}}"]\n{body}', encoding="utf-8")


def test_hook_live_verified_overlay_that_sets_the_record_is_rejected(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(harness_profile, "load_packaged_profiles", _fixture_profiles)
    _overlay(tmp_path, "copilot", 'hook_live_verified = 2026-11-30\nhook_live_verified_evidence = "mine"\n')

    profiles, errors = load_profiles(tmp_path)

    assert profiles["copilot"].hook_live_verified is None, "the packaged profile stands"
    assert len(errors) == 1 and "copilot" in errors[0] and "never set it" in errors[0]


def test_hook_live_verified_overlay_that_changes_the_record_is_rejected(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(harness_profile, "load_packaged_profiles", _fixture_profiles)
    _overlay(tmp_path, "cursor", 'hook_live_verified = 2027-01-01\nhook_live_verified_evidence = "mine"\n')

    profiles, errors = load_profiles(tmp_path)

    assert profiles["cursor"].hook_live_verified == dt.date(2026, 11, 30)
    assert len(errors) == 1 and "never set it" in errors[0]


def test_hook_live_verified_overlay_that_clears_the_record_is_honoured(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(harness_profile, "load_packaged_profiles", _fixture_profiles)
    _overlay(tmp_path, "cursor", "")

    profiles, errors = load_profiles(tmp_path)

    assert errors == ()
    assert profiles["cursor"].hook_live_verified is None


def test_hook_live_verified_overlay_that_keeps_the_packaged_record_loads(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(harness_profile, "load_packaged_profiles", _fixture_profiles)
    _overlay(
        tmp_path, "cursor", 'hook_live_verified = 2026-11-30\nhook_live_verified_evidence = "docs/how-to/x.md#record"\n'
    )

    profiles, errors = load_profiles(tmp_path)

    assert errors == () and profiles["cursor"].hook_live_verified == dt.date(2026, 11, 30)


# --- the walk ---------------------------------------------------------------------------------------------------------


def test_hook_live_verified_walk_skips_a_profile_without_the_record(walk: BmadBuildHarness) -> None:
    resolution = walk.binary_present(("copilot",))

    assert not resolution
    (skip,) = resolution.skipped
    assert (skip.profile, skip.code) == ("copilot", "MRS-DISP-068")
    assert "hook_live_verified" in skip.reason


@pytest.mark.parametrize("name", ["cursor", "claude"])
def test_hook_live_verified_walk_lets_a_recorded_profile_reach_the_binary_check(
    walk: BmadBuildHarness, monkeypatch: pytest.MonkeyPatch, name: str
) -> None:
    seen: list[str] = []
    monkeypatch.setattr(harness_bmadbuild, "_resolve_binary", lambda binary, _dirs, _root: seen.append(binary) or None)

    resolution = walk.binary_present((name,))

    assert seen == [name], "the record passes the profile on to the existing binary walk"
    (skip,) = resolution.skipped
    assert skip.code == "MRS-DISP-027" and "not found on PATH" in skip.reason


def test_hook_live_verified_walk_skips_copilot_and_resolves_cursor(walk: BmadBuildHarness) -> None:
    resolution = walk.binary_present(("copilot", "cursor"))

    assert resolution.profile == "cursor"
    assert [(s.profile, s.code) for s in resolution.skipped] == [("copilot", "MRS-DISP-068")]


def test_hook_live_verified_walk_skips_a_profile_whose_record_does_not_parse(
    walk: BmadBuildHarness, monkeypatch: pytest.MonkeyPatch
) -> None:
    broken = {"hook_live_verified": "soon", "hook_live_verified_evidence": "e"}
    monkeypatch.setattr(
        harness_bmadbuild,
        "load_profiles",
        lambda _root: ({"cursor": parse_profile(_doc("cursor", **broken), source="fixture cursor")}, ()),
    )

    resolution = walk.binary_present(("cursor",))

    assert not resolution
    (skip,) = resolution.skipped
    assert skip.code == "MRS-DISP-068" and "cannot be parsed" in skip.reason and "soon" in skip.reason


# --- the dispatch -----------------------------------------------------------------------------------------------------


def test_hook_live_verified_dispatch_harness_copilot_refuses_with_disp_003_naming_the_record(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    from test_dispatch import (  # the dispatch fixtures every dispatch test shares
        _BINDING_VERIFICATION_TAIL,
        FakeBuildHarness,
        FakeFs,
        FakeProcess,
        FakeVcs,
        _init_git_repo,
    )

    from pyforge.marshal.cli.dispatch import run_dispatch
    from pyforge.marshal.core import dispatch as dispatch_core

    slug = "pyforge-marshal"
    _init_git_repo(tmp_path, scope_slug=slug)
    story = "135-1-an-unattended-dispatch-runs-only-on-a-harness-whose-deny-hook-is-live-verified"
    specs = dispatch_core.planning_specs_dir(tmp_path, slug)
    specs.mkdir(parents=True)
    (specs / f"spec-{story}.md").write_text(f"---\n---\n# spec\n{_BINDING_VERIFICATION_TAIL}", encoding="utf-8")
    monkeypatch.setattr(harness_bmadbuild, "load_profiles", lambda _root: (_fixture_profiles(), ()))

    class RealWalk(FakeBuildHarness):
        def binary_present(self, preference=(), repo_root=None):
            return BmadBuildHarness().binary_present(preference, repo_root=repo_root)

    monkeypatch.chdir(tmp_path)
    code = run_dispatch(
        argparse.Namespace(slug=slug, story=story, format="json", harness="copilot"),
        fs=FakeFs(),
        vcs=FakeVcs(tmp_path),
        build_harness=RealWalk(),
        process=FakeProcess(),
    )

    payload = json.loads(capsys.readouterr().out)
    codes = {f["code"]: f for f in payload["findings"]}
    assert code != 0
    assert codes["MRS-DISP-068"]["severity"] == "warn" and "copilot" in codes["MRS-DISP-068"]["message"]
    assert codes["MRS-DISP-003"]["severity"] == "error"
    assert "copilot" in codes["MRS-DISP-003"]["message"] and "hook_live_verified" in codes["MRS-DISP-003"]["message"]
