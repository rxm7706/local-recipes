"""Steward Story 165.1 (CAP-9 as amended): the pre-flight of a BMAD move by pinned refs.

Under STEWRD-CAP-196 the pre-flight reads the module set, the rows that move and the target's own
records from a checkout of their repository at the ref, and reports what the move would change: each installed skill
a target ``retired.toml`` renames or removes, each ``_bmad/custom/<skill>.toml`` key the target skill's
``customize.toml`` does not take, each setup question with no tracked answer, and each migration the target offers.
It writes nothing, refuses a ref that is a branch name by the lock check's own rule, and moves one repository at a
time. Every fixture is built by ``upgrade_testkit``; no test fetches anything.

It reads ``scripts/skill_lock_check.py`` outside steward's package, so it runs in steward's live-tree half.
"""

from __future__ import annotations

import json
import subprocess
from pathlib import Path

import pytest
from upgrade_testkit import (
    BMAD_METHOD,
    REPO_ROOT,
    TARGET_REF,
    git,
    isolate_git,
    target_tree,
    v7_repo,
    write,
)

from pyforge.steward import upgrade
from pyforge.steward.cli import main

pytestmark = pytest.mark.live_tree


@pytest.fixture(autouse=True)
def _isolated_git(monkeypatch: pytest.MonkeyPatch) -> None:
    isolate_git(monkeypatch)


def _commit(repo: Path, files: dict[str, str]) -> None:
    write(repo, files)
    git(repo, "add", "-A")
    git(repo, "commit", "-q", "-m", "a planted change")


def test_the_preflight_names_each_planted_change_and_writes_nothing(tmp_path: Path) -> None:
    repo = v7_repo(tmp_path / "repo")
    _commit(repo, {"_bmad/custom/bmad-alpha.toml": '[agent]\npersona = "kept"\nnonsense = "planted"\n'})
    target = target_tree(tmp_path / "target", extra_question=True)

    report = upgrade.build_preflight_report(repo=repo, target_ref=TARGET_REF, target_tree=target)

    assert [(item.kind, item.name, item.successor, item.row) for item in report.retired] == [
        ("renamed", "bmad-beta", "bmad-gamma", "method"),
        ("removed", "bmad-old", None, "method"),
    ]
    assert [(item.file, item.key, item.kind) for item in report.overrides] == [
        ("_bmad/custom/bmad-alpha.toml", "agent.nonsense", "unknown-key")
    ]
    assert [(item.module, item.key, item.scope) for item in report.questions] == [("method", "team_size", "team")]
    assert [(item.module, item.from_version, item.to_version) for item in report.migrations] == [
        ("method", "7.2.1", "7.3.0")
    ]
    assert report.added == (("method", "bmad-new"),)
    assert [row.name for row in report.rows] == ["core-tools", "method"]
    assert len(report.blocking) == 2
    assert report.skills_after(report.rows[1]) == ("bmad-alpha", "bmad-gamma", "bmod-method")
    assert git(repo, "status", "--porcelain") == ""


def test_a_clean_move_reports_nothing_that_stops_the_apply(tmp_path: Path) -> None:
    repo = v7_repo(tmp_path / "repo")
    target = target_tree(tmp_path / "target")

    report = upgrade.build_preflight_report(repo=repo, target_ref=TARGET_REF, target_tree=target)

    assert report.overrides == () and report.questions == ()
    assert report.blocking == ()
    text = upgrade.format_preflight(report, as_json=False)
    assert "renamed: bmad-beta -> bmad-gamma (row method; skills/method/bmod-method/retired.toml)" in text
    assert "removed: bmad-old" in text
    assert "method: 7.2.1 -> 7.3.0: the plans move into tickets" in text
    assert "apply:   nothing in this report stops it" in text
    assert json.loads(upgrade.format_preflight(report, as_json=True))["blocking"] == []


@pytest.mark.parametrize(
    ("override", "key", "kind"),
    [
        ('agent = "a value where the skill declares a table"\n', "agent", "type-mismatch"),
        ('[agent]\nmenu = "a value where the skill declares a list"\n', "agent.menu", "type-mismatch"),
        ('[agent.persona]\nname = "a table where the skill declares a value"\n', "agent.persona", "type-mismatch"),
        ('[workflow]\nstep = "a table the skill does not declare"\n', "workflow", "unknown-key"),
    ],
)
def test_an_override_the_target_skill_would_refuse_is_named(tmp_path: Path, override: str, key: str, kind: str) -> None:
    repo = v7_repo(tmp_path / "repo")
    _commit(repo, {"_bmad/custom/bmad-alpha.toml": override})
    target = target_tree(tmp_path / "target")

    report = upgrade.build_preflight_report(repo=repo, target_ref=TARGET_REF, target_tree=target)

    assert [(item.key, item.kind) for item in report.overrides] == [(key, kind)]


