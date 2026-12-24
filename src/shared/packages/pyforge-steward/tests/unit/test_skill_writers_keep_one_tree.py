"""Steward Story 164.13 (STEWRD-CAP-191; operator ruling 2026-12-07 (bd), 'One real tree for everything'):
nothing steward writes puts a real folder into a harness folder.

Since Story 164.9 every skill is a real folder under ``.agents/skills/``, and ``.claude/skills/`` and ``.devin/skills/``
hold only relative links to it. Each test here builds a fixture repository laid the way Story 164.9 leaves this one: a
locked skill, Skill Forge's estate entries (two ``skf-*`` skills and the ``shared`` and ``knowledge`` folders beside
them), a link to each in ``.claude/skills/`` and a link to each skill in ``.devin/skills/``, a lock, a module set and an
estate list, all committed, and this repository's own layout check (``scripts/skill_lock_check.py``) copied in. It runs
one of steward's writers of a skill folder (the upgrade duty's lay step, module provisioning by the plugin path and by a
module's installer) and holds the tree to that check, run as its command: it exits 0 once the run's output is staged, as
the duty's review commit or the operator's commit would stage it, and a second run changes nothing. A planted writer that
puts a real folder in a harness folder fails the same assertion on the check's own ``[layout]`` line. The writers
refuse to write through a link, leave a link that resolves, and refuse a name a locked module owns, by the check's
own estate rule. The upgrade duty's tree fingerprint walks the real tree, through each link.

It reads ``scripts/skill_lock_check.py`` outside steward's package, so it runs in steward's live-tree half.
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from pyforge.steward import provision, skill_tree, upgrade

pytestmark = pytest.mark.live_tree

# tests/unit -> tests -> pyforge-steward -> packages -> shared -> src -> repo root
REPO_ROOT = Path(__file__).resolve().parents[6]
LAYOUT_CHECK = REPO_ROOT / "scripts" / "skill_lock_check.py"

CANONICAL = ".agents/skills"
HARNESS_FOLDERS = (".claude/skills", ".devin/skills")
SEVEN = ("claude-code", "cursor", "antigravity", "codex", "github-copilot", "devin", "gemini-cli")
#: The ids the Skills CLI is given (Story 172.2, STEWRD-CAP-213).
THREE = ("claude-code", "devin", "universal")
SHA = "1" * 40
PACKAGED_SOURCE = ".pixi/envs/pyforge-guild/lib/node_modules/bmad-module-skill-forge/src"
LABS_SHARE = ".pixi/envs/pyforge-guild/share/bmad-labs-skills/skills"

# The estate's entries as the fixture lays them, each a real folder under .agents/skills/ (a skill holds a SKILL.md).
ESTATE_TREE = {
    "skf-alpha/SKILL.md": "# skf-alpha, the older release\n",
    "skf-alpha/steps/step-01.md": "an older step\n",
    "skf-campaign/SKILL.md": "# skf-campaign\n",
    "shared/helpers.md": "an older helper\n",
    "knowledge/index.md": "knowledge\n",
}
# The locked package Skill Forge's skills are laid from: skf-alpha and shared differ from the tree, the rest equal it.
PACKAGED_TREE = {
    "skf-alpha/SKILL.md": "# skf-alpha, the locked release\n",
    "skf-alpha/steps/step-01.md": "the locked step\n",
    "skf-alpha/steps/step-02.md": "a step the older release did not have\n",
    "skf-campaign/SKILL.md": "# skf-campaign\n",
    "shared/helpers.md": "the locked helper\n",
    "knowledge/index.md": "knowledge\n",
    "module.yaml": "code: skf\n",
}
ESTATE_NAMES = ("skf-alpha", "skf-campaign", "shared", "knowledge", "mcp-builder", "bmad-os-demo")


@pytest.fixture(autouse=True)
def _isolated_git(monkeypatch: pytest.MonkeyPatch) -> None:
    # A git hook (the pre-push preflight) may export GIT_DIR or GIT_INDEX_FILE; either would point the fixture's git,
    # and the check's own, at the outer repository. The user's global config may sign commits or set hooks.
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


def _load_check(root: Path):
    spec = importlib.util.spec_from_file_location(
        "skill_lock_check_164_13_fixture", root / "scripts/skill_lock_check.py"
    )
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module  # dataclasses resolve their module through sys.modules
    try:
        spec.loader.exec_module(module)
    finally:
        sys.modules.pop(spec.name, None)
    return module


def _link(root: Path, name: str) -> None:
    for folder in HARNESS_FOLDERS:
        if folder == ".devin/skills" and not (root / CANONICAL / name / "SKILL.md").exists():
            continue
        (root / folder).mkdir(parents=True, exist_ok=True)
        (root / folder / name).symlink_to(f"../../{CANONICAL}/{name}")


# Story 165.3: the rows a fixture may carry that are not installed yet, each from its own upstream, and what the Skills
# CLI lays for each skill of them.
ROW_SKILLS = {"labs": ("mcp-builder",), "utility": ("bmad-os-demo",), "tea": ("bmod-tea", "bmad-tea")}
UPSTREAM = {
    "mcp-builder": {"SKILL.md": "# mcp-builder, from the labs row\n"},
    "bmad-os-demo": {"SKILL.md": "# bmad-os-demo, from the utility row\n"},
    "bmod-tea": {
        "SKILL.md": "# bmod-tea\n",
        "bmod.toml": '[bmod]\ncode = "tea"\nversion = "2.0.0"\nskills = ["bmad-tea"]\n',
    },
    "bmad-tea": {"SKILL.md": "# bmad-tea\n", "bmod.toml": '[skill]\nbmod = "bmod-tea"\n'},
}
ROW_SHA = "2" * 40
SKILLS_CLI = ".pixi/envs/pyforge-guild/lib/node_modules/bmad-method/node_modules/skills/bin/cli.mjs"


def _row_text(name: str, skills: tuple[str, ...]) -> str:
    quoted = ", ".join(f'"{skill}"' for skill in skills)
    return (
        f'\n[[source]]\nname = "{name}"\nrepo = "acme/{name}"\npath = "skills"\nref = "v2.0.0"\ncommit = "{ROW_SHA}"\n'
        f"skills = [{quoted}]\n"
    )


def _fake_skills_cli(root: Path, calls: list[list[str]]):
    """The Skills CLI as Story 164.1 runs it, faked: for each skill after ``-s`` it lays the row's folder under
    ``.agents/skills/``, records it in the lock with the folder's hash, and links it for ``claude-code`` and ``devin``."""
    check = _load_check(root)

    def run(argv: list[str], *, cwd: Path) -> subprocess.CompletedProcess[str]:
        calls.append(list(argv))
        assert Path(cwd) == root and argv[2] == "add" and argv[-2:] == ["-y", "--json"]
        source, ref = argv[3].split("#")
        repo, path = source.rsplit("/", 1)
        skills = argv[argv.index("-s") + 1 : argv.index("-a")]
        agents = argv[argv.index("-a") + 1 : argv.index("-y")]
        lock = json.loads((root / "skills-lock.json").read_text(encoding="utf-8"))
        for skill in skills:
            folder = root / CANONICAL / skill
            if folder.exists():
                shutil.rmtree(folder)
            _write(root, {f"{CANONICAL}/{skill}/{rel}": body for rel, body in UPSTREAM[skill].items()})
            lock["skills"][skill] = {
                "source": repo,
                "sourceType": "github",
                "ref": ref,
                "commit": ROW_SHA,
                "skillPath": f"{path}/{skill}/SKILL.md",
                "computedHash": check.skill_folder_hash(folder),
            }
            for agent, harness in (("claude-code", ".claude/skills"), ("devin", ".devin/skills")):
                if agent in agents and not os.path.lexists(root / harness / skill):
                    (root / harness).mkdir(parents=True, exist_ok=True)
                    (root / harness / skill).symlink_to(f"../../{CANONICAL}/{skill}")
        (root / "skills-lock.json").write_text(json.dumps(lock, indent=2) + "\n", encoding="utf-8")
        return subprocess.CompletedProcess(argv, 0, stdout="[]", stderr="")

    return run


