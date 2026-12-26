"""Steward Story 165.1 (CAP-10 as amended): the apply of a BMAD move, by STEWRD-CAP-196 with STEWRD-CAP-14.

The apply runs on a committed tree, never on ``main``, on a new review branch, in three forms: the add form installs
the moved rows at the target ref through the Skills CLI the locked ``bmad-method`` package carries, the restore form
restores from the lock by the frozen form, and the update form moves skills by the update form. Each then runs setup
with the tracked answers and the override check, and holds the tree to the lock check, each of which stops it; an
apply whose installs change nothing is a refusal, never a green. Skill Forge is a row of the module set like any other
(CAP-15; Story 173.1), so the apply has no step of its own for it.

Every program the apply runs is ``upgrade_testkit.FakeTools``: no test runs the Skills CLI, setup, the override check
or the network. The tree each test ends on is held to this repository's own layout check
(``scripts/skill_lock_check.py``), run as its command, so it runs in steward's live-tree half.
"""

from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
import sys
import tomllib
from pathlib import Path

import pytest
from upgrade_testkit import (
    BMAD_METHOD,
    CURRENT_REF,
    CURRENT_SHA,
    SEVEN,
    TARGET_REF,
    TARGET_SHA,
    TEA_SHA,
    THREE,
    FakeTools,
    git,
    isolate_git,
    read_lock,
    target_tree,
    v7_repo,
    write,
)

from pyforge.steward import skill_tree, upgrade
from pyforge.steward.cli import main

pytestmark = pytest.mark.live_tree


@pytest.fixture(autouse=True)
def _isolated_git(monkeypatch: pytest.MonkeyPatch) -> None:
    isolate_git(monkeypatch)


def _layout_check(root: Path) -> tuple[int, list[str]]:
    """The layout check's exit code and its finding lines, run as its command on the fixture."""
    done = subprocess.run(
        [sys.executable, str(root / "scripts/skill_lock_check.py"), "--root", str(root)],
        capture_output=True,
        text=True,
        check=False,
    )
    lines = [line for line in done.stdout.splitlines() if line.startswith("skill-lock-check: [")]
    return done.returncode, lines + [line for line in done.stderr.splitlines() if line]


def _branches(repo: Path) -> list[str]:
    return git(repo, "branch", "--format=%(refname:short)").split()


def _rows(repo: Path) -> dict[str, dict]:
    data = tomllib.loads((repo / "docs/governance/bmad-module-set.toml").read_text(encoding="utf-8"))
    return {row["name"]: row for row in data["source"]}


def _add_apply(tmp_path: Path, **tools) -> tuple[Path, FakeTools, upgrade.ApplyReport]:
    repo = v7_repo(tmp_path / "repo")
    target = target_tree(tmp_path / "target")
    tools.setdefault("setup_moves", {"bmad-beta": "bmad-gamma"})
    fake = FakeTools(repo, target=target, **tools)
    report = upgrade.apply_bmad_core_upgrade(
        repo=repo, target_ref=TARGET_REF, target_tree=target, runner=fake, skills_cli=Path("/fake/cli.mjs")
    )
    return repo, fake, report


def test_the_fixture_estate_passes_the_layout_check(tmp_path: Path) -> None:
    repo = v7_repo(tmp_path / "repo")

    assert _layout_check(repo) == (0, [])


