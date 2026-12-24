"""The installed BMAD skills are what the committed lock says, and every skill is a real folder under
``.agents/skills/`` with only links in the harness folders (steward Stories 164.1 and 164.9, spec-pyforge-steward
CAP-191; operator rulings 2026-12-07 (x), (aa) and (bd): 'One real tree for everything').

Reads ``skills-lock.json`` (written by the Skills CLI), the module set (``docs/governance/bmad-module-set.toml``),
the estate's list (``docs/governance/estate-skills.toml``) and the three skill folders, ``.agents/skills/``,
``.claude/skills/`` and ``.devin/skills/``. It runs no installer and needs no network; git is read for what is
tracked and what is ignored.

Rules, each finding one line naming the skill or the path:

- ``harnesses``: the module set's harness list is exactly the seven ids of operator rulings 2026-12-07 (x),
  'Several harnesses', and (aa), 'All seven': the harnesses the estate serves. The lock records no harness, so the
  set holds the list.
- ``install``: the module set's ``install_ids`` are exactly the three ids the Skills CLI is given (operator ruling
  2026-12-23, 'Three to install, seven named'; steward Story 172.2, STEWRD-CAP-213): ``claude-code`` for
  ``.claude/skills/``, ``devin`` for ``.devin/skills/`` and ``universal``, the CLI's id for ``.agents/skills/``,
  which the other five harnesses read.
- ``ref``: every row's ref and every lock entry's ref is a release tag or a full 40-hex commit, never a branch
  name (CAP-191: "A ref is a release tag or a full commit, never a branch"). Offline, a branch is any ref of
  neither shape.
- ``row``: every lock entry has exactly one row whose skills name it; the entry's ``source``, ``ref`` and
  ``commit`` equal the row's ``repo``, ``ref`` and ``commit``, and its ``skillPath`` lies under the row's ``path``.
  Every skill a row names is in the lock.
- ``folder``: every locked skill is a real folder under ``.agents/skills/`` holding a ``SKILL.md``, every file in
  it is tracked, and its content hash, computed as the Skills CLI 1.9.1 computes ``computedHash``, equals the
  lock's.
- ``layout``: ``.agents/skills/`` is the one real tree. Every entry of ``.claude/skills/`` and ``.devin/skills/`` is
  a link, never a real folder or file, ignored or not; and every entry of ``.agents/skills/`` that is not a locked
  skill (the folder rule judges those) is a real folder or file, never a link.
- ``link``: every locked skill and every skill of ``.agents/skills/`` (an entry with a top-level ``SKILL.md``, real or
  a link) has, in ``.claude/skills/`` and in ``.devin/skills/``, a tracked relative link that resolves to
  ``.agents/skills/<its name>``; every other entry of ``.agents/skills/`` (a folder that is not a skill, a file) has
  one in ``.claude/skills/``. Every link in either harness folder is relative, resolves to the entry of its own
  name and reads ``../../.agents/skills/<its name>``, no other text, even when another text resolves to the same
  folder. Every link below an entry of ``.agents/skills/`` (a ``SKILL.md`` link, an ``active`` link, any other) resolves,
  and an entry whose ``SKILL.md`` is a link that does not resolve is still a skill. A link git ignores need not be
  tracked, and an entry git ignores is not walked.
- ``untracked``: every entry of ``.agents/skills/`` that is not locked and that git does not ignore has a tracked
  file (a locked skill's files are the folder rule's).
- ``retired``: no entry of the three folders carries a name that a locked skill's ``retired.toml`` lists (a
  ``renamed`` ``from`` name or a ``removed`` name), estate-listed or not.
- ``unknown``: every entry of the three folders is a locked skill or on the estate's list; an entry git ignores
  (a tool's machine-local output, such as ``.agents/skills/caveman/``) is not judged.
- ``estate``: no name on the estate's list is a skill the module set names, since the Skills CLI replaces a
  folder by its name alone.
- ``scripts``: a module's scripts, which v7 setup copies out of its installed skills to ``_bmad/<row name>/scripts/``
  and agent sessions run there, are what the upgrade duty saw laid: the row's ``scripts_digest``, which the apply
  writes after setup (steward Story 173.1), equals ``scripts_digest`` of the folder. A file changed, added or removed
  there is a finding; so is a folder whose row records no digest, a digest with no folder, and a folder that is a
  link. The digest covers paths and bytes, not modes, and leaves out ``__pycache__``; a file the index tracks
  under such a folder of the laid scripts is a finding of its own. An untracked file there is not judged.

Exit 0 when every rule holds, 1 on a finding, 2 when it cannot judge (an input missing or unreadable, or a root
that is not in a git checkout).

Not a detector (``scripts/detectors.py`` reads ``DETECTOR``): ``tests/scripts/test_skill_lock_check.py`` runs it on
the live tree on every pull request, and Story 165.2 runs it in the upgrade gate. ``scripts/skill_tree_move.py`` laid
the tree it holds.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import tomllib
from dataclasses import dataclass
from pathlib import Path

DETECTOR = None

EXIT_PASS, EXIT_FINDINGS, EXIT_COULD_NOT_RUN = 0, 1, 2

LOCK = "skills-lock.json"
MODULE_SET = "docs/governance/bmad-module-set.toml"
ESTATE_LIST = "docs/governance/estate-skills.toml"
CANONICAL = ".agents/skills"
LINKED = (".claude/skills", ".devin/skills")
FOLDERS = (CANONICAL, *LINKED)
HARNESSES = frozenset(
    {
        "claude-code",
        "cursor",
        "antigravity",
        "codex",
        "github-copilot",
        "devin",
        "gemini-cli",
    }
)
#: The ids the Skills CLI is given, one for each of ``FOLDERS`` (operator ruling 2026-12-23; Story 172.2).
INSTALL_IDS = ("claude-code", "devin", "universal")
LOCK_VERSION = 2

# DW-steward-165-1-6: `\Z`, not `$`, which also matches before a final newline.
_TAG = re.compile(r"^v?\d+\.\d+\.\d+(?:[-+.][0-9A-Za-z.-]+)?\Z")
_COMMIT = re.compile(r"^[0-9a-f]{40}\Z")

# The row key that holds the digest of what setup laid for the module (Story 173.1).
SCRIPTS_KEY = "scripts_digest"

# What the Skills CLI 1.9.1 leaves out of a skill's hash (``dist/_chunks/remove.mjs``, ``EXCLUDE_FILES`` and
# ``EXCLUDE_DIRS``).
_EXCLUDED_FILES = frozenset({"metadata.json"})
_EXCLUDED_DIRS = frozenset({".git", "__pycache__", "__pypackages__"})


class CannotJudge(Exception):
    """An input is missing or unreadable, so no verdict is given."""


@dataclass(frozen=True)
class Finding:
    rule: str
    subject: str
    message: str

    def line(self) -> str:
        return f"skill-lock-check: [{self.rule}] {self.subject}: {self.message}"


# --- the Skills CLI's content hash -----------------------------------------------------------------------------------


def _excluded(name: str, is_dir: bool) -> bool:
    return name in _EXCLUDED_FILES or (is_dir and name in _EXCLUDED_DIRS)


def _collect(
    directory: Path,
    prefix: str,
    root_real: str,
    ancestors: frozenset[str],
    out: list[tuple[str, Path]],
) -> None:
    real = os.path.realpath(directory)
    if real in ancestors:
        return
    branch = ancestors | {real}
    for entry in os.scandir(directory):
        is_dir = entry.is_dir(follow_symlinks=False)
        if _excluded(entry.name, is_dir):
            continue
        full = Path(entry.path)
        if entry.is_symlink():
            try:
                target = os.path.realpath(full, strict=True)
            except OSError:
                continue
            if target != root_real and not target.startswith(root_real + os.sep):
                continue
            is_dir = os.path.isdir(target)
            if is_dir and _excluded(entry.name, True):
                continue
        elif not is_dir and not entry.is_file(follow_symlinks=False):
            continue
        if is_dir:
            _collect(full, f"{prefix}{entry.name}/", root_real, branch, out)
        else:
            out.append((prefix + entry.name, full))


def skill_folder_hash(folder: Path) -> str:
    """``computeSkillFolderHash`` of the Skills CLI 1.9.1: sha256 over each file's path, NUL, its length, NUL and its
    content, in byte order of the paths, with CRLF read as LF in a file that holds no NUL byte, ``metadata.json`` and
    the ``.git``, ``__pycache__`` and ``__pypackages__`` folders left out, and a link followed only inside the folder."""
    files: list[tuple[str, Path]] = []
    _collect(folder, "", os.path.realpath(folder), frozenset(), files)
    digest = hashlib.sha256()
    for path, full in sorted(files, key=lambda item: item[0].encode("utf-8")):
        content = full.read_bytes()
        if b"\0" not in content and b"\r\n" in content:
            content = content.replace(b"\r\n", b"\n")
        digest.update(path.replace("\\", "/").encode("utf-8"))
        digest.update(b"\0")
        digest.update(str(len(content)).encode("ascii"))
        digest.update(b"\0")
        digest.update(content)
    return digest.hexdigest()


# --- the scripts setup lays for a module -------------------------------------------------------------------------------


def laid_scripts(name: str) -> str:
    """Where v7 setup copies the scripts of the module ``name``, the installer's code and its row's name."""
    return f"_bmad/{name}/scripts"


def scripts_digest(folder: Path) -> str:
    """sha256 over each file below the folder: its path, NUL, its length, NUL and its bytes, in byte order of the paths.

    The upgrade duty records it and the ``scripts`` rule compares it. It differs from ``skill_folder_hash``: no line
    ending is rewritten, a file of any name counts, and a link counts as a link with its text, never followed. What
    Python writes under ``__pycache__`` is left out. Raises ``CannotJudge`` on an entry that is no file, and on one
    that cannot be read."""
    entries: list[tuple[bytes, bytes, bytes]] = []

    def walk(directory: str, prefix: bytes) -> None:
        with os.scandir(directory) as scan:
            for entry in scan:
                path = prefix + os.fsencode(entry.name)
                if entry.is_symlink():
                    entries.append(
                        (path, b"link ", os.fsencode(os.readlink(entry.path)))
                    )
                elif entry.is_dir(follow_symlinks=False):
                    if entry.name != "__pycache__":
                        walk(entry.path, path + b"/")
                elif entry.is_file(follow_symlinks=False):
                    entries.append((path, b"", Path(entry.path).read_bytes()))
                else:
                    raise CannotJudge(
                        f"{entry.path} is neither a file, a folder nor a link"
                    )

    try:
        walk(str(folder), b"")
    except OSError as exc:
        raise CannotJudge(
            f"{exc.filename or folder} cannot be read: {exc.strerror}"
        ) from None
    digest = hashlib.sha256()
    for path, kind, content in sorted(entries):
        digest.update(
            path + b"\0" + kind + str(len(content)).encode("ascii") + b"\0" + content
        )
    return digest.hexdigest()


# --- inputs ----------------------------------------------------------------------------------------------------------


def _read_toml(root: Path, rel: str) -> dict:
    try:
        return tomllib.loads((root / rel).read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, tomllib.TOMLDecodeError) as exc:
        raise CannotJudge(f"{rel} cannot be read: {exc}") from None


def _read_lock(root: Path) -> dict[str, dict]:
    try:
        lock = json.loads((root / LOCK).read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, ValueError) as exc:
        raise CannotJudge(f"{LOCK} cannot be read: {exc}") from None
    if not isinstance(lock, dict) or not isinstance(lock.get("skills"), dict):
        raise CannotJudge(f'{LOCK} is not an object with a "skills" object')
    if lock.get("version") != LOCK_VERSION:
        raise CannotJudge(
            f"{LOCK} has version {lock.get('version')!r}; this check reads version {LOCK_VERSION}"
        )
    if not all(isinstance(entry, dict) for entry in lock["skills"].values()):
        raise CannotJudge(f"{LOCK} has a skill entry that is not an object")
    return lock["skills"]


def _git_lines(root: Path, *args: str) -> list[str]:
    try:
        done = subprocess.run(
            ["git", "-C", str(root), *args], capture_output=True, check=False
        )
    except OSError as exc:
        raise CannotJudge(f"git cannot run: {exc}") from None
    if done.returncode != 0:
        raise CannotJudge(
            f"git {' '.join(args[:2])} failed: {done.stderr.decode('utf-8', 'replace').strip()}"
        )
    return [
        item
        for item in done.stdout.decode("utf-8", "surrogateescape").split("\0")
        if item
    ]


def _ignored(root: Path, rels: list[str]) -> set[str]:
    if not rels:
        return set()
    try:
        done = subprocess.run(
            ["git", "-C", str(root), "check-ignore", "-z", "--stdin"],
            input="\0".join(rels).encode("utf-8", "surrogateescape") + b"\0",
            capture_output=True,
            check=False,
        )
    except OSError as exc:
        raise CannotJudge(f"git cannot run: {exc}") from None
    if done.returncode not in (0, 1):
        raise CannotJudge(
            f"git check-ignore failed: {done.stderr.decode('utf-8', 'replace').strip()}"
        )
    return {
        item
        for item in done.stdout.decode("utf-8", "surrogateescape").split("\0")
        if item
    }


def _names(value: object) -> list[str]:
    return (
        [item for item in value if isinstance(item, str)]
        if isinstance(value, list)
        else []
    )


# --- the rules -------------------------------------------------------------------------------------------------------


def _is_pinned(ref: object) -> bool:
    return isinstance(ref, str) and bool(_TAG.match(ref) or _COMMIT.match(ref))


def _check_harnesses(module_set: dict) -> list[Finding]:
    listed = module_set.get("harnesses")
    ids = _names(listed)
    if (
        isinstance(listed, list)
        and len(ids) == len(listed) == len(HARNESSES)
        and set(ids) == HARNESSES
    ):
        return []
    return [
        Finding(
            "harnesses",
            MODULE_SET,
            f"the harness list is {listed!r}, not the seven ids {sorted(HARNESSES)} (operator rulings (x) and (aa))",
        )
    ]


def _check_install_ids(module_set: dict) -> list[Finding]:
    listed = module_set.get("install_ids")
    ids = _names(listed)
    if (
        isinstance(listed, list)
        and len(ids) == len(listed) == len(INSTALL_IDS)
        and set(ids) == set(INSTALL_IDS)
    ):
        return []
    return [
        Finding(
            "install",
            MODULE_SET,
            f"`install_ids` is {listed!r}, not the three ids {sorted(INSTALL_IDS)} the Skills CLI is given "
            "(operator ruling 2026-12-23, STEWRD-CAP-213)",
        )
    ]


def _rows(module_set: dict) -> tuple[dict[str, dict], list[Finding]]:
    """Each skill the module set names, mapped to its row; and the rows' own findings."""
    findings: list[Finding] = []
    by_skill: dict[str, dict] = {}
    rows = module_set.get("source")
    if not isinstance(rows, list) or not rows:
        return {}, [Finding("row", MODULE_SET, "names no [[source]] row")]
    for index, row in enumerate(rows):
        name = row.get("name") if isinstance(row, dict) else None
        label = name if isinstance(name, str) and name else f"source #{index + 1}"
        if not isinstance(row, dict):
            findings.append(Finding("row", label, "is not a table"))
            continue
        missing = [
            key
            for key in ("repo", "path", "ref", "commit")
            if not isinstance(row.get(key), str) or not row[key]
        ]
        if missing:
            findings.append(Finding("row", label, f"has no {', '.join(missing)}"))
        if not _is_pinned(row.get("ref")):
            findings.append(
                Finding(
                    "ref",
                    label,
                    f"its ref {row.get('ref')!r} is a branch name, not a release tag or a full commit",
                )
            )
        if isinstance(row.get("commit"), str) and not _COMMIT.match(row["commit"]):
            findings.append(
                Finding(
                    "row",
                    label,
                    f"its commit {row['commit']!r} is not a full 40-hex commit",
                )
            )
        skills = _names(row.get("skills"))
        if not skills:
            findings.append(Finding("row", label, "names no skills"))
        for skill in skills:
            if skill in by_skill:
                findings.append(
                    Finding(
                        "row",
                        skill,
                        f"is named by two rows, {by_skill[skill].get('name')!r} and {label!r}",
                    )
                )
                continue
            by_skill[skill] = row
    return by_skill, findings


