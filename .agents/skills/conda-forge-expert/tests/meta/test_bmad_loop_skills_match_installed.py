"""Meta: the repo's bmad-loop-* skill dirs never silently drift from the
installed `bmad_loop` package's own canon.

`bmad-loop-setup` vendors three skill dirs into this repo
(`.agents/skills/bmad-loop-setup`, `-sweep`, `-resolve`) as hand-copies of the
installed `bmad_loop` conda package's `bmad_loop/data/skills/<name>/` — the
same files the package's own installer would otherwise refresh on demand.
Nothing caught these copies drifting apart from the package when it upgrades:
`module.yaml`'s `module_version` field once lagged the installed package by
one release (0.11.0 vendored vs 0.11.1 installed) and no test noticed. As of
this story's landing, `test_repo_bmad_loop_skills_match_installed_package`
below passes unskipped against the live tree, which is the checkable proof
that `module_version` and the three skill-dir contents already matched the
installed package at that point in time — the gap this test closes is that
no such check existed before, so a future package bump could silently drift
the repo copies again without any signal.

This test closes that gap: it locates the installed `bmad_loop` package via
`importlib.util.find_spec` (deliberately never
`importlib.metadata.distribution(...).locate_file`, which does not reliably
locate a conda-installed package's data files the same way) and recursively
diffs each of the three repo skill dirs against the package's own
`data/skills/<name>/` canon — file sets and byte content both. If `bmad_loop`
is not importable in the environment running this suite (e.g. a pixi env that
doesn't include it), the real-tree assertion skips rather than false-failing:
this is a repo-hygiene guard, not a hard dependency requirement.

The diff logic itself is proven correct independent of whatever happens to be
installed, via a `tmp_path`-based fixture: two small synthetic directory
trees, never the real skill dirs, with a planted one-line divergence that the
guard must report.

BMAD v7 move (steward Story 164.1, DW-steward-164-1-6): the three skill dirs
are no longer hand-copied from the installed package. The Skills CLI lays them
from the release the estate locks, bmad-loop v0.13.2 (operator ruling
2026-12-07 (z), 'Lock at released tag'), and the estate records that release
in `docs/governance/bmad-module-set.toml` and each skill's `computedHash` in
`skills-lock.json`. The environments still install bmad-loop 0.12.0 (the floor
at `pixi.toml:759` stays until the suite's next upload), so a byte compare with
the installed package can hold only where the two are one release. The tests
therefore read the estate's record: the repo dirs equal the lock's hash
(`test_repo_bmad_loop_skills_match_the_lock`), and equal the installed canon
byte for byte when the installed release is the locked one, are held to its
file set when the package is older, and are red when the package is newer than
the lock (`test_repo_bmad_loop_skills_match_installed_package`).
"""
from __future__ import annotations

import importlib.metadata
import importlib.util
import json
import re
import sys
import tomllib
from pathlib import Path

import pytest

# .agents/skills/<skill>/tests/meta/<file> -> repo root.
SKILL_DIR = Path(__file__).resolve().parent.parent.parent
REPO_ROOT = SKILL_DIR.parents[2]

# The three repo skill dirs hand-vendored from the installed bmad_loop
# package's own data/skills/ canon.
BMAD_LOOP_SKILL_NAMES = ("bmad-loop-setup", "bmad-loop-sweep", "bmad-loop-resolve")

PACKAGE_NAME = "bmad_loop"

# The estate's record of the release the three skills are locked at.
MODULE_SET = REPO_ROOT / "docs" / "governance" / "bmad-module-set.toml"
SKILLS_LOCK = REPO_ROOT / "skills-lock.json"
SKILL_LOCK_CHECK = REPO_ROOT / "scripts" / "skill_lock_check.py"


def find_installed_package_dir() -> Path | None:
    """Locate the installed `bmad_loop` package's directory, or None.

    Deliberately `importlib.util.find_spec`, never `importlib.metadata` --
    see the module docstring. Prefers `submodule_search_locations` (the
    package's own directory); falls back to the parent of `spec.origin` for
    the unlikely case a spec has no search locations but does have an
    origin.
    """
    spec = importlib.util.find_spec(PACKAGE_NAME)
    if spec is None:
        return None
    if spec.submodule_search_locations:
        return Path(next(iter(spec.submodule_search_locations)))
    if spec.origin:
        return Path(spec.origin).parent
    return None


