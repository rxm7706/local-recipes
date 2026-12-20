#!/usr/bin/env python3
"""Every BMAD override renders against its v7 skill, and the disposition table accounts for it (steward Story
164.2, STEWRD-CAP-192).

    pixi run -e pyforge-guild bmad-override-check     # python scripts/bmad_override_check.py [--project-root .]

Rules, each finding one line ``FINDING <file>: <key, row or -> : <what is wrong>``:

- ``check``: for every ``_bmad/custom/<skill>.toml`` and ``<skill>.user.toml`` (not ``config`` or ``rules``), the
  skill is installed, found by name in ``.agents/skills/``, ``.claude/skills/`` or ``.devin/skills/`` (a link is
  followed), and the ``bmad`` skill's own ``scripts/resolve_customization.py --check`` (v7's validator of an
  override against the skill's ``customize.toml``) reports no error; each error names its file and key.
- ``render``: a skill that passes ``check`` and has a ``workflow.md`` renders with the ``bmad`` skill's
  ``scripts/render_skill.py``; a ``HALT`` is a finding naming the workflow file. The snapshot lands under
  ``_bmad/render/``, which setup's ``_bmad/render/.gitignore`` keeps out of git.
- ``disposition``: every row of ``docs/governance/bmad-override-dispositions.toml`` has a unique ``id``, a
  ``subject`` and a ``rule``, and names either an override (``override``, a file that exists, and ``key``, a dotted
  key it sets; ``item``, when given, the ``id`` or ``code`` of an entry of that array) or a reason it ends (``reason``
  and ``owner``, who carries what replaces it), never both, never neither. Every tracked-shape override (not
  ``.user``) is named by at least one row.

Both v7 tools run with this interpreter, without isolated mode (they import their sibling scripts), and with
``--no-workspace``, so only this checkout's ``_bmad/`` is read. A tool that exits without its report (a traceback)
is a could-not-run, never a finding.

EXIT  0 clean · 1 findings · 2 could-not-run (no ``bmad`` skill, no table, an unreadable table or override, no
``_bmad/render/.gitignore``, or a tool that did not report)

Not a detector (``scripts/detectors.py`` reads ``DETECTOR``): steward Story 165.1 runs it in the upgrade gate.
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import tomllib
from pathlib import Path
from typing import Any

DETECTOR = None

EXIT_PASS, EXIT_FINDINGS, EXIT_COULD_NOT_RUN = 0, 1, 2
ROOT = Path(__file__).resolve().parent.parent
SKILL_ROOTS = (".agents/skills", ".claude/skills", ".devin/skills")
TABLE = "docs/governance/bmad-override-dispositions.toml"
CUSTOM = "_bmad/custom"
NOT_SKILL_LAYERS = frozenset({"config", "rules"})
RENDER_IGNORE = "_bmad/render/.gitignore"


class CouldNotRun(Exception):
    """A reason the check cannot judge."""


def find_skill(root: Path, name: str) -> Path | None:
    """The skill's folder by name in the skill roots; ``is_file`` follows a link."""
    for skill_root in SKILL_ROOTS:
        candidate = root / skill_root / name
        if (candidate / "SKILL.md").is_file():
            return candidate
    return None


def overrides(root: Path) -> dict[str, list[Path]]:
    """Each skill name with its override files in ``_bmad/custom/``, team layer first."""
    found: dict[str, list[Path]] = {}
    for path in sorted((root / CUSTOM).glob("*.toml")):
        stem = path.name[: -len(".toml")]
        name = stem[: -len(".user")] if stem.endswith(".user") else stem
        if name in NOT_SKILL_LAYERS:
            continue
        found.setdefault(name, []).append(path)
    for files in found.values():
        files.sort(key=lambda p: p.name.endswith(".user.toml"))
    return found


def _rel(root: Path, path: str | Path) -> str:
    try:
        return Path(path).resolve().relative_to(root.resolve()).as_posix()
    except ValueError:
        return Path(path).as_posix()


def _tool(command: list[str], root: Path) -> subprocess.CompletedProcess[str]:
    env = {k: v for k, v in os.environ.items() if k != "PYTHONSAFEPATH"}
    return subprocess.run(command, cwd=root, capture_output=True, text=True, env=env, check=False)


def _last_line(text: str) -> str:
    lines = [line for line in text.strip().splitlines() if line.strip()]
    return lines[-1] if lines else "(no output)"


def check_skill(root: Path, bmad: Path, name: str, skill: Path) -> list[str]:
    """The ``--check`` errors for one skill, each ``<file>: <key>: <kind>``."""
    result = _tool([sys.executable, str(bmad / "scripts" / "resolve_customization.py"), "--check",
                    "--project-root", str(root), "--skill", str(skill), "--no-workspace"], root)
    try:
        report = json.loads(result.stdout)
        errors = report["errors"]
        ok = report["ok"]
    except (ValueError, KeyError, TypeError) as exc:
        raise CouldNotRun(
            f"resolve_customization.py --check for {name} exited {result.returncode} without a report: "
            f"{_last_line(result.stderr or result.stdout)}"
        ) from exc
    lines = [f"{_rel(root, e.get('file', '-'))}: {e.get('key') or '-'}: {e.get('kind', 'error')}" for e in errors]
    if not ok and not lines:
        raise CouldNotRun(f"resolve_customization.py --check for {name} failed and named no error")
    return lines