def _check_lock_rows(lock: dict[str, dict], by_skill: dict[str, dict]) -> list[Finding]:
    findings: list[Finding] = []
    for skill in sorted(lock):
        entry = lock[skill]
        if not _is_pinned(entry.get("ref")):
            findings.append(
                Finding(
                    "ref",
                    skill,
                    f"the lock's ref {entry.get('ref')!r} is a branch name, not a release tag or a full commit",
                )
            )
        row = by_skill.get(skill)
        if row is None:
            findings.append(
                Finding("row", skill, "is locked, and no module-set row names it")
            )
            continue
        if entry.get("source") != row.get("repo"):
            findings.append(
                Finding(
                    "row",
                    skill,
                    f"the lock's source {entry.get('source')!r} is not its row's {row.get('repo')!r}",
                )
            )
        if entry.get("ref") != row.get("ref"):
            findings.append(
                Finding(
                    "row",
                    skill,
                    f"the lock's ref {entry.get('ref')!r} is not its row's {row.get('ref')!r}",
                )
            )
        if entry.get("commit") != row.get("commit"):
            findings.append(
                Finding(
                    "row",
                    skill,
                    f"the lock's commit {entry.get('commit')!r} is not its row's {row.get('commit')!r}",
                )
            )
        prefix = f"{str(row.get('path', '')).strip('/')}/"
        skill_path = entry.get("skillPath")
        if not isinstance(skill_path, str) or not skill_path.startswith(prefix):
            findings.append(
                Finding(
                    "row",
                    skill,
                    f"the lock's skillPath {skill_path!r} is not under its row's path {prefix!r}",
                )
            )
    for skill in sorted(set(by_skill) - set(lock)):
        findings.append(
            Finding(
                "row",
                skill,
                f"its row {by_skill[skill].get('name')!r} names it, and the lock does not hold it",
            )
        )
    return findings


