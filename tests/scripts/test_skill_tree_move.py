"""steward Story 164.9 (STEWRD-CAP-191): ``scripts/skill_tree_move.py`` makes ``.agents/skills/`` the one
real skill tree.

Each test builds a fixture repository laid as Story 164.1 left this one: a locked skill real under ``.agents/skills/``
with a relative link to it in ``.claude/skills/`` and ``.devin/skills/``; the estate's own entries real under
``.claude/skills/`` (a skill with a CRLF file, a skill versioned the way a station skill is, a folder that is not a skill,
and a file); and older links under ``.agents/skills/`` that point back into ``.claude/skills/``. The script moves every
real entry of ``.claude/skills/`` by ``git mv``, removes the old links it replaces, and leaves a relative link for each
entry in ``.claude/skills/`` and for each skill in ``.devin/skills/``. The tests hold every moved file to the digest it
had, a second run to no change, a clash or an untracked entry to a refusal that moves nothing, and the layout check of
``scripts/skill_lock_check.py`` to exit 1 before the move and 0 after it.

Stdlib only, so it runs in ``pyforge-ci`` with the rest of ``tests/scripts``.
"""

from __future__ import annotations

import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
_SCRIPTS_DIR = REPO_ROOT / "scripts"
if str(_SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS_DIR))

import skill_lock_check as lock_check

MOVE = _SCRIPTS_DIR / "skill_tree_move.py"
SEVEN = (
    "claude-code",
    "cursor",
    "antigravity",
    "codex",
    "github-copilot",
    "devin",
    "gemini-cli",
)
SHA = "1" * 40

# The estate's entries of the fixture, all real under ``.claude/skills/`` before the move.
ESTATE_SKILLS = ("estate-one", "pystation")
ESTATE_NON_SKILLS = ("shared", ".export-manifest.json")
MOVED = ESTATE_SKILLS + ESTATE_NON_SKILLS
# The older links under ``.agents/skills/`` that point back into ``.claude/skills/``.
OLD_LINKS = {
    "estate-one": "../../.claude/skills/estate-one",
    "pystation": "../../.claude/skills/pystation/active/pystation",
}


@pytest.fixture(autouse=True)
def _isolated_git(monkeypatch: pytest.MonkeyPatch) -> None:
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
    return done.stdout


def _write(root: Path, rel: str, data: str | bytes) -> None:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    if isinstance(data, bytes):
        path.write_bytes(data)
    else:
        path.write_text(data, encoding="utf-8")


def _link(root: Path, rel: str, target: str) -> None:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.symlink_to(target)


def _commit(root: Path, message: str) -> None:
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", message)


def _module_set() -> str:
    return "\n".join(
        [
            "schema = 1",
            "harnesses = [" + ", ".join(f'"{h}"' for h in SEVEN) + "]",
            # The ids the Skills CLI is given (steward Story 172.2); the layout check holds them as it holds the seven.
            'install_ids = ["claude-code", "devin", "universal"]',
            "",
            "[[source]]",
            'name = "mod"',
            'repo = "acme/upstream"',
            'path = "skills"',
            'ref = "v1.0.0"',
            f'commit = "{SHA}"',
            'skills = ["locked-a"]',
            "",
        ]
    )


ESTATE = (
    "schema = 1\n\n[groups]\n"
    'skills = ["estate-one", "pystation"]\n'
    'non_skills = ["shared"]\n'
    'files = [".export-manifest.json"]\n'
)


@pytest.fixture
def tree(tmp_path: Path) -> Path:
    root = tmp_path / "repo"
    root.mkdir()
    _git(root, "init", "-q", "-b", "main")
    _write(root, ".gitattributes", "* text=auto\n")
    # The locked skill, as the Skills CLI lays it.
    _write(
        root,
        ".agents/skills/locked-a/SKILL.md",
        "---\nname: locked-a\ndescription: a\n---\n",
    )
    _link(root, ".claude/skills/locked-a", "../../.agents/skills/locked-a")
    _link(root, ".devin/skills/locked-a", "../../.agents/skills/locked-a")
    # The estate's own entries, real under .claude/skills/.
    _write(
        root,
        ".claude/skills/estate-one/SKILL.md",
        "---\nname: estate-one\ndescription: e\n---\n",
    )
    _write(root, ".claude/skills/estate-one/scripts/run.py", "print('estate-one')\n")
    _write(root, ".claude/skills/estate-one/assets/table.csv", b"a,b\r\n1,2\r\n")
    _write(
        root,
        ".claude/skills/pystation/1.0.0/pystation/SKILL.md",
        "---\nname: pystation\ndescription: s\n---\n",
    )
    _write(root, ".claude/skills/pystation/skill-brief.yaml", "name: pystation\n")
    _link(root, ".claude/skills/pystation/active", "1.0.0")
    _link(root, ".claude/skills/pystation/SKILL.md", "active/pystation/SKILL.md")
    _write(root, ".claude/skills/shared/scripts/tool.py", "print('shared')\n")
    _write(root, ".claude/skills/.export-manifest.json", "{}\n")
    for name, target in OLD_LINKS.items():
        _link(root, f".agents/skills/{name}", target)
    # The lock check's inputs, so the layout check can judge the fixture.
    _write(root, lock_check.MODULE_SET, _module_set())
    _write(root, lock_check.ESTATE_LIST, ESTATE)
    lock = {
        "version": 2,
        "skills": {
            "locked-a": {
                "source": "acme/upstream",
                "ref": "v1.0.0",
                "commit": SHA,
                "sourceType": "github",
                "skillPath": "skills/locked-a/SKILL.md",
                "computedHash": lock_check.skill_folder_hash(
                    root / ".agents/skills/locked-a"
                ),
            }
        },
    }
    _write(root, lock_check.LOCK, json.dumps(lock, indent=2) + "\n")
    _commit(root, "fixture")
    return root


