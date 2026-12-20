"""marshal Story 136.2 (MARSHL-CAP-306 as amended 2026-11-30): a packaged ``antigravity`` profile launches
the Antigravity CLI, ``agy``, and is refused unattended without a live-verified hook record.

The profile is read from the packaged set, so each test pins what ships: ``agy`` with every flag before
``-p {prompt}`` (agy parses with Go's ``flag`` package, so flags stop at the first positional), no model flags (no
marshal tier is a verified agy model id: ``MRS-DISP-029``), no wrapper, no fix templates, and steward Story 158.2's hook
record (2026-12-02), with which the walk resolves the profile. The refusal without a record is read from the packaged
profile with its record cleared, the one fixture here. The ``gemini`` profile, the Gemini CLI's, stays as it was.
"""

from __future__ import annotations

import argparse
import dataclasses
import datetime as dt
import json
from pathlib import Path

import pytest

from pyforge.marshal.adapters import harness_bmadbuild
from pyforge.marshal.adapters.harness_bmadbuild import BmadBuildHarness
from pyforge.marshal.core.harness_profile import (
    BMADLOOP_ADAPTER_BY_PROFILE,
    HarnessProfileError,
    load_packaged_profiles,
    render_dispatch_argv,
    render_verify_fix_argv,
    translate_model,
)


def _antigravity():
    return load_packaged_profiles()["antigravity"]


def _without_record(monkeypatch: pytest.MonkeyPatch) -> None:
    """The walk reads the packaged set with antigravity's hook record cleared, as it shipped before steward Story 158.2."""
    profiles = load_packaged_profiles()
    profiles["antigravity"] = dataclasses.replace(
        profiles["antigravity"], hook_live_verified=None, hook_live_verified_evidence=""
    )
    monkeypatch.setattr(harness_bmadbuild, "load_profiles", lambda _root: (profiles, ()))


@pytest.fixture
def walk(monkeypatch: pytest.MonkeyPatch) -> BmadBuildHarness:
    """The real walk over the packaged profiles, every binary present and every authcheck passing."""
    monkeypatch.setattr(harness_bmadbuild, "load_profiles", lambda _root: (load_packaged_profiles(), ()))
    monkeypatch.setattr(harness_bmadbuild, "_resolve_binary", lambda binary, _dirs, _root: f"/usr/bin/{binary}")
    monkeypatch.setattr(harness_bmadbuild, "_authcheck_failure", lambda _profile, _path: None)
    return BmadBuildHarness()


def test_antigravity_profile_parses_with_binary_agy_and_no_fallback_dir() -> None:
    profile = _antigravity()

    assert (profile.name, profile.binary) == ("antigravity", "agy")
    assert profile.fallback_bin_dirs == ()
    # AC6's attended smoke (agy 1.5.22, 2026-12-02) exited 0 with its word, so the profile ships verified, the date
    # in its notes.
    assert profile.verified is True and "2026-12-02" in profile.notes
    assert (profile.model_args, dict(profile.model_map), profile.wrapper, profile.model_list) == ((), {}, None, None)
    assert profile.workspace_trust is not None
    assert profile.workspace_trust.settings_file == "~/.gemini/antigravity-cli/settings.json"
    assert profile.workspace_trust.list_key == "trustedWorkspaces"


def test_antigravity_render_dispatch_argv_ends_with_p_and_the_prompt(tmp_path: Path) -> None:
    argv, _model, _omitted = render_dispatch_argv(
        _antigravity(), binary_path="/usr/bin/agy", worktree=tmp_path, prompt="the story prompt", model=None
    )

    assert argv[0] == "/usr/bin/agy"
    assert argv[-2:] == ("-p", "the story prompt")
    flags = argv[1:-2]
    assert flags == ("--dangerously-skip-permissions", "--print-timeout", "24h")
    assert argv.index("-p") == len(argv) - 2, "every flag precedes -p and the prompt"


def test_antigravity_tier_yields_the_mrs_disp_029_omission(tmp_path: Path) -> None:
    rendered, reason = translate_model(_antigravity(), "sonnet")
    argv, model, omitted = render_dispatch_argv(
        _antigravity(), binary_path="/usr/bin/agy", worktree=tmp_path, prompt="p", model="sonnet"
    )

    assert rendered is None and reason
    assert model is None and omitted == reason
    assert "sonnet" not in argv


