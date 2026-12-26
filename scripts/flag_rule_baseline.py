#!/usr/bin/env python
"""Mutation-only stamper for the flag rule's pre-rule baseline (doctor Stories 34.1, 83.6 and 89.2).

The reader is `scripts/flag_rule.py` (`is_post_rule`, `load_v7_baseline`); this script owns the two
writes docs/governance/flag-rule-baseline.json takes:

    python scripts/flag_rule_baseline.py --stamp-v7   # ONCE, when the rule reached the v7 Stories
    python scripts/flag_rule_baseline.py --prune      # remove rows whose story no longer exists

The population, `specs`, is every story in the git tree of the ruling SHA -- the merge of PR
#1654, the commit at which the flag rule's Spec read `status: ready` (doctor Story 34.1) -- by the
path the flag gate reads for it: its build plan, or its story file while it has no plan. A story is
post-rule exactly when it is absent.

`--stamp-v7` (doctor Story 89.2) stamps the second list, `v7_stories`: each v7 Story of `type: story`
in the planning store of the commit `V7_SHA`, the last one on `main` before the first Story of
2026-12-24, as `<initiative>:<epic id>.<entry id>`. A reference and not a path, because an entry can be
older than its Story file. It reads that commit's tree and not the working tree, refuses a baseline that
holds the list already, and exits 2 when git cannot give it the tree.

`--prune` only ever removes, and writes the baseline's own keys alone. There is deliberately no
`--add`: a story minted after the rule carries a `flag:` block or a `flag-exempt:` value, not a
baseline entry.
"""

from __future__ import annotations

import argparse
import io
import json
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))

import flag_gate_check  # noqa: E402
import flag_rule  # noqa: E402

# PR #1654 (`Merge intake-triage-2026-09-28 into main`): the Spec reads `status: ready` here.
RULING_SHA = "5e977accb9643ff81f02ef9feca3e435d86816f9"
RULE_DATE = "2026-09-28"

# Doctor Story 89.2: the last commit on `main` before the first Story of 2026-12-24, the day from which FTFLAG-CAP-1
# covers a v7 Story of `type: story`.
V7_SHA = "c8d9f0e1d24e32c4e55f0ebc3f1ef15ddce0a4b5"
V7_RULE_DATE = "2026-12-24"

_COMMENT = [
    "flag-rule baseline (doctor Stories 34.1 and 83.6, FTFLAG-CAP-1).",
    "Every story present in the git tree of `ruling_sha`, the merge of PR #1654 at which the flag",
    "rule's Spec reached `ready`, by the path the flag gate reads for it: its build plan, or its story",
    "file while it has no plan. A story listed here is pre-rule: it warns and never reds (eventual",
    "consistency: a retrofit gives it a block or an exemption). A story absent from this list is",
    "post-rule, whatever its own `created:` says. This file only ever SHRINKS -- `python",
    "scripts/flag_rule_baseline.py --prune` removes paths that no longer exist. A hand-added path here",
    "is a governance act and a finding.",
]


_COMMENT_V7 = [
    "The v7 Stories of `type: story` the rule leaves out (doctor Story 89.2, FTFLAG-CAP-1): each one in",
    "the planning store of the commit `v7_sha`, the last on `main` before the first Story of",
    "`v7_rule_date`, as `<initiative>:<epic id>.<entry id>` (`flag_rule_baseline.py --stamp-v7`, stamped",
    "once). A v7 Story of `type: story` absent from `v7_stories` carries a `flag:` block or a",
    "`flag-exempt:` value in its Story file, or the flag gate reds it. The list only ever SHRINKS.",
]


class CommitUnreadable(flag_rule.FlagRuleError):
    """git cannot give the planning store of the commit the v7 list is stamped from."""