def render_skill(root: Path, bmad: Path, name: str, skill: Path) -> list[str]:
    """A render HALT for one skill, as one line naming its workflow file."""
    result = _tool([sys.executable, str(bmad / "scripts" / "render_skill.py"), "--project-root", str(root),
                    "--skill", str(skill), "--no-workspace"], root)
    if result.returncode == 0:
        return []
    first = result.stdout.splitlines()[0] if result.stdout else ""
    if result.returncode == 1 and first.startswith("HALT: "):
        message = first[len("HALT: "):].replace(str(root.resolve()) + "/", "").replace(str(root) + "/", "")
        return [f"{_rel(root, skill / 'workflow.md')}: -: render HALT: {message}"]
    raise CouldNotRun(f"render_skill.py for {name} exited {result.returncode}: {_last_line(result.stderr or first)}")


def _has_key(data: dict[str, Any], dotted: str) -> Any:
    current: Any = data
    for part in dotted.split("."):
        if not isinstance(current, dict) or part not in current:
            return None
        current = current[part]
    return current


def disposition_findings(root: Path, rows: list[dict[str, Any]], tracked: list[Path]) -> list[str]:
    """The table's own findings, each naming the table and the row, or the override no row names."""
    out: list[str] = []
    seen: set[str] = set()
    named: set[str] = set()
    for index, row in enumerate(rows, start=1):
        rid = str(row.get("id") or f"#{index}")
        where = f"{TABLE}: row {rid}"
        if rid in seen:
            out.append(f"{where}: the id is used twice")
            continue
        seen.add(rid)
        missing = [field for field in ("id", "subject", "rule") if not str(row.get(field, "")).strip()]
        if missing:
            out.append(f"{where}: has no {', '.join(missing)}")
        override, key = str(row.get("override", "")).strip(), str(row.get("key", "")).strip()
        reason, owner = str(row.get("reason", "")).strip(), str(row.get("owner", "")).strip()
        has_override, has_reason = bool(override or key), bool(reason or owner)
        if has_override and has_reason:
            out.append(f"{where}: names both an override and a reason")
            continue
        if not has_override and not has_reason:
            out.append(f"{where}: names neither an override (override and key) nor a reason (reason and owner)")
            continue
        if has_reason:
            if not reason:
                out.append(f"{where}: names an owner without its reason")
            elif not owner:
                out.append(f"{where}: names a reason without its owner")
            continue
        if not key:
            out.append(f"{where}: names an override without its key")
            continue
        if not override:
            out.append(f"{where}: names a key without its override")
            continue
        path = root / override
        if not path.is_file():
            out.append(f"{where}: {override} does not exist")
            continue
        named.add(path.resolve().as_posix())
        try:
            data = tomllib.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc:
            raise CouldNotRun(f"{override} cannot be read: {exc}") from exc
        value = _has_key(data, key)
        if value is None:
            out.append(f"{where}: {override} has no key {key}")
            continue
        item = str(row.get("item", "")).strip()
        if item and not (isinstance(value, list) and any(
            isinstance(entry, dict) and item in (entry.get("id"), entry.get("code")) for entry in value
        )):
            out.append(f"{where}: {override} has no {key} entry {item}")
    for path in tracked:
        if path.resolve().as_posix() not in named:
            out.append(f"{_rel(root, path)}: -: no disposition row names this override")
    return out


def run(root: Path) -> tuple[list[str], str]:
    bmad = find_skill(root, "bmad")
    if bmad is None:
        raise CouldNotRun(f"no `bmad` skill under {', '.join(SKILL_ROOTS)}")
    try:
        rows = tomllib.loads((root / TABLE).read_text(encoding="utf-8")).get("row", [])
    except (OSError, ValueError) as exc:
        raise CouldNotRun(f"{TABLE} cannot be read: {exc}") from exc
    if not (root / RENDER_IGNORE).is_file():
        raise CouldNotRun(f"{RENDER_IGNORE} is missing: run `pixi run -e pyforge-guild bmad-setup` first, so "
                          "render snapshots stay out of git")
    found = overrides(root)
    findings: list[str] = []
    files = rendered = 0
    for name, paths in found.items():
        files += len(paths)
        skill = find_skill(root, name)
        if skill is None:
            findings.extend(f"{_rel(root, p)}: -: no installed skill named {name}" for p in paths)
            continue
        errors = check_skill(root, bmad, name, skill)
        findings.extend(errors)
        if not errors and (skill / "workflow.md").is_file():
            findings.extend(render_skill(root, bmad, name, skill))
            rendered += 1
    tracked = [p for paths in found.values() for p in paths if not p.name.endswith(".user.toml")]
    findings.extend(disposition_findings(root, rows, tracked))
    plural = "" if files == 1 else "s"
    rows_plural = "" if len(rows) == 1 else "s"
    summary = f"{files} override{plural} checked, {rendered} rendered, {len(rows)} disposition row{rows_plural}"
    return findings, summary


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--project-root", type=Path, default=ROOT)
    args = parser.parse_args(argv)
    root = args.project_root.resolve()
    try:
        findings, summary = run(root)
    except CouldNotRun as exc:
        print(f"[bmad-override-check] could-not-run -- {exc}", flush=True)
        return EXIT_COULD_NOT_RUN
    for line in findings:
        print(f"FINDING {line}", flush=True)
    if findings:
        print(f"[bmad-override-check] {len(findings)} finding(s); {summary}", flush=True)
        return EXIT_FINDINGS
    print(f"[bmad-override-check] clean: {summary}", flush=True)
    return EXIT_PASS


if __name__ == "__main__":
    sys.exit(main())
