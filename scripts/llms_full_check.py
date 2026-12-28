#!/usr/bin/env python3
"""llms-full-check — detect drift between pixi.toml and docs/reference/library-llms-full.md.

The catalog (docs/reference/library-llms-full.md) is an LLM-authored derivative of
pixi.toml. This detector is the cheap, deterministic half of the
detector/reconciler loop (same pattern as bmad_drift_check.py):

  undocumented-dep  active dependency in pixi.toml never mentioned in the catalog
  ghost-entry       versioned catalog entry whose package left pixi.toml
  floor-drift       catalog version floor incompatible with the manifest spec

Reconciler: the regeneration prompt in the catalog's header (an LLM rewrite);
this script never edits either file.

Every `pyforge-*` station also carries a SECOND manifest -- its own
`src/shared/packages/pyforge-<station>/pixi.toml` `[package.run-dependencies]` table,
the one `pixi-build-python` actually builds the station's conda package from. Root
`pixi.toml` doesn't need to re-declare a station's run-dep to make it resolve (the
built package carries its own), so that manifest is a second, un-mirrored source of
"active" deps this detector must also read (`spec-library-catalog-manifest-sync`
CAP-2, 2026-09-12) -- otherwise a station could add a real run-dep there, never
mirror or document it, and this check would stay green.

Deliberately unchecked (regeneration territory, not detection): commented-out
deps vs the catalog's "explicitly NOT available" section, env-membership prose,
capability text.

Exit codes: 0 clean, 1 drift found, 2 missing input file.
"""
from __future__ import annotations

# Registry declaration — see scripts/detectors.py. `repo`: reads tracked files only.
DETECTOR = {"scope": "repo"}

import argparse
import json
import re
import sys
import tomllib
from datetime import date
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
MANIFEST = REPO_ROOT / "pixi.toml"
CATALOG = REPO_ROOT / "docs" / "reference" / "library-llms-full.md"
STATION_MANIFESTS = sorted((REPO_ROOT / "src" / "shared" / "packages").glob("pyforge-*/pixi.toml"))

# A catalog entry is "- **name** (spec)" on a bullet line; "a / b" name lists
# share one spec. Prose bolds like "**pandera** (schemas)" are excluded by
# requiring the spec to start version-ish (digit, comparison op, or *).
ENTRY_RE = re.compile(r"\*\*([A-Za-z0-9_.@ /-]+?)\*\* \(([^)]*)\)")
SPEC_OK_RE = re.compile(r"^\s*[><=~^*\d]")
NAME_RE = re.compile(r"[a-z0-9][a-z0-9_.-]*$")
VERSION_RE = re.compile(r"\d+(?:\.\d+)*")


def manifest_deps(manifest: dict) -> dict[str, set[str]]:
    """name -> set of version-spec strings, from every *dependencies table
    ([dependencies], feature deps, pypi-dependencies, target tables)."""
    deps: dict[str, set[str]] = {}

    def walk(node: object) -> None:
        if not isinstance(node, dict):
            return
        for key, value in node.items():
            if key.endswith("dependencies") and isinstance(value, dict):
                for name, spec in value.items():
                    if isinstance(spec, dict):  # {version = "...", extras = [...]}
                        spec = str(spec.get("version", "*"))
                    deps.setdefault(name, set()).add(str(spec))
            elif isinstance(value, dict):
                walk(value)

    walk(manifest)
    return deps


def station_run_deps() -> dict[str, set[str]]:
    """name -> set of version-spec strings, from every pyforge-* station's own
    pixi.toml [package.run-dependencies] table (STATION_MANIFESTS) -- the
    manifest pixi-build-python actually builds that station's conda package
    from, invisible to a root-pixi.toml-only walk. Each [package.extra-dependencies.<group>]
    counts too: an extra is part of what the package installs (atlas Story 33.3)."""
    deps: dict[str, set[str]] = {}
    for manifest_path in STATION_MANIFESTS:
        package = tomllib.loads(manifest_path.read_text()).get("package", {})
        tables = [package.get("run-dependencies", {}), *package.get("extra-dependencies", {}).values()]
        for name, spec in (item for table in tables for item in table.items()):
            if isinstance(spec, dict):  # {path = "..."} path deps
                spec = str(spec.get("version", "*"))
            deps.setdefault(name, set()).add(str(spec))
    return deps