def test_the_installed_v7_rule_judges_an_override_when_it_loads(tmp_path: Path) -> None:
    # v7's own rule (the locked bmad skill's config_utils.py) also judges a value's type, which steward's table rule
    # does not: the planted int where the skill declares a string is named only when the installed rule is called.
    repo = v7_repo(tmp_path / "repo")
    installed = REPO_ROOT / ".agents/skills/bmad/scripts/config_utils.py"
    _commit(
        repo,
        {
            ".agents/skills/bmad/scripts/config_utils.py": installed.read_text(encoding="utf-8"),
            "_bmad/custom/bmad-alpha.toml": "[agent]\npersona = 7\n",
        },
    )
    target = target_tree(tmp_path / "target")

    report = upgrade.build_preflight_report(repo=repo, target_ref=TARGET_REF, target_tree=target)

    assert [(item.key, item.kind) for item in report.overrides] == [("agent.persona", "type-mismatch")]
    assert "expected str, got int" in report.overrides[0].message
    assert not any("table rule only" in note for note in report.notes)


def test_without_an_installed_rule_the_table_rule_judges_and_says_so(tmp_path: Path) -> None:
    repo = v7_repo(tmp_path / "repo")
    _commit(repo, {"_bmad/custom/bmad-alpha.toml": "[agent]\npersona = 7\n"})
    target = target_tree(tmp_path / "target")

    report = upgrade.build_preflight_report(repo=repo, target_ref=TARGET_REF, target_tree=target)

    assert report.overrides == ()
    assert any("judged by steward's table rule only: no installed config_utils.py" in note for note in report.notes)


def test_an_override_of_a_renamed_skill_is_judged_by_its_successor(tmp_path: Path) -> None:
    repo = v7_repo(tmp_path / "repo")
    _commit(repo, {"_bmad/custom/bmad-beta.toml": '[agent]\nretired_key = "planted"\n'})
    target = target_tree(tmp_path / "target")

    report = upgrade.build_preflight_report(repo=repo, target_ref=TARGET_REF, target_tree=target)

    assert [(item.file, item.key, item.kind) for item in report.overrides] == [
        ("_bmad/custom/bmad-beta.toml", "agent.retired_key", "unknown-key")
    ]


def test_an_override_of_another_repository_or_a_user_layer_is_not_this_moves(tmp_path: Path) -> None:
    repo = v7_repo(tmp_path / "repo")
    _commit(
        repo,
        {
            "_bmad/custom/bmad-tea.toml": '[agent]\nnot_this_move = "kept"\n',
            "_bmad/custom/bmad-alpha.user.toml": '[agent]\nlocal_only = "kept"\n',
            "_bmad/custom/rules.toml": 'anything = "kept"\n',
        },
    )
    target = target_tree(tmp_path / "target")

    report = upgrade.build_preflight_report(repo=repo, target_ref=TARGET_REF, target_tree=target)

    assert report.overrides == ()


def test_a_retired_name_another_row_installs_or_the_target_still_ships_is_not_reported(tmp_path: Path) -> None:
    repo = v7_repo(tmp_path / "repo")
    target = target_tree(tmp_path / "target")
    write(
        target,
        {
            "skills/method/bmod-method/retired.toml": 'removed = ["bmad-tea", "bmad-alpha", "bmad-old"]\n',
        },
    )

    report = upgrade.build_preflight_report(repo=repo, target_ref=TARGET_REF, target_tree=target)

    assert [(item.kind, item.name) for item in report.retired] == [("removed", "bmad-old")]


@pytest.mark.parametrize("ref", ["main", "next", "release/7.3", "", None])
def test_the_preflight_refuses_a_ref_that_is_not_pinned(tmp_path: Path, ref: str | None) -> None:
    repo = v7_repo(tmp_path / "repo")
    target = target_tree(tmp_path / "target")

    with pytest.raises(upgrade.UpgradeError, match="branch name|is required"):
        upgrade.build_preflight_report(repo=repo, target_ref=ref, target_tree=target)


def test_a_full_commit_and_a_prerelease_tag_are_pinned(tmp_path: Path) -> None:
    repo = v7_repo(tmp_path / "repo")
    target = target_tree(tmp_path / "target")

    for ref in ("a" * 40, "v7.3.0-next.1"):
        assert upgrade.build_preflight_report(repo=repo, target_ref=ref, target_tree=target).target_ref == ref


def test_one_move_is_one_repository(tmp_path: Path) -> None:
    repo = v7_repo(tmp_path / "repo")
    target = target_tree(tmp_path / "target")

    with pytest.raises(upgrade.UpgradeError, match="one move is one repository"):
        upgrade.build_preflight_report(repo=repo, target_ref=TARGET_REF, sources=["method", "tea"], target_tree=target)
    with pytest.raises(upgrade.UpgradeError, match="no row named nope"):
        upgrade.build_preflight_report(repo=repo, target_ref=TARGET_REF, sources=["nope"], target_tree=target)
    report = upgrade.build_preflight_report(repo=repo, target_ref=TARGET_REF, sources=["method"], target_tree=target)
    assert [row.name for row in report.rows] == ["method"]