def _one_tree(
    root: Path,
    *,
    locked: tuple[str, ...] = ("locked-one",),
    roster: tuple[str, ...] = (),
    rows: tuple[str, ...] = (),
) -> Path:
    """A committed repository laid the way Story 164.9 leaves this one; ``rows`` adds rows of ``ROW_SKILLS`` to its
    module set that are not installed yet (Story 165.3), and the Skills CLI the locked ``bmad-method`` carries."""
    root.mkdir(parents=True)
    _git(root, "init", "-q")
    (root / "scripts").mkdir()
    shutil.copyfile(LAYOUT_CHECK, root / "scripts/skill_lock_check.py")
    _write(root, {f"{CANONICAL}/{rel}": body for rel, body in ESTATE_TREE.items()})
    for name in locked:
        _write(root, {f"{CANONICAL}/{name}/SKILL.md": f"# {name}, a locked skill\n"})
    if roster:
        _write(
            root,
            {
                "_bmad/custom/config.toml": (
                    '[modules.labs]\nprovisioned_by = "steward"\ninstaller = "steward provision --plugin labs"\n'
                    f"skills = [{', '.join(repr(name).replace(chr(39), chr(34)) for name in roster)}]\n"
                )
            },
        )
    check = _load_check(root)
    lock = {
        "version": 2,
        "skills": {
            name: {
                "source": "acme/upstream",
                "sourceType": "github",
                "ref": "v1.0.0",
                "commit": SHA,
                "skillPath": f"skills/{name}/SKILL.md",
                "computedHash": check.skill_folder_hash(root / CANONICAL / name),
            }
            for name in locked
        },
    }
    (root / "skills-lock.json").write_text(json.dumps(lock, indent=2) + "\n", encoding="utf-8")
    quoted = ", ".join(f'"{name}"' for name in locked)
    _write(
        root,
        {
            "docs/governance/bmad-module-set.toml": (
                "schema = 1\n"
                "harnesses = [" + ", ".join(f'"{harness}"' for harness in SEVEN) + "]\n"
                "install_ids = [" + ", ".join(f'"{agent}"' for agent in THREE) + "]\n\n"
                '[[source]]\nname = "mod"\nrepo = "acme/upstream"\npath = "skills"\nref = "v1.0.0"\n'
                f'commit = "{SHA}"\nskills = [{quoted}]\n' + "".join(_row_text(name, ROW_SKILLS[name]) for name in rows)
            ),
            "docs/governance/estate-skills.toml": (
                "schema = 1\n\n[groups]\n"
                + "estate = ["
                + ", ".join(
                    f'"{name}"'
                    for name in ESTATE_NAMES
                    if name not in locked and not any(name in ROW_SKILLS[row] for row in rows)
                )
                + "]\n"
            ),
            ".gitignore": ".pixi/\n",
        },
    )
    for name in (*ESTATE_TREE.keys(),):
        top = name.split("/", 1)[0]
        if not os.path.lexists(root / ".claude/skills" / top):
            _link(root, top)
    for name in locked:
        if not os.path.lexists(root / ".claude/skills" / name):
            _link(root, name)
    _write(root, {f"{PACKAGED_SOURCE}/{rel}": body for rel, body in PACKAGED_TREE.items()})
    _write(root, {f"{LABS_SHARE}/mcp-builder/SKILL.md": "# mcp-builder\n", SKILLS_CLI: "// the Skills CLI\n"})
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "a tree laid as Story 164.9 leaves it")
    return root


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