def test_an_add_apply_moves_the_rows_and_the_layout_check_exits_0(tmp_path: Path) -> None:
    repo, fake, report = _add_apply(tmp_path)

    assert report.ok, upgrade.format_apply(report, as_json=False)
    assert git(repo, "rev-parse", "--abbrev-ref", "HEAD").strip() == f"steward/bmad-core-upgrade-{TARGET_REF}"
    argvs = fake.argvs()
    assert all(Path(args[0]).name == "node" and args[1] == "/fake/cli.mjs" for args in argvs[:3])
    assert [args[2:] for args in argvs[:3]] == [
        ("add", f"{BMAD_METHOD}/skills/core-tools#{TARGET_REF}", "-s", "bmad-delta", "-a", *THREE, "-y"),
        (
            "add",
            f"{BMAD_METHOD}/skills/method#{TARGET_REF}",
            "-s",
            "bmad-alpha",
            "bmad-gamma",
            "bmod-method",
            "-a",
            *THREE,
            "-y",
        ),
        ("remove", "bmad-beta", "bmad-old", "-a", *THREE, "-y"),
    ]
    env = fake.calls[0][1]
    assert env is not None and env["DO_NOT_TRACK"] == "1"
    assert argvs[3][1:] == (str(repo / "scripts/bmad_setup.py"), "--project-root", str(repo))
    assert argvs[4][1:] == (str(repo / "scripts/bmad_override_check.py"), "--project-root", str(repo))
    assert [step.name for step in report.steps] == [
        "skills-cli add core-tools",
        "skills-cli add method",
        "skills-cli remove",
        "setup",
        "override-check",
        "lock-check",
    ]

    rows = _rows(repo)
    assert (rows["method"]["ref"], rows["method"]["commit"]) == (TARGET_REF, TARGET_SHA)
    assert rows["method"]["skills"] == ["bmad-alpha", "bmad-gamma", "bmod-method"]
    assert (rows["core-tools"]["ref"], rows["core-tools"]["commit"]) == (TARGET_REF, TARGET_SHA)
    assert (rows["tea"]["ref"], rows["tea"]["commit"]) == ("v1.0.0", TEA_SHA)
    text = (repo / "docs/governance/bmad-module-set.toml").read_text(encoding="utf-8")
    assert "# The BMAD module set of the fixture: a comment the apply keeps." in text
    assert "# The method row." in text
    assert set(read_lock(repo)) == {"bmad-delta", "bmad-alpha", "bmad-gamma", "bmod-method", "bmad-tea"}
    assert report.custom_changes == ()
    assert any(
        "setup moved _bmad/custom/bmad-beta.toml to _bmad/custom/bmad-gamma.toml" in note for note in report.notes
    )

    git(repo, "add", "-A")
    assert _layout_check(repo) == (0, [])
    assert "verdict:  ok" in upgrade.format_apply(report, as_json=False)


def _skill_state(repo: Path, name: str) -> tuple[dict[str, str], list[str], dict[str, str] | None]:
    """A skill's folder as a digest of each file, its harness links' text, and its lock row."""
    folder = repo / skill_tree.CANONICAL / name
    files = {
        path.relative_to(folder).as_posix(): hashlib.sha256(path.read_bytes()).hexdigest()
        for path in sorted(folder.rglob("*"))
        if path.is_file()
    }
    links = [
        os.readlink(repo / harness / name)
        for harness in skill_tree.HARNESS_FOLDERS
        if (repo / harness / name).is_symlink()
    ]
    return files, links, read_lock(repo).get(name)


def test_the_apply_removes_what_the_skills_cli_leaves_of_a_retired_skill(tmp_path: Path) -> None:
    """Steward Story 170.1 (STEWRD-CAP-209): the Skills CLI's remove can take a retired skill's harness links only,
    as 1.9.1 did in the v7.3.0 rehearsal of 2026-12-22, where the apply stopped at its lock check on the folder and
    the lock row the CLI left. The apply takes away what is left, names each skill, and keeps every other skill."""
    repo = v7_repo(tmp_path / "repo")
    target = target_tree(tmp_path / "target")
    kept = _skill_state(repo, "bmad-tea")
    fake = FakeTools(repo, target=target, setup_moves={"bmad-beta": "bmad-gamma"}, remove_takes_links_only=True)

    report = upgrade.apply_bmad_core_upgrade(
        repo=repo, target_ref=TARGET_REF, target_tree=target, runner=fake, skills_cli=Path("/fake/cli.mjs")
    )

    assert report.ok, upgrade.format_apply(report, as_json=False)
    for name in ("bmad-beta", "bmad-old"):
        assert not os.path.lexists(repo / skill_tree.CANONICAL / name)
        assert not any(os.path.lexists(repo / harness / name) for harness in skill_tree.HARNESS_FOLDERS)
        assert name not in read_lock(repo)
        assert any(f"retired skill {name}" in note for note in report.notes), report.notes
    assert [step.name for step in report.steps][-1] == "lock-check"
    assert _skill_state(repo, "bmad-tea") == kept
    git(repo, "add", "-A")
    assert _layout_check(repo) == (0, [])


