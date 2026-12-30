"""DOCTOR-CAP-124 (Story 96.4): one binary on/off switch per gate, read from main.

The story flag ``pyforge.doctor.gate_flag_reader`` turns the reader on. While it
is off, every gate runs as before. Gate switches live in the one flag tree and
are mapped by ``scripts/gate_flags.toml``. The reader takes those switches from
``refs/remotes/origin/main``, or from the pull request's base in CI. A missing
or unreadable switch reads on. A present value other than ``on`` or ``off``
fails validation. Workflow triggers (``pull_request``, ``push``, ``schedule``)
are not flag values.
"""

from __future__ import annotations

import json
import os
import tomllib
from collections.abc import Iterator, Mapping
from contextlib import contextmanager
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from pyforge.core.errors import PyforgeError
from pyforge.core.flags import current_environment, read_boolean

from pyforge.doctor.cli_bridge import CliBridgeError, run_git

GATE_FLAG_READER_FLAG = "pyforge.doctor.gate_flag_reader"
REGISTRY_REL = Path("scripts") / "gate_flags.toml"
FLAGS_REL = Path("src") / "platform" / "config" / "flags.json"
OVERLAYS_REL = Path("src") / "platform" / "config" / "flag-overlays.json"
ORIGIN_MAIN = "refs/remotes/origin/main"
_ON = "on"
_OFF = "off"
_SWITCHES = frozenset({_ON, _OFF})

_FORCED_ON: set[str] = set()
_SKIPS: list[str] = []


class GateSwitchError(PyforgeError, ValueError):
    """A gate switch holds a value other than ``on`` or ``off``."""


@dataclass(frozen=True)
class GateApply:
    """The outcome of consulting one gate switch."""

    skipped: bool
    exit_code: int | None
    record: str


def gate_flag_reader_enabled(*, flags_path=None) -> bool:
    """True when ``pyforge.doctor.gate_flag_reader`` renders ON."""
    return read_boolean(GATE_FLAG_READER_FLAG, default=False, flags_path=flags_path)


def validate_switch(value: object) -> str:
    """Return ``on`` or ``off``; any other value fails validation."""
    if value not in _SWITCHES:
        raise GateSwitchError(f"gate switch {value!r} is not on or off")
    return str(value)


def recorded_skips() -> tuple[str, ...]:
    """Skip records from this process, oldest first."""
    return tuple(_SKIPS)


def reset_skips() -> None:
    """Clear recorded skips (tests)."""
    _SKIPS.clear()


@contextmanager
def force_gate_on(name: str) -> Iterator[None]:
    """Force ``name`` on for the duration of a fixture test."""
    _FORCED_ON.add(name)
    try:
        yield
    finally:
        _FORCED_ON.discard(name)


def read_gate(name: str, *, repo: Path | None = None) -> bool:
    """True when gate ``name`` is on. Missing or unreadable reads on."""
    if name in _FORCED_ON:
        return True
    if not gate_flag_reader_enabled():
        return True
    root = _repo_root(repo)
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
    try:
        rendered = validate_switch(variant)
    except GateSwitchError:
        raise
    return rendered == _ON


def apply_gate(name: str, *, repo: Path | None = None) -> GateApply:
    """Skip and exit 0 when the gate is off; otherwise leave the caller to run it."""
    if read_gate(name, repo=repo):
        return GateApply(skipped=False, exit_code=None, record="")
    record = f"skipped {name}: switch off"
    _SKIPS.append(record)
    return GateApply(skipped=True, exit_code=0, record=record)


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
    return ORIGIN_MAIN


def _repo_root(repo: Path | None) -> Path:
    if repo is not None:
        return Path(repo)
    cwd = Path.cwd()
    for parent in (cwd, *cwd.parents):
        if (parent / ".git").exists():
            return parent
    return cwd


def _git(repo: Path, *args: str) -> str | None:
    """``git`` stdout, or ``None`` on any failure. Routes through ``cli_bridge.run_git`` (AD-5)."""
    try:
        return run_git(repo, list(args))
    except CliBridgeError, UnicodeDecodeError:
        return None


def _rev_parse(repo: Path, rev: str) -> bool:
    return _git(repo, "rev-parse", "-q", "--verify", f"{rev}^{{commit}}") is not None


def _show(repo: Path, ref: str, rel: Path) -> str | None:
    return _git(repo, "show", f"{ref}:{rel.as_posix()}")


def _key_for(name: str, repo: Path) -> str | None:
    path = repo / REGISTRY_REL
    try:
        payload = tomllib.loads(path.read_text(encoding="utf-8"))
    except OSError, tomllib.TOMLDecodeError, UnicodeDecodeError:
        shown = _show(repo, source_ref(repo), REGISTRY_REL)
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
    text = _show(repo, ref, FLAGS_REL)
    if text is None:
        return None
    try:
        payload = json.loads(text)
    except json.JSONDecodeError:
        return None
    if not isinstance(payload, dict):
        return None
    overlays_text = _show(repo, ref, OVERLAYS_REL)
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
    environment = current_environment()
    named = overlays.get(environment)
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