def _assert_one_tree(root: Path) -> None:
    """Stage what the run wrote, then the layout check of Story 164.9 exits 0 on the tree."""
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


def _skf_module() -> upgrade.CustomModuleDef:
    return upgrade.load_custom_modules(
        {
            "custom_modules": [
                {
                    "name": "skf",
                    "own_installer": ["bmad-module-skill-forge", "update"],
                    "packaged_source": PACKAGED_SOURCE,
                    "beside_skills": ["shared", "knowledge"],
                }
            ]
        }
    )[0]


def _harness_entries_are_links(root: Path) -> list[str]:
    return [
        entry.relative_to(root).as_posix()
        for folder in HARNESS_FOLDERS
        for entry in sorted((root / folder).iterdir())
        if not entry.is_symlink()
    ]


# --- the fixture itself ----------------------------------------------------------------------------------------------


def test_the_fixture_is_the_tree_story_164_9_leaves(tmp_path: Path) -> None:
    root = _one_tree(tmp_path / "repo")

    assert _layout_check(root) == (0, [])
    assert _harness_entries_are_links(root) == []


def test_a_planted_writer_that_puts_a_real_folder_in_a_harness_folder_fails_the_assertion(tmp_path: Path) -> None:
    root = _one_tree(tmp_path / "repo")

    def planted_writer(repo: Path) -> None:
        folder = repo / ".claude/skills/skf-planted"
        folder.mkdir()
        (folder / "SKILL.md").write_text("# a real folder where only links belong\n", encoding="utf-8")

    planted_writer(root)

    with pytest.raises(AssertionError) as caught:
        _assert_one_tree(root)
    assert (
        "skill-lock-check: [layout] skf-planted: .claude/skills/skf-planted is a real folder; a harness folder holds "
        "only relative links to .agents/skills/skf-planted"
    ) in str(caught.value).splitlines()