def _check_scripts(root: Path, module_set: dict) -> list[Finding]:
    """Each row's laid scripts are what the upgrade duty recorded, and the index tracks nothing under ``__pycache__``
    there, which the digest does not read."""
    findings: list[Finding] = []
    rows = module_set.get("source")
    for row in rows if isinstance(rows, list) else []:
        name = row.get("name") if isinstance(row, dict) else None
        if not isinstance(name, str) or not name:
            continue
        rel = laid_scripts(name)
        findings.extend(
            Finding("scripts", name, f"{path} is tracked under __pycache__, which {SCRIPTS_KEY} does not read")
            for path in _git_lines(root, "ls-files", "-z", "--", rel)
            if "__pycache__" in path.split("/")[:-1]
        )
        folder = root / rel
        recorded = row.get(SCRIPTS_KEY)
        if not os.path.lexists(folder):
            message = f"{rel} is absent, and its row records a {SCRIPTS_KEY}"
            if recorded is None:
                continue
        elif folder.is_symlink() or not folder.is_dir():
            message = f"{rel} is {'a link' if folder.is_symlink() else 'a file'}, not a real folder"
        elif recorded is None:
            message = f"{rel} is laid, and its row records no {SCRIPTS_KEY}"
        else:
            actual = scripts_digest(folder)
            if actual == recorded:
                continue
            message = (
                f"{rel} digests to {actual}, its row's {SCRIPTS_KEY} is {recorded!r}: a file there was changed, added "
                "or removed without the upgrade duty"
            )
        findings.append(Finding("scripts", name, message))
    return findings


