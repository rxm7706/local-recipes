"""The older skill-name check fails when an instruction or a skill names an older BMAD skill."""

from __future__ import annotations

import subprocess
import sys
import tomllib
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
_SCRIPTS = REPO_ROOT / "scripts"
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

import older_skill_name_check as m


def _git(root: Path, *args: str) -> None:
    subprocess.run(["git", "-C", str(root), *args], check=True, capture_output=True, text=True)


def _repo(tmp_path: Path) -> Path:
    _git(tmp_path, "init")
    _git(tmp_path, "config", "user.email", "check@test")
    _git(tmp_path, "config", "user.name", "check")
    (tmp_path / "skills-lock.json").write_text('{"skills": {}}\n', encoding="utf-8")
    return tmp_path


def test_a_skill_that_names_an_older_skill_is_a_finding(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    skill = root / ".agents" / "skills" / "example" / "SKILL.md"
    skill.parent.mkdir(parents=True)
    skill.write_text("Build with `bmad-quick-dev`.\n", encoding="utf-8")
    _git(root, "add", ".agents/skills/example/SKILL.md")
    findings = m.judge(root)
    assert findings == [".agents/skills/example/SKILL.md:1: bmad-quick-dev"]


def test_the_parked_loop_skill_may_name_an_older_skill(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    skill = root / ".agents" / "skills" / "bmad-loop-dev" / "SKILL.md"
    skill.parent.mkdir(parents=True)
    skill.write_text("The parked loop still calls `bmad-dev-auto`.\n", encoding="utf-8")
    _git(root, "add", ".agents/skills/bmad-loop-dev/SKILL.md")
    assert m.judge(root) == []


def test_a_dated_record_is_not_read(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    dream = root / "docs" / "dreams" / "example.md"
    dream.parent.mkdir(parents=True)
    dream.write_text("Once `bmad-spec` wrote the Spec.\n", encoding="utf-8")
    _git(root, "add", "docs/dreams/example.md")
    assert m.judge(root) == []


def test_the_detector_is_registered_with_a_task() -> None:
    assert m.DETECTOR == {"scope": "repo"}
    pixi = tomllib.loads((REPO_ROOT / "pixi.toml").read_text(encoding="utf-8"))
    tasks = pixi["feature"]["guild-tasks"]["tasks"]
    assert tasks["older-skill-name-check"]["cmd"] == "python scripts/older_skill_name_check.py"


def test_the_check_exits_0_on_this_checkout(capsys: pytest.CaptureFixture[str]) -> None:
    code = m.main([])
    captured = capsys.readouterr()
    assert code == 0, captured.out + captured.err
