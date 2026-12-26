"""Story 168.2 (STEWRD-CAP-203): a machine's harness settings against the repository's policy.

The module under test reads a policy file and each harness's settings files, and answers three questions as data (the
rows ``machine-allows``, ``machine-guards`` and ``machine-only-denials``); ``install_baseline`` is what ``steward setup``
does for them. Every test builds its own fixture checkout and fixture home folder under ``tmp_path``: none reads the
running user's files, and none holds a real credential (the one secret-shaped string is built at run time).
"""

from __future__ import annotations

import json
import subprocess
from pathlib import Path

import pytest
from machine_baseline_testkit import (
    _POLICY,
    _checkout,
    _clean_home,
    _dirty_home,
    _json,
    _rows,
    _snapshot,
    _trust,
    _worktree,
)

from pyforge.steward import machine_baseline
from pyforge.steward.machine_baseline import (
    PolicyError,
    baseline_rows,
    entry_words,
    install_baseline,
    load_policy,
)

# ---- AC1: each contradiction, guard and denial is reported by name ----------------------------------------------------


def test_a_dirty_home_reports_each_forbidden_allow_missing_guard_and_machine_only_denial_by_name(
    tmp_path: Path,
) -> None:
    root, home = _checkout(tmp_path), tmp_path / "home"
    _dirty_home(home, root)

    rows = _rows(root, home)

    assert list(rows) == ["machine-allows", "machine-guards", "machine-only-denials"]
    allows = "\n".join(rows["machine-allows"].items)
    assert "Antigravity ~/.gemini/antigravity-cli/settings.json: command(git push origin main)" in allows
    assert "session-denial:git-push-to-main" in allows
    assert 'Claude Code .claude/settings.local.json: Bash(pkill -f "tail -f")' in allows
    assert "team-memory:stop-only-the-processes-you-started" in allows
    assert "Bash(scripts/shared-launcher pyforge-herald *)" in allows
    assert "agents-md:Address BMAD projects deliberately" in allows
    assert "Claude Code ~/.claude/settings.json: Bash(git push origin main)" in allows
    assert len(rows["machine-allows"].items) == 4
    guards = "\n".join(rows["machine-guards"].items)
    assert "folder trust (Claude Code)" in guards and "operator step: start Claude Code here" in guards
    assert "folder trust (Antigravity)" in guards
    assert "attribution (Claude Code)" in guards and "run `steward setup`" in guards
    assert "attribution (Cursor)" in guards and "operator step: set both attribution keys to false" in guards
    denials = "\n".join(rows["machine-only-denials"].items)
    assert "Claude Code ~/.claude/settings.json: Bash(rm -rf /)" in denials
    assert "destructive kubectl writes in the platform namespaces" in denials
    assert "$defaults" not in denials
    assert not any(row.ok for row in rows.values())
    assert all(row.remedy for row in rows.values())


def test_a_dirty_home_report_never_prints_a_value_the_check_does_not_use(tmp_path: Path) -> None:
    root, home = _checkout(tmp_path), tmp_path / "home"
    _dirty_home(home, root)

    shown = json.dumps([[row.detail, row.items, row.remedy] for row in baseline_rows(root, home)])

    assert "value-that-must-never-reach-a-report" not in shown
    assert str(home) not in shown, "a home path is shown as ~, never as an absolute path"


# ---- AC2: a clean home reports nothing --------------------------------------------------------------------------------


def test_a_clean_home_reports_nothing_on_each_row(tmp_path: Path) -> None:
    root, home = _checkout(tmp_path), tmp_path / "home"
    _clean_home(home, root)

    rows = _rows(root, home)

    assert [row.items for row in rows.values()] == [(), (), ()]
    assert all(row.ok and row.remedy is None for row in rows.values())


def test_a_machine_with_no_harness_files_reports_nothing(tmp_path: Path) -> None:
    root, home = _checkout(tmp_path), tmp_path / "home"
    home.mkdir()

    assert [row.items for row in baseline_rows(root, home)] == [(), (), ()]


