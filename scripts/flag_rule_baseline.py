#!/usr/bin/env python
"""Mutation-only stamper for the flag rule's pre-rule baseline (doctor Stories 34.1 and 83.6).

The reader is `scripts/flag_rule.py` (`is_post_rule`); this script owns the two writes
docs/governance/flag-rule-baseline.json takes after the move to BMAD v7:

    python scripts/flag_rule_baseline.py --convert    # ONCE, at the move
    python scripts/flag_rule_baseline.py --prune      # remove paths that no longer exist

The population was stamped once, on 2026-09-28 (doctor Story 34.1), as every v6 story spec in
the git tree of the ruling SHA -- the merge of PR #1654, the commit at which
spec-feature-flag-governance read `status: ready`. A spec was post-rule exactly when it was
absent. The move to BMAD v7 turned each story spec into a build plan, or a story file while the
story had no plan, and its ledger key into its entry's `v6_key`.

`--convert` (doctor Story 83.6) stamps the baseline once in the v7 form: each v6 row becomes the
path of the story the gate judges for the entry of that row's station whose `v6_key` names the
row's file (`spec-<v6_key>.md`), and `converted_from` keeps the v6 row each path stands for, so
every row is justified against the v6 baseline. A v6 row that names no entry is dropped and
listed. No row is added for a story the v6 baseline did not hold. It refuses a baseline already
converted, and exits 2 when the planning store cannot be read.

`--prune` only ever removes. There is deliberately no `--add`: a story minted after the rule
carries a `flag:` block or a `flag-exempt:` value, not a baseline entry.
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import date
from pathlib import Path, PurePosixPath
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))

import flag_gate_check  # noqa: E402
import flag_rule  # noqa: E402

# PR #1654 (`Merge intake-triage-2026-09-28 into main`): the Spec reads `status: ready` here.
RULING_SHA = "5e977accb9643ff81f02ef9feca3e435d86816f9"
RULE_DATE = "2026-09-28"
CONVERTED_FROM = "converted_from"

_COMMENT = [
    "flag-rule baseline (doctor Stories 34.1 and 83.6, spec-feature-flag-governance CAP-1).",
    "Every story whose v6 story spec was present in the git tree of `ruling_sha`, the merge of PR",
    "#1654 at which the Spec reached `ready`, by the path the flag gate reads for it since the move",
    "to BMAD v7: its build plan, or its story file while it has no plan. `converted_from` names the",
    "v6 row each path stands for (`flag_rule_baseline.py --convert`, stamped once). A story listed",
    "here is pre-rule: it warns and never reds (eventual consistency: a retrofit gives it a block",
    "or an exemption). A story absent from this list is post-rule, whatever its own `created:`",
    "says. This file only ever SHRINKS -- `python scripts/flag_rule_baseline.py --prune` removes",
    "paths that no longer exist. A hand-added path here is a governance act and a finding.",
]


def v6_identity(row: str) -> tuple[str, str] | None:
    """(project, ledger key) a v6 baseline row names: its third part (`pyforge-<station>`) and its file's name
    without `spec-` and `.md`; None for a row of another shape."""
    parts = PurePosixPath(row).parts
    name = parts[-1] if parts else ""
    if len(parts) < 4 or not name.startswith("spec-") or not name.endswith(".md"):
        return None
    return parts[2], name[len("spec-") : -len(".md")]


def convert(repo_root: Path, data: dict[str, Any]) -> tuple[dict[str, Any], list[str]]:
    """(the v7 baseline, the v6 rows that name no entry) for the v6 baseline document ``data``."""
    by_identity = {
        (subject.station, subject.v6_key): subject.rel
        for subject in flag_gate_check.subjects(repo_root)
        if subject.v6_key
    }
    converted: dict[str, str] = {}
    dropped: list[str] = []
    for row in data["specs"]:
        identity = v6_identity(row)
        rel = by_identity.get(identity) if identity is not None else None
        if rel is None:
            dropped.append(row)
        else:
            converted.setdefault(rel, row)
    return (
        {
            "$comment": _COMMENT,
            "ruling_sha": data.get("ruling_sha", RULING_SHA),
            "rule_date": data.get("rule_date", RULE_DATE),
            "converted_on": date.today().isoformat(),
            "specs": sorted(converted),
            CONVERTED_FROM: dict(sorted(converted.items())),
        },
        dropped,
    )


def prune(repo_root: Path) -> tuple[dict[str, Any], list[str]]:
    """(the baseline without paths that no longer exist, the removed paths)."""
    data = flag_rule.read_baseline(repo_root)
    kept: list[str] = []
    removed: list[str] = []
    for rel in data["specs"]:
        (kept if (repo_root / rel).exists() else removed).append(rel)
    out = {**data, "specs": kept}
    if isinstance(data.get(CONVERTED_FROM), dict):
        out[CONVERTED_FROM] = {rel: row for rel, row in data[CONVERTED_FROM].items() if rel in kept}
    return out, removed


def _write(path: Path, data: dict[str, Any]) -> None:
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def main(argv: list[str] | None = None, repo_root: Path | None = None) -> int:
    ap = argparse.ArgumentParser(prog="flag-rule-baseline", description=__doc__.split("\n\n")[0])
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--convert", action="store_true", help="stamp the v6 baseline once in the v7 form")
    g.add_argument("--prune", action="store_true", help="remove paths that no longer exist")
    args = ap.parse_args(argv)

    root = repo_root if repo_root is not None else REPO_ROOT
    path = root / flag_rule.BASELINE_REL
    if args.convert:
        try:
            data = flag_rule.read_baseline(root)
            if CONVERTED_FROM in data:
                print(f"refusing: {flag_rule.BASELINE_REL.as_posix()} is already converted -- it is stamped once")
                return 1
            converted, dropped = convert(root, data)
        except flag_rule.FlagRuleError as exc:
            print(f"cannot convert: {exc}")
            return 2
        _write(path, converted)
        print(f"convert: {len(converted['specs'])} of {len(data['specs'])} v6 rows name a story; {len(dropped)} dropped")
        for row in dropped:
            print(f"  - {row}")
        return 0

    try:
        data, removed = prune(root)
    except flag_rule.BaselineUnreadable as exc:
        print(exc)
        return 2
    if not removed:
        print("prune: nothing to remove")
        return 0
    _write(path, data)
    print(f"prune: removed {len(removed)} entr{'y' if len(removed) == 1 else 'ies'}")
    for entry in removed:
        print(f"  - {entry}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
