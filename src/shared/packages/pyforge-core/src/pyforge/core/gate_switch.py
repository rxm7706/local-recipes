"""Stdlib-only origin/main gate-switch reader (Story 245.1, STEWRD-CAP-222).

Pre-commit, the session hook, and coverage-gate jobs cannot import
``pyforge.core.gate_flags``, which uses ``pyforge.core.process`` and
``pyforge.core.flags``. This module reads the same switches with the standard
library alone: ``origin/main``, or the pull request's base in CI, including
``HEAD^1`` when a depth-2 checkout has no ``origin/main``. A missing or
unreadable switch reads on.
"""

from __future__ import annotations

import json
import os
import subprocess
import tomllib
from collections.abc import Mapping
from pathlib import Path
from typing import Any

GATE_FLAGS_FLAG = "pyforge.steward.gate_flags"
ORIGIN_MAIN = "refs/remotes/origin/main"
_REGISTRY_REL = Path("scripts") / "gate_flags.toml"
_FLAGS_REL = Path("src") / "platform" / "config" / "flags.json"
_OVERLAYS_REL = Path("src") / "platform" / "config" / "flag-overlays.json"
_ON = "on"
_OFF = "off"
_SWITCHES = frozenset({_ON, _OFF})
_DEFAULT_ENVIRONMENT = "dev"
_ENV_ENVIRONMENT = "PYFORGE_ENVIRONMENT"
_PARKED_CHECKS = frozenset(
    {
        "story-status",
        "loop_stall_check",
        "index_freshness_check",
        "missing_preserve_check",
        "bmad_loop_baseline_drift_check",
    }
)
_SKIPS: list[str] = []


def source_ref(repo: Path, environ: Mapping[str, str] | None = None) -> str:
    """The commit or full ref the reader takes switches from."""
    env = os.environ if environ is None else environ
    if env.get("GITHUB_EVENT_NAME") == "pull_request":
        base = (env.get("GITHUB_BASE_SHA") or "").strip()
        if base and _rev_parse(repo, base):
            return base
        base_ref = (env.get("GITHUB_BASE_REF") or "main").strip() or "main"
        remote = f"refs/remotes/origin/{base_ref}"
        if _rev_parse(repo, remote):
            return remote
        parent = _git(repo, "rev-parse", "-q", "--verify", "HEAD^1^{commit}")
        if parent:
            return parent.strip()
    return ORIGIN_MAIN


def read_gate(name: str, *, repo: Path | None = None) -> bool:
    """True when gate ``name`` is on. Missing or unreadable reads on."""
    root = _repo_root(repo)
    if not _gate_flags_enabled(root):
        return True
    key = _key_for(name, root)
    if key is None:
        return True
    payload = _tree_at_source(root)
    if payload is None:
        return True
    flags = payload.get("flags")
    if not isinstance(flags, dict) or key not in flags:
        return True
    entry = flags[key]
    if not isinstance(entry, Mapping):
        return True
    variant = entry.get("defaultVariant")
    if not isinstance(variant, str) or variant not in _SWITCHES:
        return True
    return variant == _ON


def skip_script_if_off(name: str, *, repo: Path | None = None) -> int | None:
    """Print the skip and return 0 when ``name`` is off; otherwise ``None``."""
    if name in _PARKED_CHECKS and os.environ.get("PYTEST_CURRENT_TEST"):
        return None
    if read_gate(name, repo=repo):
        return None
    record = f"skipped {name}: switch off"
    _SKIPS.append(record)
    print(record)
    return 0


def _repo_root(repo: Path | None) -> Path:
    if repo is not None:
        return Path(repo)
    cwd = Path.cwd()
    for parent in (cwd, *cwd.parents):
        if (parent / ".git").exists():
            return parent
    return cwd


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
    except OSError, UnicodeDecodeError:
        return None
    if done.returncode != 0:
        return None
    return done.stdout


def _rev_parse(repo: Path, rev: str) -> bool:
    return _git(repo, "rev-parse", "-q", "--verify", f"{rev}^{{commit}}") is not None


def _show(repo: Path, ref: str, rel: Path) -> str | None:
    return _git(repo, "show", f"{ref}:{rel.as_posix()}")


def _gate_flags_enabled(repo: Path) -> bool:
    payload = _tree_at_source(repo)
    if payload is None:
        return True
    flags = payload.get("flags")
    if not isinstance(flags, dict) or GATE_FLAGS_FLAG not in flags:
        return True
    entry = flags[GATE_FLAGS_FLAG]
    if not isinstance(entry, Mapping):
        return True
    variant = entry.get("defaultVariant")
    if not isinstance(variant, str) or variant not in _SWITCHES:
        return True
    return variant == _ON


def _key_for(name: str, repo: Path) -> str | None:
    path = repo / _REGISTRY_REL
    try:
        payload = tomllib.loads(path.read_text(encoding="utf-8"))
    except OSError, tomllib.TOMLDecodeError, UnicodeDecodeError:
        shown = _show(repo, source_ref(repo), _REGISTRY_REL)
        if shown is None:
            return None
        try:
            payload = tomllib.loads(shown)
        except tomllib.TOMLDecodeError:
            return None
    rows = payload.get("gate")
    if not isinstance(rows, list):
        return None
    for row in rows:
        if isinstance(row, dict) and row.get("name") == name:
            key = row.get("key")
            return key if isinstance(key, str) and key else None
    return None


def _tree_at_source(repo: Path) -> dict[str, Any] | None:
    ref = source_ref(repo)
    text = _show(repo, ref, _FLAGS_REL)
    if text is None:
        return None
    try:
        payload = json.loads(text)
    except json.JSONDecodeError:
        return None
    if not isinstance(payload, dict):
        return None
    overlays_text = _show(repo, ref, _OVERLAYS_REL)
    if overlays_text is None:
        return payload
    try:
        overlays = json.loads(overlays_text)
    except json.JSONDecodeError:
        return payload
    return _compose(payload, overlays)


def _compose(payload: dict[str, Any], overlays: object) -> dict[str, Any]:
    if not isinstance(overlays, dict):
        return payload
    environment = os.environ.get(_ENV_ENVIRONMENT) or _DEFAULT_ENVIRONMENT
    named = overlays.get(environment)
    flags = payload.get("flags")
    if not isinstance(named, dict) or not isinstance(flags, dict):
        return payload
    loaded = json.loads(json.dumps(payload))
    if not isinstance(loaded, dict):
        return payload
    composed: dict[str, Any] = loaded
    composed_flags = composed["flags"]
    for key, variant in named.items():
        entry = composed_flags.get(key)
        if isinstance(entry, dict) and isinstance(variant, str):
            entry["defaultVariant"] = variant
    return composed
