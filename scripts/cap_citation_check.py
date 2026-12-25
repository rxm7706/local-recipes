#!/usr/bin/env python3
"""Hold that no live file outside the store cites a capability in a form of before the move (steward Story 165.13,
STEWRD-CAP-195; operator rulings 2026-12-07 (aj): 'v7.2 ids everywhere (Recommended)' and (be): 'Prefix every Spec').

It reads exactly what ``scripts/cap_citation_rewrite.py`` reads, through that script's own planner: the map (as marshal
Story 139.19's check reads it), the fold's tokenizer and the tracked list ``scripts/cap_citation_files.toml``, which
says which files are live. So the two never disagree: the check names a citation exactly when the rewrite would change
it, or when it stays as written, the list does not record it, and it is one of these: a qualified form the map holds no
row for, a station's possessive, a citation split over two lines, or the head of a list a station's name begins. It
names, by file and line:

* ``path:line: `<form>` is a form of before the move: write <ID>`` -- a citation ``--write`` rewrites (run it);
* ``path:line: `<form>` names its Spec before the prefixed id: write <ID>`` -- a Spec's name (or a short alias) left in
  front of its own prefixed id; outside the store the citation is the plain id (operator ruling (ch), 2026-12-17);
* ``path:line: `<form>` names no capability of the map: <why>`` -- a qualified form the map holds no row for, not
  recorded under ``[unresolved]`` (fix the id, or record it there with the reason);
* ``path:line: `<form>` is a form of before the move: <why>`` -- one that ``--write`` leaves to a person: a station's
  possessive (``doctor's CAP-93``), which means the station's own capability or another Spec's; a citation whose Spec's
  or station's name ends the line above; and ``steward CAP-1`` in ``steward CAP-1, CAP-9999``, a list held whole;
* ``list: <key>: <why>`` -- an entry of the list that names a file no longer tracked (a glob may match nothing).

A dated record, a file another Story rewrites and a file whose subject is the forms are not read, so the same text
in a Dream entry, a memlog, a retro or an archive copy is no finding. A bare ``CAP-n`` with no Spec named before it
on its line and no station's name right before it, a bare one the rewrite cannot place, and a list a Spec's name begins
and the rewrite holds whole as written (one of its ids has no owner the map gives) stay as they are and are no finding.

Exit 0: no finding. Exit 1: a finding. Exit 2: it cannot judge (no git work tree, an unreadable map or list).
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

_SCRIPTS = Path(__file__).resolve().parent
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

import cap_citation_rewrite as rewrite

DETECTOR = {"scope": "repo"}

ROOT = rewrite.ROOT

#: The kinds of a citation the rewrite cannot place that are findings, and what the check says of each.
_NAMED = {
    "qualified": "names no capability of the map",
    "possessive": "is a form of before the move",
    "split": "is a form of before the move",
    "held": "is a form of before the move",
}


def _tracked(root: Path) -> set[str]:
    proc = subprocess.run(
        ["git", "-C", str(root), "ls-files", "-z"],
        capture_output=True,
        text=True,
        check=False,
    )
    if proc.returncode != 0:
        raise rewrite.CannotRun(f"git ls-files failed in {root}: {proc.stderr.strip()}")
    return {rel for rel in proc.stdout.split("\0") if rel}


def findings(root: Path, list_file: Path | None = None) -> list[str]:
    """Every finding, in file and line order, then the list's stale entries."""
    forms = rewrite.load_forms(root)
    judgments = rewrite.load_judgments(root, list_file)
    run = rewrite.survey(root, forms, judgments)
    out: list[tuple[str, int, str]] = []
    for rel, plan in run.plans.items():
        for c in plan.changes:
            what = (
                f"`{c.form}` names its Spec before the prefixed id: write {c.id}"
                if c.kind == "qualifier"
                else f"`{c.form}` is a form of before the move: write {c.id}"
            )
            out.append((rel, c.line, what))
        for u in plan.unplaced:
            if u.kind in _NAMED and not u.recorded:
                out.append((rel, u.line, f"`{u.form}` {_NAMED[u.kind]}: {u.reason}"))
    lines = [f"{rel}:{line}: {what}" for rel, line, what in sorted(out)]
    tracked = _tracked(root)
    for key, name in judgments.entries():
        if not rewrite._is_glob(key) and key not in tracked:
            lines.append(f"list: {key}: [{name}] names a file that is not tracked")
    return lines


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n", 1)[0])
    ap.add_argument("--root", type=Path, default=ROOT, help=argparse.SUPPRESS)
    ap.add_argument("--list-file", type=Path, default=None, help=argparse.SUPPRESS)
    args = ap.parse_args(argv)
    try:
        found = findings(args.root.resolve(), args.list_file)
    except rewrite.CannotRun as exc:
        print(f"[cap-citation-check] cannot judge: {exc}", file=sys.stderr)
        return 2
    for line in found:
        print(f"[cap-citation-check] {line}")
    if found:
        print(
            f"[cap-citation-check] {len(found)} finding(s): run `python scripts/cap_citation_rewrite.py --write`, "
            "or judge the file in scripts/cap_citation_files.toml"
        )
        return 1
    print(
        "[cap-citation-check] ok: no live file cites a capability in a form of before the move"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