# --- the upgrade duty's lay step -------------------------------------------------------------------------------------


def test_the_lay_step_writes_the_real_tree_and_leaves_the_links(tmp_path: Path) -> None:
    root = _one_tree(tmp_path / "repo")

    laid, notes = upgrade._lay_custom_module_skill_dirs(root, _skf_module())

    _assert_one_tree(root)
    assert laid == ("skf-alpha", "shared"), notes
    assert _harness_entries_are_links(root) == []
    assert (root / CANONICAL / "skf-alpha/SKILL.md").read_text(encoding="utf-8") == "# skf-alpha, the locked release\n"
    assert (root / CANONICAL / "skf-alpha/steps/step-02.md").is_file()
    assert (root / CANONICAL / "shared/helpers.md").read_text(encoding="utf-8") == "the locked helper\n"
    for folder in HARNESS_FOLDERS:
        assert os.readlink(root / folder / "skf-alpha") == "../../.agents/skills/skf-alpha"
    _git(root, "commit", "-q", "-m", "laid")

    before = _snapshot(root)
    again, again_notes = upgrade._lay_custom_module_skill_dirs(root, _skf_module())

    assert (again, again_notes) == ((), ())
    assert _snapshot(root) == before
    assert _git(root, "status", "--porcelain") == ""


def test_the_lay_step_makes_a_missing_link_and_lays_a_missing_folder(tmp_path: Path) -> None:
    root = _one_tree(tmp_path / "repo")
    # Each path is built from the folder names: a literal naming a path this repository tracks would read as a read of it.
    _git(root, "rm", "-q", "-r", *(f"{folder}/skf-campaign" for folder in (CANONICAL, *HARNESS_FOLDERS)))
    _git(root, "rm", "-q", ".claude/skills/knowledge")
    _git(root, "commit", "-q", "-m", "a module folder and a link gone")

    laid, notes = upgrade._lay_custom_module_skill_dirs(root, _skf_module())

    assert laid == ("skf-alpha", "skf-campaign", "shared"), notes
    assert os.readlink(root / ".claude/skills/knowledge") == "../../.agents/skills/knowledge"
    assert not os.path.lexists(root / ".devin/skills/knowledge")
    for folder in HARNESS_FOLDERS:
        assert os.readlink(root / folder / "skf-campaign") == "../../.agents/skills/skf-campaign"
    _assert_one_tree(root)


def test_the_lay_step_refuses_to_write_through_a_link_in_the_real_tree(tmp_path: Path) -> None:
    root = _one_tree(tmp_path / "repo")
    elsewhere = tmp_path / "elsewhere"
    elsewhere.mkdir()
    (elsewhere / "keep.md").write_text("not this estate's to replace\n", encoding="utf-8")
    shutil.rmtree(root / CANONICAL / "shared")
    (root / CANONICAL / "shared").symlink_to(elsewhere, target_is_directory=True)

    laid, notes = upgrade._lay_custom_module_skill_dirs(root, _skf_module())

    assert "shared" not in laid
    assert any("could not lay" in n and ".agents/skills/shared" in n and "link" in n for n in notes), notes
    assert (root / CANONICAL / "shared").is_symlink()
    assert sorted(p.name for p in elsewhere.iterdir()) == ["keep.md"]


def test_the_swap_refuses_a_set_aside_copy_that_is_a_link(tmp_path: Path) -> None:
    """A run that finds ``.<name>.replaced`` and no ``<name>`` puts the old copy back first; when that copy is a link,
    the swap refuses before it writes anything through it (``upgrade._replace_skill_dir``, Story 165.2: the 165.1
    review's surviving mutant S6)."""
    skills = tmp_path / CANONICAL
    skills.mkdir(parents=True)
    packaged = tmp_path / "packaged" / "shared"
    packaged.mkdir(parents=True)
    (packaged / "helpers.md").write_text("the locked helper\n", encoding="utf-8")
    elsewhere = tmp_path / "elsewhere"
    elsewhere.mkdir()
    (elsewhere / "keep.md").write_text("not this estate's to replace\n", encoding="utf-8")
    (skills / ".shared.replaced").symlink_to(elsewhere, target_is_directory=True)

    with pytest.raises(skill_tree.SkillWriteRefused, match="shared is a link"):
        upgrade._replace_skill_dir(packaged, skills / "shared")

    assert (skills / "shared").is_symlink()
    assert sorted(p.name for p in elsewhere.iterdir()) == ["keep.md"]
    assert sorted(p.name for p in skills.iterdir()) == ["shared"]


