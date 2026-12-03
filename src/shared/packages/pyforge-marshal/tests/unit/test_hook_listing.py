"""marshal Story 136.2, operator ruling D79 (2026-12-02): before the launch, dispatch runs the profile's hook listing
in the run's dispatch worktree and refuses unless the guardrail hook is listed enabled.

agy 1.5.22 in print mode loads ``.agents/hooks.json`` in a folder it does not trust, with no prompt and no trust write
(the operator's smoke and hook probe of 2026-12-02), so the trust write alone does not show the guardrail hook will
run. The profile declares the listing (``[hook_listing]``: its argv, the hook's name and the state that means it is
on), so no code names a harness (AD-19). The listing runs through ``BmadBuildHarness``, the one module that invokes a
session-harness CLI, with a fake process standing in for ``agy``: no live ``agy`` runs here.
"""

from __future__ import annotations

from pathlib import Path

import pytest
from pyforge.core.process import ProcessError, ProcessResult

from pyforge.marshal.adapters.harness_bmadbuild import BmadBuildHarness
from pyforge.marshal.core import harness_profile
from pyforge.marshal.core.harness_profile import HarnessProfileError, load_packaged_profiles, load_profiles
from pyforge.marshal.ports.build_harness import HarnessResolution

# The names this Story adds are read as attributes at call time, so a run before them fails each test, never the
# file's collection.

_HOOK = "pyforge-session-guardrails"
#: A row in the shape the operator's hook probe saw agy 1.5.22 print: name, state, event, matcher, type, command.
_ROW = f"{_HOOK}  enabled  PreToolUse  run_command|write_to_file  command  python3 .claude/hooks/pre-shell.py"


class _FakeAgy:
    """Stands in for ``agy`` behind ``ProcessPort.run``: records each call and answers with one scripted result."""

    def __init__(
        self, *, returncode: int = 0, stdout: str = "", stderr: str = "", error: ProcessError | None = None
    ) -> None:
        self.result = ProcessResult(returncode=returncode, stdout=stdout, stderr=stderr)
        self.error = error
        self.calls: list[tuple[list[str], Path, float | None]] = []

    def run(self, argv, *, cwd: Path, timeout_s: float | None = None) -> ProcessResult:
        self.calls.append((list(argv), cwd, timeout_s))
        if self.error is not None:
            raise self.error
        return self.result


def _resolution() -> HarnessResolution:
    return HarnessResolution(
        profile="antigravity", binary_path="/usr/bin/agy", spec=load_packaged_profiles()["antigravity"]
    )


def test_hook_listing_antigravity_declares_p_slash_hooks_for_the_guardrail_hook() -> None:
    profiles = load_packaged_profiles()

    expected = harness_profile.HookListing(argv=("-p", "/hooks"), hook=_HOOK, state="enabled")
    assert profiles["antigravity"].hook_listing == expected
    assert [name for name, profile in profiles.items() if profile.hook_listing is not None] == ["antigravity"]


@pytest.mark.parametrize(
    ("table", "message"),
    [
        ("not a table", "must be a table"),
        ({"argv": ["-p", "/hooks"], "hook": _HOOK, "state": "enabled", "matcher": "x"}, "unknown 'hook_listing'"),
        ({"argv": [], "hook": _HOOK, "state": "enabled"}, "non-empty 'argv', 'hook' and 'state'"),
        ({"argv": ["-p", "/hooks"], "hook": "", "state": "enabled"}, "non-empty 'argv', 'hook' and 'state'"),
        ({"argv": ["-p", "/hooks"], "hook": _HOOK}, "non-empty 'argv', 'hook' and 'state'"),
        ({"argv": ["-p", "/hooks"], "hook": "two words", "state": "enabled"}, "must each be one word"),
    ],
    ids=["not-a-table", "unknown-key", "empty-argv", "empty-hook", "missing-state", "spaced-hook"],
)
def test_hook_listing_table_refuses_a_malformed_table(table: object, message: str) -> None:
    with pytest.raises(HarnessProfileError, match=message):
        harness_profile.parse_hook_listing(table, source="fixture")