def _paths(folder: Path, prefix: str = "") -> list[str]:
    """Every file and link under the folder, as paths relative to it, walked without following a link and without
    what the hash leaves out."""
    out: list[str] = []
    for entry in sorted(os.scandir(folder), key=lambda item: item.name):
        is_dir = entry.is_dir(follow_symlinks=False)
        if _excluded(entry.name, is_dir):
            continue
        if is_dir:
            out.extend(_paths(Path(entry.path), f"{prefix}{entry.name}/"))
        else:
            out.append(prefix + entry.name)
    return out


def _check_folders(
    root: Path, lock: dict[str, dict], tracked: set[str]
) -> list[Finding]:
    findings: list[Finding] = []
    for skill in sorted(lock):
        rel = f"{CANONICAL}/{skill}"
        folder = root / rel
        if folder.is_symlink() or not folder.is_dir():
            kind = "a link" if folder.is_symlink() else "absent"
            findings.append(
                Finding("folder", skill, f"{rel} is {kind}, not a real folder")
            )
            continue
        if not (folder / "SKILL.md").is_file():
            findings.append(Finding("folder", skill, f"{rel} holds no SKILL.md"))
        paths = _paths(folder)
        untracked = [path for path in paths if f"{rel}/{path}" not in tracked]
        if paths and len(untracked) == len(paths):
            findings.append(Finding("folder", skill, f"{rel} is untracked"))
        else:
            findings.extend(
                Finding("folder", skill, f"{rel}/{path} is untracked")
                for path in untracked
            )
        actual = skill_folder_hash(folder)
        if actual != lock[skill].get("computedHash"):
            findings.append(
                Finding(
                    "folder",
                    skill,
                    f"{rel} hashes to {actual}, the lock says {lock[skill].get('computedHash')!r}",
                )
            )
    return findings


