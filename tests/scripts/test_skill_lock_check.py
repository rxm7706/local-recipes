"""steward Stories 164.1 and 164.9 (STEWRD-CAP-191): ``scripts/skill_lock_check.py`` holds the installed
BMAD skills to the committed ``skills-lock.json``, the module set and the estate's list, and holds the one real skill
tree: every entry real under ``.agents/skills/``, and ``.claude/skills/`` and ``.devin/skills/`` holding only links.

Each test builds a fixture repository laid as Story 164.9 leaves this one: every entry a real, tracked folder or file
under ``.agents/skills/`` (three locked skills; an estate skill; an estate skill versioned the way a station skill is,
with a top ``SKILL.md`` link and an ``active`` link; a non-skill estate folder; and an estate file), a relative link to
each in ``.claude/skills/``, and a relative link to each skill in ``.devin/skills/``; a lock whose hashes are the CLI's,
a module set of two sources (one at a release tag, one at a full commit) and an estate list. One record folder carries
a ``retired.toml``. The fixture passes; each test plants one failure Story 164.1's or Story 164.9's Then lists, or one
that loosens a rule of the check, and the check exits 1 naming the skill or the path on a finding line. Story 173.1's
tests add the scripts setup lays for a module, and change, add or remove a file there. The last test runs the check on
this repository's own tree, whose lock the real Skills CLI wrote, so the hash this check computes is held to the CLI's
and the layout rules hold on the live tree.

Stdlib only, so it runs in ``pyforge-ci`` with the rest of ``tests/scripts``.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tomllib
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
_SCRIPTS_DIR = REPO_ROOT / "scripts"
if str(_SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS_DIR))

import skill_lock_check as m

SEVEN = (
    "claude-code",
    "cursor",
    "antigravity",
    "codex",
    "github-copilot",
    "devin",
    "gemini-cli",
)
#: The ids the Skills CLI is given (operator ruling 2026-12-23, 'Three to install, seven named'; Story 172.2).
THREE = ("claude-code", "devin", "universal")
SHA_A = "1" * 40
SHA_B = "2" * 40

# The fixture's two sources: ``mod`` at a release tag (two skills, one of them the record that carries
# ``retired.toml``) and ``plain`` at a full commit (one skill).
SKILLS = {
    "alpha": ("acme/upstream", "skills/mod/alpha/SKILL.md", "v1.2.3", SHA_A),
    "bmod-mod": ("acme/upstream", "skills/mod/bmod-mod/SKILL.md", "v1.2.3", SHA_A),
    "beta": ("acme/plain", "skills/beta/SKILL.md", SHA_B, SHA_B),
}
RETIRED_TOML = (
    'renamed = [{ from = "old-alpha", to = "alpha" }]\nremoved = ["gone-skill"]\n'
)


def _toml_list(names: tuple[str, ...]) -> str:
    return "[" + ", ".join(f'"{name}"' for name in names) + "]"


def _module_set(
    harnesses: tuple[str, ...] = SEVEN,
    install_ids: tuple[str, ...] | None = THREE,
    mod_ref: str = "v1.2.3",
    mod_commit: str = SHA_A,
    mod_skills: tuple[str, ...] = ("alpha", "bmod-mod"),
    plain_repo: str = "acme/plain",
    plain_ref: str = SHA_B,
    plain_commit: str = SHA_B,
    plain_skills: tuple[str, ...] = ("beta",),
    plain_drop: str = "",
) -> str:
    plain = {
        "repo": f'repo = "{plain_repo}"',
        "path": 'path = "skills"',
        "ref": f'ref = "{plain_ref}"',
        "commit": f'commit = "{plain_commit}"',
    }
    lines = [
        "schema = 1",
        "harnesses = " + _toml_list(harnesses),
        *(["install_ids = " + _toml_list(install_ids)] if install_ids is not None else []),
        "",
        "[skills_cli]",
        'package = "skills"',
        'version = "1.9.1"',
        "",
        "[[source]]",
        'name = "mod"',
        'repo = "acme/upstream"',
        'path = "skills/mod"',
        f'ref = "{mod_ref}"',
        f'commit = "{mod_commit}"',
        "skills = " + _toml_list(mod_skills),
        "",
        "[[source]]",
        'name = "plain"',
        *(line for key, line in plain.items() if key != plain_drop),
        "skills = " + _toml_list(plain_skills),
        "",
    ]
    return "\n".join(lines)


# The estate's own entries of the fixture: a skill, a skill versioned the way a station skill is, a folder that is not
# a skill (as Skill Forge's ``shared``) and a file (as Skill Forge's export manifest).
ESTATE = (
    "schema = 1\n\n[groups]\n"
    'estate = ["estate-one"]\n'
    'more = ["pystation", "shared"]\n'
    'files = [".export-manifest.json"]\n'
)
ESTATE_SKILLS = ("estate-one", "pystation")
ESTATE_NON_SKILLS = ("shared", ".export-manifest.json")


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
        [
            "git",
            "-C",
            str(root),
            "-c",
            "user.name=fixture",
            "-c",
            "user.email=fixture@example.invalid",
            "-c",
            "commit.gpgsign=false",
            "-c",
            "core.hooksPath=/dev/null",
            *args,
        ],
        check=True,
        capture_output=True,
        text=True,
    )
    return done.stdout.strip()


def _write(root: Path, rel: str, text: str) -> None:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _link(root: Path, rel: str, target: str) -> None:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.symlink_to(target)


def _lock_of(root: Path) -> dict:
    skills = {}
    for name, (source, skill_path, ref, commit) in SKILLS.items():
        skills[name] = {
            "source": source,
            "ref": ref,
            "commit": commit,
            "sourceType": "github",
            "skillPath": skill_path,
            "computedHash": m.skill_folder_hash(root / ".agents" / "skills" / name),
        }
    return {"version": 2, "skills": skills}


def _write_lock(root: Path, lock: dict) -> None:
    (root / "skills-lock.json").write_text(
        json.dumps(lock, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )


@pytest.fixture
def tree(tmp_path: Path) -> Path:
    root = tmp_path / "repo"
    root.mkdir()
    _git(root, "init", "-q", "-b", "main")
    for name in SKILLS:
        _write(
            root,
            f".agents/skills/{name}/SKILL.md",
            f"---\nname: {name}\ndescription: {name}\n---\n\n# {name}\n",
        )
        _link(root, f".claude/skills/{name}", f"../../.agents/skills/{name}")
        _link(root, f".devin/skills/{name}", f"../../.agents/skills/{name}")
    _write(root, ".agents/skills/alpha/scripts/run.py", "print('alpha')\n")
    _write(root, ".agents/skills/bmod-mod/retired.toml", RETIRED_TOML)
    _write(
        root,
        ".agents/skills/estate-one/SKILL.md",
        "---\nname: estate-one\ndescription: estate\n---\n",
    )
    # A station skill's shape: the versioned folder, ``active`` linking the version, a top ``SKILL.md`` link.
    _write(
        root,
        ".agents/skills/pystation/1.0.0/pystation/SKILL.md",
        "---\nname: pystation\ndescription: station\n---\n",
    )
    _link(root, ".agents/skills/pystation/active", "1.0.0")
    _link(root, ".agents/skills/pystation/SKILL.md", "active/pystation/SKILL.md")
    _write(root, ".agents/skills/shared/scripts/tool.py", "print('shared')\n")
    _write(root, ".agents/skills/.export-manifest.json", "{}\n")
    for name in ESTATE_SKILLS:
        _link(root, f".claude/skills/{name}", f"../../.agents/skills/{name}")
        _link(root, f".devin/skills/{name}", f"../../.agents/skills/{name}")
    for name in ESTATE_NON_SKILLS:
        _link(root, f".claude/skills/{name}", f"../../.agents/skills/{name}")
    _write(root, m.MODULE_SET, _module_set())
    _write(root, m.ESTATE_LIST, ESTATE)
    _write_lock(root, _lock_of(root))
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "fixture")
    return root


def _run(root: Path) -> tuple[int, str]:
    done = subprocess.run(
        [
            sys.executable,
            str(_SCRIPTS_DIR / "skill_lock_check.py"),
            "--root",
            str(root),
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    return done.returncode, done.stdout + done.stderr


# Every finding the check prints is one line that starts so (``Finding.line``); the count line and the could-not-judge
# line do not.
_FINDING_PREFIX = "skill-lock-check: ["


def _assert_names(root: Path, *subjects: str) -> str:
    """Exit 1, no traceback, and each subject on a finding line: a crash that prints the path is not a finding."""
    code, out = _run(root)
    assert code == 1, out
    assert "Traceback" not in out, out
    finding_lines = [
        line for line in out.splitlines() if line.startswith(_FINDING_PREFIX)
    ]
    assert finding_lines, out
    for subject in subjects:
        assert any(subject in line for line in finding_lines), out
    return out


def _assert_line(root: Path, *parts: str) -> str:
    """Exit 1, no traceback, and one finding line that holds every part: the rule, the subject and the path together."""
    code, out = _run(root)
    assert code == 1, out
    assert "Traceback" not in out, out
    finding_lines = [
        line for line in out.splitlines() if line.startswith(_FINDING_PREFIX)
    ]
    assert any(all(part in line for part in parts) for line in finding_lines), out
    return out


_RULE_OF_LINE = re.compile(r"^skill-lock-check: \[([a-z]+)\] ")


def _assert_only_rule(root: Path, rule: str, *paths: str) -> str:
    """Exit 1, no traceback, every finding line of the one ``rule`` (so no other rule can carry the case), and each
    path on a finding line of it."""
    code, out = _run(root)
    assert code == 1, out
    assert "Traceback" not in out, out
    finding_lines = [
        line for line in out.splitlines() if line.startswith(_FINDING_PREFIX)
    ]
    assert finding_lines, out
    for line in finding_lines:
        found = _RULE_OF_LINE.match(line)
        assert found and found.group(1) == rule, out
    for path in paths:
        assert any(path in line for line in finding_lines), out
    return out


def _commit(root: Path, message: str) -> None:
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", message)


def _replace(root: Path, rel: str) -> Path:
    """Remove what sits at ``rel`` (a link, a file or a folder) and return its path."""
    path = root / rel
    if path.is_symlink() or path.is_file():
        path.unlink()
    elif path.is_dir():
        shutil.rmtree(path)
    return path


# --- the fixture passes ----------------------------------------------------------------------------------------------


def test_the_fixture_passes(tree: Path) -> None:
    code, out = _run(tree)
    assert code == 0, out


# --- the Then's failures, each exit 1 naming the skill ---------------------------------------------------------------


def test_a_planted_byte_change_in_a_locked_skill_is_named(tree: Path) -> None:
    with (tree / ".agents/skills/alpha/scripts/run.py").open("ab") as handle:
        handle.write(b"#")
    _assert_names(tree, "alpha")


def test_a_locked_skill_whose_folder_is_absent_is_named(tree: Path) -> None:
    shutil.rmtree(tree / ".agents/skills/beta")
    _assert_names(tree, "beta")


def test_a_locked_skill_whose_folder_is_untracked_is_named(tree: Path) -> None:
    _git(tree, "rm", "-q", "-r", "--cached", ".agents/skills/beta")
    _assert_names(tree, "beta")


def test_a_locked_skill_with_one_untracked_file_is_named(tree: Path) -> None:
    _git(tree, "rm", "-q", "--cached", ".agents/skills/alpha/scripts/run.py")
    _assert_names(tree, "alpha", "scripts/run.py")


def test_a_locked_skill_whose_folder_is_a_link_is_named(tree: Path) -> None:
    shutil.rmtree(tree / ".agents/skills/beta")
    _write(
        tree,
        "elsewhere/beta/SKILL.md",
        "---\nname: beta\ndescription: beta\n---\n\n# beta\n",
    )
    _link(tree, ".agents/skills/beta", "../../elsewhere/beta")
    _assert_names(tree, "beta")


@pytest.mark.parametrize("harness_dir", [".claude/skills", ".devin/skills"])
def test_a_locked_skill_with_no_link_is_named(tree: Path, harness_dir: str) -> None:
    (tree / harness_dir / "alpha").unlink()
    _assert_line(tree, "[link] alpha:", f"{harness_dir}/alpha")


@pytest.mark.parametrize("harness_dir", [".claude/skills", ".devin/skills"])
def test_a_locked_skill_with_an_absolute_link_is_named(
    tree: Path, harness_dir: str
) -> None:
    (tree / harness_dir / "alpha").unlink()
    _link(tree, f"{harness_dir}/alpha", str(tree / ".agents/skills/alpha"))
    _assert_line(tree, "[link] alpha:", f"{harness_dir}/alpha", "absolute")


@pytest.mark.parametrize("harness_dir", [".claude/skills", ".devin/skills"])
def test_a_locked_skill_whose_link_does_not_resolve_is_named(
    tree: Path, harness_dir: str
) -> None:
    (tree / harness_dir / "alpha").unlink()
    _link(tree, f"{harness_dir}/alpha", "../../.agents/skills/no-such-skill")
    _assert_line(tree, "[link] alpha:", f"{harness_dir}/alpha")


@pytest.mark.parametrize("harness_dir", [".claude/skills", ".devin/skills"])
def test_a_locked_skill_whose_link_points_at_another_skill_is_named(
    tree: Path, harness_dir: str
) -> None:
    (tree / harness_dir / "alpha").unlink()
    _link(tree, f"{harness_dir}/alpha", "../../.agents/skills/beta")
    _assert_line(tree, "[link] alpha:", f"{harness_dir}/alpha")


@pytest.mark.parametrize("harness_dir", [".claude/skills", ".devin/skills"])
def test_a_locked_skill_whose_link_is_a_real_folder_is_named(
    tree: Path, harness_dir: str
) -> None:
    (tree / harness_dir / "alpha").unlink()
    shutil.copytree(tree / ".agents/skills/alpha", tree / harness_dir / "alpha")
    _git(tree, "add", "-A")
    _git(tree, "commit", "-q", "-m", "a real folder where the link belongs")
    _assert_line(tree, "[layout] alpha:", f"{harness_dir}/alpha")


@pytest.mark.parametrize("harness_dir", [".claude/skills", ".devin/skills"])
def test_a_locked_skill_whose_link_is_untracked_is_named(
    tree: Path, harness_dir: str
) -> None:
    _git(tree, "rm", "-q", "--cached", f"{harness_dir}/alpha")
    _assert_line(tree, "[link] alpha:", f"{harness_dir}/alpha", "untracked")


@pytest.mark.parametrize(
    ("rel", "name"),
    [
        (".claude/skills/old-alpha", "old-alpha"),
        (".agents/skills/gone-skill", "gone-skill"),
        (".devin/skills/gone-skill", "gone-skill"),
    ],
)
def test_a_planted_folder_under_a_retired_name_is_named(
    tree: Path, rel: str, name: str
) -> None:
    _write(tree, f"{rel}/SKILL.md", f"---\nname: {name}\ndescription: v6\n---\n")
    _assert_names(tree, name, "retired")


def test_a_retired_name_on_the_estate_list_is_still_named(tree: Path) -> None:
    _write(
        tree,
        m.ESTATE_LIST,
        ESTATE.replace('["estate-one"]', '["estate-one", "gone-skill"]'),
    )
    _write(
        tree,
        ".claude/skills/gone-skill/SKILL.md",
        "---\nname: gone-skill\ndescription: v6\n---\n",
    )
    _assert_names(tree, "gone-skill", "retired")


@pytest.mark.parametrize(
    "folder", [".agents/skills", ".claude/skills", ".devin/skills"]
)
def test_a_planted_folder_in_neither_the_lock_nor_the_estate_list_is_named(
    tree: Path, folder: str
) -> None:
    _write(
        tree,
        f"{folder}/stranger/SKILL.md",
        "---\nname: stranger\ndescription: who\n---\n",
    )
    _assert_names(tree, "stranger", folder)


def test_a_planted_file_in_neither_the_lock_nor_the_estate_list_is_named(
    tree: Path,
) -> None:
    _write(tree, ".claude/skills/stray.txt", "x\n")
    _assert_names(tree, "stray.txt")


@pytest.mark.parametrize("branch", ["main", "dev", "next", "1234567", None])
def test_a_lock_entry_whose_ref_is_a_branch_name_is_named(
    tree: Path, branch: str | None
) -> None:
    lock = json.loads((tree / "skills-lock.json").read_text(encoding="utf-8"))
    if branch is None:
        del lock["skills"]["alpha"]["ref"]
    else:
        lock["skills"]["alpha"]["ref"] = branch
    _write_lock(tree, lock)
    _assert_names(tree, "alpha", "ref")


def test_a_module_set_row_whose_ref_is_a_branch_name_is_named(tree: Path) -> None:
    _write(tree, m.MODULE_SET, _module_set(mod_ref="main"))
    lock = json.loads((tree / "skills-lock.json").read_text(encoding="utf-8"))
    for name in ("alpha", "bmod-mod"):
        lock["skills"][name]["ref"] = "main"
    _write_lock(tree, lock)
    # "mod" is also inside "bmod-mod", so the row is named by its finding's own prefix.
    _assert_names(tree, "[ref] mod:", "[ref] alpha:", "[ref] bmod-mod:", "main")


@pytest.mark.parametrize(
    "harnesses",
    [
        SEVEN[:-1],
        (*SEVEN, "windsurf"),
        ("claude-code",),
        (*SEVEN[:-1], "antigravity-cli"),
        (*SEVEN[:-1], "claude-code"),
        # The seven ids and one of them again: the same set, so only the list's length tells it apart.
        (*SEVEN, "claude-code"),
        (),
    ],
)
def test_a_module_set_whose_harness_list_is_not_the_seven_ids_is_named(
    tree: Path, harnesses: tuple[str, ...]
) -> None:
    _write(tree, m.MODULE_SET, _module_set(harnesses=harnesses))
    _assert_names(tree, "harness")


@pytest.mark.parametrize(
    "install_ids",
    [
        None,  # the key is absent
        (),
        THREE[:-1],
        (*THREE, "cursor"),
        ("claude-code", "devin", "cursor"),  # a served harness's name where the id of its folder belongs
        SEVEN,
        # The three ids and one of them again: the same set, so only the list's length tells it apart.
        (*THREE, "universal"),
    ],
)
def test_a_module_set_whose_install_ids_are_not_the_three_ids_is_named(
    tree: Path, install_ids: tuple[str, ...] | None
) -> None:
    _write(tree, m.MODULE_SET, _module_set(install_ids=install_ids))
    _assert_only_rule(tree, "install", m.MODULE_SET)


def test_a_lock_entry_whose_source_differs_from_its_row_is_named(tree: Path) -> None:
    lock = json.loads((tree / "skills-lock.json").read_text(encoding="utf-8"))
    lock["skills"]["beta"]["source"] = "acme/fork"
    _write_lock(tree, lock)
    _assert_names(tree, "beta", "source")


def test_a_lock_entry_whose_ref_differs_from_its_row_is_named(tree: Path) -> None:
    lock = json.loads((tree / "skills-lock.json").read_text(encoding="utf-8"))
    lock["skills"]["alpha"]["ref"] = "v1.2.4"
    _write_lock(tree, lock)
    _assert_names(tree, "alpha", "ref")


def test_a_lock_entry_whose_commit_differs_from_its_row_is_named(tree: Path) -> None:
    lock = json.loads((tree / "skills-lock.json").read_text(encoding="utf-8"))
    lock["skills"]["alpha"]["commit"] = "3" * 40
    _write_lock(tree, lock)
    _assert_names(tree, "alpha", "commit")


def test_a_row_whose_source_differs_from_the_lock_is_named(tree: Path) -> None:
    _write(tree, m.MODULE_SET, _module_set(plain_repo="acme/elsewhere"))
    _assert_names(tree, "beta", "source")


def test_a_lock_entry_outside_its_rows_path_is_named(tree: Path) -> None:
    lock = json.loads((tree / "skills-lock.json").read_text(encoding="utf-8"))
    lock["skills"]["alpha"]["skillPath"] = "elsewhere/alpha/SKILL.md"
    _write_lock(tree, lock)
    _assert_names(tree, "alpha", "skillPath")


def test_a_locked_skill_no_row_names_is_named(tree: Path) -> None:
    # A real, tracked, linked folder whose hash the lock holds: only the row rule can name it.
    _write(
        tree,
        ".agents/skills/extra/SKILL.md",
        "---\nname: extra\ndescription: extra\n---\n",
    )
    _link(tree, ".claude/skills/extra", "../../.agents/skills/extra")
    _link(tree, ".devin/skills/extra", "../../.agents/skills/extra")
    lock = json.loads((tree / "skills-lock.json").read_text(encoding="utf-8"))
    lock["skills"]["extra"] = dict(
        lock["skills"]["beta"],
        skillPath="skills/extra/SKILL.md",
        computedHash=m.skill_folder_hash(tree / ".agents/skills/extra"),
    )
    _write_lock(tree, lock)
    _git(tree, "add", "-A")
    _git(tree, "commit", "-q", "-m", "an unrowed skill")
    _assert_names(tree, "extra", "row")


def test_a_skill_a_row_names_that_the_lock_does_not_hold_is_named(tree: Path) -> None:
    # The skill is gone from the lock and from the folders: only the module set still names it.
    lock = json.loads((tree / "skills-lock.json").read_text(encoding="utf-8"))
    del lock["skills"]["beta"]
    _write_lock(tree, lock)
    _git(
        tree,
        "rm",
        "-q",
        "-r",
        ".agents/skills/beta",
        ".claude/skills/beta",
        ".devin/skills/beta",
    )
    _assert_names(tree, "beta", "row")


def test_an_estate_entry_named_as_a_locked_module_names_a_skill_is_named(
    tree: Path,
) -> None:
    _write(
        tree, m.ESTATE_LIST, ESTATE.replace('["estate-one"]', '["estate-one", "alpha"]')
    )
    _assert_names(tree, "alpha", "estate")


# --- the rules no case held when they were loosened (DW-steward-164-1-5) ---------------------------------------------


def test_a_short_commit_as_a_rows_ref_and_commit_is_named(tree: Path) -> None:
    # The row and the lock agree on a seven-digit sha, so only the shape of a full commit names it.
    short = "1234567"
    _write(tree, m.MODULE_SET, _module_set(plain_ref=short, plain_commit=short))
    lock = json.loads((tree / "skills-lock.json").read_text(encoding="utf-8"))
    lock["skills"]["beta"].update(ref=short, commit=short)
    _write_lock(tree, lock)
    _assert_line(tree, "[ref] plain:", short)
    _assert_line(tree, "[ref] beta:", short)


@pytest.mark.parametrize("ref", ["v7.3.0\n", f"{'a' * 40}\n"])
def test_a_ref_that_ends_in_a_newline_is_not_pinned(ref: str) -> None:
    """DW-steward-165-1-6: `$` matches before a final newline, so `v7.3.0` and a newline passed the pin rule."""
    assert m._is_pinned(ref.rstrip("\n"))
    assert not m._is_pinned(ref)


@pytest.mark.parametrize("tag", ["v1.2", "v1", "1.2.3x", "v1.2.3-"])
def test_a_ref_that_is_not_a_full_release_tag_is_named(tree: Path, tag: str) -> None:
    # The row and the lock agree on the ref, so only the tag's shape names it.
    _write(tree, m.MODULE_SET, _module_set(mod_ref=tag))
    lock = json.loads((tree / "skills-lock.json").read_text(encoding="utf-8"))
    for name in ("alpha", "bmod-mod"):
        lock["skills"][name]["ref"] = tag
    _write_lock(tree, lock)
    _assert_line(tree, "[ref] mod:", tag)


def test_a_rows_commit_that_is_not_a_full_commit_is_named(tree: Path) -> None:
    # A release tag as the ref, and a short sha as the commit the row and the lock both record.
    short = "1234567"
    _write(tree, m.MODULE_SET, _module_set(mod_commit=short))
    lock = json.loads((tree / "skills-lock.json").read_text(encoding="utf-8"))
    for name in ("alpha", "bmod-mod"):
        lock["skills"][name]["commit"] = short
    _write_lock(tree, lock)
    _assert_line(tree, "[row] mod:", "commit", short)


def test_a_skill_named_by_two_rows_is_named(tree: Path) -> None:
    _write(tree, m.MODULE_SET, _module_set(mod_skills=("alpha", "bmod-mod", "beta")))
    _assert_line(tree, "[row] beta:", "two rows")


@pytest.mark.parametrize("key", ["repo", "path", "ref", "commit"])
def test_a_row_with_a_missing_key_is_named(tree: Path, key: str) -> None:
    _write(tree, m.MODULE_SET, _module_set(plain_drop=key))
    _assert_line(tree, "[row] plain:", f"has no {key}")


def test_a_row_that_names_no_skill_is_named(tree: Path) -> None:
    _write(tree, m.MODULE_SET, _module_set(plain_skills=()))
    _assert_line(tree, "[row] plain:", "names no skills")


def test_a_locked_folder_with_no_skill_md_is_named(tree: Path) -> None:
    # The lock is rehashed without the file, so only the folder rule's SKILL.md check names it.
    _git(tree, "rm", "-q", ".agents/skills/beta/SKILL.md")
    _write(tree, ".agents/skills/beta/README.md", "beta\n")
    lock = json.loads((tree / "skills-lock.json").read_text(encoding="utf-8"))
    lock["skills"]["beta"]["computedHash"] = m.skill_folder_hash(
        tree / ".agents/skills/beta"
    )
    _write_lock(tree, lock)
    _commit(tree, "a locked folder with no SKILL.md")
    _assert_line(tree, "[folder] beta:", "SKILL.md")


# --- the one real tree (steward Story 164.9) -------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("harness_dir", "name"),
    [
        (".claude/skills", "estate-one"),
        (".devin/skills", "estate-one"),
        (".claude/skills", "pystation"),
        (".claude/skills", "shared"),
        (".claude/skills", ".export-manifest.json"),
    ],
)
def test_a_real_entry_in_a_harness_folder_is_named(
    tree: Path, harness_dir: str, name: str
) -> None:
    # The link is replaced by a real copy of what it pointed at, committed.
    target = tree / ".agents/skills" / name
    path = _replace(tree, f"{harness_dir}/{name}")
    if target.is_dir():
        shutil.copytree(target, path, symlinks=True)
    else:
        shutil.copyfile(target, path)
    _commit(tree, "a real entry where the link belongs")
    _assert_line(tree, f"[layout] {name}:", f"{harness_dir}/{name}")


@pytest.mark.parametrize("harness_dir", [".claude/skills", ".devin/skills"])
def test_a_planted_real_folder_in_a_harness_folder_is_named(
    tree: Path, harness_dir: str
) -> None:
    # A new estate skill written into a harness folder instead of the real tree, as a writer that predates the move
    # would write it.
    _write(
        tree,
        m.ESTATE_LIST,
        ESTATE.replace('["estate-one"]', '["estate-one", "estate-two"]'),
    )
    _write(
        tree,
        f"{harness_dir}/estate-two/SKILL.md",
        "---\nname: estate-two\ndescription: x\n---\n",
    )
    _assert_line(tree, "[layout] estate-two:", f"{harness_dir}/estate-two")


@pytest.mark.parametrize("harness_dir", [".claude/skills", ".devin/skills"])
@pytest.mark.parametrize(
    "target",
    ["../../.agents/skills/no-such-skill", "../../.agents/skills/estate-one/missing"],
)
def test_an_estate_link_that_does_not_resolve_is_named(
    tree: Path, harness_dir: str, target: str
) -> None:
    _replace(tree, f"{harness_dir}/estate-one")
    _link(tree, f"{harness_dir}/estate-one", target)
    _commit(tree, "a link that does not resolve")
    _assert_line(tree, "[link] estate-one:", f"{harness_dir}/estate-one")


@pytest.mark.parametrize("harness_dir", [".claude/skills", ".devin/skills"])
def test_a_link_in_the_canonical_form_to_an_absent_entry_is_named(
    tree: Path, harness_dir: str
) -> None:
    # The link's text is the canonical ``../../.agents/skills/<name>``; the entry it names does not exist.
    _write(
        tree,
        m.ESTATE_LIST,
        ESTATE.replace('["estate-one"]', '["estate-one", "estate-ghost"]'),
    )
    _link(tree, f"{harness_dir}/estate-ghost", "../../.agents/skills/estate-ghost")
    _commit(tree, "a link to an entry that is not there")
    _assert_line(tree, "[link] estate-ghost:", f"{harness_dir}/estate-ghost")


@pytest.mark.parametrize("harness_dir", [".claude/skills", ".devin/skills"])
def test_an_estate_link_to_another_entry_is_named(tree: Path, harness_dir: str) -> None:
    _replace(tree, f"{harness_dir}/estate-one")
    _link(tree, f"{harness_dir}/estate-one", "../../.agents/skills/pystation")
    _commit(tree, "a link to another entry")
    _assert_line(tree, "[link] estate-one:", f"{harness_dir}/estate-one")


@pytest.mark.parametrize("harness_dir", [".claude/skills", ".devin/skills"])
def test_an_absolute_estate_link_is_named(tree: Path, harness_dir: str) -> None:
    _replace(tree, f"{harness_dir}/estate-one")
    _link(tree, f"{harness_dir}/estate-one", str(tree / ".agents/skills/estate-one"))
    _commit(tree, "an absolute link")
    _assert_line(tree, "[link] estate-one:", f"{harness_dir}/estate-one", "absolute")


@pytest.mark.parametrize(
    ("harness_dir", "name"),
    [
        (".claude/skills", "estate-one"),
        (".devin/skills", "estate-one"),
        (".devin/skills", "pystation"),
        (".claude/skills", "shared"),
        (".claude/skills", ".export-manifest.json"),
    ],
)
def test_an_entry_of_the_real_tree_with_no_link_is_named(
    tree: Path, harness_dir: str, name: str
) -> None:
    _git(tree, "rm", "-q", f"{harness_dir}/{name}")
    _commit(tree, "no link")
    _assert_line(tree, f"[link] {name}:", f"{harness_dir}/{name}")


@pytest.mark.parametrize("harness_dir", [".claude/skills", ".devin/skills"])
def test_an_untracked_estate_link_is_named(tree: Path, harness_dir: str) -> None:
    _git(tree, "rm", "-q", "--cached", f"{harness_dir}/estate-one")
    _assert_line(tree, "[link] estate-one:", f"{harness_dir}/estate-one", "untracked")


@pytest.mark.parametrize(
    "name", ["estate-one", "pystation", "shared", ".export-manifest.json"]
)
def test_an_untracked_entry_of_the_real_tree_is_named(tree: Path, name: str) -> None:
    _git(tree, "rm", "-q", "-r", "--cached", f".agents/skills/{name}")
    _assert_line(tree, f"[untracked] {name}:", f".agents/skills/{name}")


def test_a_planted_untracked_entry_of_the_real_tree_is_named(tree: Path) -> None:
    # On the estate's list and linked from both harness folders, tracked links and all; only its own folder is
    # untracked.
    _write(
        tree,
        m.ESTATE_LIST,
        ESTATE.replace('["estate-one"]', '["estate-one", "estate-two"]'),
    )
    for harness_dir in (".claude/skills", ".devin/skills"):
        _link(tree, f"{harness_dir}/estate-two", "../../.agents/skills/estate-two")
    _commit(tree, "two links and the list")
    _write(
        tree,
        ".agents/skills/estate-two/SKILL.md",
        "---\nname: estate-two\ndescription: x\n---\n",
    )
    _assert_line(tree, "[untracked] estate-two:", ".agents/skills/estate-two")


@pytest.mark.parametrize("resolves", [False, True])
def test_a_link_at_the_top_of_the_real_tree_is_named(
    tree: Path, resolves: bool
) -> None:
    # DW-steward-164-1-4: an estate entry of ``.agents/skills/`` that is a link, whose target is missing or present.
    content = tree / "elsewhere/estate-one"
    if resolves:
        shutil.copytree(tree / ".agents/skills/estate-one", content)
    _replace(tree, ".agents/skills/estate-one")
    _link(tree, ".agents/skills/estate-one", "../../elsewhere/estate-one")
    _commit(tree, "a link where the real folder belongs")
    _assert_line(tree, "[layout] estate-one:", ".agents/skills/estate-one")


def test_an_estate_entry_named_as_a_skill_a_locked_module_ships_is_named(
    tree: Path,
) -> None:
    # The module set's row names a skill the lock does not hold yet, and the estate keeps a real, tracked, linked
    # entry of that name under the real tree: a run of that module's install would replace it by its name.
    _write(tree, m.MODULE_SET, _module_set(plain_skills=("beta", "gamma")))
    _write(
        tree, m.ESTATE_LIST, ESTATE.replace('["estate-one"]', '["estate-one", "gamma"]')
    )
    _write(
        tree,
        ".agents/skills/gamma/SKILL.md",
        "---\nname: gamma\ndescription: estate\n---\n",
    )
    for harness_dir in (".claude/skills", ".devin/skills"):
        _link(tree, f"{harness_dir}/gamma", "../../.agents/skills/gamma")
    _commit(tree, "an estate entry under a module's skill name")
    _assert_line(tree, "[estate] gamma:")


# --- the unknown rule and the ignore clauses (steward Story 164.9, review round 3) ----------------------------------------


@pytest.mark.parametrize("shape", ["skill", "non-skill file"])
def test_an_entry_in_neither_the_lock_nor_the_estate_list_is_named_by_the_unknown_rule(
    tree: Path, shape: str
) -> None:
    # Tracked, a real folder or file, linked as the layout rules want: no other rule has anything to say, so only the
    # unknown rule can name it. A skill is linked in both harness folders, a file in the first only.
    if shape == "skill":
        name = "stranger"
        _write(
            tree,
            f".agents/skills/{name}/SKILL.md",
            "---\nname: stranger\ndescription: who\n---\n",
        )
        harness_dirs = (".claude/skills", ".devin/skills")
    else:
        name = "stray.txt"
        _write(tree, f".agents/skills/{name}", "x\n")
        harness_dirs = (".claude/skills",)
    for harness_dir in harness_dirs:
        _link(tree, f"{harness_dir}/{name}", f"../../.agents/skills/{name}")
    _commit(tree, "an entry nothing lists")
    _assert_only_rule(
        tree,
        "unknown",
        *(f"{folder}/{name}" for folder in (".agents/skills", *harness_dirs)),
    )


@pytest.mark.parametrize(
    ("name", "is_dir"), [("caveman", True), ("export-skill-result-1.json", False)]
)
def test_an_ignored_entry_of_the_real_tree_is_not_judged(
    tree: Path, name: str, is_dir: bool
) -> None:
    # What a tool writes on the machine (the tree's own ``.agents/skills/caveman/`` and the Skill Forge result file):
    # git ignores it, nothing lists it and nothing links it, and the check leaves it alone.
    _write(
        tree,
        ".gitignore",
        ".agents/skills/caveman/\n.agents/skills/export-skill-result-*.json\n",
    )
    _commit(tree, "the ignore list")
    if is_dir:
        _write(tree, f".agents/skills/{name}/SKILL.md", "---\nname: caveman\n---\n")
    else:
        _write(tree, f".agents/skills/{name}", "{}\n")
    _git(tree, "check-ignore", "-q", f".agents/skills/{name}")
    code, out = _run(tree)
    assert code == 0, out


def test_an_ignored_link_to_an_ignored_entry_is_not_judged(tree: Path) -> None:
    # The tree's own shape for a tool's output: the real folder and the harness link to it are both git-ignored (here
    # as two ignore lines; the link is a link, so its line names no folder).
    _write(tree, ".gitignore", ".agents/skills/caveman/\n.claude/skills/caveman\n")
    _commit(tree, "the ignore list")
    _write(tree, ".agents/skills/caveman/SKILL.md", "---\nname: caveman\n---\n")
    _link(tree, ".claude/skills/caveman", "../../.agents/skills/caveman")
    for rel in (".agents/skills/caveman", ".claude/skills/caveman"):
        _git(tree, "check-ignore", "-q", rel)
    code, out = _run(tree)
    assert code == 0, out


@pytest.mark.parametrize("harness_dir", [".claude/skills", ".devin/skills"])
def test_a_link_git_ignores_need_not_be_tracked(tree: Path, harness_dir: str) -> None:
    # A locked skill's own link, ignored and out of the index: the clause "a link git ignores need not be tracked"
    # is the only thing between this tree and an untracked-link finding.
    _write(tree, ".gitignore", f"{harness_dir}/alpha\n")
    _git(tree, "rm", "-q", "--cached", f"{harness_dir}/alpha")
    _commit(tree, "an ignored link")
    assert f"{harness_dir}/alpha" not in _git(tree, "ls-files", harness_dir)
    code, out = _run(tree)
    assert code == 0, out


# --- a link below an entry of the real tree must resolve (steward Story 164.9, review round 3) ---------------------------


@pytest.mark.parametrize(
    "rel",
    [
        "alpha/dangling-nested",
        "alpha/scripts/deep/dangling-nested",
        "estate-one/dangling-nested",
        "shared/scripts/dangling-nested",
        "pystation/1.0.0/pystation/dangling-nested",
    ],
)
def test_a_dangling_link_inside_an_entry_of_the_real_tree_is_named(
    tree: Path, rel: str
) -> None:
    # A tracked link that does not resolve, inside a locked skill (the hash skips it), an estate skill and a folder that
    # is not a skill.
    _link(tree, f".agents/skills/{rel}", "no-such-target")
    _commit(tree, "a link that does not resolve")
    _assert_line(tree, "[link]", f".agents/skills/{rel}", "no-such-target")


def test_every_dangling_link_inside_one_entry_is_named(tree: Path) -> None:
    """DW-steward-164-9-5: two links below one entry that do not resolve are two findings, not the first alone."""
    _link(tree, ".agents/skills/alpha/one-dangling", "no-such-target")
    _link(tree, ".agents/skills/alpha/scripts/two-dangling", "no-such-target")
    _commit(tree, "two links that do not resolve")
    _assert_line(tree, "[link]", ".agents/skills/alpha/one-dangling")
    _assert_line(tree, "[link]", ".agents/skills/alpha/scripts/two-dangling")


def test_an_entry_of_the_real_tree_that_is_a_dangling_link_says_it_does_not_resolve(tree: Path) -> None:
    """DW-steward-164-9-5: the `layout` finding of an entry that is a link names a link that resolves nowhere."""
    _link(tree, ".agents/skills/stray-dangling", "no-such-target")
    _commit(tree, "an entry that is a link that does not resolve")
    _assert_line(tree, "[layout]", "stray-dangling", ", which does not resolve")


def test_a_dangling_link_git_ignores_below_an_entry_is_not_judged(tree: Path) -> None:
    """DW-steward-164-9-6: a link a nested `.gitignore` ignores below a tracked skill folder (a `.venv` there) is not
    the tree's, so it is not judged; a dangling link beside it that git does not ignore still is."""
    _write(tree, ".agents/skills/estate-one/.gitignore", ".venv/\n")
    _commit(tree, "a nested ignore list")
    _link(tree, ".agents/skills/estate-one/.venv/bin/python", "no-such-interpreter")
    code, out = _run(tree)
    assert code == 0, out
    _link(tree, ".agents/skills/estate-one/kept-dangling", "no-such-target")
    _commit(tree, "a link that does not resolve")
    _assert_line(tree, "[link]", ".agents/skills/estate-one/kept-dangling")
    assert ".venv/bin/python" not in _run(tree)[1]


