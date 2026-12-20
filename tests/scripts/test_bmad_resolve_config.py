"""steward Story 164.2 (STEWRD-CAP-192): the estate's copy of the multi-project config resolver.

v7 setup writes its own ``_bmad/scripts/resolve_config.py`` and ``config_utils.py`` over the 6.x pair that carried
the local-recipes project overlay (layers 5 and 6 from ``_bmad-output/projects/<slug>/``). The overlay is kept in
``scripts/bmad_resolve_config.py``, self-contained, until marshal's Story 139.1 gives project addressing its v7
home. Each case runs the script as a child, from a tree with no ``_bmad/scripts/`` at all.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "scripts" / "bmad_resolve_config.py"


def _tree(tmp_path: Path) -> Path:
    root = tmp_path / "repo"
    (root / "_bmad" / "custom").mkdir(parents=True)
    (root / "_bmad" / "config.toml").write_text(
        '[core]\nproject_name = "base"\noutput_folder = "{project-root}/_bmad-output"\n'
        '[[agents]]\nid = "a"\nname = "Base A"\n',
        encoding="utf-8",
    )
    (root / "_bmad" / "custom" / "config.toml").write_text(
        '[core]\nproject_name = "custom"\n[[agents]]\nid = "b"\nname = "Custom B"\n', encoding="utf-8"
    )
    for slug, name in (("pyforge-x", "project x"), ("pyforge-y", "project y")):
        project = root / "_bmad-output" / "projects" / slug
        project.mkdir(parents=True)
        (project / ".bmad-config.toml").write_text(
            f'[core]\nproject_name = "{name}"\n[[agents]]\nid = "a"\nname = "{name} A"\n', encoding="utf-8"
        )
    (root / "_bmad-output" / "projects" / "pyforge-x" / ".bmad-config.user.toml").write_text(
        '[core]\nuser_only = "x user"\n', encoding="utf-8"
    )
    return root


def _run(root: Path, *args: str, env_project: str | None = None) -> subprocess.CompletedProcess[str]:
    env = {k: v for k, v in os.environ.items() if k != "BMAD_ACTIVE_PROJECT"}
    if env_project is not None:
        env["BMAD_ACTIVE_PROJECT"] = env_project
    return subprocess.run(
        [sys.executable, "-I", str(SCRIPT), "--project-root", str(root), *args],
        capture_output=True, text=True, env=env, cwd=root, check=False,
    )


def _json(result: subprocess.CompletedProcess[str]) -> dict:
    assert result.returncode == 0, result.stderr
    return json.loads(result.stdout)


def test_the_four_global_layers_merge_with_no_active_project(tmp_path: Path) -> None:
    out = _json(_run(_tree(tmp_path)))
    assert out["core"]["project_name"] == "custom"
    assert [a["name"] for a in out["agents"]] == ["Base A", "Custom B"]
    assert "active_project" not in out


def test_the_project_flag_adds_layers_five_and_six(tmp_path: Path) -> None:
    out = _json(_run(_tree(tmp_path), "--project", "pyforge-x"))
    assert out["core"]["project_name"] == "project x"
    assert out["core"]["user_only"] == "x user"
    assert [a["name"] for a in out["agents"]] == ["project x A", "Custom B"]
    assert out["active_project"] == "pyforge-x"


def test_the_flag_beats_the_environment_which_beats_the_marker(tmp_path: Path) -> None:
    root = _tree(tmp_path)
    (root / "_bmad" / "custom" / ".active-project").write_text("pyforge-x\n", encoding="utf-8")
    assert _json(_run(root))["active_project"] == "pyforge-x"
    assert _json(_run(root, env_project="pyforge-y"))["active_project"] == "pyforge-y"
    assert _json(_run(root, "--project", "pyforge-x", env_project="pyforge-y"))["active_project"] == "pyforge-x"


def test_show_active_project_writes_the_slug_to_stderr(tmp_path: Path) -> None:
    result = _run(_tree(tmp_path), "--show-active-project", env_project="pyforge-y")
    assert result.returncode == 0
    assert "active_project: pyforge-y" in result.stderr


@pytest.mark.parametrize(("args", "env_project", "source"), [
    (("--project", "Bad Slug"), None, "--project flag"),
    ((), "../escape", "BMAD_ACTIVE_PROJECT env"),
])
def test_an_invalid_slug_exits_2_naming_its_source(tmp_path: Path, args: tuple[str, ...], env_project: str | None,
                                                   source: str) -> None:
    result = _run(_tree(tmp_path), *args, env_project=env_project)
    assert result.returncode == 2
    assert f"error: invalid project slug from {source}" in result.stderr


def test_keys_return_only_what_resolves(tmp_path: Path) -> None:
    out = _json(_run(_tree(tmp_path), "--key", "core.project_name", "--key", "core.nothing", "--project", "pyforge-y"))
    assert out == {"core.project_name": "project y"}


def test_a_missing_team_config_exits_1(tmp_path: Path) -> None:
    root = _tree(tmp_path)
    (root / "_bmad" / "config.toml").unlink()
    result = _run(root)
    assert result.returncode == 1
    assert "error: required TOML file not found" in result.stderr


def test_a_broken_layer_exits_1_naming_it(tmp_path: Path) -> None:
    root = _tree(tmp_path)
    (root / "_bmad-output" / "projects" / "pyforge-y" / ".bmad-config.toml").write_text("[core\n", encoding="utf-8")
    result = _run(root, "--project", "pyforge-y")
    assert result.returncode == 1
    assert "error: failed to parse" in result.stderr and ".bmad-config.toml" in result.stderr
