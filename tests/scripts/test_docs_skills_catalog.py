"""Unit tests for ``scripts/docs_skills_catalog.py`` (Story 30.3,
DOCTOR-CAP-84): docs/reference/skills-catalog.md generated
from every ``.agents/skills/*/`` directory's own frontmatter, across the
three real on-disk layouts (plain SKILL.md, SKF-exported active/<name>/
SKILL.md, skill-brief.yaml fallback) plus a non-skill support directory.

Story 79.1: in a git work tree, only the skill directories git lists without
ignoring them render, so a hook-deployed, gitignored skill (the caveman
SessionStart hook's ``.agents/skills/caveman/``) never makes the page differ
from CI's checkout.

Doctor Story 83.14: the one real skill tree is ``.agents/skills/`` and ``.claude/skills/`` holds only relative links to
it (steward Story 164.9), so the generator reads the real tree: a harness link is no second entry, and a git listing
of the real tree sees what git keeps (git matches no path below a link).
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

yaml = pytest.importorskip("yaml")

REPO_ROOT = Path(__file__).resolve().parents[2]
_SCRIPTS_DIR = REPO_ROOT / "scripts"
if str(_SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS_DIR))

import _docs_gen_common as common
import docs_skills_catalog as m

_STAMP = {"derived_at": "2026-01-01T00:00:00", "tree": "deadbeef"}


def _write_plain_skill(root: Path, name: str, description: str) -> None:
    skill_dir = root / ".agents" / "skills" / name
    skill_dir.mkdir(parents=True)
    (skill_dir / "SKILL.md").write_text(
        f"---\nname: {name}\ndescription: {description}\n---\n\nbody\n",
        encoding="utf-8",
    )


def _write_skf_exported_skill(
    root: Path, name: str, version: str, description: str
) -> None:
    skill_dir = root / ".agents" / "skills" / name
    nested = skill_dir / version / name
    nested.mkdir(parents=True)
    (nested / "SKILL.md").write_text(
        f"---\nname: {name}\ndescription: {description}\n---\n\nbody\n",
        encoding="utf-8",
    )
    (skill_dir / "active").symlink_to(version, target_is_directory=True)


def _write_skill_brief_only(root: Path, name: str, description: str) -> None:
    skill_dir = root / ".agents" / "skills" / name
    skill_dir.mkdir(parents=True)
    (skill_dir / "skill-brief.yaml").write_text(
        yaml.safe_dump({"name": name, "description": description}), encoding="utf-8"
    )


def _write_non_skill_dir(root: Path, name: str) -> None:
    support_dir = root / ".agents" / "skills" / name
    support_dir.mkdir(parents=True)
    (support_dir / "notes.md").write_text("not a skill\n", encoding="utf-8")


def test_discover_skills_reads_all_three_layouts_and_skips_support_dirs(tmp_path: Path):
    _write_plain_skill(tmp_path, "bmad-example", "a bmad skill")
    _write_skf_exported_skill(
        tmp_path, "pyforge-example", "0.1.0", "a pyforge station skill"
    )
    _write_skill_brief_only(tmp_path, "pyforge-brief-only", "brief-only fallback")
    _write_non_skill_dir(tmp_path, "shared")

    skills = m.discover_skills(tmp_path)

    names = {s["name"] for s in skills}
    assert names == {"bmad-example", "pyforge-example", "pyforge-brief-only"}


def test_discover_skills_categorizes_by_prefix(tmp_path: Path):
    _write_plain_skill(tmp_path, "bmad-example", "d")
    _write_plain_skill(tmp_path, "skf-example", "d")
    _write_plain_skill(tmp_path, "curated-example", "d")
    _write_skf_exported_skill(tmp_path, "pyforge-example", "0.1.0", "d")

    skills = {s["name"]: s["category"] for s in m.discover_skills(tmp_path)}

    assert skills == {
        "bmad-example": "bmad",
        "skf-example": "skf",
        "curated-example": "project",
        "pyforge-example": "pyforge station",
    }


def test_discover_skills_collapses_folded_yaml_description_to_one_line(tmp_path: Path):
    skill_dir = tmp_path / ".agents" / "skills" / "bmad-example"
    skill_dir.mkdir(parents=True)
    (skill_dir / "SKILL.md").write_text(
        "---\nname: bmad-example\ndescription: >\n  line one\n  line two\n---\n\nbody\n",
        encoding="utf-8",
    )

    skills = m.discover_skills(tmp_path)

    assert skills[0]["description"] == "line one line two"


def test_render_is_deterministic(tmp_path: Path):
    _write_plain_skill(tmp_path, "bmad-example", "d")

    assert m.render(tmp_path, _STAMP) == m.render(tmp_path, dict(_STAMP))


def test_main_write_then_check_roundtrip(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
):
    _write_plain_skill(tmp_path, "bmad-example", "d")
    monkeypatch.setattr(common, "REPO_ROOT", tmp_path)
    monkeypatch.setattr(common, "head_stamp", lambda root, *scope: dict(_STAMP))

    monkeypatch.setattr(sys, "argv", ["docs_skills_catalog.py"])
    assert m.main() == 0

    monkeypatch.setattr(sys, "argv", ["docs_skills_catalog.py", "--check"])
    assert m.main() == 0

    # A new skill, not yet regenerated -> --check reds it.
    _write_plain_skill(tmp_path, "bmad-second", "d")
    assert m.main() == 1


def _git(root: Path, *args: str) -> None:
    subprocess.run(["git", *args], cwd=root, check=True, capture_output=True)


@pytest.fixture(autouse=True)
def _isolated_git_env(monkeypatch: pytest.MonkeyPatch) -> None:
    # Run from a git hook, these would point the fixture's git at the real repo.
    for name in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_COMMON_DIR"):
        monkeypatch.delenv(name, raising=False)


def _init_repo_with_ignored_skill(root: Path) -> None:
    """A git work tree holding a tracked skill, an untracked new skill, a
    gitignored hook-deployed skill and a skill directory whose only file,
    its SKILL.md, is ignored."""
    _git(root, "init", "-q")
    (root / ".gitignore").write_text(
        "**/.agents/skills/caveman/\n.agents/skills/cfe-skeleton/SKILL.md\n",
        encoding="utf-8",
    )
    _write_plain_skill(root, "bmad-tracked", "tracked")
    _write_plain_skill(root, "bmad-new", "untracked, not ignored")
    _write_plain_skill(root, "caveman", "deployed by a hook, ignored")
    _write_plain_skill(root, "cfe-skeleton", "only an ignored file")
    _git(root, "add", ".gitignore", ".agents/skills/bmad-tracked")


def test_discover_skills_skips_a_gitignored_skill_directory(tmp_path: Path):
    _init_repo_with_ignored_skill(tmp_path)

    names = {s["name"] for s in m.discover_skills(tmp_path)}

    assert names == {"bmad-tracked", "bmad-new"}


def test_render_in_a_git_tree_matches_the_render_without_the_ignored_skill(
    tmp_path: Path,
):
    _init_repo_with_ignored_skill(tmp_path)
    with_hook_dir = m.render(tmp_path, _STAMP)

    (tmp_path / ".agents" / "skills" / "caveman" / "SKILL.md").unlink()
    (tmp_path / ".agents" / "skills" / "caveman").rmdir()

    assert with_hook_dir == m.render(tmp_path, _STAMP)
    assert "caveman" not in with_hook_dir


def test_discover_skills_reads_every_directory_outside_a_git_work_tree_top(
    tmp_path: Path,
):
    # A root inside another repository is not that repository's top: every
    # directory is read, as before, so the outer repository's rules never apply.
    _git(tmp_path, "init", "-q")
    (tmp_path / ".gitignore").write_text("inner/\n", encoding="utf-8")
    inner = tmp_path / "inner"
    _write_plain_skill(inner, "bmad-example", "d")

    names = {s["name"] for s in m.discover_skills(inner)}

    assert names == {"bmad-example"}


def test_discover_skills_keeps_a_tracked_symlinked_skill_directory(tmp_path: Path):
    # git lists a tracked symlink as one path, .agents/skills/<name>.
    _git(tmp_path, "init", "-q")
    _write_plain_skill(tmp_path / "vendor", "bmad-linked", "d")
    link = tmp_path / ".agents" / "skills" / "bmad-linked"
    link.parent.mkdir(parents=True)
    link.symlink_to(Path("..", "..", "vendor", ".agents", "skills", "bmad-linked"))
    _git(tmp_path, "add", ".agents/skills/bmad-linked")

    names = {s["name"] for s in m.discover_skills(tmp_path)}

    assert names == {"bmad-linked"}


def _run_check_and_read_stderr(
    root: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> tuple[int, list[str]]:
    monkeypatch.setattr(common, "REPO_ROOT", root)
    monkeypatch.setattr(common, "head_stamp", lambda root, *scope: dict(_STAMP))
    monkeypatch.setattr(sys, "argv", ["docs_skills_catalog.py", "--check"])
    code = m.main()
    return code, capsys.readouterr().err.splitlines()


def test_main_exits_2_with_a_could_not_run_line_when_git_cannot_list_the_skills(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
):
    # Story 81.1: inside a work tree a failed listing never falls back to every
    # directory and never escapes as a traceback; it is exit 2, could not run,
    # on one line even when git writes two (a zeroed index: "error: bad
    # signature 0x00000000", then "fatal: index file corrupt").
    _git(tmp_path, "init", "-q")
    _write_plain_skill(tmp_path, "bmad-example", "d")
    _git(tmp_path, "add", ".agents/skills/bmad-example")
    index = tmp_path / ".git" / "index"
    index.write_bytes(b"\0" * index.stat().st_size)

    code, lines = _run_check_and_read_stderr(tmp_path, monkeypatch, capsys)

    assert code == 2
    assert len(lines) == 1, lines
    assert "could-not-run" in lines[0]
    assert "index file corrupt" in lines[0]
    assert "bad signature" in lines[0]
    assert str(tmp_path) in lines[0]


def test_main_exits_2_with_a_could_not_run_line_when_git_cannot_start(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
):
    _git(tmp_path, "init", "-q")
    _write_plain_skill(tmp_path, "bmad-example", "d")
    real_run = subprocess.run

    def ls_files_cannot_start(cmd, *args, **kwargs):
        if list(cmd[:2]) == ["git", "ls-files"]:
            raise FileNotFoundError(2, "No such file or directory", "git")
        return real_run(cmd, *args, **kwargs)

    monkeypatch.setattr(m.subprocess, "run", ls_files_cannot_start)

    code, lines = _run_check_and_read_stderr(tmp_path, monkeypatch, capsys)

    assert code == 2
    assert len(lines) == 1, lines
    assert "could-not-run" in lines[0] and "could not start" in lines[0]


# --- Doctor Story 83.14: the real tree is the one read; a harness link is no second entry ---------------------


def _link_into_harness(root: Path, name: str) -> Path:
    """The relative link steward's skills move leaves under the harness folder: ``.claude/skills/<name>``."""
    link = root / ".claude" / "skills" / name
    link.parent.mkdir(parents=True, exist_ok=True)
    link.symlink_to(Path("..", "..", ".agents", "skills", name), target_is_directory=True)
    return link