def test_removing_a_retired_skill_takes_its_harness_links_when_the_skills_cli_left_them(tmp_path: Path) -> None:
    """Review of Story 170.1 (2026-12-23): in the apply test above the Skills CLI takes the links itself, so that test
    still passes with the link removal taken out of ``_remove_retired_skill``. Here the CLI removed nothing: the step
    takes the folder, each harness link and the lock row and names all three, and a second call finds nothing left."""
    repo = v7_repo(tmp_path / "repo")
    links = [repo / harness / "bmad-beta" for harness in skill_tree.HARNESS_FOLDERS]
    assert links and all(link.is_symlink() for link in links)

    assert upgrade._remove_retired_skill(repo, "bmad-beta") == ("its folder", "its harness links", "its lock row")

    assert not os.path.lexists(repo / skill_tree.CANONICAL / "bmad-beta")
    assert not any(os.path.lexists(link) for link in links)
    assert "bmad-beta" not in read_lock(repo)
    assert upgrade._remove_retired_skill(repo, "bmad-beta") == ()


def test_a_retired_skill_the_skills_cli_removed_whole_is_named_and_nothing_else_goes(tmp_path: Path) -> None:
    """Steward Story 170.1: a remove that took the folder, the links and the row leaves the apply nothing to take."""
    repo, _fake, report = _add_apply(tmp_path)

    assert report.ok, upgrade.format_apply(report, as_json=False)
    named = [note for note in report.notes if note.startswith("retired skill ")]
    assert [note.split()[2] for note in named] == ["bmad-beta", "bmad-old"]
    assert all("the Skills CLI's remove left" not in note for note in named)
    assert set(read_lock(repo)) == {"bmad-delta", "bmad-alpha", "bmad-gamma", "bmod-method", "bmad-tea"}


@pytest.mark.parametrize("ref", ["main", "next", "7.3", None])
def test_the_apply_refuses_a_ref_that_is_not_pinned_before_any_branch(tmp_path: Path, ref: str | None) -> None:
    repo = v7_repo(tmp_path / "repo")
    fake = FakeTools(repo)

    with pytest.raises(upgrade.UpgradeError, match="branch name|is required"):
        upgrade.apply_bmad_core_upgrade(repo=repo, target_ref=ref, runner=fake)

    assert _branches(repo) == ["work"] and fake.calls == []


def test_the_apply_refuses_a_dirty_tree_before_any_branch(tmp_path: Path) -> None:
    repo = v7_repo(tmp_path / "repo")
    write(repo, {"_bmad/custom/bmad-alpha.toml": '[agent]\npersona = "uncommitted"\n'})
    fake = FakeTools(repo)

    with pytest.raises(upgrade.UpgradeError, match="clean working tree"):
        upgrade.apply_bmad_core_upgrade(repo=repo, target_ref=TARGET_REF, runner=fake)

    assert _branches(repo) == ["work"] and fake.calls == []


@pytest.mark.parametrize("form", ["add", "restore", "update"])
def test_the_apply_refuses_main_before_any_branch(tmp_path: Path, form: str) -> None:
    repo = v7_repo(tmp_path / "repo", branch="main")
    fake = FakeTools(repo)

    with pytest.raises(upgrade.UpgradeError, match="refuse to apply on main"):
        upgrade.apply_bmad_core_upgrade(
            repo=repo, form=form, target_ref=TARGET_REF if form == "add" else None, runner=fake
        )

    assert _branches(repo) == ["main"] and fake.calls == []


def test_the_apply_refuses_a_question_without_an_answer_before_any_branch(tmp_path: Path) -> None:
    repo = v7_repo(tmp_path / "repo")
    target = target_tree(tmp_path / "target", extra_question=True)
    fake = FakeTools(repo, target=target)

    module_set = (repo / "docs/governance/bmad-module-set.toml").read_bytes()

    with pytest.raises(upgrade.UpgradeError, match=r"setup question method\.team_size .* has no answer"):
        upgrade.apply_bmad_core_upgrade(repo=repo, target_ref=TARGET_REF, target_tree=target, runner=fake)

    assert _branches(repo) == ["work"] and fake.calls == []
    assert (repo / "docs/governance/bmad-module-set.toml").read_bytes() == module_set
    assert git(repo, "status", "--porcelain") == ""


