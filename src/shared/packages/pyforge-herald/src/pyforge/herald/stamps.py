"""Provenance sidecars for every derived deck artifact (Story 23.3; the shape since
herald Story 67.5, spec-pyforge-herald CAP-33 as amended 2026-11-28).

Each derived trio and export file carries ``<artifact-path>.stamp.json`` beside it,
naming what it was made from and with what::

    {"inputs": {"<repo path>": "<sha256 hex>", ...},
     "tools": {"<tool>": "<version>", ...}}

* ``inputs`` -- the hash of each input's bytes, keyed by its repository path; the
  shape ``scripts/deck_currency.py`` judges (its ``input-hash`` rule).
* ``tools`` -- the versions of the tools that derived it (``refresh.tool_versions``).

The stamp names no commit, no etag, no time and no working-tree state: it changes only
when an input or a tool version does, so ``write_stamp`` on unchanged inputs writes
nothing and a refresh of an unchanged deck adds nothing to git. A stamp written before
herald's adversarial review of 2026-11-28 may still carry ``uncommitted`` (the inputs
left uncommitted at derive time, a field that never cleared once they were committed):
it still reads, the field is never written again, and the next write of that stamp
drops it. A stamp of the retired shape (``tree``, ``etag``, ``derived_at``) still
reads, as a ``legacy`` stamp recording no input hash: it is never current, so the next
refresh re-derives its artifact and rewrites it.

Every failure (an input that is missing, unreadable or outside the repository, a
refused write, a corrupt sidecar) raises ``errors.HeraldError`` naming what failed,
this package's AD-6 discipline -- never a raw ``OSError`` leak.
"""

from __future__ import annotations

import hashlib
import json
from collections.abc import Iterable, Mapping
from dataclasses import dataclass, field
from pathlib import Path

from pyforge.core.atomic_write import atomic_write_text

from . import errors

_LEGACY_FIELDS = frozenset({"tree", "etag", "derived_at"})
_FIELDS = frozenset({"inputs", "tools"})
_RETIRED_FIELDS = frozenset({"uncommitted"})
"""Read from a stamp written before 2026-11-28's review, never written."""


@dataclass(frozen=True)
class Stamp:
    """One artifact's provenance record: its inputs' hashes by repository path and the
    tool versions that derived it. ``uncommitted`` is the retired field an older stamp
    may still carry (never written; the next write drops it). ``legacy`` marks a stamp
    of the retired tree/etag shape, which records no input."""

    inputs: Mapping[str, str]
    tools: Mapping[str, str]
    uncommitted: tuple[str, ...] = ()
    legacy: bool = field(default=False)


def _stamp_path(artifact_path: Path) -> Path:
    """``<artifact-path>.stamp.json`` -- appended to the full original filename (never
    a suffix swap), so ``foo.pptx`` stamps as ``foo.pptx.stamp.json``."""
    return artifact_path.with_name(artifact_path.name + ".stamp.json")


def _rel(repo_root: Path, path: Path) -> str:
    try:
        return Path(path).resolve().relative_to(Path(repo_root).resolve()).as_posix()
    except ValueError as exc:
        raise errors.HeraldError(f"stamp input {path} is not inside the repository {repo_root}") from exc


def hash_inputs(repo_root: Path, inputs: Iterable[Path]) -> dict[str, str]:
    """Each input's ``sha256`` hex digest, keyed by its repository path (posix)."""
    hashed: dict[str, str] = {}
    for path in inputs:
        rel = _rel(repo_root, path)
        try:
            hashed[rel] = hashlib.sha256(Path(path).read_bytes()).hexdigest()
        except OSError as exc:
            raise errors.HeraldError(f"stamp input {rel} could not be read: {exc}") from exc
    return dict(sorted(hashed.items()))