def test_the_check_writes_nothing(tmp_path: Path) -> None:
    root, home = _checkout(tmp_path), tmp_path / "home"
    _dirty_home(home, root)
    before_home, before_root = _snapshot(home), _snapshot(root / ".claude")

    baseline_rows(root, home)

    assert _snapshot(home) == before_home and _snapshot(root / ".claude") == before_root


# ---- which allow entries are forbidden --------------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("entry", "words"),
    [
        ("Bash(git push origin main)", ["git", "push", "origin", "main"]),
        ("Bash(git push origin main:*)", ["git", "push", "origin", "main"]),
        ("command(git push origin main)", ["git", "push", "origin", "main"]),
        ("Shell(ls)", ["ls"]),
        ("Bash(pkill:*)", ["pkill"]),
        ("Bash(git push *)", ["git", "push"]),
        ('Bash(PYFORGE_PREFLIGHT_SKIP=1 PYFORGE_PREFLIGHT_SKIP_REASON=* pkill -f "a b")', ["pkill", "-f", "a b"]),
        ("EnterWorktree", []),
        ("WebFetch(domain:github.com)", []),
        ("mcp__terminal__run_in_terminal", []),
    ],
)
def test_entry_words_reads_the_command_an_allow_entry_names(entry: str, words: list[str]) -> None:
    assert entry_words(entry) == words


@pytest.mark.parametrize(
    ("entry", "reported"),
    [
        ("Bash(git push origin main)", True),
        ("Bash(git push origin main:*)", True),
        ("command(git push origin main)", True),
        ("Shell(git push origin main)", True),
        ("Bash(git push -f origin x)", True),
        ("Bash(pkill -9 -f bmad-loop)", True),
        ("Bash(pkill:*)", True),
        ("Bash(bash scripts/shared-launcher pyforge-herald)", True),
        ("Bash(./scripts/shared-launcher pyforge-herald *)", True),
        ("Bash(FOO=1 git push origin main)", True),
        ("Bash(git push)", False),
        ("Bash(git push *)", False),
        ("Bash(git push origin feature)", False),
        ("Bash(git push origin main-fix)", False),
        ("command(pixi)", False),
        ("command(git diff)", False),
        ("Bash(pgrep -f x)", False),
        ("Bash(gh pr merge * --repo rxm7706/local-recipes --merge *)", False),
        ("EnterWorktree", False),
    ],
)
def test_an_allow_entry_is_reported_when_it_names_a_forbidden_command(
    tmp_path: Path, entry: str, reported: bool
) -> None:
    root, home = _checkout(tmp_path), tmp_path / "home"
    _json(home / ".claude" / "settings.json", {"permissions": {"allow": [entry]}})

    items = _rows(root, home)["machine-allows"].items

    assert bool(items) is reported, items


def test_a_codex_rule_is_read_as_an_allow_and_a_forbidden_rule_as_a_denial(tmp_path: Path) -> None:
    root, home = _checkout(tmp_path), tmp_path / "home"
    rules = home / ".codex" / "rules"
    rules.mkdir(parents=True)
    (rules / "default.rules").write_text(
        'prefix_rule(pattern=["git", "push", "origin", "main"], decision="allow")\n'
        'prefix_rule(pattern=["git", "switch", "-c"], decision="allow")\n'
        'prefix_rule(pattern=["rm", "-rf"], decision="forbidden")\n',
        encoding="utf-8",
    )

    rows = _rows(root, home)

    assert [item.split(": ", 1)[1].split(" --")[0] for item in rows["machine-allows"].items] == ["git push origin main"]
    assert rows["machine-only-denials"].items == ("Codex ~/.codex/rules/default.rules: rm -rf",)


def test_an_entry_that_looks_like_a_credential_is_redacted_before_it_is_shown(tmp_path: Path) -> None:
    root, home = _checkout(tmp_path), tmp_path / "home"
    token = "gh" + "p_" + "A1b2C3d4E5" * 4  # built at run time: a joined literal still matches a secret scan
    _json(home / ".claude" / "settings.json", {"permissions": {"allow": [f"Bash(pkill -f {token})"]}})

    shown = "\n".join(_rows(root, home)["machine-allows"].items)

    assert token not in shown
    assert "Bash(pkill -f " in shown


