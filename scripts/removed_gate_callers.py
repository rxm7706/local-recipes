#!/usr/bin/env python3
"""Name leftover callers of a gate Story 246.1 removes (STEWRD-CAP-223).

A caller is a detectors-ci discovery row, any pixi task ``depends-on`` entry, a CI workflow
``run:`` step, or a platform-ci path trigger that still names a removed gate. Exit 0: none.
Exit 1: at least one, each named. Exit 2: the tree cannot be read.
"""

from __future__ import annotations

import sys
import tomllib
from pathlib import Path

REMOVED = (
    "scripts/platform_ci_test_requirements_check.py",
    "platform-ci-test-requirements-check",
    "platform_ci_test_requirements_check",
    "scripts/cap_citation_check.py",
    "cap-citation-check",
    "cap_citation_check",
    "scripts/older_skill_name_check.py",
    "older-skill-name-check",
    "older_skill_name_check",
    "docs-map-render-test",
    "docs-gen-test",
)


def _task_name(item: object) -> str:
    if isinstance(item, str):
        return item
    if isinstance(item, dict):
        return str(item.get("task", ""))
    return ""


def callers(root: Path) -> list[str]:
    found: list[str] = []
    pixi_path = root / "pixi.toml"
    if pixi_path.is_file():
        pixi = tomllib.loads(pixi_path.read_text(encoding="utf-8"))
        tasks = pixi.get("feature", {}).get("guild-tasks", {}).get("tasks", {})
        detectors_ci = str(tasks.get("detectors-ci", {}).get("cmd", ""))
        for marker in REMOVED:
            if marker in detectors_ci:
                found.append(f"pixi.toml: detectors-ci still names {marker}")
        for task_name, task in tasks.items():
            if not isinstance(task, dict):
                continue
            names = [_task_name(item) for item in task.get("depends-on", [])]
            for marker in REMOVED:
                if marker in names:
                    found.append(f"pixi.toml: {task_name} still depends on {marker}")
    workflows = root / ".github" / "workflows"
    if workflows.is_dir():
        for path in sorted(workflows.glob("*.yml")):
            text = path.read_text(encoding="utf-8")
            rel = path.relative_to(root).as_posix()
            for marker in REMOVED:
                if marker in text:
                    found.append(f"{rel}: still names {marker}")
    scripts = root / "scripts"
    if (scripts / "detectors.py").is_file():
        sys.path.insert(0, str(scripts))
        import detectors

        discovered, _gaps = detectors.discover()
        names = {row["name"] for row in discovered}
        for marker in (
            "platform_ci_test_requirements_check",
            "cap_citation_check",
            "older_skill_name_check",
        ):
            if marker in names:
                found.append(f"scripts/detectors.py: discover still runs {marker}")
    return found


def main(argv: list[str] | None = None) -> int:
    root = Path(__file__).resolve().parents[1]
    if argv:
        root = Path(argv[0])
    try:
        found = callers(root)
    except (OSError, tomllib.TOMLDecodeError) as exc:
        print(f"removed-gate-callers: cannot read: {exc}", file=sys.stderr)
        return 2
    for row in found:
        print(row)
    return 1 if found else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