def first_version(spec: str) -> str | None:
    m = VERSION_RE.search(spec or "")
    return m.group(0) if m else None


def versions_compatible(doc: str | None, live: str | None) -> bool:
    """Component-wise prefix match in either direction, so an abbreviated doc
    floor stays valid ('5.2' ~ '5.2.15', '21' ~ '21.0.0') but a real bump
    trips ('0.76.0' !~ '0.77.0')."""
    if doc is None or live is None:
        return True
    a, b = doc.split("."), live.split(".")
    n = min(len(a), len(b))
    return a[:n] == b[:n]


def catalog_entries(text: str) -> set[tuple[str, str]]:
    """(name, spec) for every well-formed versioned entry on bullet lines."""
    entries: set[tuple[str, str]] = set()
    for line in text.splitlines():
        if not line.lstrip().startswith("- "):
            continue
        for match in ENTRY_RE.finditer(line):
            spec = match.group(2)
            if not SPEC_OK_RE.match(spec):
                continue
            for name in match.group(1).split("/"):
                name = name.strip()
                if NAME_RE.match(name):
                    entries.add((name, spec))
    return entries


def mentioned(name: str, text: str) -> bool:
    return re.search(
        rf"(?<![A-Za-z0-9_-]){re.escape(name)}(?![A-Za-z0-9_-])", text, re.IGNORECASE
    ) is not None


def run(
    *,
    manifest_path: Path | None = None,
    catalog_path: Path | None = None,
    catalog_text: str | None = None,
) -> tuple[list[dict], dict]:
    manifest = manifest_path or MANIFEST
    catalog = catalog_path or CATALOG
    deps = manifest_deps(tomllib.loads(manifest.read_text()))
    for name, specs in station_run_deps().items():
        deps.setdefault(name, set()).update(specs)
    text = catalog_text if catalog_text is not None else catalog.read_text()

    findings: list[dict] = []
    for name in sorted(deps):
        if not mentioned(name, text):
            findings.append({
                "kind": "undocumented-dep", "name": name,
                "detail": f"active in pixi.toml ({', '.join(sorted(deps[name]))}) "
                          "but never mentioned in the catalog"})

    entries = sorted(catalog_entries(text))
    for name, spec in entries:
        if name not in deps:
            findings.append({
                "kind": "ghost-entry", "name": name,
                "detail": f"catalog documents it ({spec}) but it is not an "
                          "active pixi.toml dependency"})
            continue
        doc_v = first_version(spec)
        if doc_v is None:
            continue
        if not any(versions_compatible(doc_v, first_version(s)) for s in deps[name]):
            findings.append({
                "kind": "floor-drift", "name": name,
                "detail": f"catalog says ({spec}) but pixi.toml pins "
                          f"{', '.join(sorted(deps[name]))}"})

    return findings, {"manifest_deps": len(deps), "catalog_entries": len(entries)}


def _preferred_floor(specs: set[str]) -> str:
    """Pick the manifest floor token to write into the catalog row."""
    versions = sorted({first_version(s) for s in specs if first_version(s)}, key=lambda v: [int(x) for x in v.split(".")])
    if not versions:
        return "*"
    return versions[-1]


def _rewrite_catalog_floor(line: str, name: str, new_floor: str) -> str:
    """Rewrite the version token for ``name`` on one bullet line, if present."""
    if not line.lstrip().startswith("- "):
        return line
    for match in ENTRY_RE.finditer(line):
        spec = match.group(2)
        if not SPEC_OK_RE.match(spec):
            continue
        names = [n.strip() for n in match.group(1).split("/")]
        if name not in names:
            continue
        old = match.group(0)
        op = ">=" if spec.lstrip().startswith(">=") else ">="
        new_spec = f"{op}{new_floor}"
        if "," in spec or ";" in spec:
            # keep trailing channel / inline notes after the first version token
            tail = spec.split(",", 1)[1] if "," in spec else spec.split(";", 1)[1]
            new_spec = f"{new_spec}, {tail.lstrip()}" if "," in spec else f"{new_spec}; {tail.lstrip()}"
        new = old.replace(f"({spec})", f"({new_spec})", 1)
        return line.replace(old, new, 1)
    return line