def test_a_settings_file_that_does_not_parse_is_named_and_never_printed(tmp_path: Path) -> None:
    root, home = _checkout(tmp_path), tmp_path / "home"
    broken = home / ".claude" / "settings.json"
    broken.parent.mkdir(parents=True)
    broken.write_text('{"env": {"K": "text-that-must-stay-unprinted"', encoding="utf-8")
    _json(home / ".cursor" / "cli-config.json", {"permissions": {"allow": ["Shell(pkill -f x)"]}})

    rows = _rows(root, home)

    assert "~/.claude/settings.json cannot be read (JSONDecodeError)" in rows["machine-allows"].detail
    assert "text-that-must-stay-unprinted" not in json.dumps([[r.detail, r.items] for r in rows.values()])
    assert len(rows["machine-allows"].items) == 1, "the readable files are still judged"


def test_a_trust_state_file_that_does_not_parse_is_named_on_the_guards_row_and_never_printed(tmp_path: Path) -> None:
    root, home = _checkout(tmp_path), tmp_path / "home"
    home.mkdir()
    (home / ".claude.json").write_text(
        '{"oauthAccount": {"emailAddress": "text-that-must-stay-unprinted"', encoding="utf-8"
    )

    row = _rows(root, home)["machine-guards"]

    assert "~/.claude.json cannot be read (JSONDecodeError)" in row.detail
    assert "text-that-must-stay-unprinted" not in row.detail + " ".join(row.items)
    assert row.items == ()


# ---- denials the machine holds and the repository lacks ----------------------------------------------------------------


def test_a_denial_the_checked_in_settings_hold_is_not_a_machine_only_denial(tmp_path: Path) -> None:
    root, home = _checkout(tmp_path), tmp_path / "home"
    _json(root / ".claude" / "settings.json", {"permissions": {"deny": ["Bash(git push --force)"]}})
    _json(
        home / ".claude" / "settings.json",
        {"permissions": {"deny": ["Bash(git push --force *)", "Bash(git push --force:*)", "Bash(shred *)"]}},
    )

    items = _rows(root, home)["machine-only-denials"].items

    assert items == ("Claude Code ~/.claude/settings.json: Bash(shred *)",)


# ---- guards --------------------------------------------------------------------------------------------------------------


def test_a_checkout_missing_its_git_hooks_is_a_missing_guard(tmp_path: Path) -> None:
    root, home = _checkout(tmp_path, hooks=("pre-commit",)), tmp_path / "home"
    home.mkdir()

    items = _rows(root, home)["machine-guards"].items

    assert len(items) == 1 and items[0].startswith("git hooks: ") and "commit-msg" in items[0]


def test_claude_code_trusts_a_checkout_by_its_own_path_or_by_the_main_checkouts(tmp_path: Path) -> None:
    root, home = _checkout(tmp_path), tmp_path / "home"
    _clean_home(home, root)
    _trust(home, root, trusted=False)
    assert any("folder trust (Claude Code)" in item for item in _rows(root, home)["machine-guards"].items)

    _trust(home, root)
    assert _rows(root, home)["machine-guards"].items == ()

    # A worktree is trusted through the main checkout it belongs to.
    subprocess.run(
        [
            "git",
            "-C",
            str(root),
            "-c",
            "user.name=t",
            "-c",
            "user.email=t@example.com",
            "commit",
            "--allow-empty",
            "-qm",
            "x",
        ],
        check=True,
        capture_output=True,
    )
    worktree = tmp_path / "wt"
    subprocess.run(
        ["git", "-C", str(root), "worktree", "add", "-q", "--detach", str(worktree)], check=True, capture_output=True
    )
    (worktree / "docs" / "governance").mkdir(parents=True)
    (worktree / "docs" / "governance" / "machine-baseline.toml").write_text(_POLICY, encoding="utf-8")
    assert [i for i in _rows(worktree, home)["machine-guards"].items if "folder trust" in i] == []
    _trust(home, root, trusted=False)
    assert any("folder trust (Claude Code)" in i for i in _rows(worktree, home)["machine-guards"].items)


