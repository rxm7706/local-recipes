"""A pull request takes no dated record out of the tree.

A memlog, a deferral ledger, a Dream, a finished Story's plan or result, a retrospective, a research, review, readiness,
closeout or design-thinking note, team memory and a changelog tell what happened. A later reader can only trust them if nothing was removed. This check compares the working tree
with the merge base and fails when a record file is gone, a memlog entry is gone, a deferral row id is gone or a Dream
section is gone. ``--strict`` also fails when any line of a record is changed or removed; appending is always clean.

Exit codes: 0 nothing was lost; 1 something was; 2 the base cannot be resolved, so nothing was judged.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from collections.abc import Callable, Iterator
from pathlib import Path

DETECTOR = {"scope": "repo"}

#: Files that hold dated records whole.
RECORD_RE = re.compile(
    r"^archive/|/archive-v6/|/migration-v6-v7/|^docs/dreams/(?!README\.md)|^\.agents/memory/|CHANGELOG\.md$|\.memlog\.md$"
    r"|deferred-work-ledger\.md$|/retros/|retrospective|/research/|-research-|-resear-20|sprint-change-proposal"
    r"|/reviews/|readiness-report|readiness-assessment|closeout-20|/design-thinking-|-draft\.txt$"
)
#: A Story plan or result is a record once its Story is finished.
PLAN_RE = re.compile(r"^_bmad-output/.*-(plan|result)\.md$")
FINISHED_RE = re.compile(r"(?m)^status:\s*['\"]?(done|dropped)\b")
ROW_RE = re.compile(r"(?m)^#{2,4} (DW-[A-Za-z0-9-]+)")


class CannotJudge(Exception):
    """The base or the repository cannot be read."""


def git(root: Path, *args: str) -> str:
    # A record may be binary (an old archive held images): decode leniently, the line comparison stays exact enough.
    proc = subprocess.run(
        ["git", "-C", str(root), *args],
        capture_output=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )
    if proc.returncode != 0:
        raise CannotJudge(
            f"git {' '.join(args[:3])} failed: {proc.stderr.strip()[:160]}"
        )
    return proc.stdout


def resolve_base(root: Path, base: str | None) -> str:
    return base if base else git(root, "merge-base", "HEAD", "origin/main").strip()


def changed(root: Path, base: str) -> Iterator[tuple[str, str, str | None]]:
    """``(status, path at base, path now or None)`` for each file the tree differs from ``base`` in."""
    out = git(root, "-c", "diff.renameLimit=20000", "diff", "-M", "--name-status", base)
    for line in out.splitlines():
        parts = line.split("\t")
        status = parts[0][0]
        if status == "D":
            yield status, parts[1], None
        elif status == "R":
            yield status, parts[1], parts[2]
        elif status == "M":
            yield status, parts[1], parts[1]


def is_record(path: str, before: str) -> bool:
    return bool(RECORD_RE.search(path)) or (
        bool(PLAN_RE.search(path)) and bool(FINISHED_RE.search(before))
    )


def missing_lines(before: str, after: str) -> list[str]:
    """Lines of ``before`` that ``after`` no longer holds in the same order (appending and inserting are clean)."""
    now = iter(after.split("\n"))
    missing = []
    for line in before.split("\n"):
        wanted = line.rstrip()
        saved = list(now)
        for index, candidate in enumerate(saved):
            if candidate.rstrip() == wanted:
                now = iter(saved[index + 1 :])
                break
        else:
            missing.append(line)
            now = iter(saved)
    return missing


def _entries(text: str) -> list[str]:
    return [line for line in text.split("\n") if line.startswith("- (")]


def _sections(text: str) -> list[str]:
    return [line for line in text.split("\n") if line.startswith("## ")]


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
    """``text`` with each wiki link to a renamed Dream pointing at its new name: the one edit a record allows."""
    for old, new in renames.items():
        text = text.replace(f"[[{old}]]", f"[[{new}]]")
    return text


def judge(root: Path, base: str, strict: bool) -> list[str]:
    findings: list[str] = []
    changes = list(changed(root, base))
    renamed_dreams = {
        Path(old).stem: Path(new).stem
        for status, old, new in changes
        if status == "R" and new is not None and old.startswith("docs/dreams/")
    }
    for _status, old, new in changes:
        before = git(root, "show", f"{base}:{old}")
        if not is_record(old, before):
            continue
        if new is None:
            findings.append(f"{old}: record file deleted")
            continue
        after = (root / new).read_text(encoding="utf-8", errors="replace")
        if strict:
            gone = missing_lines(follow_renames(before, renamed_dreams), after)
            if gone:
                findings.append(
                    f"{old}: {len(gone)} record line(s) changed or removed, first: {gone[0].strip()[:120]}"
                )
        else:
            findings.extend(_kind_findings(old, before, after))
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
        base = resolve_base(args.root, args.base)
        findings = judge(args.root, base, args.strict)
    except CannotJudge as exc:
        print(f"record-loss-check: cannot judge: {exc}", file=sys.stderr)
        return 2
    for line in findings:
        print(line)
    print(f"record-loss-check: {f'{len(findings)} finding(s)' if findings else 'ok'}")
    return 1 if findings else 0


if __name__ == "__main__":
    raise SystemExit(main())