def test_a_dangling_link_inside_an_ignored_entry_is_not_judged(tree: Path) -> None:
    _write(tree, ".gitignore", ".agents/skills/caveman/\n")
    _commit(tree, "the ignore list")
    _write(tree, ".agents/skills/caveman/SKILL.md", "---\nname: caveman\n---\n")
    _link(tree, ".agents/skills/caveman/dangling-nested", "no-such-target")
    _git(tree, "check-ignore", "-q", ".agents/skills/caveman")
    code, out = _run(tree)
    assert code == 0, out


def test_a_link_inside_an_entry_that_resolves_is_not_named(tree: Path) -> None:
    # Out of its own folder, to a file of another skill: it resolves, so the check has nothing to say.
    _link(tree, ".agents/skills/alpha/other", "../beta/SKILL.md")
    _commit(tree, "a link that resolves")
    code, out = _run(tree)
    assert code == 0, out


def test_a_link_at_the_top_of_the_real_tree_is_not_walked(tree: Path) -> None:
    # The link is the layout rule's; what it leads to is outside the real tree and is not this rule's to walk.
    content = tree / "elsewhere/estate-one"
    shutil.copytree(tree / ".agents/skills/estate-one", content)
    _link(tree, "elsewhere/estate-one/dangling-nested", "no-such-target")
    _replace(tree, ".agents/skills/estate-one")
    _link(tree, ".agents/skills/estate-one", "../../elsewhere/estate-one")
    _commit(tree, "a link where the real folder belongs")
    _assert_only_rule(tree, "layout", ".agents/skills/estate-one")