def test_the_lay_step_leaves_a_harness_link_that_resolves_elsewhere(tmp_path: Path) -> None:
    root = _one_tree(tmp_path / "repo")
    elsewhere = tmp_path / "elsewhere"
    elsewhere.mkdir()
    (root / ".claude/skills/shared").unlink()
    (root / ".claude/skills/shared").symlink_to(elsewhere, target_is_directory=True)

    laid, notes = upgrade._lay_custom_module_skill_dirs(root, _skf_module())

    assert "shared" in laid
    assert os.readlink(root / ".claude/skills/shared") == str(elsewhere)
    assert (root / CANONICAL / "shared/helpers.md").read_text(encoding="utf-8") == "the locked helper\n"
    assert any(".claude/skills/shared" in n and "left as it is" in n for n in notes), notes


def test_the_lay_step_refuses_a_real_folder_in_a_harness_folder_and_writes_nothing_for_it(tmp_path: Path) -> None:
    root = _one_tree(tmp_path / "repo")
    (root / ".devin/skills/skf-alpha").unlink()
    (root / ".devin/skills/skf-alpha").mkdir()
    (root / ".devin/skills/skf-alpha/SKILL.md").write_text("# someone's real copy\n", encoding="utf-8")

    laid, notes = upgrade._lay_custom_module_skill_dirs(root, _skf_module())

    assert "skf-alpha" not in laid
    assert any("could not lay" in n and ".devin/skills/skf-alpha" in n and "real" in n for n in notes), notes
    assert (root / CANONICAL / "skf-alpha/SKILL.md").read_text(encoding="utf-8") == "# skf-alpha, the older release\n"
    assert (root / ".devin/skills/skf-alpha/SKILL.md").read_text(encoding="utf-8") == "# someone's real copy\n"


def test_the_lay_step_refuses_a_name_a_locked_module_owns(tmp_path: Path) -> None:
    root = _one_tree(tmp_path / "repo", locked=("locked-one", "skf-campaign"))
    (root / CANONICAL / "skf-campaign/SKILL.md").write_text("# the lock's copy, edited\n", encoding="utf-8")

    laid, notes = upgrade._lay_custom_module_skill_dirs(root, _skf_module())

    assert "skf-campaign" not in laid
    assert any(
        "skill-lock-check: [estate] skf-campaign: is a skill the module set or the lock names" in n for n in notes
    ), notes
    assert (root / CANONICAL / "skf-campaign/SKILL.md").read_text(encoding="utf-8") == "# the lock's copy, edited\n"


# --- module provisioning ---------------------------------------------------------------------------------------------