def _run(root: Path, *extra: str) -> tuple[int, str]:
    done = subprocess.run(
        [sys.executable, str(MOVE), "--root", str(root), *extra],
        capture_output=True,
        text=True,
        check=False,
    )
    return done.returncode, done.stdout + done.stderr


def _check(root: Path) -> tuple[int, str]:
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


def _digests(path: Path) -> dict[str, str]:
    """Every file and link of an entry, without following a link: a file by the sha256 of its bytes, a link by its
    target's text."""
    if path.is_file() and not path.is_symlink():
        return {".": hashlib.sha256(path.read_bytes()).hexdigest()}
    out: dict[str, str] = {}
    for top, dirs, files in os.walk(path, followlinks=False):
        here = Path(top)
        for name in files + [d for d in dirs if (here / d).is_symlink()]:
            full = here / name
            rel = full.relative_to(path).as_posix()
            if full.is_symlink():
                out[rel] = "link:" + os.readlink(full)
            else:
                out[rel] = hashlib.sha256(full.read_bytes()).hexdigest()
    return out


def _snapshot(root: Path) -> dict[str, dict[str, str]]:
    """The three folders, each entry by kind and content."""
    snap: dict[str, dict[str, str]] = {}
    for folder in (".agents/skills", ".claude/skills", ".devin/skills"):
        base = root / folder
        for entry in sorted(os.listdir(base)):
            full = base / entry
            if full.is_symlink():
                snap[f"{folder}/{entry}"] = {"link": os.readlink(full)}
            else:
                snap[f"{folder}/{entry}"] = _digests(full)
    return snap


def _status(root: Path) -> str:
    return _git(root, "status", "--porcelain")


# --- the move --------------------------------------------------------------------------------------------------------


def test_every_moved_file_keeps_its_digest(tree: Path) -> None:
    before = {name: _digests(tree / ".claude/skills" / name) for name in MOVED}
    code, out = _run(tree)
    assert code == 0, out
    for name in MOVED:
        real = tree / ".agents/skills" / name
        assert not real.is_symlink(), out
        assert real.exists(), out
        assert _digests(real) == before[name], name
        # Through the link the harness reads, the same content.
        assert _digests((tree / ".claude/skills" / name).resolve()) == before[name], (
            name
        )


def _index(root: Path, *args: str) -> dict[str, tuple[str, str]]:
    """Path to (mode, blob) from ``git ls-files -s`` or ``git ls-tree -r``."""
    out: dict[str, tuple[str, str]] = {}
    for line in _git(root, *args).splitlines():
        meta, path = line.split("\t", 1)
        fields = meta.split()
        out[path] = (fields[0], fields[2] if args[0] == "ls-tree" else fields[1])
    return out


def test_the_move_is_a_rename_to_git(tree: Path) -> None:
    head = _index(tree, "ls-tree", "-r", "HEAD", "--", ".claude/skills")
    code, out = _run(tree)
    assert code == 0, out
    staged = _index(tree, "ls-files", "-s", "--", ".agents/skills")
    moved = {
        path: entry for path, entry in head.items() if path.split("/", 3)[2] in MOVED
    }
    assert len(moved) == sum(
        len(_digests(tree / ".agents/skills" / name)) for name in MOVED
    )
    # Every moved path is staged at its new place with the mode and the blob it had.
    for path, entry in moved.items():
        assert staged[".agents/skills/" + path.split("/", 2)[2]] == entry, path
    # Git reads each file of a moved folder as an exact rename; a moved file entry leaves a link at its old path, so
    # git reads that one as a type change there and a new file here.
    status = _git(
        tree,
        "diff",
        "--cached",
        "-M",
        "--name-status",
        "--",
        ".claude/skills",
        ".agents/skills",
    )
    renames = [line for line in status.splitlines() if line.startswith("R")]
    in_folders = [path for path in moved if path.count("/") > 2]
    assert len(renames) == len(in_folders), status
    assert all(line.startswith("R100\t") for line in renames), status
    # Everything the move did is staged: nothing unstaged, nothing untracked.
    assert _git(tree, "diff", "--name-only") == "", _status(tree)
    assert _git(tree, "ls-files", "--others", "--exclude-standard") == "", _status(tree)


