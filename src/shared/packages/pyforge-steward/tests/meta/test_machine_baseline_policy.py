"""Story 168.2 (STEWRD-CAP-203): the checked-in machine-baseline policy holds what it says it holds.

``docs/governance/machine-baseline.toml`` names, for each allow the repository forbids, where the repository forbids it:
a row of the roster's ``session_denials``, a phrase of AGENTS.md, a team-memory record, or an entry of the checked-in
Claude Code settings. A source that no longer resolves would leave a forbidden allow named for a rule nobody can find, so
each resolves here; and the policy, run against a fixture machine, reports the three departures the 2026-12-19 audit
found on a real one. The policy names no machine's home folder.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

import pytest
from machine_baseline_testkit import _checkout, _json, _rows, _trust
from pyforge.core.flags import read_boolean

from pyforge.steward import machine_baseline
from pyforge.steward.machine_baseline import POLICY_RELATIVE_PATH, load_policy

# Story 117.4 (STEWRD-CAP-175): this module reads the live tree outside its package, so it runs in the
# station's live-tree half (pyforge-<station>-live-test) and fires on what it reads, not on every edit of the package.
pytestmark = pytest.mark.live_tree


def _repo_root() -> Path:
    here = Path(__file__).resolve()
    for ancestor in here.parents:
        if (ancestor / "scripts" / "bmad-loop-worktree").is_file():
            return ancestor
    raise AssertionError("could not locate the repo root from the test file location")


def _team_memory_root(agents_md: str) -> Path:
    """The folder AGENTS.md says its team-memory index sits in, wherever the layout puts it."""
    match = re.search(r"Read `([^`]*MEMORY\.md)` at session start", agents_md)
    assert match, "AGENTS.md no longer names its team-memory index in the `Read ... at session start` form"
    return (_repo_root() / match[1]).parent


def test_the_policy_loads_and_holds_each_kind_of_row() -> None:
    policy = load_policy(_repo_root())

    assert policy is not None
    assert {f.harness for f in policy.files} >= {"claude-code", "antigravity", "cursor", "codex"}
    assert {g.id for g in policy.guards} == {"git-hooks", "folder-trust", "attribution-off"}
    assert len({rule.id for rule in policy.forbidden}) == len(policy.forbidden), "a forbidden-allow id is used twice"
    assert {"git-push-main", "kill-by-name", "retired-bmad-launcher"} <= {rule.id for rule in policy.forbidden}


def test_every_forbidden_allow_names_a_source_that_resolves() -> None:
    root = _repo_root()
    policy = load_policy(root)
    assert policy is not None
    agents_md = (root / "AGENTS.md").read_text(encoding="utf-8")
    roster = json.loads((root / "docs/governance/guild-roster.json").read_text(encoding="utf-8"))
    denial_ids = {row["id"] for row in roster["session_denials"]}
    settings = json.loads((root / ".claude/settings.json").read_text(encoding="utf-8"))
    deny = set(settings["permissions"]["deny"])
    memory = _team_memory_root(agents_md)

    unresolved = []
    for rule in policy.forbidden:
        kind, _, ref = rule.source.partition(":")
        found = {
            "session-denial": ref in denial_ids,
            "agents-md": ref in agents_md,
            "team-memory": any(memory.rglob(f"{ref}.md")),
            "settings-deny": ref in deny,
        }[kind]
        if not found:
            unresolved.append(rule.source)

    assert unresolved == []


def test_the_policy_names_no_home_directory_path() -> None:
    text = (_repo_root() / POLICY_RELATIVE_PATH).read_text(encoding="utf-8")
    policy = load_policy(_repo_root())
    assert policy is not None

    assert not re.search(r"/home/|/Users/|~/|\$HOME|\$\{HOME\}", text)
    assert all(not spec.path.startswith(("/", "~")) for spec in policy.files)
    assert all(not guard.path.startswith(("/", "~")) for guard in policy.guards)


def test_the_policy_reads_the_checked_in_settings_for_the_attribution_and_forbids_nothing_they_allow() -> None:
    root = _repo_root()
    policy = load_policy(root)
    assert policy is not None
    reads, unreadable = machine_baseline._read_all(policy, root, root / "no-such-home")
    project = [read for read in reads if read.spec.layer == "project"]

    assert unreadable == [] and len(project) == 1
    assert machine_baseline._allow_items(policy, project) == [], "the tracked settings contradict the policy"


def test_the_policy_run_on_a_fixture_machine_reports_what_the_audit_found_on_a_real_one(tmp_path: Path) -> None:
    root = _checkout(tmp_path, policy=(_repo_root() / POLICY_RELATIVE_PATH).read_text(encoding="utf-8"))
    home = tmp_path / "home"
    _json(
        home / ".gemini" / "antigravity-cli" / "settings.json",
        {"permissions": {"allow": ["command(git commit)", "command(git push origin main)"]}, "trustedWorkspaces": []},
    )
    _json(
        root / ".claude" / "settings.local.json",
        {
            "permissions": {
                "allow": [
                    'Bash(pkill -f "http.server 8000")',
                    "Bash(bash scripts/bmad-switch pyforge-herald)",
                    "Bash(git push)",
                ]
            }
        },
    )
    _json(home / ".claude" / "settings.json", {"model": "x"})
    _trust(home, root, trusted=False)

    rows = _rows(root, home)

    allows = rows["machine-allows"].items
    assert sorted(item.split(": ", 1)[1].split(" -- ")[0] for item in allows) == [
        "Bash(bash scripts/bmad-switch pyforge-herald)",
        'Bash(pkill -f "http.server 8000")',
        "command(git push origin main)",
    ]
    assert any("session-denial:git-push-to-main" in item for item in allows)
    guards = "\n".join(rows["machine-guards"].items)
    assert "folder trust (Claude Code)" in guards and "attribution (Claude Code)" in guards
    assert "folder trust (Antigravity)" in guards


@pytest.mark.parametrize(("environment", "expected"), [("production", False), ("staging", True), ("dev", True)])
def test_the_flag_reads_off_in_production_and_on_in_staging_and_dev(
    monkeypatch: pytest.MonkeyPatch, environment: str, expected: bool
) -> None:
    monkeypatch.setenv("PYFORGE_ENVIRONMENT", environment)
    flags = _repo_root() / "src" / "platform" / "config" / "flags.json"

    assert read_boolean(machine_baseline.FLAG_KEY, default=False, flags_path=flags) is expected


def test_the_two_how_to_pages_say_what_the_check_reports_and_what_setup_installs() -> None:
    root = _repo_root()
    agent = (root / "docs/how-to/configure-your-coding-agent.md").read_text(encoding="utf-8")
    bootstrap = (root / "docs/how-to/bootstrap-a-machine-with-steward.md").read_text(encoding="utf-8")

    for row in machine_baseline.ROW_NAMES:
        assert row in agent, row
    assert machine_baseline.FLAG_KEY in agent
    assert "docs/governance/machine-baseline.toml" in agent
    assert "--dry-run" in bootstrap and "machine baseline" in bootstrap
    assert "never" in agent and "folder trust" in agent
