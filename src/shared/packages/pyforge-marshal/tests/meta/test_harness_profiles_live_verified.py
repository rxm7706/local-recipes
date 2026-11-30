"""spec-pyforge-marshal CAP-306's success (marshal Story 135.1; the records are steward Story 156.5's): the packaged
Claude and Cursor dispatch profiles carry ``hook_live_verified`` with its evidence, each written from a live denial by
the session hook, Cursor's naming its ``conda_forge_server`` submission denial (ruling D29). No other packaged profile
carries one until its harness's hook is live-verified (Phase 3).

It reads the packaged profiles as shipped, so it runs in marshal's live-tree half.
"""

from __future__ import annotations

import datetime as dt

import pytest

from pyforge.marshal.core.harness_profile import load_packaged_profiles

pytestmark = pytest.mark.live_tree

_VERIFIED = ("claude", "cursor")


@pytest.mark.parametrize("name", _VERIFIED)
def test_harness_profiles_live_verified_claude_and_cursor_carry_the_record(name: str) -> None:
    profile = load_packaged_profiles()[name]

    assert profile.hook_record_error == "", profile.hook_record_error
    assert isinstance(profile.hook_live_verified, dt.date), f"{name} has no hook_live_verified record"
    assert profile.hook_live_verified >= dt.date(2026, 11, 30)
    evidence = profile.hook_live_verified_evidence
    assert "spec-156-5" in evidence, "the evidence names the story spec that records the live denials"
    for denied in ("direct-write-governed-path", "pixi-add-or-update", "outward-mcp-submission"):
        assert denied in evidence, f"{name}'s evidence does not name its {denied} denial"


def test_harness_profiles_live_verified_cursor_names_its_conda_forge_server_denial() -> None:
    assert "conda_forge_server" in load_packaged_profiles()["cursor"].hook_live_verified_evidence


def test_harness_profiles_live_verified_no_other_profile_carries_a_record() -> None:
    others = {
        name: profile.hook_live_verified
        for name, profile in load_packaged_profiles().items()
        if name not in _VERIFIED and (profile.hook_live_verified is not None or profile.hook_record_error)
    }

    assert others == {}, "a profile is recorded live-verified that has not been (Phase 3)"