def test_hook_listing_reads_the_state_only_from_the_row_whose_first_column_is_the_hook() -> None:
    other_rows = "\n".join(
        [
            "NAME  STATE  EVENT  MATCHER  TYPE  COMMAND",
            f"probe  enabled  Stop  -  command  /srv/{_HOOK}.sh",
            f"{_HOOK}-old  enabled  PreToolUse  -  command  old.sh",
        ]
    )

    assert harness_profile.listed_hook_state(other_rows, _HOOK) is None
    assert harness_profile.listed_hook_state(f"{other_rows}\n{_ROW}\n", _HOOK) == "enabled"
    assert harness_profile.listed_hook_state(_ROW.replace("enabled", "disabled", 1), _HOOK) == "disabled"
    assert harness_profile.listed_hook_state(f"  {_HOOK}\n", _HOOK) == ""


def test_hook_listing_runs_the_resolved_binary_in_the_worktree_and_reads_enabled(tmp_path: Path) -> None:
    agy = _FakeAgy(stdout=f"probe  enabled  Stop  -  command  log.sh\n{_ROW}\n")

    result = BmadBuildHarness(process=agy).list_hooks(tmp_path, resolution=_resolution())

    [(argv, cwd, timeout_s)] = agy.calls
    assert (argv, cwd) == (["/usr/bin/agy", "-p", "/hooks"], tmp_path)
    assert timeout_s is not None and timeout_s > 0, "a listing that cannot answer is bounded, never a hang"
    assert result.ok
    assert result.journal_payload() == {
        "argv": ["/usr/bin/agy", "-p", "/hooks"],
        "worktree_path": str(tmp_path),
        "hook": _HOOK,
        "outcome": "enabled",
        "returncode": 0,
        "row": _ROW,
    }


@pytest.mark.parametrize(
    ("agy", "reason"),
    [
        (_FakeAgy(stdout="probe  enabled  Stop  -  command  log.sh\n"), f"does not list the guardrail hook {_HOOK!r}"),
        (_FakeAgy(stdout=_ROW.replace("enabled", "disabled", 1)), "as 'disabled', not 'enabled'"),
        (_FakeAgy(returncode=1, stdout=_ROW, stderr="not signed in"), "exited 1 (not signed in)"),
        (_FakeAgy(error=ProcessError("command timed out after 60.0s: agy -p /hooks")), "could not run"),
    ],
    ids=["not-listed", "disabled", "non-zero-exit", "cannot-run"],
)
def test_hook_listing_refuses_unless_the_hook_is_listed_enabled(tmp_path: Path, agy: _FakeAgy, reason: str) -> None:
    result = BmadBuildHarness(process=agy).list_hooks(tmp_path, resolution=_resolution())

    assert not result.ok and result.outcome == "refused"
    assert reason in result.reason and "/usr/bin/agy -p /hooks" in result.reason
    payload = result.journal_payload()
    assert payload["reason"] == result.reason and "row" not in payload


def test_hook_listing_overlay_may_never_set_change_or_clear(tmp_path: Path) -> None:
    overlay = tmp_path / "_bmad-output" / "harness-profiles"
    overlay.mkdir(parents=True)
    head = '\nname = "{name}"\nbinary = "agy"\nargv = ["-p", "{{prompt}}"]\n'
    trust = (
        '[workspace_trust]\nsettings_file = "~/.gemini/antigravity-cli/settings.json"\nlist_key = "trustedWorkspaces"\n'
    )
    listing = '[hook_listing]\nargv = ["-p", "/hooks"]\nhook = "{hook}"\nstate = "{state}"\n'
    packaged = load_packaged_profiles()

    (overlay / "antigravity.toml").write_text(
        head.format(name="antigravity") + trust + listing.format(hook=_HOOK, state="enabled"), encoding="utf-8"
    )
    profiles, errors = load_profiles(tmp_path)
    assert errors == () and profiles["antigravity"].hook_listing == packaged["antigravity"].hook_listing

    for label, text in [
        ("clear", head.format(name="antigravity") + trust),
        ("change", head.format(name="antigravity") + trust + listing.format(hook=_HOOK, state="on")),
    ]:
        (overlay / "antigravity.toml").write_text(text, encoding="utf-8")
        profiles, errors = load_profiles(tmp_path)
        assert len(errors) == 1 and "never set, change or clear 'hook_listing'" in errors[0], label
        assert profiles["antigravity"] == packaged["antigravity"], f"{label}: the packaged profile stands"

    (overlay / "antigravity.toml").unlink()
    (overlay / "cursor.toml").write_text(
        head.format(name="cursor") + listing.format(hook=_HOOK, state="enabled"), encoding="utf-8"
    )
    profiles, errors = load_profiles(tmp_path)
    assert len(errors) == 1 and "never set, change or clear 'hook_listing'" in errors[0]
    assert profiles["cursor"] == packaged["cursor"], "set: the packaged cursor profile stands"
