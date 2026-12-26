"""steward Story 164.2 (STEWRD-CAP-192): the estate's BMAD setup step.

``scripts/bmad_setup.py`` runs v7 setup from the tracked answers file and then writes back the estate's own scripts
that setup removes from ``_bmad/scripts/`` (the rows of ``docs/governance/bmad-estate-scripts.toml``). Each case runs
the step as a child against a tree whose ``bmad`` skill carries a stand-in ``setup.py`` that does what v7 setup does
to ``_bmad/scripts/`` (empties it and writes its own scripts), records the arguments it was given, and exits with
the code the case asks for.
"""
from __future__ import annotations

import json
import os
import stat
import subprocess
import sys
import tomllib
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
STEP = ROOT / "scripts" / "bmad_setup.py"
ANSWERS = "docs/governance/bmad-setup-answers.toml"
LISTING = "docs/governance/bmad-estate-scripts.toml"

STAND_IN = '''
import json, os, shutil, sys
from pathlib import Path
args = sys.argv[1:]
root = Path(args[args.index("--project-root") + 1])
(root / "setup-argv.json").write_text(json.dumps({"argv": args, "python": sys.executable}))
scripts = root / "_bmad" / "scripts"
shutil.rmtree(scripts, ignore_errors=True)
scripts.mkdir(parents=True)
(scripts / "config_utils.py").write_text("SETUP = 1\\n")
print(json.dumps({"stand_in": "setup"}))
sys.exit(int(os.environ.get("STAND_IN_EXIT", "0")))
'''


def _tree(tmp_path: Path, *, skill_root: str = ".agents/skills", link_from: str | None = None) -> Path:
    root = tmp_path / "repo"
    (root / "_bmad" / "scripts").mkdir(parents=True)
    ours = root / "_bmad" / "scripts" / "ours.py"
    ours.write_text("OURS = 'working tree'\n", encoding="utf-8")
    ours.chmod(0o755)
    skill = root / skill_root / "bmad"
    (skill / "scripts").mkdir(parents=True)
    (skill / "SKILL.md").write_text("---\nname: bmad\n---\n", encoding="utf-8")
    (skill / "scripts" / "setup.py").write_text(STAND_IN, encoding="utf-8")
    if link_from is not None:
        (root / link_from).mkdir(parents=True, exist_ok=True)
        (root / link_from / "bmad").symlink_to(skill, target_is_directory=True)
    (root / "docs" / "governance").mkdir(parents=True)
    (root / LISTING).write_text('[[script]]\npath = "_bmad/scripts/ours.py"\nowner = "a Story"\n', encoding="utf-8")
    (root / ANSWERS).write_text('[modules."method"]\nrepo_topology = "monorepo"\n', encoding="utf-8")
    return root


def _git(root: Path, *args: str) -> None:
    subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", "-c", "commit.gpgsign=false", *args],
                   cwd=root, check=True, capture_output=True)


def _run(root: Path, *, setup_exit: int = 0) -> subprocess.CompletedProcess[str]:
    env = dict(os.environ, STAND_IN_EXIT=str(setup_exit))
    return subprocess.run([sys.executable, "-I", str(STEP), "--project-root", str(root)],
                          capture_output=True, text=True, env=env, cwd=tmp_cwd(root), check=False)


def tmp_cwd(root: Path) -> Path:
    return root.parent


def _argv(root: Path) -> dict:
    return json.loads((root / "setup-argv.json").read_text(encoding="utf-8"))


def test_setup_runs_from_the_tracked_answers_and_the_listed_script_comes_back(tmp_path: Path) -> None:
    root = _tree(tmp_path)
    result = _run(root)
    assert result.returncode == 0, result.stderr
    ours = root / "_bmad" / "scripts" / "ours.py"
    assert ours.read_text(encoding="utf-8") == "OURS = 'working tree'\n"
    assert stat.S_IMODE(ours.stat().st_mode) == 0o755
    assert (root / "_bmad" / "scripts" / "config_utils.py").read_text(encoding="utf-8") == "SETUP = 1\n"
    assert "[bmad-setup] restored _bmad/scripts/ours.py (from the working tree)" in result.stdout
    seen = _argv(root)
    skill = (root / ".agents" / "skills" / "bmad").as_posix()
    assert seen["argv"] == ["--project-root", root.as_posix(), "--skill", skill, "--module-answers",
                            (root / ANSWERS).as_posix()]
    assert Path(seen["python"]).resolve() == Path(sys.executable).resolve()


def test_the_bmad_skill_is_read_from_the_real_tree_with_a_harness_link_beside_it(tmp_path: Path) -> None:
    root = _tree(tmp_path, link_from=".claude/skills")
    result = _run(root)
    assert result.returncode == 0, result.stderr
    assert (root / "_bmad" / "scripts" / "ours.py").is_file()
    assert "[bmad-setup] restored _bmad/scripts/ours.py" in result.stdout
    assert (root / ".agents" / "skills" / "bmad").as_posix() in _argv(root)["argv"]


