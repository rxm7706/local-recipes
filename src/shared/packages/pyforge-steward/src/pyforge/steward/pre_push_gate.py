"""Story 241.4: the pre-push hook behind ``pyforge.steward.gate.pre_push``.

The switch is read from ``origin/main``. A missing or unreadable switch reads on.
On, ``PYFORGE_PREFLIGHT=off|touched|full`` chooses the hook's action, ``touched``
when unset. ``PYFORGE_PREFLIGHT_SKIP=1`` is an alias of ``off``. Off, the hook
runs as before: full unless ``PYFORGE_PREFLIGHT_SCOPE`` is set.
"""

from __future__ import annotations

import json
import os
from collections.abc import Mapping
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from pyforge.core.flags import current_environment
from pyforge.core.process import PosixProcess, ProcessError

FLAG_KEY = "pyforge.steward.gate.pre_push"
GATE_NAME = "pre_push"
FLAGS_REL = Path("src") / "platform" / "config" / "flags.json"
OVERLAYS_REL = Path("src") / "platform" / "config" / "flag-overlays.json"
ORIGIN_MAIN = "refs/remotes/origin/main"
SWITCH_ENV = "PYFORGE_PREFLIGHT"
SCOPE_ENV = "PYFORGE_PREFLIGHT_SCOPE"
SKIP_ENV = "PYFORGE_PREFLIGHT_SKIP"
SKIP_REASON_ENV = "PYFORGE_PREFLIGHT_SKIP_REASON"
VALUES = ("off", "touched", "full")
_OFF = "off"
_NO_REASON = "no reason given"


@dataclass(frozen=True)
class HookDecision:
    action: str
    scope: str
    reason: str
    message: str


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
    """True when the pre-push gate is on. Missing or unreadable reads on."""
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


def _skip_reason(env: Mapping[str, str]) -> str:
    return env.get(SKIP_REASON_ENV) or _NO_REASON


def hook_decision(
    *,
    repo: Path | None = None,
    environ: Mapping[str, str] | None = None,
) -> HookDecision:
    env = os.environ if environ is None else environ
    if env.get(SKIP_ENV) == "1":
        reason = _skip_reason(env)
        return HookDecision("skip", "", reason, "PYFORGE_PREFLIGHT_SKIP=1")
    if not enabled(repo=repo):
        scope = env.get(SCOPE_ENV) or "full"
        return HookDecision("legacy", scope, "", "gate off")
    raw = env.get(SWITCH_ENV)
    if raw is None or raw == "":
        return HookDecision("run", "touched", "", "PYFORGE_PREFLIGHT unset")
    if raw == "off":
        reason = _skip_reason(env)
        return HookDecision("skip", "", reason, "PYFORGE_PREFLIGHT=off")
    if raw in ("touched", "full"):
        return HookDecision("run", raw, "", f"PYFORGE_PREFLIGHT={raw}")
    named = ", ".join(VALUES)
    return HookDecision(
        "refuse",
        "",
        "",
        f"PYFORGE_PREFLIGHT={raw!r} is not one of {named}",
    )


def main(argv: list[str] | None = None) -> int:
    del argv
    decision = hook_decision()
    print(f"{decision.action}\t{decision.scope}\t{decision.reason}\t{decision.message}")
    if decision.action == "refuse":
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