def test_the_apply_refuses_without_the_skills_cli_before_any_branch(tmp_path: Path) -> None:
    repo = v7_repo(tmp_path / "repo")

    with pytest.raises(upgrade.UpgradeError, match="the Skills CLI .* is missing"):
        upgrade.apply_bmad_core_upgrade(repo=repo, form="restore", skills_cli=tmp_path / "no-such-cli.mjs", runner=None)

    assert _branches(repo) == ["work"]


def test_an_update_that_moves_a_skill_to_a_ref_no_row_names_stops_at_the_lock_check(tmp_path: Path) -> None:
    repo = v7_repo(tmp_path / "repo")
    fake = FakeTools(repo, update_moves=("bmad-alpha",), update_ref="v7.9.9")

    report = upgrade.apply_bmad_core_upgrade(repo=repo, form="update", runner=fake, skills_cli=Path("/fake/cli.mjs"))

    assert fake.argvs()[0][2:] == ("update", "-p", "-y")
    assert report.stopped_at == "lock-check"
    assert not report.ok
    assert (
        "skill-lock-check: [row] bmad-alpha: the lock's ref 'v7.9.9' is not its row's 'v7.2.1'" in report.lock_findings
    )
    assert "stopped:  at lock-check" in upgrade.format_apply(report, as_json=False)


def test_no_skills_cli_call_of_an_add_apply_carries_a_harness_name_that_is_no_install_id(tmp_path: Path) -> None:
    """Story 172.2 (STEWRD-REQ-81): the ids after ``-a`` are the module set's install ids and no other id, so no
    name of a harness that is not an install id too."""
    _repo, fake, _report = _add_apply(tmp_path)

    served_only = set(SEVEN) - set(THREE)
    calls = [args for args in fake.argvs() if "-a" in args]
    assert calls, fake.argvs()
    for args in calls:
        agents = args[args.index("-a") + 1 : args.index("-y")]
        assert agents == THREE, args
        assert not served_only.intersection(agents), args


#: What may stand where the module set's ``install_ids`` line stands, none of it a list of ids. The string is one
#: with no hyphen, so that a reader that walked its letters would take each for an id.
_NO_USABLE_INSTALL_IDS = {
    "no key": "",
    "an empty list": "install_ids = []\n",
    "a string": 'install_ids = "universal"\n',
    "a list with a number": 'install_ids = ["claude-code", 5]\n',
    "an empty id": 'install_ids = ["claude-code", ""]\n',
    "an id that starts with a dash": 'install_ids = ["--global", "devin", "universal"]\n',
    "a blank id": 'install_ids = [" "]\n',
    "a star": "install_ids = ['*']\n",
    "a dash after a space": 'install_ids = ["claude-code", " --global"]\n',
    "two ids in one entry": 'install_ids = ["claude-code devin"]\n',
}


def _replace_install_ids(repo: Path, line: str) -> None:
    module_set = repo / "docs/governance/bmad-module-set.toml"
    text = module_set.read_text(encoding="utf-8")
    assert "\ninstall_ids = " in text
    module_set.write_text(
        "".join(line if kept.startswith("install_ids = ") else kept for kept in text.splitlines(keepends=True)),
        encoding="utf-8",
    )
    git(repo, "commit", "-qam", "the module set's install ids are changed")


@pytest.mark.parametrize("form", ["add", "restore"])
@pytest.mark.parametrize("line", _NO_USABLE_INSTALL_IDS.values(), ids=_NO_USABLE_INSTALL_IDS.keys())
def test_an_apply_on_a_module_set_with_no_usable_install_ids_is_refused_before_anything_runs(
    tmp_path: Path, form: str, line: str
) -> None:
    """Story 172.2 (STEWRD-REQ-81): the add and restore forms name the key and run nothing when ``install_ids`` is
    missing, empty, no list, or holds an entry that is no id (``skill_tree.is_install_id``). They do not fall back to
    the harness names, and they do not go on with the entries that are left."""
    repo = v7_repo(tmp_path / "repo")
    _replace_install_ids(repo, line)
    fake = FakeTools(repo, target=target_tree(tmp_path / "target"))
    branches = _branches(repo)
    moved = {"target_ref": TARGET_REF, "target_tree": tmp_path / "target"} if form == "add" else {}

    with pytest.raises(upgrade.UpgradeError, match="install_ids"):
        upgrade.apply_bmad_core_upgrade(repo=repo, form=form, runner=fake, skills_cli=Path("/fake/cli.mjs"), **moved)

    assert fake.calls == []
    assert _branches(repo) == branches