_GH_DELETE_RULE = """
[[forbidden_allow]]
id = "gh-api-delete"
command = "gh api -X DELETE"
source = "team-memory:never-delete-an-object-of-this-repository-through-gh-api-x-d"
why = "never delete a GitHub object of this repository through gh api"
"""


def test_an_allow_is_judged_by_the_command_it_runs_not_by_the_wrapper_or_spelling_around_it(tmp_path: Path) -> None:
    """The 2026-12-20 review: a prefix match missed ``git -C <dir> push origin main``, ``sudo pkill`` and
    ``gh api --method DELETE``, each the forbidden command in another spelling."""
    root, home = _checkout(tmp_path, policy=_POLICY + _GH_DELETE_RULE), tmp_path / "home"
    forbidden = [
        "Bash(git -C /some/dir push origin main)",
        "Bash(git -c core.editor=true -C /some/dir push -f)",
        "Bash(sudo pkill -f tail)",
        "Bash(sudo -u root pkill:*)",
        "Bash(gh api --method DELETE:*)",
        "Bash(gh api --method=DELETE:*)",
        "Bash(gh api -X DELETE:*)",
    ]
    fine = [
        "Bash(git -C /some/dir push origin feature)",
        "Bash(git -C /some/dir status)",
        "Bash(sudo ls /root)",
        "Bash(gh api --method GET repos/x/y)",
        "Bash(gh api repos/x/y)",
    ]
    _json(home / ".claude" / "settings.json", {"permissions": {"allow": [*forbidden, *fine]}})

    items = _rows(root, home)["machine-allows"].items

    assert len(items) == len(forbidden)
    for entry in forbidden:
        assert any(f": {entry} -- " in item for item in items), entry


def test_a_worktree_also_reads_the_main_checkouts_local_settings_file(tmp_path: Path) -> None:
    """Claude Code keeps ``.claude/settings.local.json`` at the main checkout's root, resolved through a worktree, and
    still reads one in the starting directory: both files' rules combine. The 2026-12-20 review found the allows a
    machine keeps there (``pkill``, ``scripts/shared-launcher``) invisible from a worktree, where sessions work."""
    root, home = _checkout(tmp_path), tmp_path / "home"
    _clean_home(home, root)
    _json(
        root / ".claude" / "settings.local.json",
        {"permissions": {"allow": ['Bash(pkill -f "tail -f")', "Bash(scripts/shared-launcher pyforge-herald *)"]}},
    )
    worktree = _worktree(root, tmp_path)
    _trust(home, root)

    primary = _rows(root, home)["machine-allows"].items
    from_worktree = _rows(worktree, home)["machine-allows"].items

    assert len(primary) == 2 and all(item.startswith("Claude Code .claude/settings.local.json: ") for item in primary)
    assert len(from_worktree) == 2
    assert all(item.startswith("Claude Code .claude/settings.local.json (main checkout): ") for item in from_worktree)
    assert any("pkill" in item for item in from_worktree)
    assert any("shared-launcher" in item for item in from_worktree)

    # The worktree's own file is read too, and a file read once is not reported twice.
    _json(worktree / ".claude" / "settings.local.json", {"permissions": {"allow": ["Bash(git push origin main)"]}})
    both = _rows(worktree, home)["machine-allows"].items
    assert len(both) == 3
    assert sum("(main checkout)" in item for item in both) == 2
    assert any(item.startswith("Claude Code .claude/settings.local.json: Bash(git push origin main)") for item in both)


