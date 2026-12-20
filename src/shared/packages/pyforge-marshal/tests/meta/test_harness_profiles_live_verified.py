"""MARSHL-CAP-306's success (marshal Story 135.1): the packaged Claude, Cursor and Antigravity dispatch
profiles carry ``hook_live_verified`` with its evidence, each written from a live denial by the session hook, Cursor's
and Antigravity's naming their ``conda_forge_server`` submission denial (ruling D29). Claude's record is steward Story
158.1's, re-verified from ``claude.toml``'s own argv (ruling D51); Cursor's is steward Story 158.7's, re-verified under
the argv dispatch loads (rulings D57, D85 and D86; it replaced Story 156.5's record); Antigravity's is steward Story 158.2's, from a session in a dispatch-shaped worktree
(ruling D38). No other packaged profile carries one until its harness's hook is live-verified (Phase 3).

Dispatch reads ``load_profiles(repo_root)``, where a repo overlay replaces the packaged profile of its name whole, so
an overlay of a live-verified profile must carry the packaged record too (marshal Story 137.1, operator ruling D60).

It reads the packaged profiles as shipped and the repository's overlays, so it runs in marshal's live-tree half.
"""

from __future__ import annotations

import datetime as dt
from pathlib import Path

import pytest

from pyforge.marshal.core.harness_profile import load_packaged_profiles, load_profiles

pytestmark = pytest.mark.live_tree

_VERIFIED = ("claude", "cursor", "antigravity")
#: The story spec each profile's evidence names (steward Story 158.1, the fourth look's F1): Claude's record moved to
#: Story 158.1's live session; Cursor's moved to Story 158.7's live sessions; Antigravity's is Story 158.2's. Marshal
#: Story 139.2 re-pointed Claude's and Antigravity's to the plan each story spec converted to on the ticket tree (no
#: harness re-verified, the date unchanged); steward Story 165.9 re-pointed Cursor's packaged line and its repository
#: overlay together.
_RECORDED_BY = {
    "claude": "story-the-session-hook-knows-a-submission-tool-under-a-plan.md",
    "cursor": "story-cursor-s-hook-record-is-re-verified-under-the-ar-plan.md",
    "antigravity": "story-the-session-hook-covers-antigravity-live-verifie-plan.md",
}


def _repo_root() -> Path:
    """Found when a test runs, never at import: the package half collects this module before the marker deselects it."""
    for candidate in Path(__file__).resolve().parents:
        if (candidate / "pixi.toml").is_file() and (candidate / "_bmad-output").is_dir():
            return candidate
    raise AssertionError("could not locate the repository root (pixi.toml + _bmad-output)")


@pytest.mark.parametrize("name", _VERIFIED)
def test_harness_profiles_live_verified_each_verified_profile_carries_the_record(name: str) -> None:
    profile = load_packaged_profiles()[name]

    assert profile.hook_record_error == "", profile.hook_record_error
    assert isinstance(profile.hook_live_verified, dt.date), f"{name} has no hook_live_verified record"
    assert profile.hook_live_verified >= dt.date(2026, 11, 30)
    evidence = profile.hook_live_verified_evidence
    assert _RECORDED_BY[name] in evidence, "the evidence names the story spec that records the live denials"
    for path in (word.strip("`'\"(),;") for word in evidence.split()):
        if path.startswith("_bmad-output/"):
            assert (_repo_root() / path).is_file(), f"{name}'s evidence names {path}, which this checkout does not hold"
    for denied in ("direct-write-governed-path", "pixi-add-or-update", "outward-mcp-submission"):
        assert denied in evidence, f"{name}'s evidence does not name its {denied} denial"


def test_harness_profiles_live_verified_cursor_names_its_conda_forge_server_denial() -> None:
    assert "conda_forge_server" in load_packaged_profiles()["cursor"].hook_live_verified_evidence


def test_harness_profiles_live_verified_antigravity_names_its_denial_and_its_dispatch_shaped_worktree() -> None:
    """Steward Story 158.2: the MCP denial (ruling D29) and the worktree at the path dispatch would give it (D38)."""
    evidence = load_packaged_profiles()["antigravity"].hook_live_verified_evidence
    assert "conda_forge_server" in evidence
    assert ".worktrees/dispatch-pyforge-steward-" in evidence


def test_harness_profiles_live_verified_no_other_profile_carries_a_record() -> None:
    others = {
        name: profile.hook_live_verified
        for name, profile in load_packaged_profiles().items()
        if name not in _VERIFIED and (profile.hook_live_verified is not None or profile.hook_record_error)
    }

    assert others == {}, "a profile is recorded live-verified that has not been (Phase 3)"


@pytest.mark.parametrize("name", _VERIFIED)
def test_harness_profiles_live_verified_dispatch_reads_the_packaged_record_through_the_repo_overlay(name: str) -> None:
    packaged = load_packaged_profiles()[name]
    profiles, errors = load_profiles(_repo_root())

    assert errors == (), errors
    dispatched = profiles[name]
    assert dispatched.hook_record_error == "", dispatched.hook_record_error
    assert (dispatched.hook_live_verified, dispatched.hook_live_verified_evidence) == (
        packaged.hook_live_verified,
        packaged.hook_live_verified_evidence,
    ), f"the repo overlay of {name} drops or changes its packaged hook record, so dispatch refuses it (MRS-DISP-068)"