def test_the_update_form_names_no_agent_and_reads_no_install_id(tmp_path: Path) -> None:
    """The Skills CLI's ``update`` takes no ``-a``, so the update form is as it was before Story 172.2: it names no
    agent, and a module set with no install ids does not stop it (DW-steward-172-2-1 holds what that leaves)."""
    repo = v7_repo(tmp_path / "repo")
    _replace_install_ids(repo, "")
    fake = FakeTools(repo, update_moves=("bmad-alpha",), update_ref="v7.9.9")

    upgrade.apply_bmad_core_upgrade(repo=repo, form="update", runner=fake, skills_cli=Path("/fake/cli.mjs"))

    assert fake.argvs()[0][2:] == ("update", "-p", "-y")


def test_an_apply_whose_installs_change_nothing_is_a_refusal(tmp_path: Path) -> None:
    repo = v7_repo(tmp_path / "repo")
    fake = FakeTools(repo)

    report = upgrade.apply_bmad_core_upgrade(repo=repo, form="restore", runner=fake, skills_cli=Path("/fake/cli.mjs"))

    assert fake.argvs()[0][2:] == ("install", "--frozen-lockfile", "-a", *THREE)
    assert report.stopped_at is None and report.lock_findings == ()
    assert report.zero_diff and not report.ok
    assert json.loads(upgrade.format_apply(report, as_json=True))["trap_id"] == upgrade.TRAP_SILENT_NOOP_APPLY
    assert "a refusal" in upgrade.format_apply(report, as_json=False)


def test_an_add_whose_cli_writes_nothing_is_a_refusal_and_stops_at_the_lock_check(tmp_path: Path) -> None:
    repo, _fake, report = _add_apply(tmp_path, cli_writes=False, setup_moves={})

    assert report.zero_diff and not report.ok
    assert report.stopped_at == "lock-check"
    assert any(
        f"the lock's ref '{CURRENT_REF}' is not its row's '{TARGET_REF}'" in line for line in report.lock_findings
    )


@pytest.mark.parametrize(
    ("tools", "stopped"),
    [({"setup_exit": 1}, "setup"), ({"override_exit": 1}, "override-check"), ({"override_exit": 2}, "override-check")],
)
def test_setup_or_the_override_check_stops_the_apply(tmp_path: Path, tools: dict, stopped: str) -> None:
    repo, fake, report = _add_apply(tmp_path, **tools)

    assert report.stopped_at == stopped and not report.ok
    names = [step.name for step in report.steps]
    assert names[-1] == stopped and "lock-check" not in names
    assert f"NOT {stopped}" in upgrade.format_apply(report, as_json=False)


LAID = {"_bmad/method/scripts/run.py": "print('laid')\n", "_bmad/method/scripts/data/a.json": "{}\n"}


def test_an_apply_records_the_scripts_setup_laid_and_the_layout_check_holds_them(tmp_path: Path) -> None:
    """Story 173.1: agent sessions run what setup lays under ``_bmad/<code>/scripts/``, so the apply writes its digest
    into the module's row, and a file changed, added or removed there without the duty is a finding."""
    repo, _fake, report = _add_apply(tmp_path, setup_writes=LAID)

    assert report.ok, upgrade.format_apply(report, as_json=False)
    digests = {name: row.get("scripts_digest") for name, row in _rows(repo).items()}
    expected = skill_tree._load_layout_check(repo / "scripts/skill_lock_check.py").scripts_digest(
        repo / "_bmad/method/scripts"
    )
    assert digests == {"core-tools": None, "method": expected, "tea": None}
    assert "row method: scripts_digest is that of _bmad/method/scripts as setup laid it" in report.notes
    assert _layout_check(repo) == (0, [])

    script = repo / "_bmad/method/scripts/run.py"
    body = script.read_bytes()

    def finding() -> bool:
        code, lines = _layout_check(repo)
        assert all(line.startswith("skill-lock-check: [scripts] method: ") for line in lines), lines
        return (code, len(lines)) == (1, 1)

    script.write_bytes(body + b"#")
    assert finding(), "a changed byte passes"
    script.unlink()
    assert finding(), "a removed file passes"
    script.write_bytes(body)
    write(repo, {"_bmad/method/scripts/extra.py": "planted\n"})
    assert finding(), "an added file passes"
    (repo / "_bmad/method/scripts/extra.py").unlink()
    assert _layout_check(repo) == (0, [])