def _check_tree(
    root: Path,
    entries: list[tuple[str, str]],
    lock: dict[str, dict],
    tracked: set[str],
    ignored: set[str],
) -> list[Finding]:
    """Every entry of ``.agents/skills/`` the lock does not hold is real and tracked."""
    findings: list[Finding] = []
    prefix = f"{CANONICAL}/"
    tracked_names = {
        path[len(prefix) :].split("/", 1)[0]
        for path in tracked
        if path.startswith(prefix)
    }
    for folder, name in entries:
        rel = f"{folder}/{name}"
        if folder != CANONICAL or name in lock or rel in ignored:
            continue
        path = root / rel
        if path.is_symlink():
            dangling = "" if path.exists() else ", which does not resolve"
            findings.append(
                Finding(
                    "layout",
                    name,
                    f"{rel} is a link (-> {os.readlink(path)}{dangling}); every entry of {CANONICAL}/ is a real "
                    "folder or file",
                )
            )
        elif name not in tracked_names:
            findings.append(Finding("untracked", name, f"{rel} is untracked"))
    return findings


def _check_links(
    root: Path,
    entries: list[tuple[str, str]],
    lock: dict[str, dict],
    tracked: set[str],
    ignored: set[str],
) -> list[Finding]:
    """The harness folders hold only links, one to each entry of ``.agents/skills/`` that needs one."""
    findings: list[Finding] = []
    present: dict[str, set[str]] = {harness_dir: set() for harness_dir in LINKED}
    for folder, name in entries:
        if folder in present:
            present[folder].add(name)
    needed: dict[str, set[str]] = {harness_dir: set() for harness_dir in LINKED}
    canonical = {
        name
        for folder, name in entries
        if folder == CANONICAL and f"{folder}/{name}" not in ignored
    }
    for name in canonical | set(lock):
        is_skill = name in lock or os.path.lexists(root / CANONICAL / name / "SKILL.md")
        for harness_dir in LINKED if is_skill else LINKED[:1]:
            needed[harness_dir].add(name)
    for harness_dir in LINKED:
        for name in sorted(present[harness_dir] | needed[harness_dir]):
            rel = f"{harness_dir}/{name}"
            link = root / rel
            if not link.is_symlink():
                if os.path.lexists(link):
                    kind = "folder" if link.is_dir() else "file"
                    findings.append(
                        Finding(
                            "layout",
                            name,
                            f"{rel} is a real {kind}; a harness folder holds only relative links to "
                            f"{CANONICAL}/{name}",
                        )
                    )
                else:
                    findings.append(
                        Finding(
                            "link",
                            name,
                            f"{rel} is absent, not a relative link to {CANONICAL}/{name}",
                        )
                    )
                continue
            target = os.readlink(link)
            if os.path.isabs(target):
                findings.append(
                    Finding(
                        "link",
                        name,
                        f"{rel} is an absolute link ({target}), not a relative one",
                    )
                )
            elif (
                not link.exists()
                or link.resolve() != (root / CANONICAL / name).resolve()
            ):
                findings.append(
                    Finding(
                        "link",
                        name,
                        f"{rel} -> {target} does not resolve to {CANONICAL}/{name}",
                    )
                )
            elif target != f"../../{CANONICAL}/{name}":
                findings.append(
                    Finding(
                        "link",
                        name,
                        f"{rel} -> {target} resolves to {CANONICAL}/{name}, but a harness link reads "
                        f"../../{CANONICAL}/{name}, no other text",
                    )
                )
            if rel not in tracked and rel not in ignored:
                findings.append(Finding("link", name, f"{rel} is untracked"))
    return findings


