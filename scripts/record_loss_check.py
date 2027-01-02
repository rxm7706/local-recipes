"""A pull request takes no dated record out of the tree.

A memlog, a deferral ledger, a Dream, a finished Story's plan or result, a retrospective, a research, review, readiness,
closeout or design-thinking note, team memory and a changelog tell what happened. A later reader can only trust them if nothing was removed. This check compares the working tree
with the merge base and fails when a record file is gone, emptied, replaced by another kind of file or moved to a path
that is no record, or when a memlog entry, a deferral row id or a Dream section is gone. A record that moved keeps every
line, and ``--strict`` asks that of every record: it fails on each line that is changed or removed. Appending is always
clean, and so is a wiki link that follows a renamed Dream and the ``updated:`` stamp a memlog is given on each write.

Exit codes: 0 nothing was lost; 1 something was; 2 the base is no commit or a record cannot be read, so nothing was
judged.
"""

from __future__ import annotations

import argparse
import difflib
import os
import re
import subprocess
import sys
from collections.abc import Callable, Iterator
from pathlib import Path

DETECTOR = {"scope": "repo"}

#: Files that hold dated records whole.
RECORD_RE = re.compile(
    r"^archive/|/archive-v6/|/migration-v6-v7/|^docs/dreams/(?!README\.md)|^\.agents/memory/|CHANGELOG\.md$|\.memlog\.md$"
    r"|deferred-work-ledger\.md$|/retros/|retrospective(-20[^/]*)?\.md$|/research/|-research-|-resear-20|sprint-change-proposal"
    r"|/reviews/|readiness-report|readiness-assessment|closeout-20|/design-thinking-|-draft\.txt$"
)
#: A Story plan or result is a record once its Story is finished.
PLAN_RE = re.compile(r"-(plan|result)\.md$")
FINISHED_RE = re.compile(r"(?m)^status:\s*['\"]?(done|dropped)\b")
ROW_RE = re.compile(r"(?m)^#{2,4} (DW-[A-Za-z0-9-]+)")
#: The one line of a record its own tool rewrites: a memlog's ``updated:`` stamp, in its frontmatter.
STAMP_RE = re.compile(r"\A(---\n(?:(?!---\n)[^\n]*\n)*?)updated:[^\n]*\n")


class CannotJudge(Exception):
    """The base or the repository cannot be read."""


def decoded(data: bytes) -> str:
    """A record may be binary (an old archive held images): every byte survives, so a changed one is seen."""
    return data.decode("utf-8", errors="surrogateescape")


def git(root: Path, *args: str) -> str:
    proc = subprocess.run(["git", "-C", str(root), *args], capture_output=True, check=False)
    if proc.returncode != 0:
        raise CannotJudge(
            f"git {' '.join(args[:3])} failed: {proc.stderr.decode('utf-8', errors='replace').strip()[:160]}"
        )
    return decoded(proc.stdout)


def resolve_base(root: Path, base: str | None) -> str:
    """The commit to compare with: a path or an option is no base, and ``git diff`` would take either without complaint."""
    wanted = base if base else git(root, "merge-base", "HEAD", "origin/main").strip()
    return git(root, "rev-parse", "--verify", "--end-of-options", f"{wanted}^{{commit}}").strip()


def changed(root: Path, base: str) -> Iterator[tuple[str, str, str | None]]:
    """``(status, path at base, path now or None)`` for each file the tree differs from ``base`` in."""
    out = git(root, "-c", "diff.renameLimit=20000", "diff", "-M", "--name-status", "-z", base, "--")
    fields = iter(out.split("\0"))
    for code in fields:
        if not code:
            continue
        status = code[0]
        old = next(fields)
        new = next(fields) if status in "RC" else old
        if status != "A":
            yield status, old, None if status == "D" else new


def plan_beside(root: Path, base: str, path: str) -> str:
    """The plan of a result file, at ``base``: a Story's status sits in its plan where it has one."""
    if not path.endswith("-result.md"):
        return ""
    plan = path.removesuffix("-result.md") + "-plan.md"
    return git(root, "show", f"{base}:{plan}") if git(root, "ls-tree", "--name-only", base, "--", plan) else ""


def is_record(path: str, before: str, plan: str = "") -> bool:
    return bool(RECORD_RE.search(path)) or (
        bool(PLAN_RE.search(path)) and bool(FINISHED_RE.search(plan or before))
    )


def lines_of(text: str) -> list[str]:
    return [line.rstrip() for line in text.split("\n")]


def missing_lines(before: str, after: str) -> list[str]:
    """Lines of ``before`` that ``after`` no longer holds in the same order (appending and inserting are clean)."""
    was, now = lines_of(before), lines_of(after)
    later = iter(now)
    if all(line in later for line in was):
        return []
    matcher = difflib.SequenceMatcher(None, was, now, autojunk=False)
    return [
        line
        for tag, start, end, _, _ in matcher.get_opcodes()
        if tag in ("delete", "replace")
        for line in was[start:end]
    ]