def test_a_later_apply_records_what_setup_lays_then(tmp_path: Path) -> None:
    repo, _fake, _report = _add_apply(tmp_path, setup_writes=LAID)
    first = _rows(repo)["method"]["scripts_digest"]
    git(repo, "add", "-A")
    git(repo, "commit", "-q", "-m", "the move")
    fake = FakeTools(repo, setup_writes={"_bmad/method/scripts/run.py": "print('laid again')\n"})

    report = upgrade.apply_bmad_core_upgrade(repo=repo, form="restore", runner=fake, skills_cli=Path("/fake/cli.mjs"))

    assert report.ok, upgrade.format_apply(report, as_json=False)
    assert _rows(repo)["method"]["scripts_digest"] != first
    text = (repo / "docs/governance/bmad-module-set.toml").read_text(encoding="utf-8")
    assert text.count("scripts_digest") == 1
    assert _layout_check(repo) == (0, [])


def test_a_module_whose_scripts_are_gone_loses_its_digest_and_an_unchanged_one_is_not_rewritten(tmp_path: Path) -> None:
    repo = v7_repo(tmp_path / "repo")
    path = repo / "docs/governance/bmad-module-set.toml"
    before = path.read_text(encoding="utf-8")
    write(repo, LAID)

    assert len(upgrade.record_scripts_digests(repo)) == 1
    assert upgrade.record_scripts_digests(repo) == ()
    assert [line for line in path.read_text(encoding="utf-8").splitlines() if line not in before.splitlines()] == [
        f'scripts_digest = "{_rows(repo)["method"]["scripts_digest"]}"'
    ]
    shutil.rmtree(repo / "_bmad/method/scripts")
    assert upgrade.record_scripts_digests(repo) == (
        "row method: scripts_digest is taken away, since setup lays no _bmad/method/scripts",
    )
    assert path.read_text(encoding="utf-8") == before


def test_a_setup_that_fails_records_no_digest(tmp_path: Path) -> None:
    repo, _fake, report = _add_apply(tmp_path, setup_writes=LAID, setup_exit=1)

    assert report.stopped_at == "setup"
    assert "scripts_digest" not in _rows(repo)["method"]


def test_the_command_runs_the_apply_forms_only_with_apply(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    repo = v7_repo(tmp_path / "repo")

    assert main(["upgrade", "bmad-core", "--restore", "--repo-root", str(repo)]) == 1
    assert "add --apply" in capsys.readouterr().err
    assert main(["upgrade", "bmad-core", "--apply", "--restore", "--update", "--repo-root", str(repo)]) == 1
    assert "pass one" in capsys.readouterr().err
    assert main(["upgrade", "bmad-core", "--apply", "--restore", "--target", TARGET_REF, "--repo-root", str(repo)]) == 1
    assert "--target is the add form's" in capsys.readouterr().err
    assert _branches(repo) == ["work"]


@pytest.mark.parametrize("form", ["--restore", "--update"])
@pytest.mark.parametrize(
    ("flag", "value"), [("--source", "method"), ("--target-tree", "somewhere")], ids=["source", "target-tree"]
)
def test_the_restore_and_update_forms_refuse_the_flags_only_the_add_form_reads(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], form: str, flag: str, value: str
) -> None:
    """DW-steward-165-1-9: `--source` and `--target-tree` pick rows and a target; the restore and update forms install
    what the lock and the module set name, so each is refused by name, as `--target` is, and no branch is made."""
    repo = v7_repo(tmp_path / "repo")

    assert main(["upgrade", "bmad-core", "--apply", form, flag, value, "--repo-root", str(repo)]) == 1

    assert f"{flag} is the add form's" in capsys.readouterr().err
    assert _branches(repo) == ["work"]


