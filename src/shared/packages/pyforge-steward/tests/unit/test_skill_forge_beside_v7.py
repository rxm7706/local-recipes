"""Steward Story 164.7 (STEWRD-CAP-193): Skill Forge's compiled skills and its customization lookup on BMAD v7.

Skill Forge is a row of the module set (operator ruling 2026-12-24; Story 173.1), so the Skills CLI lays its skills, the
lock check holds them, and ``test_skill_forge_row.py`` holds the row. ``pyforge.steward.skill_forge`` keeps two steps:
it links a skill Skill Forge compiled into ``.agents/skills/``, and it runs each skill's customization lookup as the
skill's ``SKILL.md`` runs it.

The fixture tests build a repository under ``tmp_path``: a tree as v7's installs leave it (a locked skill, its lock,
the module set and the estate's list, all committed, and this repository's own layout check copied in), or a tree that
holds Skill Forge's lookup helper and v7's resolver copied from this repository. The live tests read this repository:
each skill's lookup on the tree v7 setup leaves. The module reads ``scripts/skill_lock_check.py``, ``_bmad/`` and
``.agents/skills/`` outside steward's package, so it runs in steward's live-tree half.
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

from pyforge.steward import skill_forge, skill_tree

pytestmark = pytest.mark.live_tree

# tests/unit -> tests -> pyforge-steward -> packages -> shared -> src -> repo root
REPO_ROOT = Path(__file__).resolve().parents[6]
LAYOUT_CHECK = REPO_ROOT / "scripts" / "skill_lock_check.py"
LOOKUP_HELPER = REPO_ROOT / skill_forge.LOOKUP_HELPER
V7_RESOLVER = REPO_ROOT / "_bmad" / "scripts" / "resolve_customization.py"
V7_RESOLVER_UTILS = REPO_ROOT / "_bmad" / "scripts" / "config_utils.py"
EXPORT_OVERRIDE = REPO_ROOT / "_bmad" / "custom" / "skf-export-skill.toml"

CANONICAL = ".agents/skills"
HARNESS_FOLDERS = (".claude/skills", ".devin/skills")
SEVEN = ("claude-code", "cursor", "antigravity", "codex", "github-copilot", "devin", "gemini-cli")
SHA = "1" * 40

#: The sixteen skills Skill Forge 14 ships beside its record folder ``bmod-skf``.
SIXTEEN = (
    "skf-analyze-source",
    "skf-audit-skill",
    "skf-brief-skill",
    "skf-campaign",
    "skf-create-skill",
    "skf-create-stack-skill",
    "skf-drop-skill",
    "skf-export-skill",
    "skf-forger",
    "skf-init-forge",
    "skf-quick-skill",
    "skf-refine-architecture",
    "skf-rename-skill",
    "skf-test-skill",
    "skf-update-skill",
    "skf-verify-stack",
)


@pytest.fixture(autouse=True)
def _isolated_git(monkeypatch: pytest.MonkeyPatch) -> None:
    # A git hook may export GIT_DIR or GIT_INDEX_FILE, which would point the fixture's git at the outer repository;
    # the user's global config may sign commits or set hooks.
    for key in list(os.environ):
        if key.startswith("GIT_"):
            monkeypatch.delenv(key)
    monkeypatch.setenv("GIT_CONFIG_NOSYSTEM", "1")
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", os.devnull)


def _git(root: Path, *args: str) -> str:
    done = subprocess.run(
        ["git", "-C", str(root), "-c", "user.name=fixture", "-c", "user.email=fixture@example.invalid", *args],
        capture_output=True,
        text=True,
        check=True,
    )
    return done.stdout


def _write(root: Path, files: dict[str, str]) -> None:
    for rel, body in files.items():
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(body, encoding="utf-8")


def _folder_hash(folder: Path) -> str:
    """The lock's hash of a skill folder, by this repository's layout check's own function."""
    done = subprocess.run(
        [
            sys.executable,
            "-c",
            "import importlib.util, sys; spec = importlib.util.spec_from_file_location('c', sys.argv[1]); "
            "m = importlib.util.module_from_spec(spec); sys.modules['c'] = m; spec.loader.exec_module(m); "
            "print(m.skill_folder_hash(__import__('pathlib').Path(sys.argv[2])))",
            str(LAYOUT_CHECK),
            str(folder),
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    return done.stdout.strip()


def _v7_tree(root: Path) -> Path:
    """A committed repository as v7's installs leave it: one locked skill, real under ``.agents/skills/`` with its links,
    the lock, the module set, and the estate's list naming two skills a test compiles."""
    root.mkdir(parents=True)
    _git(root, "init", "-q")
    (root / "scripts").mkdir()
    shutil.copyfile(LAYOUT_CHECK, root / "scripts" / "skill_lock_check.py")
    _write(root, {f"{CANONICAL}/locked-one/SKILL.md": "# locked-one, a skill v7's Skills CLI laid\n"})
    for folder in HARNESS_FOLDERS:
        (root / folder).mkdir(parents=True)
        (root / folder / "locked-one").symlink_to(f"../../{CANONICAL}/locked-one")
    lock = {
        "version": 2,
        "skills": {
            "locked-one": {
                "source": "acme/upstream",
                "sourceType": "github",
                "ref": "v1.0.0",
                "commit": SHA,
                "skillPath": "skills/locked-one/SKILL.md",
                "computedHash": _folder_hash(root / CANONICAL / "locked-one"),
            }
        },
    }
    (root / "skills-lock.json").write_text(json.dumps(lock, indent=2) + "\n", encoding="utf-8")
    estate = ("skf-compiled", "skf-plain")
    _write(
        root,
        {
            "docs/governance/bmad-module-set.toml": (
                "schema = 1\n"
                "harnesses = [" + ", ".join(f'"{harness}"' for harness in SEVEN) + "]\n"
                'install_ids = ["claude-code", "devin", "universal"]\n\n'
                '[[source]]\nname = "mod"\nrepo = "acme/upstream"\npath = "skills"\nref = "v1.0.0"\n'
                f'commit = "{SHA}"\nskills = ["locked-one"]\n'
            ),
            "docs/governance/estate-skills.toml": (
                "schema = 1\n\n[groups]\nestate = [" + ", ".join(f'"{name}"' for name in estate) + "]\n"
            ),
        },
    )
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "a tree as v7's installs leave it")
    return root


def _layout_check(root: Path) -> tuple[int, list[str]]:
    """The layout check's exit code and its finding lines, run as its command on the fixture."""
    done = subprocess.run(
        [sys.executable, str(root / "scripts" / "skill_lock_check.py"), "--root", str(root)],
        capture_output=True,
        text=True,
        check=False,
    )
    lines = [line for line in done.stdout.splitlines() if line.startswith("skill-lock-check: [")]
    return done.returncode, lines + [line for line in done.stderr.splitlines() if line]


def _assert_one_tree(root: Path) -> None:
    """Stage what the step wrote, as the operator's commit would; then the layout check exits 0 on the tree."""
    _git(root, "add", "-A")
    code, lines = _layout_check(root)
    assert (code, lines) == (0, []), "\n".join(lines)


def _snapshot(root: Path) -> dict[str, str]:
    """Each entry of the three skill folders and below: a link by its text, a file by its bytes."""
    out: dict[str, str] = {}
    for folder in (CANONICAL, *HARNESS_FOLDERS):
        for current, dirs, files in os.walk(root / folder):
            for name in sorted(dirs + files):
                path = Path(current) / name
                rel = path.relative_to(root).as_posix()
                if path.is_symlink():
                    out[rel] = "-> " + os.readlink(path)
                elif path.is_file():
                    out[rel] = hashlib.sha256(path.read_bytes()).hexdigest()
                else:
                    out[rel] = "dir"
    return out


def _main(root: Path, *argv: str, capsys: pytest.CaptureFixture[str]) -> tuple[int, list[str]]:
    code = skill_forge.main(["--repo-root", str(root), *argv])
    return code, capsys.readouterr().out.splitlines()


# --- a skill Skill Forge compiles is linked by the named step --------------------------------------------------------


def test_a_compiled_skill_is_linked_by_the_named_step_and_the_layout_check_holds(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    root = _v7_tree(tmp_path / "repo")
    _write(root, {f"{CANONICAL}/skf-compiled/SKILL.md": "# a skill Skill Forge compiled into its output folder\n"})
    _git(root, "add", "-A")
    assert _layout_check(root) == (
        1,
        [
            f"skill-lock-check: [link] skf-compiled: {folder}/skf-compiled is absent, not a relative link to "
            f"{CANONICAL}/skf-compiled"
            for folder in HARNESS_FOLDERS
        ],
    )

    notes = skill_forge.link(root, "skf-compiled")

    assert notes == ()
    for folder in HARNESS_FOLDERS:
        assert os.readlink(root / folder / "skf-compiled") == f"../../{CANONICAL}/skf-compiled"
    _assert_one_tree(root)
    linked = _snapshot(root)
    code, lines = _main(root, "link", "skf-compiled", capsys=capsys)
    assert (code, lines[-1]) == (0, "skill-forge: linked .agents/skills/skf-compiled into the harness folders")
    assert _snapshot(root) == linked


@pytest.mark.parametrize(
    ("plant", "refusal"),
    [
        ("missing", "is not a folder, so there is no compiled skill to link"),
        ("no-skill-md", "holds no SKILL.md, so it is not a skill to link"),
        ("link", "is a link (-> "),
        ("harness-folder", "is a real folder; a harness folder holds only links"),
    ],
)
def test_the_named_step_refuses_what_is_not_a_compiled_skill_and_writes_nothing(
    tmp_path: Path, plant: str, refusal: str, capsys: pytest.CaptureFixture[str]
) -> None:
    root = _v7_tree(tmp_path / "repo")
    if plant == "no-skill-md":
        _write(root, {f"{CANONICAL}/skf-plain/notes.md": "not a skill\n"})
    elif plant == "link":
        (tmp_path / "elsewhere").mkdir()
        _write(tmp_path / "elsewhere", {"SKILL.md": "# not this estate's\n"})
        (root / CANONICAL / "skf-plain").symlink_to(tmp_path / "elsewhere", target_is_directory=True)
    elif plant == "harness-folder":
        _write(root, {f"{CANONICAL}/skf-plain/SKILL.md": "# compiled\n", ".claude/skills/skf-plain/SKILL.md": "# x\n"})
    before = _snapshot(root)

    with pytest.raises(skill_tree.SkillWriteRefused, match=None) as caught:
        skill_forge.link(root, "skf-plain")

    assert refusal in str(caught.value)
    assert _snapshot(root) == before
    code, lines = _main(root, "link", "skf-plain", capsys=capsys)
    assert code == skill_forge.EXIT_FINDINGS and lines[-1].startswith("skill-forge: refused: "), lines


def test_the_named_step_reports_a_harness_link_it_left_pointing_elsewhere_as_a_finding(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    root = _v7_tree(tmp_path / "repo")
    _write(
        root,
        {
            f"{CANONICAL}/skf-compiled/SKILL.md": "# a skill Skill Forge compiled into its output folder\n",
            "elsewhere/skf-compiled/SKILL.md": "# another folder of the same name\n",
        },
    )
    (root / ".claude/skills/skf-compiled").symlink_to("../../elsewhere/skf-compiled", target_is_directory=True)

    code, lines = _main(root, "link", "skf-compiled", capsys=capsys)

    assert code == skill_forge.EXIT_FINDINGS, lines
    assert lines == [
        "skill-forge: .claude/skills/skf-compiled -> ../../elsewhere/skf-compiled resolves, so it is left as it is; "
        f"the one real tree's link reads ../../{CANONICAL}/skf-compiled",
        f"skill-forge: not linked: 1 harness link(s) of {CANONICAL}/skf-compiled do not read "
        f"../../{CANONICAL}/skf-compiled; each is left as it is, named above",
    ]
    assert os.readlink(root / ".claude/skills/skf-compiled") == "../../elsewhere/skf-compiled"
    assert os.readlink(root / ".devin/skills/skf-compiled") == f"../../{CANONICAL}/skf-compiled"


def test_the_locked_name_refusal_says_only_what_holds_of_the_name(tmp_path: Path) -> None:
    """DW-steward-164-13-8: the refusal of a locked name named it "on the estate's list", the layout check's `estate`
    line, which is false of a name a writer would write; it says a locked module owns it and nothing more."""
    root = _v7_tree(tmp_path / "repo")

    with pytest.raises(skill_tree.SkillWriteRefused) as caught:
        skill_forge.link(root, "locked-one")

    message = str(caught.value)
    assert "skill-lock-check: [estate] locked-one: is a skill the module set or the lock names" in message
    assert "is on the estate's list" not in message


@pytest.mark.parametrize(
    ("name", "refusal"),
    [
        ("locked-one", "a locked module owns the name, so the Skills CLI writes it and steward does not: "),
        ("../escape", "'../escape' is not one folder name"),
        ("sub/inner", "'sub/inner' is not one folder name"),
    ],
)
def test_the_named_step_refuses_a_locked_name_or_a_path_and_writes_nothing(
    tmp_path: Path, name: str, refusal: str, capsys: pytest.CaptureFixture[str]
) -> None:
    root = _v7_tree(tmp_path / "repo")
    _write(
        root,
        {
            ".agents/escape/SKILL.md": "# beside the real tree\n",
            f"{CANONICAL}/sub/inner/SKILL.md": "# one folder down\n",
        },
    )
    before = _snapshot(root), sorted(os.listdir(root / ".claude")), sorted(os.listdir(root / ".devin"))

    with pytest.raises(skill_tree.SkillWriteRefused) as caught:
        skill_forge.link(root, name)

    assert refusal in str(caught.value)
    assert (_snapshot(root), sorted(os.listdir(root / ".claude")), sorted(os.listdir(root / ".devin"))) == before
    code, lines = _main(root, "link", name, capsys=capsys)
    assert code == skill_forge.EXIT_FINDINGS and lines[-1].startswith("skill-forge: refused: "), lines


# --- each skill's customization lookup --------------------------------------------------------------------------------


def _lookup_tree(root: Path, *, v7_resolver: bool = True) -> Path:
    """A tree with Skill Forge's lookup helper and, unless told not to, v7's resolver, both copied from this
    repository, and three skills: two workflows and an agent."""
    for source, rel in (
        (LOOKUP_HELPER, "_bmad/skf/scripts/skf-resolve-customization.py"),
        *(
            (
                (V7_RESOLVER, "_bmad/scripts/resolve_customization.py"),
                (V7_RESOLVER_UTILS, "_bmad/scripts/config_utils.py"),
            )
            if v7_resolver
            else ()
        ),
    ):
        (root / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, root / rel)
    for name, table in (("skf-good", "workflow"), ("skf-other", "workflow"), ("skf-agent", "agent")):
        _write(
            root,
            {
                f"{CANONICAL}/{name}/SKILL.md": f"# {name}\n",
                f"{CANONICAL}/{name}/customize.toml": f'[{table}]\non_complete = ""\npersistent_facts = []\n',
            },
        )
    return root


def test_the_lookup_resolves_each_skill_of_a_fixture_through_v7s_resolver(tmp_path: Path) -> None:
    root = _lookup_tree(tmp_path / "repo")
    _write(root, {"_bmad/custom/skf-good.toml": '[workflow]\non_complete = "a team hook"\n'})

    assert skill_forge.skills(root) == ("skf-agent", "skf-good", "skf-other")
    assert skill_forge.lookup_failures(root) == {}


def test_the_lookup_names_the_skill_whose_override_v7s_resolver_cannot_read(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    root = _lookup_tree(tmp_path / "repo")
    _write(root, {"_bmad/custom/skf-other.toml": "[workflow\non_complete = 1\n"})

    failures = skill_forge.lookup_failures(root)

    assert list(failures) == ["skf-other"]
    assert failures["skf-other"].startswith("exit 1: "), failures
    code, lines = _main(root, "lookup", capsys=capsys)
    assert code == skill_forge.EXIT_FINDINGS
    assert lines[0].startswith("skill-forge: lookup failed: skf-other: exit 1: ")
    assert lines[-1] == "skill-forge: 2 of 3 lookups resolved"


def test_the_lookup_names_every_skill_when_v7s_resolver_is_missing(tmp_path: Path) -> None:
    """DW-steward-164-7-10: Skill Forge 12's helper fell back to the skill's bundled file, so a missing resolver failed
    only a skill with an override; version 14's helper stops."""
    root = _lookup_tree(tmp_path / "repo", v7_resolver=False)

    assert skill_forge.lookup_failures(root) == dict.fromkeys(
        ("skf-agent", "skf-good", "skf-other"), "exit 1: not found"
    )


def test_the_lookup_names_a_skill_whose_customize_toml_holds_no_one_table(tmp_path: Path) -> None:
    root = _lookup_tree(tmp_path / "repo")
    (root / CANONICAL / "skf-good/customize.toml").write_text("[agent]\n[workflow]\n", encoding="utf-8")

    assert skill_forge.lookup_failures(root) == {
        "skf-good": "its customize.toml cannot be read: customize.toml holds 2 of the tables agent, workflow, not one"
    }


@pytest.mark.parametrize(
    ("printed", "why"),
    [
        ("resolved, but not as JSON", "exit 0 and no JSON"),
        ('{"agent": {}}', "exit 0 and no `workflow` table in its JSON"),
    ],
)
def test_the_lookup_names_a_helper_that_exits_0_without_the_skills_table(
    tmp_path: Path, printed: str, why: str
) -> None:
    """DW-steward-164-7-11: a helper that exits 0 with no JSON, or JSON without the skill's table, is a failure the
    lookup names, the two cases its `SKILL.md` reports as `customization_resolver_unavailable`."""
    root = _lookup_tree(tmp_path / "repo")
    helper = root / "_bmad/skf/scripts/skf-resolve-customization.py"
    helper.write_text(f"print({printed!r})\n", encoding="utf-8")

    assert skill_forge.lookup(root, "skf-good", helper) == why


def test_the_lookup_cannot_judge_a_tree_with_no_skill_forge_skill(tmp_path: Path) -> None:
    """DW-steward-164-7-11: with the helper there and no Skill Forge skill to look up, the lookup cannot judge."""
    root = _lookup_tree(tmp_path / "repo")
    for name in ("skf-good", "skf-other", "skf-agent"):
        shutil.rmtree(root / CANONICAL / name)

    with pytest.raises(skill_forge.CannotJudge, match="no Skill Forge skill under"):
        skill_forge.lookup_failures(root)


def test_the_lookup_cannot_judge_a_tree_without_skill_forges_helper(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    root = _lookup_tree(tmp_path / "repo")
    (root / "_bmad/skf/scripts/skf-resolve-customization.py").unlink()

    with pytest.raises(skill_forge.CannotJudge, match="no Skill Forge customization helper"):
        skill_forge.lookup_failures(root)
    code, _lines = _main(root, "lookup", capsys=capsys)
    assert code == skill_forge.EXIT_CANNOT_JUDGE


# --- this repository: the tree v7 setup leaves -----------------------------------------------------------------------


def test_each_of_the_sixteen_skills_resolves_its_customization_on_the_tree_v7_setup_leaves() -> None:
    assert skill_forge.skills(REPO_ROOT) == SIXTEEN

    failures = skill_forge.lookup_failures(REPO_ROOT)

    assert failures == {}, "the lookup of these Skill Forge skills fails:\n" + "\n".join(
        f"  {name}: {why}" for name, why in failures.items()
    )


def test_the_export_skills_lookup_merges_the_estates_override_through_the_resolver_v7_setup_installs() -> None:
    with EXPORT_OVERRIDE.open("rb") as handle:
        override = tomllib.load(handle)["workflow"]["snippet_format_path"]
    done = subprocess.run(
        [
            sys.executable,
            str(LOOKUP_HELPER),
            "--skill",
            str(REPO_ROOT / CANONICAL / "skf-export-skill"),
            "--project-root",
            str(REPO_ROOT),
            "--key",
            "workflow",
        ],
        capture_output=True,
        text=True,
        check=False,
        env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"},
    )

    assert done.returncode == 0, done.stderr
    assert json.loads(done.stdout)["workflow"]["snippet_format_path"] == override