def test_a_skill_with_a_harness_link_is_listed_once(tmp_path: Path):
    _write_plain_skill(tmp_path, "bmad-example", "a bmad skill")
    _link_into_harness(tmp_path, "bmad-example")
    _write_skf_exported_skill(tmp_path, "pyforge-example", "0.1.0", "a pyforge station skill")
    _link_into_harness(tmp_path, "pyforge-example")

    skills = m.discover_skills(tmp_path)

    assert sorted(s["dir"] for s in skills) == ["bmad-example", "pyforge-example"]
    assert m.render(tmp_path, _STAMP).count("bmad-example") == 1


def test_in_a_git_tree_the_real_skill_is_listed_once_with_its_link_tracked_beside_it(tmp_path: Path):
    _git(tmp_path, "init", "-q")
    _write_plain_skill(tmp_path, "bmad-example", "d")
    _link_into_harness(tmp_path, "bmad-example")
    _write_plain_skill(tmp_path, "bmad-unlinked", "no harness link yet")
    _git(tmp_path, "add", "-A")

    skills = m.discover_skills(tmp_path)

    assert sorted(s["dir"] for s in skills) == ["bmad-example", "bmad-unlinked"]


def test_a_skill_only_the_harness_folder_holds_is_not_listed(tmp_path: Path):
    _write_plain_skill(tmp_path, "bmad-real", "d")
    deployed = tmp_path / ".claude" / "skills" / "bmad-deployed"
    deployed.mkdir(parents=True)
    (deployed / "SKILL.md").write_text("---\nname: bmad-deployed\ndescription: d\n---\n", encoding="utf-8")

    assert [s["dir"] for s in m.discover_skills(tmp_path)] == ["bmad-real"]


def test_main_leaves_docs_map_yaml_byte_identical(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, docs_map_row
):
    """Doctor Story 30.6: a regeneration writes the page and its own header stamp, and nothing into the registry."""
    _write_plain_skill(tmp_path, "bmad-example", "d")
    map_yaml, before = docs_map_row(m.PAGE_REL)
    monkeypatch.setattr(common, "REPO_ROOT", tmp_path)
    monkeypatch.setattr(common, "head_stamp", lambda root, *scope: dict(_STAMP))
    monkeypatch.setattr(sys, "argv", ["docs_skills_catalog.py"])

    assert m.main() == 0
    page = (tmp_path / "docs" / m.PAGE_REL).read_text(encoding="utf-8")
    assert f"derived_at: {_STAMP['derived_at']}\n" in page
    assert f"tree: {_STAMP['tree']} -->" in page
    assert map_yaml.read_bytes() == before