def v7_stories_at(repo_root: Path, sha: str) -> list[str]:
    """The reference of every v7 Story of `type: story` in the planning store of the commit ``sha``, sorted (doctor
    Story 89.2). The store is unpacked into a temporary folder and read there as the gate reads the working tree."""
    store_rel = flag_gate_check._store_adapter().store_rel()
    try:
        proc = subprocess.run(
            ["git", "-C", str(repo_root), "archive", "--format=tar", sha, "--", store_rel],
            capture_output=True,
            check=False,
        )
    except OSError as exc:
        raise CommitUnreadable(f"cannot run `git archive` for {sha}: {exc}") from exc
    if proc.returncode != 0:
        detail = proc.stderr.decode("utf-8", "replace").strip() or f"exit {proc.returncode}"
        raise CommitUnreadable(f"cannot read {store_rel} at {sha}: {detail}")
    with tempfile.TemporaryDirectory() as folder, tarfile.open(fileobj=io.BytesIO(proc.stdout)) as tar:
        tar.extractall(folder, filter="data")
        return flag_gate_check.v7_stories(Path(folder))


def stamp_v7(repo_root: Path, data: dict[str, Any]) -> dict[str, Any]:
    """The baseline document ``data`` with the v7 list of ``V7_SHA`` after its other keys."""
    return {
        **data,
        "$comment_v7_stories": _COMMENT_V7,
        "v7_sha": V7_SHA,
        "v7_rule_date": V7_RULE_DATE,
        flag_rule.V7_STORIES_FIELD: v7_stories_at(repo_root, V7_SHA),
    }


def prune(repo_root: Path) -> tuple[dict[str, Any], list[str]]:
    """(the baseline without the paths and the v7 Stories that no longer exist, what was removed)."""
    data = flag_rule.read_baseline(repo_root)
    kept: list[str] = []
    removed: list[str] = []
    for rel in data["specs"]:
        (kept if (repo_root / rel).exists() else removed).append(rel)
    out = {"$comment": _COMMENT, **{key: data[key] for key in ("ruling_sha", "rule_date") if key in data}, "specs": kept}
    if flag_rule.V7_STORIES_FIELD in data:
        held = set(flag_gate_check.v7_stories(repo_root))
        listed = sorted(flag_rule.load_v7_baseline(repo_root))
        out["$comment_v7_stories"] = _COMMENT_V7
        out.update({key: data[key] for key in ("v7_sha", "v7_rule_date") if key in data})
        out[flag_rule.V7_STORIES_FIELD] = [ref for ref in listed if ref in held]
        removed += [ref for ref in listed if ref not in held]
    return out, removed


def _write(path: Path, data: dict[str, Any]) -> None:
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def main(argv: list[str] | None = None, repo_root: Path | None = None) -> int:
    ap = argparse.ArgumentParser(prog="flag-rule-baseline", description=__doc__.split("\n\n")[0])
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--stamp-v7", action="store_true", help="stamp the v7 Stories minted before 2026-12-24 once")
    g.add_argument("--prune", action="store_true", help="remove rows whose story no longer exists")
    args = ap.parse_args(argv)

    root = repo_root if repo_root is not None else REPO_ROOT
    path = root / flag_rule.BASELINE_REL
    if args.stamp_v7:
        try:
            data = flag_rule.read_baseline(root)
            if flag_rule.V7_STORIES_FIELD in data:
                print(f"refusing: {flag_rule.BASELINE_REL.as_posix()} holds the v7 list already -- it is stamped once")
                return 1
            stamped = stamp_v7(root, data)
        except flag_rule.FlagRuleError as exc:
            print(f"cannot stamp: {exc}")
            return 2
        _write(path, stamped)
        print(f"stamp-v7: {len(stamped[flag_rule.V7_STORIES_FIELD])} v7 Stories at {V7_SHA}")
        return 0

    try:
        data, removed = prune(root)
        current = data == flag_rule.read_baseline(root)
    except flag_rule.FlagRuleError as exc:
        print(exc)
        return 2
    if not current:
        _write(path, data)
    if not removed:
        print("prune: nothing to remove")
        return 0
    print(f"prune: removed {len(removed)} entr{'y' if len(removed) == 1 else 'ies'}")
    for entry in removed:
        print(f"  - {entry}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
