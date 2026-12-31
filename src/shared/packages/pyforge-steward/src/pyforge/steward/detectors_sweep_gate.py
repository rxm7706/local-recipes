"""Story 241.3: the repo-scope detector sweep behind ``pyforge.steward.gate.detectors_sweep``.

The switch is read from ``origin/main`` (the pull request's base in CI). A missing
or unreadable switch reads on. Off records the skipped sweep and exits 0. On, the
sweep's own exit code stands: a finding or a detector that could not run fails CI.
"""

from __future__ import annotations

import json
import os
import sys
from collections.abc import Callable, Mapping
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from pyforge.core.flags import current_environment
from pyforge.core.process import PosixProcess, ProcessError

FLAG_KEY = "pyforge.steward.gate.detectors_sweep"
GATE_NAME = "detectors_sweep"
FLAGS_REL = Path("src") / "platform" / "config" / "flags.json"
OVERLAYS_REL = Path("src") / "platform" / "config" / "flag-overlays.json"
ORIGIN_MAIN = "refs/remotes/origin/main"
_OFF = "off"


@dataclass(frozen=True)
class StepVerdict:
    ok: bool
    exit_code: int
    skipped: bool
    record: str


def _git_env() -> dict[str, str]:
    return {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}


def _git(repo: Path, *args: str) -> str | None:
    try:
        done = PosixProcess().run(["git", *args], cwd=repo, env=_git_env())
    except ProcessError:
        return None
    if done.returncode != 0:
        return None
    return done.stdout


def _repo_root(repo: Path | None) -> Path:
    if repo is not None:
        return Path(repo)
    cwd = Path.cwd()
    for parent in (cwd, *cwd.parents):
        if (parent / ".git").exists():
            return parent
    return cwd


def source_ref(repo: Path, environ: Mapping[str, str] | None = None) -> str:
    env = os.environ if environ is None else environ
    if env.get("GITHUB_EVENT_NAME") == "pull_request":
        base = (env.get("GITHUB_BASE_SHA") or "").strip()
        if base and _git(repo, "rev-parse", "-q", "--verify", f"{base}^{{commit}}"):
            return base
        base_ref = (env.get("GITHUB_BASE_REF") or "main").strip() or "main"
        remote = f"refs/remotes/origin/{base_ref}"
        if _git(repo, "rev-parse", "-q", "--verify", f"{remote}^{{commit}}"):
            return remote
    return ORIGIN_MAIN


def _show(repo: Path, ref: str, rel: Path) -> str | None:
    return _git(repo, "show", f"{ref}:{rel.as_posix()}")


def _compose(payload: dict[str, Any], overlays: object) -> dict[str, Any]:
    if not isinstance(overlays, dict):
        return payload
    named = overlays.get(current_environment())
    flags = payload.get("flags")
    if not isinstance(named, dict) or not isinstance(flags, dict):
        return payload
    composed = json.loads(json.dumps(payload))
    composed_flags = composed["flags"]
    for key, variant in named.items():
        entry = composed_flags.get(key)
        if isinstance(entry, dict) and isinstance(variant, str):
            entry["defaultVariant"] = variant
    return composed


def enabled(*, repo: Path | None = None) -> bool:
    """True when the detectors-sweep gate is on. Missing or unreadable reads on."""
    root = _repo_root(repo)
    ref = source_ref(root)
    text = _show(root, ref, FLAGS_REL)
    if text is None:
        return True
    try:
        payload = json.loads(text)
    except json.JSONDecodeError:
        return True
    if not isinstance(payload, dict):
        return True
    overlays_text = _show(root, ref, OVERLAYS_REL)
    if overlays_text is not None:
        try:
            payload = _compose(payload, json.loads(overlays_text))
        except json.JSONDecodeError:
            pass
    flags = payload.get("flags")
    if not isinstance(flags, dict) or FLAG_KEY not in flags:
        return True
    entry = flags[FLAG_KEY]
    if not isinstance(entry, Mapping):
        return True
    variant = entry.get("defaultVariant")
    if variant == _OFF:
        return False
    return True


def skip_sweep(*, repo: Path | None = None, force_on: bool | None = None) -> StepVerdict:
    on = enabled(repo=repo) if force_on is None else force_on
    if on:
        return StepVerdict(True, 0, False, "")
    record = f"skipped {GATE_NAME}: switch off"
    return StepVerdict(True, 0, True, record)


def run_ci_step(
    *,
    sweep: Callable[[], int] | None = None,
    repo: Path | None = None,
    force_on: bool | None = None,
) -> StepVerdict:
    skipped = skip_sweep(repo=repo, force_on=force_on)
    if skipped.skipped:
        return skipped
    code = sweep() if sweep is not None else _run_sweep(repo)
    if code == 0:
        return StepVerdict(True, 0, False, "detectors sweep passed")
    return StepVerdict(False, code if code != 0 else 1, False, f"detectors sweep failed (exit {code})")


def _run_sweep(repo: Path | None) -> int:
    root = _repo_root(repo)
    script = root / "scripts" / "detectors.py"
    try:
        done = PosixProcess().run(
            [sys.executable, str(script), "--scope", "repo", "--jobs", "auto"],
            cwd=root,
        )
    except ProcessError:
        return 2
    return int(done.returncode)


def main(argv: list[str] | None = None) -> int:
    del argv
    verdict = run_ci_step()
    stream = sys.stdout if verdict.ok else sys.stderr
    print(verdict.record, file=stream)
    return verdict.exit_code


if __name__ == "__main__":
    raise SystemExit(main())