def _entries(text: str) -> list[str]:
    """Each entry's first line and each indented line that continues one."""
    lines = lines_of(text)
    first = next((number for number, line in enumerate(lines) if line.startswith("- (")), len(lines))
    return [line for line in lines[first:] if line.startswith("- (") or (line[:1].isspace() and line.strip())]


def _sections(text: str) -> list[str]:
    return [line for line in lines_of(text) if re.match(r"#{2,6} ", line)]


def _kind_findings(path: str, before: str, after: str) -> list[str]:
    """What a change took out of one record, judged by the record's kind."""
    checks: list[tuple[bool, str, Callable[[str], list[str]]]] = [
        (path.endswith(".memlog.md"), "memlog entry gone", _entries),
        (
            path.endswith("deferred-work-ledger.md"),
            "deferral row gone",
            lambda t: ROW_RE.findall(t),
        ),
        (path.startswith("docs/dreams/"), "Dream section gone", _sections),
    ]
    found = []
    for applies, label, read in checks:
        if not applies:
            continue
        have = read(after)
        remaining = list(have)
        for item in read(before):
            if item in remaining:
                remaining.remove(item)
            else:
                found.append(f"{path}: {label}: {item[:120]}")
    return found


def follow_renames(text: str, renames: dict[str, str]) -> str:
    """``text`` with each wiki link to a renamed Dream pointing at its new name: the one edit a record allows. A link
    may carry a label or a section: ``[[name|label]]``, ``[[name#section]]``."""
    for old, new in renames.items():
        text = re.sub(rf"\[\[{re.escape(old)}(?=[\]|#])", lambda _, name=new: f"[[{name}", text)
    return text


def comparable(path: str, text: str, renames: dict[str, str]) -> str:
    """A record's text as it is compared, the same way on both sides."""
    if path.endswith(".memlog.md"):
        text = STAMP_RE.sub(r"\1", text)
    return follow_renames(text, renames)


def is_gone(path: Path) -> bool:
    """True when no file is at ``path``. A folder that cannot be read hides a file: that is not the same."""
    try:
        path.lstat()
    except FileNotFoundError, NotADirectoryError:
        return True
    except OSError as exc:
        raise CannotJudge(f"{path} cannot be read: {exc}") from exc
    return False


def judge(root: Path, base: str, strict: bool) -> list[str]:
    findings: list[str] = []
    changes = list(changed(root, base))
    renamed_dreams = {
        Path(old).stem: Path(new).stem
        for status, old, new in changes
        if status == "R" and new is not None and old.startswith("docs/dreams/")
    }
    for status, old, new in changes:
        before = git(root, "show", f"{base}:{old}")
        plan = plan_beside(root, base, old)
        if not is_record(old, before, plan):
            continue
        if new is None:
            is_gone(root / old)
            findings.append(f"{old}: record file deleted")
            continue
        if status == "T":
            findings.append(f"{old}: record file replaced by another kind of file")
            continue
        if new != old and not is_record(new, before, plan):
            findings.append(f"{old}: record moved to {new}, which is no record")
            continue
        target = root / new
        try:
            after = os.readlink(target) if target.is_symlink() else decoded(target.read_bytes())
        except OSError as exc:
            raise CannotJudge(f"{new} cannot be read: {exc}") from exc
        was, now = (comparable(old, text, renamed_dreams) for text in (before, after))
        if before.strip() and not after.strip():
            findings.append(f"{old}: record file emptied")
        elif strict or new != old:
            findings.extend(
                f"{old}: record line changed or removed: {line.strip()[:120]}"
                for line in missing_lines(was, now)
            )
        else:
            findings.extend(_kind_findings(old, was, now))
    return findings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument(
        "--root", type=Path, default=Path(__file__).resolve().parents[1]
    )
    parser.add_argument(
        "--base",
        help="the commit to compare with (default: the merge base with origin/main)",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="also fail on any changed or removed record line",
    )
    args = parser.parse_args(argv)
    try:
        from pyforge.core.gate_flags import skip_script_if_off
    except ImportError:
        skip_script_if_off = None  # type: ignore[assignment]
    if skip_script_if_off is not None:
        skipped = skip_script_if_off("record_loss_check")
        if skipped is not None:
            return skipped
    try:
        base = resolve_base(args.root, args.base)
        findings = judge(args.root, base, args.strict)
    except CannotJudge as exc:
        print(f"record-loss-check: cannot judge: {exc}", file=sys.stderr)
        return 2
    for line in findings:
        print(line.encode("utf-8", "backslashreplace").decode("utf-8"))
    print(f"record-loss-check: {f'{len(findings)} finding(s)' if findings else 'ok'}")
    return 1 if findings else 0


if __name__ == "__main__":
    raise SystemExit(main())
