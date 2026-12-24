"""The one real skill tree, as steward's writers of a skill folder keep it (steward Story 164.13, spec-pyforge-steward
CAP-191; operator ruling 2026-12-07 (bd), 'One real tree for everything').

Since Story 164.9 every skill is a real folder under ``.agents/skills/``, and ``.claude/skills/`` and ``.devin/skills/``
hold only relative links to it, each reading ``../../.agents/skills/<name>``. Two steps of steward add a name to that
tree and call ``refuse_write`` before and ``link_harnesses`` after: module and plugin provisioning, which has the
Skills CLI write ``.agents/skills/<name>``, and Skill Forge's ``link`` step, for a skill it compiled there. The upgrade
duty's apply calls neither: the Skills CLI writes what it installs, and the apply ends on the layout check (the step
that laid folders from a conda package left with Story 173.1). The two functions:

- ``refuse_write`` raises ``SkillWriteRefused``, with nothing written, when the write would go through a link (the real
  folder, ``.agents/skills/`` or ``.agents/`` is a link), when a harness folder holds a real entry of that name (a real
  folder there is the layout check's finding, and no writer removes it), or when a locked module owns the name: the
  repository's own layout check, ``scripts/skill_lock_check.py``, judges that by its ``estate`` rule, called through
  its ``locked_names`` and ``estate_findings``, and its finding line is the refusal's text. A tree with neither a lock
  nor a module set has no locked name; a tree with one and no check, or one the check cannot read, refuses.
- ``link_harnesses`` makes each link that is missing: in ``.claude/skills/`` for every entry, and in ``.devin/skills/``
  for a skill (an entry with a top-level ``SKILL.md``). A link that resolves is never removed, even one that reads
  another text or reaches another folder; it is named in a note, and the layout check names it too. A link that
  resolves nowhere is replaced.

The layout rules these leave true are ``scripts/skill_lock_check.py``'s; this module copies none of them.
"""

from __future__ import annotations

import importlib.util
import json
import os
import re
import sys
import tomllib
from pathlib import Path

from pyforge.core.errors import PyforgeError

CANONICAL = Path(".agents/skills")
HARNESS_FOLDERS = (Path(".claude/skills"), Path(".devin/skills"))
LAYOUT_CHECK = Path("scripts/skill_lock_check.py")
LOCK = Path("skills-lock.json")
MODULE_SET = Path("docs/governance/bmad-module-set.toml")


class SkillWriteRefused(PyforgeError, RuntimeError):
    """A skill folder was not written: the write would break the one real tree. Nothing was changed.

    Rooted at ``PyforgeError`` (CORE-CAP-5); ``RuntimeError`` stays a base, so each ``except
    RuntimeError`` that caught it still does (``provision.py``'s plugin-skill duty).
    """


def link_text(name: str) -> str:
    """The one text a harness link to ``.agents/skills/<name>`` reads."""
    return f"../../{CANONICAL.as_posix()}/{name}"


def canonical_dir(repo: Path, name: str) -> Path:
    return repo / CANONICAL / name


def _harness_folders_for(repo: Path, name: str) -> tuple[Path, ...]:
    is_skill = os.path.lexists(repo / CANONICAL / name / "SKILL.md")
    return HARNESS_FOLDERS if is_skill else HARNESS_FOLDERS[:1]


def _load_layout_check(script: Path):
    spec = importlib.util.spec_from_file_location(f"_steward_skill_lock_check_{os.getpid()}", script)
    if spec is None or spec.loader is None:
        raise SkillWriteRefused(f"cannot load {LAYOUT_CHECK.as_posix()} to judge the name")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module  # its dataclasses resolve their module through sys.modules
    try:
        spec.loader.exec_module(module)
    finally:
        sys.modules.pop(spec.name, None)
    return module


def locked_name_findings(repo: Path, names: tuple[str, ...]) -> list[str]:
    """The layout check's ``estate`` finding line for each of *names* a locked module owns."""
    if not names or (not (repo / LOCK).exists() and not (repo / MODULE_SET).exists()):
        return []
    script = repo / LAYOUT_CHECK
    if not script.is_file():
        raise SkillWriteRefused(
            f"{LAYOUT_CHECK.as_posix()} is missing, so no name can be judged against the locked modules' names"
        )
    check = _load_layout_check(script)
    try:
        locked = check.locked_names(repo)
    except check.CannotJudge as exc:
        raise SkillWriteRefused(f"the locked modules' names cannot be read: {exc}") from None
    # DW-steward-164-13-8: the layout check's `estate` line says a name is on the estate's list, which is false of a
    # name a writer would write; the refusal says only what holds, that a locked module owns it.
    return [
        check.Finding(finding.rule, finding.subject, "is a skill the module set or the lock names").line()
        for finding in check.estate_findings(names, locked)
    ]


#: An agent id as the installer's and the Skills CLI's tables write them: lower-case letters, digits and hyphens, a
#: letter or a digit first.
_INSTALL_ID = re.compile(r"[a-z0-9][a-z0-9-]*")