def test_without_a_target_tree_the_target_is_fetched_by_git_at_depth_one(tmp_path: Path) -> None:
    repo = v7_repo(tmp_path / "repo")
    calls: list[list[str]] = []

    def runner(argv, cwd, env=None):
        calls.append(list(argv))
        if argv[-1] == "FETCH_HEAD":
            target_tree(Path(argv[2]))
        return subprocess.CompletedProcess(argv, 0, "", "")

    report = upgrade.build_preflight_report(repo=repo, target_ref=TARGET_REF, runner=runner)

    dest = calls[0][-1]
    assert calls == [
        ["git", "init", "-q", dest],
        ["git", "-C", dest, "fetch", "-q", "--depth", "1", f"https://github.com/{BMAD_METHOD}.git", TARGET_REF],
        ["git", "-C", dest, "checkout", "-q", "FETCH_HEAD"],
    ]
    assert [item.name for item in report.retired] == ["bmad-beta", "bmad-old"]
    assert not Path(dest).exists()  # the temporary checkout is gone


def test_the_fetch_never_waits_on_a_terminal_prompt(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    envs: list[dict[str, str] | None] = []
    # The prompt is switched off on top of the caller's environment, never in place of it: git still needs its PATH,
    # its HOME and whatever proxy the caller set (Story 165.2, the 165.1 review).
    monkeypatch.setenv("PYFORGE_FETCH_INHERITED", "kept")

    def runner(argv, cwd, env=None):
        envs.append(dict(env) if env is not None else None)
        return subprocess.CompletedProcess(argv, 0, "", "")

    upgrade.fetch_target_tree(BMAD_METHOD, TARGET_REF, tmp_path / "target", runner=runner)

    assert len(envs) == 3
    assert [(env or {}).get("GIT_TERMINAL_PROMPT") for env in envs] == ["0", "0", "0"]
    assert [(env or {}).get("PYFORGE_FETCH_INHERITED") for env in envs] == ["kept", "kept", "kept"]


def test_a_target_tree_that_is_a_checkout_at_another_ref_is_refused(tmp_path: Path) -> None:
    """DW-steward-165-1-8: `--target-tree` is read as the checkout at `--target`; when git can say it is at another
    commit than the ref names, the pre-flight refuses and names both. A tree that is no checkout, or one that does not
    hold the ref, cannot be judged and is read as given."""
    repo = v7_repo(tmp_path / "repo")
    tree = target_tree(tmp_path / "target")
    git(tree, "init", "-q", "-b", "work")
    git(tree, "add", "-A")
    git(tree, "commit", "-q", "-m", "the target")
    at_target = git(tree, "rev-parse", "HEAD").strip()
    git(tree, "tag", TARGET_REF)
    (tree / "later.txt").write_text("a later commit\n", encoding="utf-8")
    git(tree, "add", "-A")
    git(tree, "commit", "-q", "-m", "after the target")
    later = git(tree, "rev-parse", "HEAD").strip()

    with pytest.raises(upgrade.UpgradeError) as refused:
        upgrade.build_preflight_report(repo=repo, target_ref=TARGET_REF, target_tree=tree)
    assert str(refused.value) == (
        f"--target-tree {tree} is a checkout at {later[:12]}, not at {TARGET_REF} ({at_target[:12]}): check out "
        f"{TARGET_REF} there, or leave --target-tree out so git fetches it"
    )

    git(tree, "checkout", "-q", TARGET_REF)
    assert upgrade.build_preflight_report(repo=repo, target_ref=TARGET_REF, target_tree=tree).target_ref == TARGET_REF
    git(tree, "tag", "-d", TARGET_REF)  # a tree that does not hold the ref cannot be judged
    assert upgrade.build_preflight_report(repo=repo, target_ref=TARGET_REF, target_tree=tree).target_ref == TARGET_REF


def test_a_fetch_that_fails_names_the_step(tmp_path: Path) -> None:
    repo = v7_repo(tmp_path / "repo")

    def runner(argv, cwd, env=None):
        return subprocess.CompletedProcess(argv, 128 if "fetch" in argv else 0, "", "fatal: couldn't find remote ref")

    with pytest.raises(upgrade.UpgradeError, match=r"cannot fetch .* exited 128: fatal: couldn't find remote ref"):
        upgrade.build_preflight_report(repo=repo, target_ref=TARGET_REF, runner=runner)


def test_the_command_prints_the_report_and_exits_0(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    repo = v7_repo(tmp_path / "repo")
    target = target_tree(tmp_path / "target", extra_question=True)

    argv = ["upgrade", "bmad-core", "--target", TARGET_REF, "--target-tree", str(target), "--repo-root", str(repo)]
    assert main([*argv, "--json"]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["questions"] == [
        {"module": "method", "key": "team_size", "scope": "team", "record": "skills/method/bmod-method/bmod.toml"}
    ]
    assert main(["upgrade", "bmad-core", "--target", "main", "--repo-root", str(repo)]) == 1
    assert "is a branch name" in capsys.readouterr().err