def _dangling(directory: str, out: list[str]) -> None:
    """Every link under the directory whose target is missing, walked without following a link."""
    try:
        with os.scandir(directory) as scan:
            entries = sorted(scan, key=lambda item: item.name)
    except OSError as exc:
        raise CannotJudge(f"{directory} cannot be read: {exc.strerror}") from None
    for entry in entries:
        if entry.is_symlink():
            if not os.path.exists(entry.path):
                out.append(entry.path)
        elif entry.is_dir(follow_symlinks=False):
            _dangling(entry.path, out)


def _check_nested_links(
    root: Path, entries: list[tuple[str, str]], ignored: set[str]
) -> list[Finding]:
    """Every link below an entry of ``.agents/skills/`` resolves. The tree is walked, so a link git does not track is
    judged too, and no link is followed. An entry git ignores is not walked; an entry that is itself a link is the
    layout rule's."""
    findings: list[Finding] = []
    for folder, name in entries:
        rel = f"{folder}/{name}"
        top = root / rel
        if (
            folder != CANONICAL
            or rel in ignored
            or top.is_symlink()
            or not top.is_dir()
        ):
            continue
        dangling: list[str] = []
        _dangling(str(top), dangling)
        # DW-steward-164-9-6: a link git ignores below the entry (a `.venv` a nested `.gitignore` names) is not the
        # tree's, so it is not judged.
        rels = [Path(link).relative_to(root).as_posix() for link in dangling]
        skipped = _ignored(root, rels)
        findings.extend(
            Finding(
                "link",
                name,
                f"{rel_link} is a link (-> {os.readlink(link)}) that does not resolve",
            )
            for link, rel_link in zip(dangling, rels, strict=True)
            if rel_link not in skipped
        )
    return findings


