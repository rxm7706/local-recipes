"""Story 117.52: prove-row fixture git histories, built once per run and copied per test.

``PROVE_ROW_REPO_CACHE_ROOT`` comes from ``tests/conftest.py`` (one directory for every xdist worker). Without it every
repository is built from scratch under ``tmp_path``.

A cached repository is keyed by a digest of the builder's inputs (the literal file map, row ids and ledger location).
The template is stored as a git directory; each test receives a ``git clone --local`` copy so config, identity, gpgsign,
``hooksPath`` and ``refs/remotes/origin/main`` stay what a fresh build would leave on the copy.
"""

from __future__ import annotations

import fcntl
import hashlib
import json
import shutil
import subprocess
from collections.abc import Callable, Mapping, Sequence
from contextlib import contextmanager
from pathlib import Path

CACHE_ROOT_ENV = "PROVE_ROW_REPO_CACHE_ROOT"
_META = "meta.json"
_TEMPLATE = "template.git"
_LOCK = "repo-cache.lock"


def cache_root() -> Path | None:
    raw = __import__("os").environ.get(CACHE_ROOT_ENV)
    return Path(raw) if raw else None


def _digest_key(files: Mapping[str, str | None], rows: Sequence[str], *, location: str) -> str:
    digest = hashlib.sha256()
    for rel in sorted(files):
        digest.update(rel.encode())
        digest.update(b"\0")
        text = files[rel]
        digest.update(b"\xff" if text is None else text.encode())
        digest.update(b"\0")
    digest.update(location.encode())
    digest.update(b"\0")
    for ident in sorted(rows):
        digest.update(ident.encode())
        digest.update(b"\0")
    return digest.hexdigest()


@contextmanager
def _with_lock(root: Path):
    lock_path = root / _LOCK
    lock_path.parent.mkdir(parents=True, exist_ok=True)
    lock = lock_path.open("w", encoding="utf-8")
    try:
        fcntl.flock(lock, fcntl.LOCK_EX)
        yield
    finally:
        fcntl.flock(lock, fcntl.LOCK_UN)
        lock.close()


def fetch_or_build(
    *,
    files: Mapping[str, str | None],
    rows: Sequence[str],
    location: str,
    build: Callable[[], tuple[Path, dict]],
) -> tuple[Path, dict]:
    """Return ``(template_repo_path, meta)`` for this key; ``build()`` creates the repo when the key is missing."""
    root = cache_root()
    if root is None:
        return build()

    key = _digest_key(files, rows, location=location)
    entry = root / key
    template = entry / _TEMPLATE
    meta_path = entry / _META
    with _with_lock(root):
        if template.is_dir() and meta_path.is_file():
            return template, json.loads(meta_path.read_text(encoding="utf-8"))
        if entry.exists():
            shutil.rmtree(entry)
        entry.mkdir(parents=True)
        repo, meta = build()
        shutil.move(str(repo), str(template))
        meta_path.write_text(json.dumps(meta), encoding="utf-8")
        return template, meta


def clone_for_test(template: Path, dest: Path) -> None:
    """A per-test copy of ``template``; removes any prior ``dest``."""
    if dest.exists():
        shutil.rmtree(dest)
    dest.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["git", "clone", "--local", str(template), str(dest)], check=True, capture_output=True)