def _replace_header_floor_clause(text: str, *, today: date) -> str:
    command = "`python scripts/llms_full_check.py --fix-floors`"
    replacement = (
        f"> Version-floor re-sync: run {command} (deterministic; {today.isoformat()}). "
        "Prose stays hand-written; undocumenteds and ghosts still require a human."
    )
    lines = text.splitlines()
    out: list[str] = []
    skipping = False
    for line in lines:
        if line.startswith("## To regenerate"):
            skipping = True
            if not any(replacement in x for x in out):
                out.append(replacement)
            continue
        if skipping:
            if line.startswith("## ") or line.startswith("**Staleness detector:**"):
                skipping = False
            else:
                continue
        out.append(line)
    if not any(replacement in x for x in out):
        # insert before staleness block if present
        inserted = False
        final: list[str] = []
        for line in out:
            if not inserted and line.startswith("**Staleness detector:**"):
                final.append(replacement)
                inserted = True
            final.append(line)
        out = final if inserted else [replacement, *out]
    return "\n".join(out) + ("\n" if text.endswith("\n") else "")


def fix_floors(*, manifest_path: Path | None = None, catalog_path: Path | None = None, today: date | None = None) -> int:
    """Rewrite floor-drift rows in the catalog; leave other finding kinds untouched."""
    manifest = manifest_path or MANIFEST
    catalog = catalog_path or CATALOG
    today = today or date.today()
    text = catalog.read_text(encoding="utf-8")
    findings, _stats = run(manifest_path=manifest, catalog_path=catalog, catalog_text=text)
    floor = [f for f in findings if f["kind"] == "floor-drift"]
    if not floor:
        return 0
    deps = manifest_deps(tomllib.loads(manifest.read_text()))
    for name, specs in station_run_deps().items():
        deps.setdefault(name, set()).update(specs)
    lines = text.splitlines()
    for item in floor:
        name = item["name"]
        new_floor = _preferred_floor(deps[name])
        lines = [_rewrite_catalog_floor(line, name, new_floor) for line in lines]
    new_text = "\n".join(lines) + ("\n" if text.endswith("\n") else "")
    new_text = _replace_header_floor_clause(new_text, today=today)
    catalog.write_text(new_text, encoding="utf-8")
    remaining, _ = run(manifest_path=manifest, catalog_path=catalog)
    return len(remaining)


def main() -> int:
    parser = argparse.ArgumentParser(
        prog="llms-full-check",
        description="Detect drift between pixi.toml and docs/reference/library-llms-full.md "
                    "(the library catalog). Exits 1 on drift.")
    parser.add_argument("--json", action="store_true", help="machine-readable output")
    parser.add_argument(
        "--fix-floors",
        action="store_true",
        help="rewrite version floors for existing catalog rows from pixi.toml (Story 100.3)",
    )
    args = parser.parse_args()

    for path in (MANIFEST, CATALOG):
        if not path.exists():
            print(f"missing {path}", file=sys.stderr)
            return 2

    if args.fix_floors:
        remaining = fix_floors()
        if remaining:
            print(f"llms-full-check --fix-floors: {remaining} finding(s) remain after floor sync", file=sys.stderr)
            return 1
        print("llms-full-check --fix-floors: floor drift cleared")
        return 0

    findings, stats = run()
    if args.json:
        print(json.dumps({"stats": stats, "findings": findings}, indent=2))
        return 1 if findings else 0

    print(f"llms-full-check: {stats['manifest_deps']} active deps in pixi.toml | "
          f"{stats['catalog_entries']} versioned entries in {CATALOG.name}\n")
    if not findings:
        print("  clean — catalog covers every active dependency; no ghost entries "
              "or floor drift.")
        return 0
    by_kind: dict[str, list[dict]] = {}
    for f in findings:
        by_kind.setdefault(f["kind"], []).append(f)
    for kind, items in sorted(by_kind.items()):
        print(f"  {kind} ({len(items)}):")
        for f in items:
            print(f"    - {f['name']}: {f['detail']}")
    print(f"\nDRIFT: {len(findings)} finding(s). Reconcile by regenerating the "
          "catalog (prompt in its header), then re-run.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