def test_antigravity_carries_steward_158_2_hook_record_and_no_hook_record_error() -> None:
    profile = _antigravity()

    assert profile.hook_live_verified == dt.date(2026, 12, 2)
    # Marshal Story 139.2: the record names the plan steward Story 158.2's story spec converted to.
    assert "story-the-session-hook-covers-antigravity-live-verifie-plan.md" in profile.hook_live_verified_evidence
    assert profile.hook_record_error == ""


def test_antigravity_without_a_hook_record_alone_refuses_mrs_disp_003_with_skip_mrs_disp_068(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], walk: BmadBuildHarness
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

    _without_record(monkeypatch)
    slug = "pyforge-marshal"
    _init_git_repo(tmp_path, scope_slug=slug)
    story = "136-2-an-antigravity-dispatch-profile-launches-agy-once-its-hook-is-live-verified"
    specs = dispatch_core.planning_specs_dir(tmp_path, slug)
    specs.mkdir(parents=True)
    (specs / f"spec-{story}.md").write_text(f"---\n---\n# spec\n{_BINDING_VERIFICATION_TAIL}", encoding="utf-8")

    class RealWalk(FakeBuildHarness):
        def binary_present(self, preference=(), repo_root=None):
            return walk.binary_present(preference, repo_root=repo_root)

    monkeypatch.chdir(tmp_path)
    code = run_dispatch(
        argparse.Namespace(slug=slug, story=story, format="json", harness="antigravity"),
        fs=FakeFs(),
        vcs=FakeVcs(tmp_path),
        build_harness=RealWalk(),
        process=FakeProcess(),
    )

    payload = json.loads(capsys.readouterr().out)
    codes = {f["code"]: f for f in payload["findings"]}
    assert code != 0
    assert codes["MRS-DISP-068"]["severity"] == "warn" and "antigravity" in codes["MRS-DISP-068"]["message"]
    assert codes["MRS-DISP-003"]["severity"] == "error" and "antigravity" in codes["MRS-DISP-003"]["message"]


def test_antigravity_with_its_hook_record_then_cursor_resolves_antigravity_with_no_skip(
    walk: BmadBuildHarness,
) -> None:
    resolution = walk.binary_present(("antigravity", "cursor"))

    assert (resolution.profile, resolution.binary_path) == ("antigravity", "/usr/bin/agy")
    assert resolution.skipped == ()


def test_antigravity_without_a_hook_record_then_cursor_resolves_cursor(
    walk: BmadBuildHarness, monkeypatch: pytest.MonkeyPatch
) -> None:
    _without_record(monkeypatch)

    resolution = walk.binary_present(("antigravity", "cursor"))

    assert resolution.profile == "cursor"
    assert [(skip.profile, skip.code) for skip in resolution.skipped] == [("antigravity", "MRS-DISP-068")]


def test_antigravity_fixture_record_reaches_the_binary_check(
    walk: BmadBuildHarness, monkeypatch: pytest.MonkeyPatch
) -> None:
    recorded = dataclasses.replace(
        _antigravity(), hook_live_verified=dt.date(2026, 11, 30), hook_live_verified_evidence="fixture#record"
    )
    monkeypatch.setattr(harness_bmadbuild, "load_profiles", lambda _root: ({"antigravity": recorded}, ()))
    seen: list[str] = []
    monkeypatch.setattr(harness_bmadbuild, "_resolve_binary", lambda binary, _dirs, _root: seen.append(binary) or None)

    resolution = walk.binary_present(("antigravity",))

    assert seen == ["agy"]
    (skip,) = resolution.skipped
    assert skip.code == "MRS-DISP-027" and "not found on PATH" in skip.reason


def test_antigravity_fix_turn_raises_naming_antigravity(tmp_path: Path) -> None:
    with pytest.raises(HarnessProfileError, match="antigravity"):
        render_verify_fix_argv(_antigravity(), mode="fix", binary_path="/usr/bin/agy", worktree=tmp_path, model=None)


def test_antigravity_is_not_in_bmadloop_adapter_by_profile() -> None:
    assert "antigravity" not in BMADLOOP_ADAPTER_BY_PROFILE
    assert set(BMADLOOP_ADAPTER_BY_PROFILE) == {"claude", "gemini", "copilot"}


def test_antigravity_leaves_the_gemini_binary_and_argv_pinned() -> None:
    gemini = load_packaged_profiles()["gemini"]

    assert gemini.binary == "gemini"
    assert gemini.argv == ("--skip-trust", "--yolo", "{model_args}", "-p", "{prompt}")
    assert gemini.workspace_trust is None