def is_install_id(value: object) -> bool:
    """Whether *value* is one agent id and nothing else (Story 172.2): a string of lower-case letters, digits and
    hyphens that starts with a letter or a digit. A number, an empty or blank string, ``*`` (every agent, to the Skills
    CLI), a leading dash (an option, to the CLI) and two ids in one string are none."""
    return isinstance(value, str) and _INSTALL_ID.fullmatch(value) is not None


def is_one_folder_name(name: str) -> bool:
    """Whether *name* names one folder and nothing else: not empty, not ``.`` or ``..``, no separator, and no leading
    dash, which a command such as the Skills CLI would read as an option."""
    return bool(name) and name not in (".", "..") and "/" not in name and "\\" not in name and not name.startswith("-")


def refuse_write(repo: Path, names: tuple[str, ...], *, check_locked: tuple[str, ...] | None = None) -> None:
    """Raise ``SkillWriteRefused`` when writing ``.agents/skills/<name>`` for any of *names* would break the tree.

    *check_locked* names the ones judged against the locked modules' names (default: all of *names*); a folder an
    installer writes and steward then removes, such as a flatten container, is not one.
    """
    problems: list[str] = []
    for parent in (Path(".agents"), CANONICAL):
        if (repo / parent).is_symlink():
            problems.append(f"{parent.as_posix()} is a link; a writer never writes through a link")
    for folder in HARNESS_FOLDERS:
        if (repo / folder).is_symlink():
            problems.append(f"{folder.as_posix()} is a link; a harness folder is a real folder of links")
    for name in names:
        if not is_one_folder_name(name):
            problems.append(f"{name!r} is not one folder name")
            continue
        target = repo / CANONICAL / name
        if target.is_symlink():
            problems.append(
                f"{(CANONICAL / name).as_posix()} is a link (-> {os.readlink(target)}); a writer never writes "
                "through a link"
            )
        for folder in HARNESS_FOLDERS:
            entry = repo / folder / name
            if os.path.lexists(entry) and not entry.is_symlink():
                kind = "folder" if entry.is_dir() else "file"
                problems.append(
                    f"{(folder / name).as_posix()} is a real {kind}; a harness folder holds only links to "
                    f"{(CANONICAL / name).as_posix()}, and no writer removes what is there"
                )
    if problems:
        raise SkillWriteRefused("; ".join(problems))
    checked = names if check_locked is None else check_locked
    findings = locked_name_findings(repo, checked)
    if findings:
        raise SkillWriteRefused(
            "a locked module owns the name, so the Skills CLI writes it and steward does not: "
            + "; ".join([*findings, *_owners(repo, checked)])
        )


def _owners(repo: Path, names: tuple[str, ...]) -> list[str]:
    """For each of *names* the lock or a module-set row holds: which holds it, and what installs it instead."""
    try:
        rows = tomllib.loads((repo / MODULE_SET).read_text(encoding="utf-8")).get("source")
    except OSError, UnicodeDecodeError, tomllib.TOMLDecodeError:
        rows = None
    try:
        lock = json.loads((repo / LOCK).read_text(encoding="utf-8")).get("skills")
    except OSError, UnicodeDecodeError, ValueError, AttributeError:
        lock = None
    owner: dict[str, str] = {}
    for row in rows if isinstance(rows, list) else ():
        skills = row.get("skills") if isinstance(row, dict) else None
        for skill in skills if isinstance(skills, list) and isinstance(row.get("name"), str) else ():
            if isinstance(skill, str):
                owner.setdefault(skill, row["name"])
    lines = []
    for name in sorted(set(names)):
        in_lock = isinstance(lock, dict) and name in lock
        row_name = owner.get(name)
        if row_name is not None:
            held = f"{LOCK.as_posix()} and " if in_lock else ""
            lines.append(
                f"{name} is held by {held}the row {row_name!r} of {MODULE_SET.as_posix()}: install it with "
                f"`steward provision --module {row_name}`, which runs the Skills CLI for that row"
            )
        elif in_lock:
            lines.append(
                f"{name} is held by {LOCK.as_posix()}, and no row of {MODULE_SET.as_posix()} names it: add its row, "
                "then run `steward provision --module <row>`"
            )
    return lines


def link_harnesses(repo: Path, name: str) -> tuple[str, ...]:
    """Make each missing harness link to ``.agents/skills/<name>``; return a note for each link left as it is."""
    notes: list[str] = []
    for folder in _harness_folders_for(repo, name):
        entry = repo / folder / name
        text = link_text(name)
        if entry.is_symlink():
            if entry.exists():
                if os.readlink(entry) != text or entry.resolve() != (repo / CANONICAL / name).resolve():
                    notes.append(
                        f"{(folder / name).as_posix()} -> {os.readlink(entry)} resolves, so it is left as it is; "
                        f"the one real tree's link reads {text}"
                    )
                continue
            entry.unlink()  # a link that resolves nowhere
        elif os.path.lexists(entry):
            raise SkillWriteRefused(
                f"{(folder / name).as_posix()} is a real entry; a harness folder holds only links, and no writer "
                "removes what is there"
            )
        (repo / folder).mkdir(parents=True, exist_ok=True)
        entry.symlink_to(text, target_is_directory=True)
    return tuple(notes)