def write_stamp(
    artifact_path: Path,
    *,
    repo_root: Path,
    slug: str,
    inputs: Iterable[Path],
    tools: Mapping[str, str],
) -> bool:
    """Write ``<artifact_path>.stamp.json`` naming ``inputs``' hashes and ``tools``, and
    return whether it wrote: a stamp already recording the same hashes and tools is
    left as it is, unless it still carries the retired ``uncommitted`` field. ``slug``
    names the deck the artifact belongs to. Writes atomically
    (``pyforge.core.atomic_write_text``), like every other write in this package.

    Raises ``errors.HeraldError`` naming what failed when an input cannot be hashed,
    the existing sidecar is corrupt, or the filesystem refuses the write."""
    artifact_path = Path(artifact_path)
    repo_root = Path(repo_root)
    hashed = hash_inputs(repo_root, inputs)
    if not hashed:
        raise errors.HeraldError(f"cannot stamp {artifact_path.name} ({slug}): a derived file names at least one input")
    tool_map = {str(k): str(v) for k, v in sorted(tools.items())}
    existing = read_stamp(artifact_path)
    if (
        existing is not None
        and not existing.legacy
        and not existing.uncommitted
        and dict(existing.inputs) == hashed
        and dict(existing.tools) == tool_map
    ):
        return False
    payload: dict[str, object] = {"inputs": hashed, "tools": tool_map}
    stamp_path = _stamp_path(artifact_path)
    try:
        atomic_write_text(stamp_path, json.dumps(payload, indent=2, sort_keys=True) + "\n")
    except (OSError, ValueError) as exc:
        raise errors.HeraldError(f"could not write stamp {stamp_path}: {exc}") from exc
    return True


def _string_map(document: dict, key: str, stamp_path: Path) -> dict[str, str]:
    value = document[key]
    if not isinstance(value, dict) or not all(isinstance(k, str) and isinstance(v, str) for k, v in value.items()):
        raise errors.HeraldError(f"stamp {stamp_path} field {key!r} must map strings to strings")
    return dict(value)


def read_stamp(artifact_path: Path) -> Stamp | None:
    """``artifact_path``'s stamp, or ``None`` when no sidecar exists yet.

    Raises ``errors.HeraldError`` naming the stamp path when it exists but is not valid
    JSON, does not hold a JSON object, lacks ``inputs`` or ``tools``, carries a field
    beyond ``inputs``/``tools`` and the retired ``uncommitted`` (an unknown field is a typo
    or a newer schema, never silently ignored) or a field of the wrong type -- a present-but-corrupt
    stamp is corruption, not "no stamp yet". A stamp of the retired shape (``tree``
    with ``etag`` and ``derived_at``) reads as ``legacy``, recording no input."""
    stamp_path = _stamp_path(Path(artifact_path))
    try:
        text = stamp_path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return None
    except (OSError, UnicodeDecodeError) as exc:
        raise errors.HeraldError(f"stamp {stamp_path} could not be read: {exc}") from exc
    try:
        document = json.loads(text)
    except json.JSONDecodeError as exc:
        raise errors.HeraldError(f"stamp {stamp_path} is not valid JSON: {exc}") from exc
    if not isinstance(document, dict):
        raise errors.HeraldError(f"stamp {stamp_path} does not hold a JSON object at its top level")
    keys = set(document)
    if "tree" in keys and keys <= _LEGACY_FIELDS:
        return Stamp(inputs={}, tools={}, legacy=True)
    missing = sorted({"inputs", "tools"} - keys)
    if missing:
        raise errors.HeraldError(f"stamp {stamp_path} is missing field(s) {', '.join(missing)}")
    unknown = sorted(keys - _FIELDS - _RETIRED_FIELDS)
    if unknown:
        raise errors.HeraldError(f"stamp {stamp_path} carries unknown field(s) {', '.join(map(repr, unknown))}")
    uncommitted = document.get("uncommitted", [])
    if not isinstance(uncommitted, list) or not all(isinstance(item, str) for item in uncommitted):
        raise errors.HeraldError(f"stamp {stamp_path} field 'uncommitted' must be a list of strings")
    return Stamp(
        inputs=_string_map(document, "inputs", stamp_path),
        tools=_string_map(document, "tools", stamp_path),
        uncommitted=tuple(uncommitted),
    )


def is_current(artifact_path: Path, *, repo_root: Path, inputs: Iterable[Path], tools: Mapping[str, str]) -> bool:
    """Whether ``artifact_path`` exists and its stamp records ``inputs``' current hashes
    and exactly ``tools``: a derive of it would change nothing. A legacy stamp, a
    missing stamp or a missing artifact is never current."""
    artifact_path = Path(artifact_path)
    if not artifact_path.is_file():
        return False
    stamp = read_stamp(artifact_path)
    if stamp is None or stamp.legacy:
        return False
    try:
        hashed = hash_inputs(repo_root, inputs)
    except errors.HeraldError:
        return False
    return dict(stamp.inputs) == hashed and dict(stamp.tools) == {str(k): str(v) for k, v in tools.items()}