def _retired_names(root: Path, lock: dict[str, dict]) -> dict[str, str]:
    """Every name a locked skill's ``retired.toml`` lists, mapped to the skill whose file lists it."""
    retired: dict[str, str] = {}
    for skill in sorted(lock):
        path = root / CANONICAL / skill / "retired.toml"
        if not path.is_file():
            continue
        try:
            data = tomllib.loads(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError, tomllib.TOMLDecodeError) as exc:
            raise CannotJudge(
                f"{CANONICAL}/{skill}/retired.toml cannot be read: {exc}"
            ) from None
        for item in data.get("renamed", []) or []:
            if isinstance(item, dict) and isinstance(item.get("from"), str):
                retired.setdefault(item["from"], skill)
        for name in _names(data.get("removed")):
            retired.setdefault(name, skill)
    return retired


def _entries(root: Path) -> list[tuple[str, str]]:
    """Every entry of the three folders as (folder, name)."""
    out: list[tuple[str, str]] = []
    for folder in FOLDERS:
        path = root / folder
        if path.is_dir() and not path.is_symlink():
            out.extend((folder, name) for name in sorted(os.listdir(path)))
    return out


def _check_entries(
    entries: list[tuple[str, str]],
    lock: dict[str, dict],
    estate: set[str],
    retired: dict[str, str],
    ignored: set[str],
) -> list[Finding]:
    findings: list[Finding] = []
    for folder, name in entries:
        rel = f"{folder}/{name}"
        if name in retired:
            findings.append(
                Finding(
                    "retired",
                    name,
                    f"{rel} carries a name {CANONICAL}/{retired[name]}/retired.toml retires",
                )
            )
            continue
        if name in lock or name in estate or rel in ignored:
            continue
        findings.append(
            Finding(
                "unknown",
                name,
                f"{rel} is neither a locked skill nor on the estate's list ({ESTATE_LIST})",
            )
        )
    return findings