def locked_release(module_set: Path = MODULE_SET) -> str | None:
    """The release the module set locks bmad-loop's skills at (`v0.13.2` -> `0.13.2`), or None."""
    try:
        data = tomllib.loads(module_set.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, tomllib.TOMLDecodeError):
        return None
    for row in data.get("source", []):
        if isinstance(row, dict) and row.get("name") == "bmad-loop" and row.get("ref"):
            return str(row["ref"]).removeprefix("v")
    return None


def installed_release() -> str | None:
    """The installed bmad-loop's release, or None. Reads the version only: where the package's
    data files are is `find_installed_package_dir`'s question (see the module docstring)."""
    try:
        return importlib.metadata.version("bmad-loop")
    except importlib.metadata.PackageNotFoundError:
        return None


def _release(text: str) -> tuple[int, ...]:
    return tuple(int(part) for part in re.findall(r"\d+", text))


def installed_vs_lock(installed: str, locked: str) -> str:
    """`same`, `older` or `newer`: the installed release against the locked one."""
    a, b = _release(installed), _release(locked)
    return "same" if a == b else "older" if a < b else "newer"


def skill_diffs(installed_dir: Path, repo_dir: Path, relation: str) -> list[str]:
    """What one repo skill dir owes the installed package's copy of it, given `installed_vs_lock`.

    The same release owes every byte. An older package owes the file set only: the lock holds the
    skill at a later release, so its content differs by design (DW-steward-164-1-6). A newer
    package is judged by the caller, which names the lock as behind.
    """
    diffs = diff_dirs(installed_dir, repo_dir)
    if relation == "older":
        return [d for d in diffs if d.startswith("only in ")]
    return diffs


def _relative_files(root: Path) -> set[Path]:
    return {p.relative_to(root) for p in root.rglob("*") if p.is_file()}


def diff_dirs(dir_a: Path, dir_b: Path) -> list[str]:
    """Recursively diff two directory trees: file sets, then byte content.

    Returns human-readable divergence descriptions, sorted; an empty list
    means the trees are identical.
    """
    files_a = _relative_files(dir_a)
    files_b = _relative_files(dir_b)

    diffs: list[str] = []
    diffs += [f"only in {dir_a}: {rel}" for rel in sorted(files_a - files_b)]
    diffs += [f"only in {dir_b}: {rel}" for rel in sorted(files_b - files_a)]

    for rel in sorted(files_a & files_b):
        if (dir_a / rel).read_bytes() != (dir_b / rel).read_bytes():
            diffs.append(f"content differs: {rel}")

    return diffs


@pytest.mark.meta
def test_repo_bmad_loop_skills_match_installed_package():
    """Each repo bmad-loop-* skill dir matches the installed canon at the locked release.

    Restated for the BMAD v7 move: the dirs are the lock's release, not a copy of whatever is
    installed, so the comparison follows `installed_vs_lock` (see the module docstring)."""
    pkg_dir = find_installed_package_dir()
    if pkg_dir is None:
        pytest.skip(f"{PACKAGE_NAME!r} is not importable in this environment")
    installed = installed_release()
    if installed is None:
        pytest.skip(f"the installed {PACKAGE_NAME!r} package records no version")
    locked = locked_release()
    assert locked is not None, (
        f"{MODULE_SET} names no bmad-loop release: the estate's record of the three skills is gone"
    )
    relation = installed_vs_lock(installed, locked)

    all_diffs: list[str] = []
    if relation == "newer":
        all_diffs.append(
            f"the installed {PACKAGE_NAME} package is {installed}, newer than the {locked} the lock holds "
            f"the three skills at: re-lock them at v{installed} (bmad-module-set.toml, skills-lock.json)"
        )
    for name in BMAD_LOOP_SKILL_NAMES:
        canon = pkg_dir / "data" / "skills" / name
        repo = REPO_ROOT / ".agents" / "skills" / name
        # Collect missing-dir cases as diffs rather than asserting inline, so
        # one skill's missing dir never hides an already-collected divergence
        # for another, and every one of the three is always checked.
        if not canon.is_dir():
            all_diffs.append(
                f"{name}: installed {PACKAGE_NAME} package has no "
                f"data/skills/{name}/ -- the package's layout changed; "
                "update this test's scope"
            )
            continue
        if not repo.is_dir():
            all_diffs.append(f"{name}: repo skill dir missing: {repo}")
            continue
        all_diffs += [f"{name}: {d}" for d in skill_diffs(canon, repo, relation)]

    assert not all_diffs, (
        "repo bmad-loop-* skill dirs have drifted from the installed "
        f"{PACKAGE_NAME} {installed} package's own data/skills/ canon "
        f"(the lock holds them at {locked}):\n  "
        + "\n  ".join(all_diffs)
        + "\n\nRe-lay the skills from the lock with the Skills CLI run the way "
        "`docs/governance/bmad-module-set.toml` and the BMAD v7 how-to say, "
        "or move the lock to the installed release, so the repo copies match again."
    )