def test_a_dangling_link_inside_a_real_folder_of_a_harness_folder_is_not_walked(
    tree: Path,
) -> None:
    # The folder is the layout rule's; a harness folder holds links, and what is inside a folder planted there is not
    # a link below an entry of the real tree.
    _write(
        tree,
        m.ESTATE_LIST,
        ESTATE.replace('["estate-one"]', '["estate-one", "estate-two"]'),
    )
    _write(
        tree,
        ".claude/skills/estate-two/SKILL.md",
        "---\nname: estate-two\ndescription: x\n---\n",
    )
    _link(tree, ".claude/skills/estate-two/dangling-nested", "no-such-target")
    _commit(tree, "a real folder where a link belongs")
    _assert_only_rule(tree, "layout", ".claude/skills/estate-two")


def test_an_unreadable_folder_inside_an_entry_cannot_be_judged(
    tree: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # In process, so that it holds as root too: the walk meets a folder it cannot list and may not skip it, since a
    # link inside it could be the one that does not resolve.
    real = os.scandir

    def scandir(path: object = "."):
        if str(path).endswith("/.agents/skills/estate-one"):
            raise PermissionError(13, "Permission denied", str(path))
        return real(path)

    monkeypatch.setattr(os, "scandir", scandir)
    with pytest.raises(m.CannotJudge, match="estate-one"):
        m.check(tree)


def test_an_estate_skill_whose_skill_md_is_a_dangling_link_is_named(tree: Path) -> None:
    _replace(tree, ".agents/skills/estate-one/SKILL.md")
    _link(tree, ".agents/skills/estate-one/SKILL.md", "elsewhere/SKILL.md")
    _commit(tree, "a SKILL.md link that does not resolve")
    _assert_line(tree, "[link]", ".agents/skills/estate-one/SKILL.md", "elsewhere")


@pytest.mark.parametrize("name", ["estate-one", "pystation"])
def test_an_estate_skill_with_a_dangling_skill_md_is_still_a_skill(
    tree: Path, name: str
) -> None:
    # Its ``.devin/skills`` link is gone as well: a skill needs one there, and a SKILL.md that does not resolve is a
    # finding, not a reason to take the entry for a folder that is not a skill.
    if name == "estate-one":
        _replace(tree, ".agents/skills/estate-one/SKILL.md")
        _link(tree, ".agents/skills/estate-one/SKILL.md", "elsewhere/SKILL.md")
    else:
        _replace(tree, ".agents/skills/pystation/active")
        _link(tree, ".agents/skills/pystation/active", "9.9.9")
    _git(tree, "rm", "-q", f".devin/skills/{name}")
    _commit(tree, "a dangling SKILL.md and no link in .devin")
    assert not (tree / f".agents/skills/{name}/SKILL.md").exists()
    _assert_line(tree, f"[link] {name}:", f".devin/skills/{name}", "absent")


# --- a harness link's text is the one form (steward Story 164.9, review round 3) -------------------------------------


@pytest.mark.parametrize(
    "extra",
    [
        "../../.agents/../.agents/skills/{name}",
        "../../.agents/skills/./{name}",
        "../../.agents/skills/../skills/{name}",
        "../../.agents/skills/{name}/",
        "../../.agents/skills//{name}",
    ],
    ids=[
        "hop-through-agents",
        "dot",
        "dotdot-in-skills",
        "trailing-slash",
        "double-slash",
    ],
)
@pytest.mark.parametrize(
    ("harness_dir", "name"),
    [
        (".claude/skills", "alpha"),
        (".devin/skills", "alpha"),
        (".claude/skills", "estate-one"),
        (".devin/skills", "pystation"),
        (".claude/skills", "shared"),
    ],
)
def test_a_harness_link_that_resolves_through_an_extra_hop_is_named(
    tree: Path, harness_dir: str, name: str, extra: str
) -> None:
    target = extra.format(name=name)
    _replace(tree, f"{harness_dir}/{name}")
    _link(tree, f"{harness_dir}/{name}", target)
    _commit(tree, "a link with an extra hop")
    # The premise: the link reaches the right folder, so only its text is wrong.
    assert (tree / harness_dir / name).resolve() == (
        tree / ".agents/skills" / name
    ).resolve()
    _assert_line(tree, f"[link] {name}:", f"{harness_dir}/{name}", target)


# --- the scripts setup lays for a module (Story 173.1) ---------------------------------------------------------------

LAID = "_bmad/mod/scripts"


def _with_digest(digest: str | None) -> str:
    """The fixture's module set with ``scripts_digest`` on the row ``mod`` (``None``: no such line)."""
    if digest is None:
        return _module_set()
    return _module_set().replace(
        f'commit = "{SHA_A}"\n', f'commit = "{SHA_A}"\nscripts_digest = "{digest}"\n', 1
    )


@pytest.fixture
def laid(tree: Path) -> Path:
    """The fixture after a setup that laid three files for the module ``mod``, and the digest the duty recorded."""
    _write(tree, f"{LAID}/run.py", "print('mod')\n")
    _write(tree, f"{LAID}/data/metadata.json", "{}\n")
    _write(tree, f"{LAID}/data/notes.md", "notes\n")
    _write(tree, m.MODULE_SET, _with_digest(m.scripts_digest(tree / LAID)))
    _commit(tree, "setup laid the module's scripts")
    code, out = _run(tree)
    assert code == 0, out
    return tree


@pytest.mark.parametrize(
    ("rel", "body"),
    [
        ("run.py", b"print('mod');\n"),
        ("run.py", b"print('mod')\r\n"),
        ("data/metadata.json", b"[]\n"),
    ],
    ids=["a-byte-more", "another-line-ending", "a-file-the-skill-hash-leaves-out"],
)
def test_a_changed_byte_in_a_laid_script_is_named(laid: Path, rel: str, body: bytes) -> None:
    (laid / LAID / rel).write_bytes(body)
    _commit(laid, "an edit outside the duty")
    _assert_only_rule(laid, "scripts", LAID)


@pytest.mark.parametrize("rel", ["extra.py", "data/extra.json", "metadata.json", ".git-ignored"])
def test_a_file_added_beside_the_laid_scripts_is_named(laid: Path, rel: str) -> None:
    _write(laid, ".gitignore", ".git-ignored\n")
    _write(laid, f"{LAID}/{rel}", "planted\n")
    _commit(laid, "a file outside the duty")
    _assert_only_rule(laid, "scripts", LAID)


@pytest.mark.parametrize("target", ["run.py", "../../../elsewhere", "data"])
def test_a_link_added_beside_the_laid_scripts_is_named(laid: Path, target: str) -> None:
    _link(laid, f"{LAID}/extra", target)
    _commit(laid, "a link outside the duty")
    _assert_only_rule(laid, "scripts", LAID)


@pytest.mark.parametrize("rel", ["run.py", "data"])
def test_a_file_removed_from_the_laid_scripts_is_named(laid: Path, rel: str) -> None:
    _replace(laid, f"{LAID}/{rel}")
    _commit(laid, "a removal outside the duty")
    _assert_only_rule(laid, "scripts", LAID)


def test_a_file_moved_among_the_laid_scripts_is_named(laid: Path) -> None:
    (laid / LAID / "run.py").rename(laid / LAID / "other.py")
    _commit(laid, "a rename outside the duty")
    _assert_only_rule(laid, "scripts", LAID)


def test_a_laid_folder_that_is_gone_is_named(laid: Path) -> None:
    shutil.rmtree(laid / LAID)
    _commit(laid, "the folder removed")
    _assert_only_rule(laid, "scripts", LAID, "is absent")


def test_a_laid_folder_that_is_a_link_is_named(laid: Path) -> None:
    (laid / LAID).rename(laid / "elsewhere")
    _link(laid, LAID, "../../elsewhere")
    _commit(laid, "the folder behind a link")
    _assert_only_rule(laid, "scripts", LAID, "a link")


def test_laid_scripts_whose_row_records_no_digest_are_named(laid: Path) -> None:
    # Taking the line out is not a way past the check.
    _write(laid, m.MODULE_SET, _with_digest(None))
    _commit(laid, "the digest line removed")
    _assert_only_rule(laid, "scripts", LAID, "scripts_digest")


def test_what_python_caches_beside_the_laid_scripts_is_not_judged(laid: Path) -> None:
    _write(laid, f"{LAID}/__pycache__/run.cpython-314.pyc", "cache")
    _write(laid, f"{LAID}/data/__pycache__/x.pyc", "cache")
    code, out = _run(laid)
    assert code == 0, out


@pytest.mark.parametrize(
    "rel",
    ["__pycache__/run.cpython-314.pyc", "data/__pycache__/x.pyc", "__pycache__/planted.py"],
)
def test_a_tracked_file_under_pycache_of_the_laid_scripts_is_named(laid: Path, rel: str) -> None:
    # The digest does not read ``__pycache__``, so a file the index holds there would reach a checkout unjudged.
    _write(laid, f"{LAID}/{rel}", "planted\n")
    _git(laid, "add", "-f", f"{LAID}/{rel}")
    _assert_only_rule(laid, "scripts", f"{LAID}/{rel}")


def test_an_entry_that_is_no_file_among_the_laid_scripts_cannot_be_judged(laid: Path) -> None:
    os.mkfifo(laid / LAID / "pipe")
    code, out = _run(laid)
    assert code == 2, out
    assert f"{LAID}/pipe" in out, out


# --- could not judge: exit 2 -----------------------------------------------------------------------------------------


@pytest.mark.parametrize("rel", ["skills-lock.json", m.MODULE_SET, m.ESTATE_LIST])
def test_a_missing_input_cannot_be_judged(tree: Path, rel: str) -> None:
    (tree / rel).unlink()
    code, out = _run(tree)
    assert code == 2, out
    assert rel in out, out


@pytest.mark.parametrize(
    ("rel", "text"),
    [
        ("skills-lock.json", "{not json"),
        ("skills-lock.json", '{"version": 2}'),
        ("skills-lock.json", '{"version": 9, "skills": {}}'),
        (m.MODULE_SET, "harnesses = ["),
        (m.ESTATE_LIST, "[groups\n"),
    ],
)
def test_an_unreadable_input_cannot_be_judged(tree: Path, rel: str, text: str) -> None:
    _write(tree, rel, text)
    code, out = _run(tree)
    assert code == 2, out


def test_a_tree_that_is_not_a_git_checkout_cannot_be_judged(tree: Path) -> None:
    shutil.rmtree(tree / ".git")
    code, out = _run(tree)
    assert code == 2, out


# --- the hash is the Skills CLI's ------------------------------------------------------------------------------------


def _expected(files: dict[str, bytes]) -> str:
    digest = hashlib.sha256()
    for path in sorted(files, key=lambda p: p.encode("utf-8")):
        content = files[path]
        digest.update(
            path.encode("utf-8") + b"\0" + str(len(content)).encode() + b"\0" + content
        )
    return digest.hexdigest()


def test_the_hash_follows_the_cli_algorithm(tmp_path: Path) -> None:
    folder = tmp_path / "skill"
    _write(folder, "SKILL.md", "a\r\nb\n")
    _write(folder, "x/y.txt", "z")
    _write(folder, "B.md", "upper")
    (folder / "bin.dat").write_bytes(b"\0\r\n")
    expected = _expected(
        {"SKILL.md": b"a\nb\n", "x/y.txt": b"z", "B.md": b"upper", "bin.dat": b"\0\r\n"}
    )
    assert m.skill_folder_hash(folder) == expected


def test_the_hash_skips_what_the_cli_skips(tmp_path: Path) -> None:
    folder = tmp_path / "skill"
    _write(folder, "SKILL.md", "body\n")
    before = m.skill_folder_hash(folder)
    _write(folder, "metadata.json", "{}")
    _write(folder, "__pycache__/x.pyc", "cache")
    _write(folder, "deep/__pypackages__/y", "pkg")
    _write(folder, ".git/HEAD", "ref")
    # A link out of the folder, to a folder that holds a file: following it would hash ``outside/x.txt``.
    _write(tmp_path, "sibling/x.txt", "outside")
    (folder / "outside").symlink_to(tmp_path / "sibling")
    (folder / "outside-file").symlink_to(tmp_path / "sibling" / "x.txt")
    assert m.skill_folder_hash(folder) == before


def test_the_hash_follows_a_link_inside_the_folder(tmp_path: Path) -> None:
    folder = tmp_path / "skill"
    _write(folder, "SKILL.md", "body\n")
    _write(folder, "real/a.txt", "a")
    (folder / "alias").symlink_to("real")
    assert m.skill_folder_hash(folder) == _expected(
        {"SKILL.md": b"body\n", "real/a.txt": b"a", "alias/a.txt": b"a"}
    )


# --- this repository's own tree --------------------------------------------------------------------------------------


def test_this_repository_passes() -> None:
    """The lock here was written by the real Skills CLI, so a pass also holds this check's hash to the CLI's."""
    code, out = _run(REPO_ROOT)
    assert code == 0, out


def test_this_repositorys_install_ids_lay_the_three_skill_folders_by_the_installers_own_table() -> None:
    """Story 172.2 (STEWRD-CAP-213): the three ids the Skills CLI is given lay the three skill folders, one each, and
    every harness the module set serves reads one of them. The folder of an id is read from ``agents.json`` of the
    ``bmad-method`` package this environment holds, the installer's own table, so an id whose folder a later installer
    moves fails here. The Skills CLI keeps a table of its own inside its bundled code, which this test does not
    read: the two agree for these ids at 7.3.0, and a CLI that moved one alone would pass here."""
    table = Path(sys.prefix) / "lib/node_modules/bmad-method/agents.json"
    assert table.is_file(), f"{table} is missing: this module runs in an environment that carries bmad-method"
    data = json.loads(table.read_text(encoding="utf-8"))
    agents = data["agents"] if isinstance(data, dict) else data
    folder_of = {agent["id"]: agent["skillsDir"] for agent in agents}
    module_set = tomllib.loads((REPO_ROOT / m.MODULE_SET).read_text(encoding="utf-8"))

    laid = [folder_of.get(agent) for agent in module_set["install_ids"]]
    assert sorted(str(folder) for folder in laid) == sorted(m.FOLDERS), dict(zip(module_set["install_ids"], laid))
    served = {name: folder_of.get(name) for name in module_set["harnesses"]}
    outside = {name: folder for name, folder in served.items() if folder not in m.FOLDERS}
    assert not outside, f"a served harness reads a folder no install id lays: {outside}"


def test_this_repositorys_skills_cli_table_names_the_cli_the_installed_package_carries() -> None:
    """Story 172.1's review: the ``[skills_cli]`` table says which Skills CLI installs the set and which package
    carries it. Its package name and version are read here from the copy inside the ``bmad-method`` package this
    environment holds, and ``carried_by`` from that package's own version."""
    package = Path(sys.prefix) / "lib/node_modules/bmad-method"
    assert package.is_dir(), f"{package} is missing: this module runs in an environment that carries bmad-method"
    carrier = json.loads((package / "package.json").read_text(encoding="utf-8"))
    cli = json.loads((package / "node_modules/skills/package.json").read_text(encoding="utf-8"))
    table = tomllib.loads((REPO_ROOT / m.MODULE_SET).read_text(encoding="utf-8"))["skills_cli"]

    assert (table["package"], table["version"]) == (cli["name"], cli["version"])
    assert table["carried_by"] == f"{carrier['name']} {carrier['version']}"
