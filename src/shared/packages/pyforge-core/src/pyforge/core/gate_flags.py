"""Origin/main gate-switch reader shared by every station (Story 245.1, STEWRD-CAP-222).

Stations cannot import ``pyforge.doctor``, so the reader lives in this leaf.
``pyforge.steward.gate_flags`` turns the reader on. While it is off, every gate
runs as it did on that Story's start. Gate switches live in the one flag tree
and are mapped by ``scripts/gate_flags.toml``. The reader takes those switches
from ``refs/remotes/origin/main``, or from the pull request's base in CI. On a
CI pull-request checkout, ``GITHUB_BASE_SHA`` wins when it names a commit;
otherwise ``origin/<GITHUB_BASE_REF>``; otherwise ``HEAD^1``, which a depth-2
checkout holds as the base tip. A missing or unreadable switch reads on. A
present value other than ``on`` or ``off`` fails validation. Workflow triggers
(``pull_request``, ``push``, ``schedule``) are not flag values.

Stdlib-only besides ``pyforge.core.process`` for git and ``pyforge.core.flags``
for the environment overlay. Imports no ``pyforge.<station>``.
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

from pyforge.core.cutover_root import ENV_FLAGS_PATH, resolve_flags_path
from pyforge.core.errors import PyforgeError
from pyforge.core.flags import current_environment, read_boolean
from pyforge.core.process import PosixProcess, ProcessError

#: The story flag that turns origin/main reads on. Default on. Permanent.
GATE_FLAGS_FLAG = "pyforge.steward.gate_flags"
#: Full ref the reader takes switches from outside a CI pull request.
ORIGIN_MAIN = "refs/remotes/origin/main"
_REGISTRY_REL = Path("scripts") / "gate_flags.toml"
_FLAGS_REL = Path("src") / "platform" / "config" / "flags.json"
_OVERLAYS_REL = Path("src") / "platform" / "config" / "flag-overlays.json"
_ON = "on"
_OFF = "off"
_SWITCHES = frozenset({_ON, _OFF})
_PROCESS = PosixProcess()
#: Parked-loop checks stay in the tree with switches off. Their own fixture
#: tests still invoke the script under pytest, so a pytest run keeps them on.
_PARKED_CHECKS = frozenset(
    {
        "story-status",
        "loop_stall_check",
        "index_freshness_check",
        "missing_preserve_check",
        "bmad_loop_baseline_drift_check",
    }
)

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


def validate_switch(value: object) -> str:
    """Return ``on`` or ``off``; any other value fails validation."""
    if value not in _SWITCHES:
        raise GateSwitchError(f"gate switch {value!r} is not on or off")
    return str(value)


def recorded_skips() -> tuple[str, ...]:
    """Skip records from this process, oldest first."""
    return tuple(_SKIPS)


def list_skipped() -> tuple[str, ...]:
    """Each skipped gate this process recorded, oldest first."""
    return recorded_skips()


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


def gate_flags_enabled(*, repo: Path | None = None) -> bool:
    """True when ``pyforge.steward.gate_flags`` is on at the source ref.

    A missing or unreadable key reads on (this Story's default).
    """
    root = _repo_root(repo)
    payload = _tree_at_source(root)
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


def read_gate(name: str, *, repo: Path | None = None) -> bool:
    """True when gate ``name`` is on. Missing or unreadable reads on."""
    if name in _FORCED_ON:
        return True
    if not gate_flags_enabled(repo=repo):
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
    rendered = validate_switch(variant)
    return rendered == _ON


def apply_gate(name: str, *, repo: Path | None = None) -> GateApply:
    """Skip and exit 0 when the gate is off; otherwise leave the caller to run it."""
    if read_gate(name, repo=repo):
        return GateApply(skipped=False, exit_code=None, record="")
    record = f"skipped {name}: switch off"
    _SKIPS.append(record)
    return GateApply(skipped=True, exit_code=0, record=record)


def gate_on(
    name: str,
    key: str,
    *,
    flags_path: Path | str | None = None,
    default: bool = True,
    repo: Path | None = None,
) -> bool:
    """True when gate ``name`` should run.

    A fixture that passes ``flags_path``, or that points ``PYFORGE_FLAGS_PATH``
    at a tree other than the checkout's flags.json, keeps that local tree.
    While the story flag is off, the start-of-Story ``read_boolean`` read
    stands. Otherwise the switch comes from origin/main.
    """
    override = _fixture_tree(flags_path, repo)
    if override is not None:
        return read_boolean(key, default=default, flags_path=override)
    if not gate_flags_enabled(repo=repo):
        return read_boolean(key, default=default, flags_path=flags_path)
    return read_gate(name, repo=repo)


def _fixture_tree(flags_path: Path | str | None, repo: Path | None) -> Path | None:
    """A fixture tree, or ``None`` when the read is the checkout's own flags.json."""
    del repo
    if flags_path is not None:
        return Path(flags_path)
    if not os.environ.get(ENV_FLAGS_PATH):
        return None
    return resolve_flags_path()


def skip_script_if_off(name: str, *, repo: Path | None = None) -> int | None:
    """Print the skip and return 0 when ``name`` is off; otherwise ``None``."""
    if name in _PARKED_CHECKS and os.environ.get("PYTEST_CURRENT_TEST"):
        return None
    applied = apply_gate(name, repo=repo)
    if not applied.skipped:
        return None
    print(applied.record)
    for row in list_skipped():
        if row != applied.record:
            print(row)
    return 0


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
        done = _PROCESS.run(["git", *args], cwd=repo, env=_git_env())
    except ProcessError, UnicodeDecodeError:
        return None
    if done.returncode != 0:
        return None
    return done.stdout


def _rev_parse(repo: Path, rev: str) -> bool:
    return _git(repo, "rev-parse", "-q", "--verify", f"{rev}^{{commit}}") is not None


def _show(repo: Path, ref: str, rel: Path) -> str | None:
    return _git(repo, "show", f"{ref}:{rel.as_posix()}")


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
    environment = current_environment()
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