def test_a_worktree_reads_a_main_checkout_local_file_that_cannot_be_read_by_name_only(tmp_path: Path) -> None:
    root, home = _checkout(tmp_path), tmp_path / "home"
    _clean_home(home, root)
    (root / ".claude").mkdir()
    (root / ".claude" / "settings.local.json").write_text("{not json", encoding="utf-8")
    worktree = _worktree(root, tmp_path)

    row = _rows(worktree, home)["machine-allows"]

    assert ".claude/settings.local.json (main checkout) cannot be read (JSONDecodeError)" in row.detail
    assert "not json" not in row.detail


def test_the_main_checkouts_local_attribution_decides_before_the_worktrees_own(tmp_path: Path) -> None:
    """When both local files set the same key, the main checkout's root file applies (Claude Code's documented rule)."""
    root, home = _checkout(tmp_path), tmp_path / "home"
    _clean_home(home, root)
    _json(home / ".claude" / "settings.json", {"attribution": {"commit": "x", "pr": "y"}})
    worktree = _worktree(root, tmp_path)
    _trust(home, root)
    _json(worktree / ".claude" / "settings.local.json", {"attribution": {"commit": "on", "pr": "on"}})
    assert any("attribution (Claude Code)" in item for item in _rows(worktree, home)["machine-guards"].items)

    _json(root / ".claude" / "settings.local.json", {"attribution": {"commit": "", "pr": ""}})

    assert [i for i in _rows(worktree, home)["machine-guards"].items if "attribution" in i] == []


