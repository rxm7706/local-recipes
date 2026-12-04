#!/usr/bin/env python3
"""The edge of the `estate` solve-group: every environment outside it has a row with a reason and an owner.

steward Story 159.5 (spec-pyforge-steward CAP-189). The outside set is derived from pixi.toml, never kept by hand:
`docs/foundry/solve-group-edge.yaml` carries one row per outside environment with the reason it stays out, its owner
and, where one exists, the upstream row in `docs/foundry/upstream-todos.yaml`. This check fails on an environment
outside the group with no row, a row that names an environment inside it, a row whose `group` is not the
environment's own solve-group, a row with no reason or no owner, and an `upstream` id that upstream-todos.yaml does
not hold.

Exit codes: 0 the edge list matches, 1 a finding, 2 a file could not be read.
"""

from __future__ import annotations

import argparse
import sys
import tomllib
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent

DETECTOR = {"scope": "repo"}
EDGE_REL = Path("docs/foundry/solve-group-edge.yaml")
UPSTREAM_REL = Path("docs/foundry/upstream-todos.yaml")


def env_groups(manifest: dict) -> dict[str, str | None]:
    """``{environment: its solve-group or None}``."""
    out: dict[str, str | None] = {}
    for env, spec in manifest.get("environments", {}).items():
        out[env] = spec.get("solve-group") if isinstance(spec, dict) else None
    return out


def edge_findings(manifest: dict, edge: dict, upstream_ids: set[str]) -> list[str]:
    group = edge.get("group")
    rows = edge.get("outside") or []
    groups = env_groups(manifest)
    findings: list[str] = []
    if not isinstance(group, str) or not group:
        return ["the edge file names no `group`"]
    outside = {env for env, g in groups.items() if g != group}
    named: dict[str, dict] = {}
    for row in rows:
        if not isinstance(row, dict) or not isinstance(row.get("env"), str):
            findings.append(f"a row without an `env`: {row!r}")
            continue
        env = row["env"]
        if env in named:
            findings.append(f"{env}: two rows")
        named[env] = row
        if env not in groups:
            findings.append(f"{env}: a row for an environment pixi.toml does not define")
            continue
        if env not in outside:
            findings.append(f"{env}: a row for an environment inside `{group}`")
        if row.get("group") != groups[env]:
            findings.append(f"{env}: the row says group {row.get('group')!r}, pixi.toml says {groups[env]!r}")
        for key in ("reason", "owner"):
            if not isinstance(row.get(key), str) or not row[key].strip():
                findings.append(f"{env}: the row has no {key}")
        upstream = row.get("upstream")
        if upstream is not None and upstream not in upstream_ids:
            findings.append(f"{env}: upstream {upstream!r} is not a row of {UPSTREAM_REL}")
    for env in sorted(outside - set(named)):
        findings.append(f"{env}: outside `{group}` with no row (give its reason and owner, or put it in the group)")
    return findings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--manifest", type=Path, default=REPO_ROOT / "pixi.toml")
    parser.add_argument("--edge", type=Path, default=REPO_ROOT / EDGE_REL)
    parser.add_argument("--upstream", type=Path, default=REPO_ROOT / UPSTREAM_REL)
    args = parser.parse_args(argv)
    try:
        import yaml

        manifest = tomllib.loads(args.manifest.read_text(encoding="utf-8"))
        edge = yaml.safe_load(args.edge.read_text(encoding="utf-8")) or {}
        upstream = yaml.safe_load(args.upstream.read_text(encoding="utf-8")) or {}
    except (OSError, ImportError, tomllib.TOMLDecodeError, ValueError) as exc:
        print(f"solve-group-edge: could not read an input: {exc}", file=sys.stderr)
        return 2
    upstream_ids = {item.get("id") for item in upstream.get("items", []) if isinstance(item, dict)}
    findings = edge_findings(manifest, edge if isinstance(edge, dict) else {}, upstream_ids)
    if findings:
        for finding in findings:
            print(f"solve-group-edge: {finding}")
        return 1
    count = len(edge.get("outside") or [])
    print(f"solve-group-edge: ok -- {count} environments outside `{edge['group']}`, each with a reason and an owner")
    return 0


if __name__ == "__main__":
    sys.exit(main())