def lock_diffs(root: Path, skill_folder_hash) -> list[str]:
    """Each of the three skill dirs under `root` against `skills-lock.json`'s record of it."""
    lock = json.loads((root / "skills-lock.json").read_text(encoding="utf-8")).get("skills", {})
    diffs: list[str] = []
    for name in BMAD_LOOP_SKILL_NAMES:
        entry = lock.get(name)
        folder = root / ".agents" / "skills" / name
        if not isinstance(entry, dict):
            diffs.append(f"{name}: no entry in skills-lock.json")
        elif not folder.is_dir():
            diffs.append(f"{name}: repo skill dir missing: {folder}")
        elif (actual := skill_folder_hash(folder)) != entry.get("computedHash"):
            diffs.append(f"{name}: hashes to {actual}, the lock says {entry.get('computedHash')!r}")
    return diffs


def _load_skill_folder_hash():
    spec = importlib.util.spec_from_file_location("_skill_lock_check_under_test", SKILL_LOCK_CHECK)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module  # its dataclasses look their own module up while it executes
    try:
        spec.loader.exec_module(module)
    finally:
        sys.modules.pop(spec.name, None)
    return module.skill_folder_hash


@pytest.mark.meta
def test_repo_bmad_loop_skills_match_the_lock():
    """Each repo bmad-loop-* skill dir hashes to what `skills-lock.json` records, and the lock and
    the module set agree on the release: the estate's own record of the installed skills."""
    if not SKILL_LOCK_CHECK.is_file():
        pytest.skip("scripts/skill_lock_check.py not present in this checkout")
    locked = locked_release()
    assert locked is not None, f"{MODULE_SET} names no bmad-loop release"
    lock = json.loads(SKILLS_LOCK.read_text(encoding="utf-8"))["skills"]
    refs = {name: lock.get(name, {}).get("ref") for name in BMAD_LOOP_SKILL_NAMES}
    assert set(refs.values()) == {f"v{locked}"}, (
        f"skills-lock.json holds the three skills at {refs}, the module set at v{locked}"
    )
    diffs = lock_diffs(REPO_ROOT, _load_skill_folder_hash())
    assert not diffs, "repo bmad-loop-* skill dirs differ from skills-lock.json:\n  " + "\n  ".join(diffs)


@pytest.mark.meta
def test_diff_dirs_detects_a_planted_one_line_divergence(tmp_path):
    """Red-on-plant proof: the diff logic itself catches a one-line change.

    Uses two small synthetic trees -- never the real skill dirs -- so the
    guard's own correctness is proven independent of what happens to be
    installed in the environment running this suite.
    """
    dir_a = tmp_path / "a"
    dir_b = tmp_path / "b"
    for d in (dir_a, dir_b):
        (d / "sub").mkdir(parents=True)
        (d / "SKILL.md").write_text("# A skill\n\nUnchanged line.\n", encoding="utf-8")
        (d / "sub" / "helper.py").write_text("value = 1\n", encoding="utf-8")

    assert diff_dirs(dir_a, dir_b) == []

    # Plant a one-line divergence in a nested file.
    (dir_b / "sub" / "helper.py").write_text("value = 2\n", encoding="utf-8")

    diffs = diff_dirs(dir_a, dir_b)
    expected_rel = Path("sub") / "helper.py"
    assert diffs == [f"content differs: {expected_rel}"], (
        f"diff_dirs failed to report the planted divergence; got {diffs!r}"
    )


@pytest.mark.meta
def test_diff_dirs_detects_file_set_mismatch(tmp_path):
    """The diff also catches a file added to, or missing from, one side."""
    dir_a = tmp_path / "a"
    dir_b = tmp_path / "b"
    dir_a.mkdir()
    dir_b.mkdir()
    (dir_a / "only_a.md").write_text("only in a\n", encoding="utf-8")
    (dir_b / "only_b.md").write_text("only in b\n", encoding="utf-8")

    diffs = diff_dirs(dir_a, dir_b)
    assert f"only in {dir_a}: only_a.md" in diffs
    assert f"only in {dir_b}: only_b.md" in diffs