@pytest.mark.parametrize(
    ("skill_root", "link_from"),
    [(".claude/skills", None), ("elsewhere", ".claude/skills"), ("elsewhere", ".devin/skills")],
)
def test_a_bmad_skill_only_a_harness_folder_holds_is_could_not_run(tmp_path: Path, skill_root: str,
                                                                   link_from: str | None) -> None:
    root = _tree(tmp_path, skill_root=skill_root, link_from=link_from)
    result = _run(root)
    assert result.returncode == 2
    assert "[bmad-setup] could-not-run -- no `bmad` skill under .agents/skills" in result.stdout
    assert not (root / "setup-argv.json").exists()


def test_a_listed_script_missing_from_the_tree_comes_back_from_head(tmp_path: Path) -> None:
    root = _tree(tmp_path)
    _git(root, "init", "-q")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "base")
    (root / "_bmad" / "scripts" / "ours.py").unlink()
    result = _run(root)
    assert result.returncode == 0, result.stderr
    ours = root / "_bmad" / "scripts" / "ours.py"
    assert ours.read_text(encoding="utf-8") == "OURS = 'working tree'\n"
    assert stat.S_IMODE(ours.stat().st_mode) == 0o755
    assert "[bmad-setup] restored _bmad/scripts/ours.py (from HEAD)" in result.stdout


def test_a_failed_setup_exits_1_and_the_script_still_comes_back(tmp_path: Path) -> None:
    root = _tree(tmp_path)
    result = _run(root, setup_exit=1)
    assert result.returncode == 1
    assert "[bmad-setup] setup exited 1" in result.stdout
    assert (root / "_bmad" / "scripts" / "ours.py").read_text(encoding="utf-8") == "OURS = 'working tree'\n"


def test_no_bmad_skill_is_could_not_run(tmp_path: Path) -> None:
    root = _tree(tmp_path)
    (root / ".agents" / "skills" / "bmad" / "SKILL.md").unlink()
    result = _run(root)
    assert result.returncode == 2
    assert "[bmad-setup] could-not-run -- no `bmad` skill" in result.stdout
    assert not (root / "setup-argv.json").exists()


def test_no_answers_file_is_could_not_run(tmp_path: Path) -> None:
    root = _tree(tmp_path)
    (root / ANSWERS).unlink()
    result = _run(root)
    assert result.returncode == 2
    assert f"[bmad-setup] could-not-run -- {ANSWERS} is missing" in result.stdout
    assert not (root / "setup-argv.json").exists()


def test_a_listed_script_in_neither_the_tree_nor_head_is_could_not_run_before_setup(tmp_path: Path) -> None:
    root = _tree(tmp_path)
    (root / "_bmad" / "scripts" / "ours.py").unlink()
    result = _run(root)
    assert result.returncode == 2
    assert "[bmad-setup] could-not-run -- _bmad/scripts/ours.py is in neither the working tree nor HEAD" in result.stdout
    assert not (root / "setup-argv.json").exists()


def test_an_unreadable_list_is_could_not_run(tmp_path: Path) -> None:
    root = _tree(tmp_path)
    (root / LISTING).write_text("[[script]\n", encoding="utf-8")
    result = _run(root)
    assert result.returncode == 2
    assert f"[bmad-setup] could-not-run -- {LISTING}" in result.stdout
    assert not (root / "setup-argv.json").exists()


def test_the_tracked_answers_are_the_rulings_in_setup_s_format() -> None:
    """Rulings (i) and (ad) of 2026-12-07, in the one shape setup's --module-answers reads: [modules."<code>"]
    tables of strings and nothing else. The three paths carry {project-root}/, the form v7's own defaults use.
    Skill Forge's two answers joined on 2026-12-24 (steward Story 173.1): the values its version 12 config held."""
    data = tomllib.loads((ROOT / ANSWERS).read_text(encoding="utf-8"))
    assert set(data) == {"modules"}
    assert data["modules"] == {
        "core-tools": {"design_system": "{project-root}/presentations/_design-systems/modernist"},
        "creative": {"record_folder": "{project-root}/docs/foundry/creative", "voice_guide": ""},
        "founder": {"record_folder": "{project-root}/docs/foundry/founder"},
        "method": {"repo_topology": "monorepo"},
        "skf": {
            "skills_output_folder": "{project-root}/.agents/skills",
            "forge_data_folder": (
                "{project-root}/_bmad-output/projects/pyforge-atlas/implementation-artifacts/forge-data"
            ),
        },
    }
    for folder in ("presentations/_design-systems/modernist", "docs/foundry/creative", "docs/foundry/founder"):
        assert (ROOT / folder).is_dir(), folder