@pytest.mark.parametrize(
    "flag",
    [
        ["--installer", "x"],
        ["--no-shims"],
        ["--package-root", "x"],
        ["--installed-package-root", "x"],
        ["--catalog-dir", "x"],
        ["--installed-version", "7.2.1"],
    ],
)
def test_the_6x_flags_are_gone(flag: list[str], capsys: pytest.CaptureFixture[str]) -> None:
    code = main(["upgrade", "bmad-core", "--target", TARGET_REF, *flag])

    assert code != 0
    assert f"unrecognized arguments: {' '.join(flag)}" in capsys.readouterr().err


def test_the_module_set_writer_keeps_every_other_byte(tmp_path: Path) -> None:
    repo = v7_repo(tmp_path / "repo")
    before = (repo / "docs/governance/bmad-module-set.toml").read_text(encoding="utf-8")

    assert upgrade.write_module_set_row(repo, "tea", ref="v1.1.0") is True
    after = (repo / "docs/governance/bmad-module-set.toml").read_text(encoding="utf-8")
    assert [line for line in after.splitlines() if line not in before.splitlines()] == ['ref = "v1.1.0"']
    assert upgrade.write_module_set_row(repo, "tea", ref="v1.1.0") is False
    with pytest.raises(upgrade.UpgradeError, match="no row named 'nope'"):
        upgrade.write_module_set_row(repo, "nope", ref="v1.1.0")


# --- the apply's refusals and stops (CAP-10, CAP-14) -----------------------------------------------------------------


def test_the_apply_refuses_a_review_branch_that_exists(tmp_path: Path) -> None:
    repo = v7_repo(tmp_path / "repo")
    git(repo, "branch", "review/exists")
    fake = FakeTools(repo)

    with pytest.raises(upgrade.UpgradeError, match="review branch 'review/exists' already exists — refuse to clobber"):
        upgrade.apply_bmad_core_upgrade(
            repo=repo, form="restore", branch="review/exists", runner=fake, skills_cli=Path("/fake/cli.mjs")
        )

    assert git(repo, "rev-parse", "--abbrev-ref", "HEAD").strip() == "work"
    assert fake.calls == [] and git(repo, "status", "--porcelain") == ""