def test_provisioning_writes_the_real_tree_and_makes_both_links(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Story 165.3: `--plugin labs --skill mcp-builder` installs the labs row's skill through the Skills CLI, for the
    module set's install ids, into the real tree; the layout check exits 0 after it, and a second run runs nothing."""
    root = _one_tree(tmp_path / "repo", rows=("labs",))
    calls: list[list[str]] = []
    monkeypatch.setattr(provision, "_run_skills_cli", _fake_skills_cli(root, calls))

    provision.provision_plugin_skill("labs", "mcp-builder", cwd=root)

    _assert_one_tree(root)
    assert (root / CANONICAL / "mcp-builder").is_dir() and not (root / CANONICAL / "mcp-builder").is_symlink()
    for folder in HARNESS_FOLDERS:
        assert os.readlink(root / folder / "mcp-builder") == "../../.agents/skills/mcp-builder"
    prefix = root / ".pixi/envs/pyforge-guild"
    assert calls == [
        [str(prefix / "bin/node"), str(root / SKILLS_CLI), "add", "acme/labs/skills#v2.0.0", "-s", "mcp-builder"]
        + ["-a", *THREE, "-y", "--json"]
    ]
    _git(root, "commit", "-q", "-m", "provisioned")

    before = _snapshot(root)
    steps = provision.provision_plugin_skill("labs", "mcp-builder", cwd=root)

    assert steps["skills_installed"] == [] and steps["skills_already_installed"] == ["mcp-builder"]
    assert len(calls) == 1
    assert _snapshot(root) == before
    assert _git(root, "status", "--porcelain") == ""


def test_provisioning_a_module_by_its_row_writes_the_real_tree_and_makes_both_links(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Story 165.3: `--module utility-skills`, the 6.x name of the utility row, installs that row through the Skills
    CLI, never the 6.x installer; the layout check exits 0 after it."""
    root = _one_tree(tmp_path / "repo", rows=("utility",))
    calls: list[list[str]] = []
    monkeypatch.setattr(provision, "_run_skills_cli", _fake_skills_cli(root, calls))
    monkeypatch.setattr(provision, "_provision_conda_install", lambda *a, **k: pytest.fail("the 6.x installer ran"))

    provision.provision_module("utility-skills", cwd=root)

    assert [call[3:6] for call in calls] == [["acme/utility/skills#v2.0.0", "-s", "bmad-os-demo"]]
    assert (root / CANONICAL / "bmad-os-demo/SKILL.md").read_text(encoding="utf-8") == UPSTREAM["bmad-os-demo"][
        "SKILL.md"
    ]
    for folder in HARNESS_FOLDERS:
        assert os.readlink(root / folder / "bmad-os-demo") == "../../.agents/skills/bmad-os-demo"
    _assert_one_tree(root)


def test_provisioning_tea_by_its_row_holds_the_store_answer_and_leaves_one_tree(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Story 165.3: `--module tea` installs the tea row through the Skills CLI and holds TEA's `test_artifacts` answer
    at the program folder, as Story 164.3's conversion pinned it; the layout check exits 0 after it."""
    import tomllib

    root = _one_tree(tmp_path / "repo", rows=("tea",))
    calls: list[list[str]] = []
    monkeypatch.setattr(provision, "_run_skills_cli", _fake_skills_cli(root, calls))

    steps = provision.provision_module("tea", cwd=root)

    assert steps["skills_installed"] == ["bmod-tea", "bmad-tea"]
    config = tomllib.loads((root / "_bmad/custom/config.toml").read_text(encoding="utf-8"))
    assert config["modules"]["tea"]["test_artifacts"] == "{project-root}/_bmad-output/program-pyforge"
    assert provision.module_install_states(cwd=root)["tea"] == "installed"
    _assert_one_tree(root)


def test_provisioning_refuses_a_foreign_folder_in_the_real_tree_that_no_harness_links(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The Skills CLI replaces a folder by its name alone, so a real folder the lock does not hold is refused and the
    CLI never runs."""
    root = _one_tree(tmp_path / "repo", rows=("labs",))
    calls: list[list[str]] = []
    monkeypatch.setattr(provision, "_run_skills_cli", _fake_skills_cli(root, calls))
    _write(root, {f"{CANONICAL}/mcp-builder/SKILL.md": "# someone's own mcp-builder\n"})
    before = _snapshot(root)

    with pytest.raises(
        RuntimeError, match=r"\.agents/skills/mcp-builder is a real folder and the lock does not hold it"
    ):
        provision.provision_plugin_skill("labs", "mcp-builder", cwd=root)

    assert calls == []
    assert _snapshot(root) == before
    assert not os.path.lexists(root / ".claude/skills/mcp-builder")


def test_provisioning_refuses_to_write_through_a_link(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    root = _one_tree(tmp_path / "repo", rows=("labs",))
    calls: list[list[str]] = []
    monkeypatch.setattr(provision, "_run_skills_cli", _fake_skills_cli(root, calls))
    provision.provision_plugin_skill("labs", "mcp-builder", cwd=root)
    elsewhere = tmp_path / "elsewhere"
    elsewhere.mkdir()
    (elsewhere / "keep.md").write_text("not this estate's\n", encoding="utf-8")
    shutil.rmtree(root / CANONICAL / "mcp-builder")
    (root / CANONICAL / "mcp-builder").symlink_to(elsewhere, target_is_directory=True)

    with pytest.raises(RuntimeError, match=r"\.agents/skills/mcp-builder is a link"):
        provision.provision_plugin_skill("labs", "mcp-builder", cwd=root)

    assert len(calls) == 1
    assert sorted(p.name for p in elsewhere.iterdir()) == ["keep.md"]
    assert (root / CANONICAL / "mcp-builder").is_symlink()


def test_the_install_step_refuses_a_target_that_is_a_link(tmp_path: Path) -> None:
    root = _one_tree(tmp_path / "repo")
    before = _snapshot(root)

    with pytest.raises(RuntimeError, match=r"skf-alpha is a link"):
        provision._install_tree(root / PACKAGED_SOURCE / "skf-alpha", root / ".claude/skills/skf-alpha")

    assert _snapshot(root) == before
    assert not any(p.name.startswith(".skf-alpha.") for p in (root / ".claude/skills").iterdir())


def test_provisioning_a_name_a_locked_module_owns_runs_no_steward_writer_and_writes_nothing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """A name a locked module owns is the Skills CLI's to write. Once the labs row is installed, a roster left from
    before the move that names mcp-builder changes nothing: provisioning runs neither the CLI again nor steward's own
    6.x writer, and writes nothing."""
    root = _one_tree(tmp_path / "repo", rows=("labs",), roster=("mcp-builder",))
    calls: list[list[str]] = []
    monkeypatch.setattr(provision, "_run_skills_cli", _fake_skills_cli(root, calls))
    provision.provision_plugin_skill("labs", "mcp-builder", cwd=root)
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "provisioned")
    monkeypatch.setattr(provision, "_copy_setup_skill_dirs", lambda *a, **k: pytest.fail("a 6.x writer ran"))
    config = (root / "_bmad/custom/config.toml").read_bytes()
    before = _snapshot(root)

    provision.provision_plugin_skill("labs", "mcp-builder", cwd=root)

    assert len(calls) == 1
    assert _snapshot(root) == before
    assert (root / "_bmad/custom/config.toml").read_bytes() == config


def test_the_locked_name_refusal_names_the_lock_the_row_and_what_to_run(tmp_path: Path) -> None:
    """Story 164.13's review: the locked-name refusal names which lock holds the name and what installs it instead."""
    from pyforge.steward import skill_tree

    root = _one_tree(tmp_path / "repo", locked=("locked-one", "mcp-builder"))

    with pytest.raises(skill_tree.SkillWriteRefused) as raised:
        skill_tree.refuse_write(root, ("mcp-builder",))

    assert (
        "mcp-builder is held by skills-lock.json and the row 'mod' of docs/governance/bmad-module-set.toml: install it "
        "with `steward provision --module mod`, which runs the Skills CLI for that row"
    ) in str(raised.value)


# --- the upgrade duty's tree fingerprint -----------------------------------------------------------------------------


def _versioned_skill(root: Path, active: str) -> Path:
    """A skill versioned the way a station skill is: two version folders, an ``active`` link to one of them."""
    for version, text in (("0.1.6", "six\n"), ("0.1.7", "seven\n")):
        _write(root, {f"{version}/SKILL.md": text})
    (root / "SKILL.md").write_text("---\nname: demo\n---\n", encoding="utf-8")
    (root / "active").symlink_to(active, target_is_directory=True)
    return root


def test_the_fingerprint_enters_a_link_inside_a_skill(tmp_path: Path) -> None:
    one = _versioned_skill(tmp_path / "one", "0.1.7")
    other = _versioned_skill(tmp_path / "other", "0.1.6")

    assert "active/SKILL.md" in upgrade._fingerprint_skill_dir(one)
    assert upgrade._fingerprint_skill_dir(one) != upgrade._fingerprint_skill_dir(other)


def test_the_fingerprint_of_a_harness_folder_reads_the_real_tree_through_its_links(tmp_path: Path) -> None:
    root = _one_tree(tmp_path / "repo")

    through = upgrade._fingerprint_tree(root, root / ".claude/skills")

    digest = hashlib.sha256(ESTATE_TREE["skf-alpha/SKILL.md"].encode()).hexdigest()
    assert through[".claude/skills/skf-alpha/SKILL.md"] == digest
    assert ".claude/skills/shared/helpers.md" in through


def test_the_fingerprint_does_not_loop_on_a_link_to_its_own_parent(tmp_path: Path) -> None:
    skill = tmp_path / "skill"
    _write(skill, {"SKILL.md": "# loop\n"})
    (skill / "self").symlink_to(".", target_is_directory=True)

    assert upgrade._fingerprint_skill_dir(skill) == {"SKILL.md": hashlib.sha256(b"# loop\n").hexdigest()}


# --- the guards the separate review of Story 164.13 found held by no test (closed by steward Story 165.1) ------------


def test_the_fingerprint_reads_a_link_to_a_file(tmp_path: Path) -> None:
    skill = tmp_path / "skill"
    _write(skill, {"SKILL.md": "# linked\n"})
    (skill / "alias.md").symlink_to("SKILL.md")

    digest = hashlib.sha256(b"# linked\n").hexdigest()
    assert upgrade._fingerprint_skill_dir(skill) == {"SKILL.md": digest, "alias.md": digest}


def test_the_fingerprint_reads_a_loop_of_two_links_as_no_file(tmp_path: Path) -> None:
    folder = tmp_path / "loop"
    _write(folder, {"f": "kept\n"})
    (folder / "a").symlink_to("b")
    (folder / "b").symlink_to("a")

    assert upgrade._fingerprint_skill_dir(folder) == {"f": hashlib.sha256(b"kept\n").hexdigest()}


@pytest.mark.skipif(os.geteuid() == 0, reason="root reads a folder of mode 0, so the fixture cannot be unreadable")
def test_the_fingerprint_reads_a_folder_it_cannot_read_as_no_file(tmp_path: Path) -> None:
    folder = tmp_path / "custom"
    _write(folder, {"ok.txt": "read\n", "locked/hidden.txt": "unread\n"})
    (folder / "locked").chmod(0)
    try:
        found = upgrade._fingerprint_skill_dir(folder)
    finally:
        (folder / "locked").chmod(0o755)

    assert found == {"ok.txt": hashlib.sha256(b"read\n").hexdigest()}


@pytest.mark.parametrize("linked", [".agents", ".agents/skills"])
def test_a_writer_refuses_when_the_real_tree_or_its_parent_is_a_link(tmp_path: Path, linked: str) -> None:
    root = _one_tree(tmp_path / "repo")
    elsewhere = tmp_path / "elsewhere"
    (root / linked).rename(elsewhere)
    (root / linked).symlink_to(elsewhere, target_is_directory=True)

    with pytest.raises(skill_tree.SkillWriteRefused, match=f"{linked} is a link; a writer never writes through a link"):
        skill_tree.refuse_write(root, ("skf-new",))


@pytest.mark.parametrize("folder", HARNESS_FOLDERS)
def test_a_writer_refuses_when_a_harness_folder_is_a_link(tmp_path: Path, folder: str) -> None:
    root = _one_tree(tmp_path / "repo")
    elsewhere = tmp_path / "elsewhere"
    (root / folder).rename(elsewhere)
    (root / folder).symlink_to(elsewhere, target_is_directory=True)

    with pytest.raises(skill_tree.SkillWriteRefused, match=f"{folder} is a link; a harness folder is a real folder"):
        skill_tree.refuse_write(root, ("skf-new",))


def test_a_harness_link_that_resolves_nowhere_is_replaced(tmp_path: Path) -> None:
    root = _one_tree(tmp_path / "repo")
    entry = root / ".claude/skills/skf-alpha"
    entry.unlink()
    entry.symlink_to("../../.agents/skills/skf-gone", target_is_directory=True)
    assert not entry.exists()

    notes = skill_tree.link_harnesses(root, "skf-alpha")

    assert notes == ()
    assert os.readlink(entry) == "../../.agents/skills/skf-alpha"
    assert entry.resolve() == (root / CANONICAL / "skf-alpha").resolve()


@pytest.mark.parametrize(
    "value",
    ["claude-code", "devin", "universal", "github-copilot", "kimi-code-cli", "a1", "1a", "x"],
)
def test_an_agent_id_is_an_install_id(value: str) -> None:
    """Story 172.2: lower-case letters, digits and hyphens, a letter or a digit first."""
    assert skill_tree.is_install_id(value)


@pytest.mark.parametrize(
    "value",
    [
        "",
        " ",
        "*",
        "-a",
        "--global",
        " --global",
        "claude-code devin",
        "Claude-Code",
        "claude_code",
        "claude.code",
        "claude-code\n",
        "claude/code",
        5,
        None,
        ["claude-code"],
    ],
    ids=repr,
)
def test_what_is_not_one_agent_id_is_no_install_id(value: object) -> None:
    """Story 172.2's reviews: a blank, a star, an option, two ids in one string, an upper-case letter, an underscore,
    a dot, a line end, a separator, and anything that is no string."""
    assert not skill_tree.is_install_id(value)
