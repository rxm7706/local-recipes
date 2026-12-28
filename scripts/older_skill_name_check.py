#!/usr/bin/env python3
"""Fail when a living instruction or a skill names an older BMAD skill.

The v6 planning-path check covers planning paths, not skill names. This check reads tracked
instruction files and skill files and names, by file and line, each of the eight BMAD 6 skill
names the canonical-alignment mission counts: ``bmad-build-auto``, ``bmad-dev-auto``,
``bmad-quick-dev``, ``bmad-sprint-planning``, ``bmad-create-epics-and-stories``,
``bmad-create-story``, ``bmad-spec`` and ``bmad-architecture``.

It does not read a dated record: ``archive/``, a Dream, a memlog, a changelog, or the program
store. It allows the parked loop's own files: the three ``bmad-loop-*`` skills, and the marshal
code that waits with the parked loop (``cli/init.py``, ``core/status.py``, ``scope.py``,
``adapters/harness_bmadloop.py``, ``cli/refresh.py``, ``scripts/promote_sprint_status.py``).

Exit 0: no finding. Exit 1: a finding, each named ``path:line: name``. Exit 2: it cannot judge.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

DETECTOR = {"scope": "repo"}

ROOT = Path(__file__).resolve().parents[1]

OLDER_SKILL_RE = re.compile(
    r"(?<![\w-])bmad-(?:build-auto|dev-auto|quick-dev|sprint-planning|"
    r"create-epics-and-stories|create-story|spec(?![\w-])|architecture(?![\w-]))"
)

_RECORD = re.compile(
    r"(^|/)(archive|archive-[^/]+|retros)(/|$)|"
    r"(^|/)CHANGELOG\.md$|"
    r"(^|/)\.memlog\.md$|"
    r"^docs/dreams/|"
    r"^_bmad-output/"
)

_INSTRUCTION_OR_SKILL = (
    "AGENTS.md",
    "CLAUDE.md",
    "GEMINI.md",
)

_INSTRUCTION_PREFIXES = (
    ".agents/skills/",
    ".agents/rules/",
    ".cursor/",
    "docs/how-to/",
    "docs/reference/",
    "docs/governance/",
)

#: The notes page quotes the instruction text that left AGENTS.md. Those quotes are the record of the move.
_NOTES_PAGE = "docs/reference/agent-instruction-notes.md"

#: Parked loop files the check allows (operator ruling: the check allows the parked loop's own files).
PARKED_LOOP_PREFIXES = (
    ".agents/skills/bmad-loop-",
    ".claude/skills/bmad-loop-",
    ".devin/skills/bmad-loop-",
)
PARKED_LOOP_FILES = frozenset(
    {
        "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/init.py",
        "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/status.py",
        "src/shared/packages/pyforge-marshal/src/pyforge/marshal/scope.py",
        "src/shared/packages/pyforge-marshal/src/pyforge/marshal/adapters/harness_bmadloop.py",
        "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/refresh.py",
        "scripts/promote_sprint_status.py",
    }
)


class CannotJudge(Exception):
    """The check cannot read the tree."""


def tracked_files(root: Path) -> list[str]:
    done = subprocess.run(
        ["git", "-C", str(root), "ls-files", "-z"],
        capture_output=True,
        text=True,
        check=False,
    )
    if done.returncode != 0:
        raise CannotJudge(done.stderr.strip() or "git ls-files failed")
    return [rel for rel in done.stdout.split("\0") if rel]


def is_record(rel: str) -> bool:
    return _RECORD.search(rel) is not None


def is_parked_loop(rel: str) -> bool:
    return rel in PARKED_LOOP_FILES or rel.startswith(PARKED_LOOP_PREFIXES)


def lock_pinned_prefixes(root: Path) -> tuple[str, ...]:
    """Skill folders ``skills-lock.json`` pins. A local edit of one reds ``skill-lock-check``."""
    lock = root / "skills-lock.json"
    try:
        data = json.loads(lock.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise CannotJudge(f"skills-lock.json: {exc}") from exc
    skills = data.get("skills")
    if not isinstance(skills, dict):
        raise CannotJudge("skills-lock.json names no skills")
    return tuple(f".agents/skills/{name}/" for name in skills)


def is_judged(rel: str, pinned: tuple[str, ...] = ()) -> bool:
    if is_record(rel) or is_parked_loop(rel) or rel == _NOTES_PAGE:
        return False
    if rel.startswith(pinned):
        return False
    if "/tests/" in rel or rel.endswith("/tests"):
        return False
    if rel in _INSTRUCTION_OR_SKILL:
        return True
    return rel.startswith(_INSTRUCTION_PREFIXES)


def findings_in(rel: str, text: str) -> list[str]:
    found: list[str] = []
    for number, line in enumerate(text.splitlines(), 1):
        for match in OLDER_SKILL_RE.finditer(line):
            found.append(f"{rel}:{number}: {match.group(0)}")
    return found


def judge(root: Path) -> list[str]:
    findings: list[str] = []
    pinned = lock_pinned_prefixes(root)
    for rel in tracked_files(root):
        if not is_judged(rel, pinned):
            continue
        path = root / rel
        if not path.is_file() or path.is_symlink():
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        except OSError as exc:
            raise CannotJudge(f"{rel}: {exc}") from exc
        findings.extend(findings_in(rel, text))
    return findings


def main(argv: list[str] | None = None) -> int:
    root = ROOT
    try:
        findings = judge(root)
    except CannotJudge as exc:
        print(f"older-skill-name-check: cannot judge: {exc}", file=sys.stderr)
        return 2
    for finding in findings:
        print(f"{finding}: an older skill name in an instruction or a skill")
    if findings:
        print(f"older-skill-name-check: {len(findings)} finding(s)", file=sys.stderr)
        return 1
    print("older-skill-name-check: ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