@pytest.mark.meta
def test_find_installed_package_dir_is_none_when_unresolvable(monkeypatch):
    """The skip path's precondition: an unresolvable spec yields None.

    Proves the real-tree test's `pytest.skip` branch is reachable, without
    requiring an environment that actually lacks `bmad_loop`.
    """
    monkeypatch.setattr(importlib.util, "find_spec", lambda *_a, **_kw: None)
    assert find_installed_package_dir() is None


@pytest.mark.meta
def test_find_installed_package_dir_uses_origin_fallback(monkeypatch, tmp_path):
    """The `spec.origin`-parent fallback branch, exercised directly.

    A spec with no `submodule_search_locations` but a real `origin` is an
    edge case `find_spec` can genuinely return (e.g. a single-file module);
    this proves that branch -- otherwise unreached by any other test in this
    file -- resolves to `origin`'s parent directory.
    """
    fake_origin = tmp_path / "somewhere" / "bmad_loop.py"
    fake_origin.parent.mkdir(parents=True)
    fake_origin.write_text("", encoding="utf-8")

    class _FakeSpec:
        submodule_search_locations = None
        origin = str(fake_origin)

    monkeypatch.setattr(importlib.util, "find_spec", lambda *_a, **_kw: _FakeSpec())
    assert find_installed_package_dir() == fake_origin.parent


@pytest.mark.meta
@pytest.mark.parametrize("installed, locked, expected", [
    ("0.13.2", "0.13.2", "same"),
    ("0.12.0", "0.13.2", "older"),
    ("0.13.10", "0.13.2", "newer"),
    ("0.14.0", "0.13.2", "newer"),
])
def test_installed_vs_lock_reads_releases_as_numbers(installed, locked, expected):
    """`0.13.10` is newer than `0.13.2`; a text compare would say older."""
    assert installed_vs_lock(installed, locked) == expected


def _skill_pair(tmp_path: Path) -> tuple[Path, Path]:
    installed, repo = tmp_path / "installed", tmp_path / "repo"
    for d in (installed, repo):
        d.mkdir()
        (d / "SKILL.md").write_text("# A skill\n\nUnchanged line.\n", encoding="utf-8")
    (repo / "SKILL.md").write_text("# A skill\n\nA later release's line.\n", encoding="utf-8")
    return installed, repo


@pytest.mark.meta
def test_skill_diffs_hold_the_same_release_to_every_byte(tmp_path):
    installed, repo = _skill_pair(tmp_path)
    assert skill_diffs(installed, repo, "same") == ["content differs: SKILL.md"]


@pytest.mark.meta
def test_skill_diffs_hold_an_older_package_to_the_file_set_only(tmp_path):
    installed, repo = _skill_pair(tmp_path)
    assert skill_diffs(installed, repo, "older") == []
    (repo / "extra.md").write_text("only in the repo\n", encoding="utf-8")
    assert skill_diffs(installed, repo, "older") == [f"only in {repo}: extra.md"]


@pytest.mark.meta
def test_lock_diffs_report_a_planted_edit_and_a_missing_dir(tmp_path):
    """Red-on-plant proof for the lock comparison: a one-line edit to a skill dir, and a dir that is gone.

    Uses a throwaway root, never the real skill dirs; the real hash function is the one the lock check runs."""
    if not SKILL_LOCK_CHECK.is_file():
        pytest.skip("scripts/skill_lock_check.py not present in this checkout")
    skill_folder_hash = _load_skill_folder_hash()
    skills = {}
    for name in BMAD_LOOP_SKILL_NAMES:
        folder = tmp_path / ".agents" / "skills" / name
        folder.mkdir(parents=True)
        (folder / "SKILL.md").write_text(f"# {name}\n\nUnchanged line.\n", encoding="utf-8")
        skills[name] = {"computedHash": skill_folder_hash(folder)}
    (tmp_path / "skills-lock.json").write_text(json.dumps({"skills": skills}), encoding="utf-8")
    assert lock_diffs(tmp_path, skill_folder_hash) == []

    planted = tmp_path / ".agents" / "skills" / "bmad-loop-sweep" / "SKILL.md"
    planted.write_text("# bmad-loop-sweep\n\nA changed line.\n", encoding="utf-8")
    (tmp_path / ".agents" / "skills" / "bmad-loop-resolve" / "SKILL.md").unlink()
    (tmp_path / ".agents" / "skills" / "bmad-loop-resolve").rmdir()
    diffs = lock_diffs(tmp_path, skill_folder_hash)
    assert len(diffs) == 2
    assert diffs[0].startswith("bmad-loop-sweep: hashes to ")
    assert diffs[1].startswith("bmad-loop-resolve: repo skill dir missing")