def test_each_entry_gets_a_relative_link_and_each_skill_a_devin_link(
    tree: Path,
) -> None:
    code, out = _run(tree)
    assert code == 0, out
    for name in (*MOVED, "locked-a"):
        link = tree / ".claude/skills" / name
        assert link.is_symlink(), name
        assert os.readlink(link) == f"../../.agents/skills/{name}", name
    for name in (*ESTATE_SKILLS, "locked-a"):
        link = tree / ".devin/skills" / name
        assert link.is_symlink(), name
        assert os.readlink(link) == f"../../.agents/skills/{name}", name
    for name in ESTATE_NON_SKILLS:
        assert not os.path.lexists(tree / ".devin/skills" / name), name
    tracked = _git(
        tree, "ls-files", "-s", "--", ".claude/skills", ".devin/skills"
    ).splitlines()
    assert len(tracked) == len(MOVED) + 1 + len(ESTATE_SKILLS) + 1, tracked
    assert all(line.startswith("120000 ") for line in tracked), tracked


def test_the_old_links_go_and_nested_links_travel_untouched(tree: Path) -> None:
    code, out = _run(tree)
    assert code == 0, out
    for name in OLD_LINKS:
        assert not (tree / ".agents/skills" / name).is_symlink(), name
    station = tree / ".agents/skills/pystation"
    assert os.readlink(station / "active") == "1.0.0"
    assert os.readlink(station / "SKILL.md") == "active/pystation/SKILL.md"
    assert (
        (tree / ".claude/skills/pystation/SKILL.md")
        .read_text(encoding="utf-8")
        .startswith("---\nname: pystation")
    )


def test_a_second_run_changes_nothing(tree: Path) -> None:
    code, out = _run(tree)
    assert code == 0, out
    _commit(tree, "the move")
    head = _git(tree, "rev-parse", "HEAD").strip()
    snap = _snapshot(tree)
    code, out = _run(tree)
    assert code == 0, out
    assert _status(tree) == ""
    assert _git(tree, "rev-parse", "HEAD").strip() == head
    assert _snapshot(tree) == snap


def test_the_layout_check_fails_before_the_move_and_passes_after_it(tree: Path) -> None:
    code, out = _check(tree)
    assert code == 1, out
    assert "[layout] estate-one: .claude/skills/estate-one" in out, out
    code, out = _run(tree)
    assert code == 0, out
    _commit(tree, "the move")
    code, out = _check(tree)
    assert code == 0, out


def test_a_dry_run_changes_nothing(tree: Path) -> None:
    snap = _snapshot(tree)
    code, out = _run(tree, "--dry-run")
    assert code == 0, out
    assert "estate-one" in out, out
    assert _status(tree) == ""
    assert _snapshot(tree) == snap


# --- refusals: exit 2, nothing moved ---------------------------------------------------------------------------------


def _assert_refused(tree: Path, *subjects: str) -> None:
    snap = _snapshot(tree)
    status = _status(tree)
    code, out = _run(tree)
    assert code == 2, out
    assert "Traceback" not in out, out
    for subject in subjects:
        assert subject in out, out
    assert _snapshot(tree) == snap
    assert _status(tree) == status


def test_a_real_entry_of_the_same_name_in_the_real_tree_refuses(tree: Path) -> None:
    _write(tree, ".agents/skills/shared/other.txt", "already here\n")
    _commit(tree, "a clash")
    _assert_refused(tree, ".agents/skills/shared")


def test_a_devin_entry_that_is_not_the_link_refuses(tree: Path) -> None:
    _link(tree, ".devin/skills/estate-one", "../../elsewhere/estate-one")
    _commit(tree, "a devin entry in the way")
    _assert_refused(tree, ".devin/skills/estate-one")


def test_an_untracked_entry_refuses(tree: Path) -> None:
    _write(
        tree, ".claude/skills/stray/SKILL.md", "---\nname: stray\ndescription: x\n---\n"
    )
    _assert_refused(tree, ".claude/skills/stray")


def test_uncommitted_changes_in_the_skill_folders_refuse(tree: Path) -> None:
    with (tree / ".claude/skills/estate-one/scripts/run.py").open(
        "a", encoding="utf-8"
    ) as handle:
        handle.write("# edited\n")
    _assert_refused(tree, "commit")


def test_a_tree_that_is_not_a_git_checkout_cannot_be_moved(tmp_path: Path) -> None:
    (tmp_path / ".claude/skills/x").mkdir(parents=True)
    code, out = _run(tmp_path)
    assert code == 2, out
    assert "Traceback" not in out, out