def test_a_machine_without_git_on_the_path_still_judges_trust_by_the_checkouts_own_path(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    root, home = _checkout(tmp_path), tmp_path / "home"
    _clean_home(home, root)
    real_run = subprocess.run

    def no_git(argv: list[str], *args: object, **kwargs: object) -> subprocess.CompletedProcess[str]:
        if argv[0] == "git":
            raise FileNotFoundError("git")
        return real_run(argv, *args, **kwargs)  # type: ignore[call-overload, no-any-return]

    monkeypatch.setattr(subprocess, "run", no_git)
    monkeypatch.setattr("pyforge.steward.session._git_hooks_finding", lambda _root: type("F", (), {"ok": True})())

    assert _rows(root, home)["machine-guards"].items == ()
    _trust(home, root, trusted=False)
    assert any("folder trust (Claude Code)" in item for item in _rows(root, home)["machine-guards"].items)


def test_a_harness_that_is_not_set_up_on_this_machine_reports_no_trust_or_attribution_guard(tmp_path: Path) -> None:
    root, home = _checkout(tmp_path), tmp_path / "home"
    home.mkdir()

    assert _rows(root, home)["machine-guards"].items == ()


def test_antigravity_trusts_a_checkout_listed_by_its_own_path_or_by_a_parent_folder(tmp_path: Path) -> None:
    root, home = _checkout(tmp_path), tmp_path / "home"
    agy = home / ".gemini" / "antigravity-cli" / "settings.json"
    for trusted, expected in (
        ([], True),
        ([str(root)], False),
        ([str(root.parent)], False),
        ([str(tmp_path / "other")], True),
    ):
        _json(agy, {"trustedWorkspaces": trusted})
        missing = any("folder trust (Antigravity)" in item for item in _rows(root, home)["machine-guards"].items)
        assert missing is expected, trusted


def test_antigravity_trusts_a_worktree_only_by_its_own_path_never_through_the_main_checkout(tmp_path: Path) -> None:
    """Claude Code keys a worktree's trust on the main checkout (its documented rule); Antigravity's workspace trust has
    no such documented rule, and the 2026-12-19 audit found a fresh worktree running without the project's hooks while
    only the primary checkout was listed, so a worktree that is not itself listed is reported."""
    root, home = _checkout(tmp_path), tmp_path / "home"
    subprocess.run(
        [
            "git",
            "-C",
            str(root),
            "-c",
            "user.name=t",
            "-c",
            "user.email=t@example.com",
            "commit",
            "--allow-empty",
            "-qm",
            "x",
        ],
        check=True,
        capture_output=True,
    )
    worktree = tmp_path / "wt"
    subprocess.run(
        ["git", "-C", str(root), "worktree", "add", "-q", "--detach", str(worktree)], check=True, capture_output=True
    )
    (worktree / "docs" / "governance").mkdir(parents=True)
    (worktree / "docs" / "governance" / "machine-baseline.toml").write_text(_POLICY, encoding="utf-8")
    _json(home / ".gemini" / "antigravity-cli" / "settings.json", {"trustedWorkspaces": [str(root)]})

    def missing(checkout: Path) -> bool:
        return any("folder trust (Antigravity)" in item for item in _rows(checkout, home)["machine-guards"].items)

    assert missing(root) is False
    assert missing(worktree) is True
    _json(home / ".gemini" / "antigravity-cli" / "settings.json", {"trustedWorkspaces": [str(root), str(worktree)]})
    assert missing(worktree) is False


@pytest.mark.parametrize(
    ("layers", "off"),
    [
        ({}, False),
        ({"user": {"attribution": False}}, True),
        ({"user": {"attribution": {"commit": "", "pr": "", "sessionUrl": False}}}, True),
        ({"user": {"attribution": {"commit": "", "pr": ""}}}, True),
        ({"user": {"attribution": {"commit": ""}}}, False),
        ({"user": {"attribution": {"commit": "x", "pr": ""}}}, False),
        ({"user": {"includeCoAuthoredBy": False}}, True),
        ({"user": {"includeCoAuthoredBy": False, "attribution": {"commit": ""}}}, False),
        ({"user": {"includeCoAuthoredBy": True}}, False),
        ({"project": {"attribution": {"commit": "", "pr": ""}}}, True),
        ({"project": {"attribution": {"commit": "", "pr": ""}}, "local": {"attribution": {"pr": "text"}}}, False),
        ({"user": {"attribution": {"commit": "text", "pr": ""}}, "project": {"attribution": {"commit": ""}}}, True),
        ({"user": {"attribution": False}, "local": {"attribution": {"commit": "text"}}}, False),
    ],
)
def test_claude_code_attribution_is_off_by_the_documented_rules_across_its_three_layers(
    tmp_path: Path, layers: dict[str, dict[str, object]], off: bool
) -> None:
    root, home = _checkout(tmp_path), tmp_path / "home"
    (home / ".claude").mkdir(parents=True)
    paths = {
        "user": home / ".claude" / "settings.json",
        "project": root / ".claude" / "settings.json",
        "local": root / ".claude" / "settings.local.json",
    }
    for layer, data in layers.items():
        _json(paths[layer], data)

    items = _rows(root, home)["machine-guards"].items

    assert (not any("attribution (Claude Code)" in item for item in items)) is off, items


# ---- the policy file -------------------------------------------------------------------------------------------------------


def test_a_checkout_with_no_policy_file_evaluates_nothing(tmp_path: Path) -> None:
    root = _checkout(tmp_path, policy=None)

    rows = baseline_rows(root, tmp_path / "home")

    assert load_policy(root) is None
    assert [r.ok for r in rows] == [False, False, False]
    assert all(
        r.detail.startswith("not evaluated: this checkout holds no docs/governance/machine-baseline.toml") for r in rows
    )


@pytest.mark.parametrize(
    ("old", "new", "message"),
    [
        ('layer = "user"', 'layer = "everywhere"', "`layer` is 'everywhere'"),
        ('format = "claude-settings"', 'format = "yaml-settings"', "`format` is 'yaml-settings'"),
        ('match = "word"', 'match = "regex"', "`match` is 'regex'"),
        ('source = "session-denial:git-push-to-main"', 'source = "hearsay"', "`source` must be"),
        ('id = "git-hooks"', 'id = "firewall"', "`id` is 'firewall'"),
        ("install = false", "install = true", "only a documented setting is installed"),
    ],
)
def test_a_policy_row_this_module_does_not_know_is_a_named_error_never_a_silent_pass(
    tmp_path: Path, old: str, new: str, message: str
) -> None:
    assert old in _POLICY
    root = _checkout(tmp_path, policy=_POLICY.replace(old, new, 1))

    with pytest.raises(PolicyError, match=message):
        load_policy(root)
    assert all(
        r.detail.startswith("not evaluated: ") and message in r.detail for r in baseline_rows(root, tmp_path / "h")
    )


def test_a_policy_file_that_is_not_toml_is_a_named_error(tmp_path: Path) -> None:
    root = _checkout(tmp_path, policy="[[file\n")

    with pytest.raises(PolicyError, match="docs/governance/machine-baseline.toml cannot be read"):
        load_policy(root)


# ---- what `steward setup` installs ------------------------------------------------------------------------------------------


def _claude_settings(home: Path) -> dict[str, object]:
    return json.loads((home / ".claude" / "settings.json").read_text(encoding="utf-8"))


def test_setup_switches_claude_code_attribution_off_in_the_documented_form_and_keeps_every_other_key(
    tmp_path: Path,
) -> None:
    root, home = _checkout(tmp_path), tmp_path / "home"
    path = _json(home / ".claude" / "settings.json", {"model": "x", "permissions": {"allow": ["Bash(ls)"]}}, indent=4)
    path.chmod(0o640)

    writes, remaining = install_baseline(root, home)

    assert [(w.harness, w.target, w.ok) for w in writes] == [("claude-code", "~/.claude/settings.json", True)]
    assert "switched attribution off in ~/.claude/settings.json" in writes[0].detail
    assert _claude_settings(home) == {
        "model": "x",
        "permissions": {"allow": ["Bash(ls)"]},
        "attribution": {"commit": "", "pr": "", "sessionUrl": False},
    }
    text = path.read_text(encoding="utf-8")
    assert text.startswith('{\n    "model"') and text.endswith("}\n"), "indent and final newline stay"
    assert path.stat().st_mode & 0o777 == 0o640
    assert not [p for p in path.parent.iterdir() if p != path], "no temporary file is left"
    assert all("attribution (Claude Code)" not in item for item in remaining)


def test_setup_keeps_the_other_keys_of_an_attribution_object_and_is_idempotent(tmp_path: Path) -> None:
    root, home = _checkout(tmp_path), tmp_path / "home"
    _json(home / ".claude" / "settings.json", {"attribution": {"commit": "text", "other": 1}})

    install_baseline(root, home)
    first = (home / ".claude" / "settings.json").read_bytes()
    writes, _ = install_baseline(root, home)

    assert _claude_settings(home)["attribution"] == {"commit": "", "other": 1, "pr": "", "sessionUrl": False}
    assert (home / ".claude" / "settings.json").read_bytes() == first
    assert [w.detail for w in writes] == ["Claude Code: attribution is already off"]


def test_setup_creates_the_settings_file_only_where_the_harness_folder_exists(tmp_path: Path) -> None:
    root, home = _checkout(tmp_path), tmp_path / "home"
    home.mkdir()
    assert install_baseline(root, home)[0] == ()
    assert list(home.iterdir()) == [], "a machine with no Claude Code folder gets no file"

    (home / ".claude").mkdir()
    writes, _ = install_baseline(root, home)

    assert [w.ok for w in writes] == [True]
    assert _claude_settings(home) == {"attribution": {"commit": "", "pr": "", "sessionUrl": False}}


def test_setup_writes_through_a_symbolic_link_and_keeps_the_link(tmp_path: Path) -> None:
    root, home = _checkout(tmp_path), tmp_path / "home"
    target = _json(tmp_path / "dotfiles" / "claude-settings.json", {"model": "x"})
    (home / ".claude").mkdir(parents=True)
    link = home / ".claude" / "settings.json"
    link.symlink_to(target)

    install_baseline(root, home)

    assert link.is_symlink() and link.resolve() == target.resolve()
    assert json.loads(target.read_text(encoding="utf-8"))["attribution"]["commit"] == ""


def test_setup_leaves_a_file_that_is_not_json_untouched_and_says_so(tmp_path: Path) -> None:
    root, home = _checkout(tmp_path), tmp_path / "home"
    path = home / ".claude" / "settings.json"
    path.parent.mkdir(parents=True)
    path.write_text("{ not json", encoding="utf-8")

    writes, _ = install_baseline(root, home)

    assert path.read_text(encoding="utf-8") == "{ not json"
    assert [w.ok for w in writes] == [False]
    assert "could not switch attribution off in ~/.claude/settings.json" in writes[0].detail
    assert (writes[0].remedy or "").startswith("operator step: set attribution.commit")


def test_setup_does_nothing_where_the_checked_in_settings_already_switch_attribution_off(tmp_path: Path) -> None:
    root, home = _checkout(tmp_path), tmp_path / "home"
    _json(root / ".claude" / "settings.json", {"attribution": {"commit": "", "pr": ""}})
    before = _json(home / ".claude" / "settings.json", {"model": "x"}).read_bytes()

    writes, _ = install_baseline(root, home)

    assert [w.detail for w in writes] == ["Claude Code: attribution is already off"]
    assert (home / ".claude" / "settings.json").read_bytes() == before


def test_setup_reports_folder_trust_and_an_undocumented_key_but_never_writes_either(tmp_path: Path) -> None:
    root, home = _checkout(tmp_path), tmp_path / "home"
    _dirty_home(home, root)
    state_before = (home / ".claude.json").read_bytes()
    cursor_before = (home / ".cursor" / "cli-config.json").read_bytes()
    agy_before = (home / ".gemini" / "antigravity-cli" / "settings.json").read_bytes()

    _, remaining = install_baseline(root, home)

    text = "\n".join(remaining)
    assert "folder trust (Claude Code)" in text and "operator step: start Claude Code here" in text
    assert "folder trust (Antigravity)" in text
    assert "attribution (Cursor)" in text
    assert "attribution (Claude Code)" not in text
    assert (home / ".claude.json").read_bytes() == state_before
    assert (home / ".cursor" / "cli-config.json").read_bytes() == cursor_before
    assert (home / ".gemini" / "antigravity-cli" / "settings.json").read_bytes() == agy_before


def test_a_dry_run_writes_nothing_and_says_what_it_would_write(tmp_path: Path) -> None:
    root, home = _checkout(tmp_path), tmp_path / "home"
    _dirty_home(home, root)
    before = _snapshot(home)

    writes, remaining = install_baseline(root, home, dry_run=True)

    assert _snapshot(home) == before
    assert [w.detail for w in writes] == ["Claude Code: would switch attribution off in ~/.claude/settings.json"]
    assert all("attribution (Claude Code)" not in item for item in remaining), "what setup would fix is not listed"
    assert any("folder trust" in item for item in remaining)


def test_after_setup_the_check_reports_no_missing_guard_except_folder_trust(tmp_path: Path) -> None:
    root, home = _checkout(tmp_path), tmp_path / "home"
    _dirty_home(home, root)
    _json(
        home / ".cursor" / "cli-config.json",
        {"attribution": {"attributeCommitsToAgent": False, "attributePRsToAgent": False}},
    )

    install_baseline(root, home)
    items = _rows(root, home)["machine-guards"].items

    assert [item.split(" -- ")[0] for item in items] == [
        "folder trust (Claude Code): this checkout is not trusted, so the harness runs none of its hooks",
        "folder trust (Antigravity): this checkout is not trusted, so the harness runs none of its hooks",
    ]


def test_a_policy_that_cannot_be_read_is_a_failed_write_and_not_a_traceback(tmp_path: Path) -> None:
    root = _checkout(tmp_path, policy="[[file\n")

    writes, remaining = install_baseline(root, tmp_path / "home")

    assert [(w.ok, w.detail.startswith("not installed: ")) for w in writes] == [(False, True)]
    assert remaining == ()


def test_the_suite_reads_the_flag_off_unless_a_test_turns_it_on() -> None:
    assert machine_baseline.baseline_enabled() is False