def test_the_apply_refuses_without_node_before_any_branch(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    repo = v7_repo(tmp_path / "repo")
    cli = tmp_path / "cli.mjs"
    cli.write_text("", encoding="utf-8")
    fake = FakeTools(repo)
    monkeypatch.setattr(upgrade, "default_tool_runner", fake)
    real_which = shutil.which
    monkeypatch.setattr(
        upgrade.shutil,
        "which",
        lambda name, *args, **kwargs: None if name == "node" else real_which(name, *args, **kwargs),
    )

    with pytest.raises(upgrade.UpgradeError, match="node is on neither PATH nor the Guild environment's bin"):
        upgrade.apply_bmad_core_upgrade(repo=repo, form="restore", skills_cli=cli, runner=None)

    assert _branches(repo) == ["work"] and fake.calls == []


@pytest.mark.parametrize("failing", ["core-tools", "method"])
def test_a_skills_cli_add_that_fails_stops_the_apply_and_writes_no_commit(tmp_path: Path, failing: str) -> None:
    repo, fake, report = _add_apply(tmp_path, add_exits={f"skills/{failing}": 1})

    adds = ["skills-cli add core-tools", "skills-cli add method"]
    ran = adds[: adds.index(f"skills-cli add {failing}") + 1]
    assert report.stopped_at == f"skills-cli add {failing}" and not report.ok
    assert [step.name for step in report.steps] == ran
    assert [args[2] for args in fake.argvs()] == ["add"] * len(ran)
    assert report.steps[-1].detail == f"cannot add skills/{failing}"
    assert {name: row["commit"] for name, row in _rows(repo).items()} == {
        "core-tools": CURRENT_SHA,
        "method": CURRENT_SHA,
        "tea": TEA_SHA,
    }
    assert f"NOT skills-cli add {failing} (exit 1)" in upgrade.format_apply(report, as_json=False)


def test_every_skills_cli_run_has_its_telemetry_off(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    for key in ("DO_NOT_TRACK", "DISABLE_TELEMETRY"):
        monkeypatch.delenv(key, raising=False)

    _repo, fake, report = _add_apply(tmp_path)

    assert report.ok, upgrade.format_apply(report, as_json=False)
    cli_envs = [env or {} for args, env in fake.calls if args[1:2] == ("/fake/cli.mjs",)]
    assert len(cli_envs) == 3  # the two adds and the remove
    assert [(env.get("DO_NOT_TRACK"), env.get("DISABLE_TELEMETRY")) for env in cli_envs] == [("1", "1")] * 3


def test_the_default_tool_runner_closes_stdin_and_passes_the_environment(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    seen: dict[str, object] = {}

    def fake_run(args, **kwargs):
        seen["args"] = list(args)
        seen.update(kwargs)
        return subprocess.CompletedProcess(list(args), 0, "", "")

    monkeypatch.setattr(upgrade.subprocess, "run", fake_run)

    done = upgrade.default_tool_runner(("node", "cli.mjs", "add"), tmp_path, {"DO_NOT_TRACK": "1"})

    assert done.returncode == 0
    assert seen["args"] == ["node", "cli.mjs", "add"] and seen["cwd"] == tmp_path
    assert seen.get("stdin") is subprocess.DEVNULL
    assert (seen["capture_output"], seen["text"], seen["check"]) == (True, True, False)
    assert seen["env"] == {"DO_NOT_TRACK": "1"}


def _command_stand_ins(repo: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch, fake: FakeTools) -> Path:
    """The command runs the apply with no runner: the default runner becomes *fake*, a stand-in ``node`` sits on the
    Guild environment's bin (ignored by the fixture) and a stand-in Skills CLI file exists, so its own refusals pass
    and no program runs. Returns the stand-in CLI's path."""
    monkeypatch.setattr(upgrade, "default_tool_runner", fake)
    node = repo / ".pixi/envs/pyforge-guild/bin/node"
    node.parent.mkdir(parents=True, exist_ok=True)
    node.write_text("#!/bin/sh\nexit 99\n", encoding="utf-8")
    node.chmod(0o755)
    cli = tmp_path / "cli.mjs"
    cli.write_text("", encoding="utf-8")
    return cli


def test_the_command_exits_1_and_names_the_trap_on_an_apply_that_changes_nothing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    repo = v7_repo(tmp_path / "repo")
    fake = FakeTools(repo)
    cli = _command_stand_ins(repo, tmp_path, monkeypatch, fake)

    code = main(
        ["upgrade", "bmad-core", "--apply", "--restore", "--repo-root", str(repo), "--skills-cli", str(cli)]
        + ["--branch", "review/cli-zero-diff", "--json"]
    )

    assert code == 1
    payload = json.loads(capsys.readouterr().err)  # a not-ok duty prints to stderr
    assert (payload["ok"], payload["zero_diff"], payload["stopped_at"]) == (False, True, None)
    assert payload["trap_id"] == upgrade.TRAP_SILENT_NOOP_APPLY
    assert payload["steps"][0]["argv"][1:] == [str(cli), "install", "--frozen-lockfile", "-a", *THREE]
    assert "review/cli-zero-diff" in _branches(repo)


def test_the_command_exits_0_on_an_apply_that_holds(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    repo = v7_repo(tmp_path / "repo")
    target = target_tree(tmp_path / "target")
    fake = FakeTools(repo, target=target, setup_moves={"bmad-beta": "bmad-gamma"})
    cli = _command_stand_ins(repo, tmp_path, monkeypatch, fake)

    code = main(
        ["upgrade", "bmad-core", "--target", TARGET_REF, "--target-tree", str(target), "--apply"]
        + ["--repo-root", str(repo), "--skills-cli", str(cli), "--branch", "review/cli-apply", "--json"]
    )

    out = capsys.readouterr()
    assert code == 0, out.err
    payload = json.loads(out.out)
    assert (payload["ok"], payload["branch"], payload["stopped_at"]) == (True, "review/cli-apply", None)
    assert [step["name"] for step in payload["steps"]][-1] == "lock-check"


def test_the_command_exits_1_on_a_dirty_tree(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    repo = v7_repo(tmp_path / "repo")
    write(repo, {"uncommitted.txt": "dirty\n"})
    fake = FakeTools(repo)
    cli = _command_stand_ins(repo, tmp_path, monkeypatch, fake)

    code = main(
        ["upgrade", "bmad-core", "--target", TARGET_REF, "--apply", "--repo-root", str(repo), "--skills-cli", str(cli)]
    )

    assert code == 1
    assert "clean working tree" in capsys.readouterr().err
    assert _branches(repo) == ["work"] and fake.calls == []