def _estate_names(estate_list: dict) -> set[str]:
    groups = estate_list.get("groups")
    if not isinstance(groups, dict):
        raise CannotJudge(f"{ESTATE_LIST} has no [groups] table")
    names: set[str] = set()
    for value in groups.values():
        names.update(_names(value))
    return names


def locked_names(root: Path) -> set[str]:
    """Every skill name the module set or the lock at ``root`` names; raises ``CannotJudge`` when either is unreadable.

    Steward's writers of a skill folder (steward Story 164.13) call this and ``estate_findings`` before they write a
    name, so a name the Skills CLI replaces is refused by this check's own rule.
    """
    by_skill, _findings = _rows(_read_toml(root, MODULE_SET))
    return set(by_skill) | set(_read_lock(root))


def estate_findings(
    names: set[str] | list[str] | tuple[str, ...], locked: set[str]
) -> list[Finding]:
    """The ``estate`` rule: a finding for each estate name that is also a locked skill's."""
    return [
        Finding(
            "estate",
            name,
            "is on the estate's list and is a skill the module set or the lock names",
        )
        for name in sorted(set(names) & locked)
    ]


def check(root: Path) -> list[Finding]:
    """Every finding on the tree at ``root``; raises ``CannotJudge`` when an input is missing or unreadable."""
    lock = _read_lock(root)
    module_set = _read_toml(root, MODULE_SET)
    estate = _estate_names(_read_toml(root, ESTATE_LIST))
    tracked = set(_git_lines(root, "ls-files", "-z", "--", *FOLDERS))
    entries = _entries(root)
    ignored = _ignored(root, [f"{folder}/{name}" for folder, name in entries])
    by_skill, findings = _rows(module_set)
    findings += _check_harnesses(module_set)
    findings += _check_install_ids(module_set)
    findings += _check_lock_rows(lock, by_skill)
    findings += estate_findings(estate, set(by_skill) | set(lock))
    findings += _check_folders(root, lock, tracked)
    findings += _check_tree(root, entries, lock, tracked, ignored)
    findings += _check_links(root, entries, lock, tracked, ignored)
    findings += _check_nested_links(root, entries, ignored)
    findings += _check_scripts(root, module_set)
    findings += _check_entries(
        entries, lock, estate, _retired_names(root, lock), ignored
    )
    return findings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n", 1)[0])
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="the checkout to judge (default: this one)",
    )
    args = parser.parse_args(argv)
    try:
        findings = check(args.root.resolve())
    except CannotJudge as exc:
        print(f"skill-lock-check: cannot judge -- {exc}", file=sys.stderr)
        return EXIT_COULD_NOT_RUN
    for finding in findings:
        print(finding.line())
    if findings:
        print(f"skill-lock-check: {len(findings)} finding(s)")
        return EXIT_FINDINGS
    print("skill-lock-check: ok")
    return EXIT_PASS


if __name__ == "__main__":
    sys.exit(main())
