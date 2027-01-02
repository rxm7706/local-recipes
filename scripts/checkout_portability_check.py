#!/usr/bin/env python3
"""Story 211.10 (STEWRD-REQ-90): refuse a tracked path whose part holds a colon.

Standard library only, so a Windows runner can run this with no extra environment.
The switch ``pyforge.steward.gate.checkout_portability_check`` is read from
``origin/main`` through ``pyforge.core.gate_switch``. WHILE that switch is off,
the check skips, records the skip and exits 0. IF git's index cannot be read,
exit 2. Story 211.2 later extends this same check with its other rules.
"""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

# Registry declaration — see scripts/detectors.py. `repo`: reads git's index of tracked paths.
DETECTOR = {"scope": "repo"}

ROOT = Path(__file__).resolve().parent.parent
FLAG_KEY = "pyforge.steward.gate.checkout_portability_check"
GATE_NAME = "checkout_portability_check"
EXIT_OK = 0
EXIT_FINDING = 1
EXIT_CANNOT_JUDGE = 2


def _git_env() -> dict[str, str]:
    return {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}


def _git(repo: Path, *args: str) -> str | None:
    try:
        done = subprocess.run(
            ["git", *args],
            cwd=repo,
            capture_output=True,
            text=True,
            check=False,
            env=_git_env(),
        )
    except OSError:
        return None
    if done.returncode != 0:
        return None
    return done.stdout


def _repo_root(cwd: Path) -> Path | None:
    text = _git(cwd, "rev-parse", "--show-toplevel")
    if text is None:
        return None
    return Path(text.strip())


def _skip_if_off(repo: Path) -> int | None:
    """Read the origin/main switch through the stdlib gate_switch module."""
    import importlib.util

    switch = ROOT / "src" / "shared" / "packages" / "pyforge-core" / "src" / "pyforge" / "core" / "gate_switch.py"
    if not switch.is_file():
        return None
    spec = importlib.util.spec_from_file_location("pyforge_core_gate_switch", switch)
    if spec is None or spec.loader is None:
        return None
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    skip = getattr(module, "skip_script_if_off", None)
    if skip is None:
        return None
    return skip(GATE_NAME, repo=repo)


def colon_paths(listed: str) -> list[str]:
    found: list[str] = []
    for path in listed.splitlines():
        if not path:
            continue
        parts = path.replace("\\", "/").split("/")
        if any(":" in part for part in parts):
            found.append(path)
    return found


def main() -> int:
    repo = _repo_root(Path.cwd())
    if repo is None:
        print("[checkout-portability-check] cannot judge: git's index cannot be read")
        return EXIT_CANNOT_JUDGE
    skipped = _skip_if_off(repo)
    if skipped is not None:
        return skipped
    listed = _git(repo, "ls-files")
    if listed is None:
        print("[checkout-portability-check] cannot judge: git's index cannot be read")
        return EXIT_CANNOT_JUDGE
    found = colon_paths(listed)
    for path in found:
        print(path)
    if found:
        print("[checkout-portability-check] a tracked path holds a colon")
        return EXIT_FINDING
    return EXIT_OK


if __name__ == "__main__":
    sys.exit(main())
