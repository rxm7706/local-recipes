"""Story 72.1: one Astro build per key per test run; each test reads its own copy of the output.

Not a test module. ``pages_astro.astro_build`` and ``test_agent_surface_and_changes``'s builds go through
:func:`run_cached_build`."""

from __future__ import annotations

import fcntl
import hashlib
import json
import os
import re
import shutil
import subprocess
from collections.abc import Callable
from pathlib import Path

from pages_astro import build_site_dir

#: Substituted for this worker's repository-copy root in keys, so two workers with the same inputs share a key.
_TREE_PLACEHOLDER = "{HERALD_BUILD_TREE}"
#: Substituted for the ``--outDir`` path in the argv part of a key.
_OUT_PLACEHOLDER = "{HERALD_BUILD_OUT}"

#: Environment names dropped from the key (pytest / coverage worker state).
_ENV_IGNORE = frozenset({"PYTEST_CURRENT_TEST", "PYTEST_XDIST_WORKER"})
#: Named path inputs: keyed by a digest of what they name, never by the per-test path string.
_CONTENT_KEYED_ENV = frozenset({"HERALD_PAGES_REPO_ROOT", "PAGES_BUILD_INPUTS_DIR"})
#: Every path-valued variable the build helpers may set. A helper that sets another fails
#: ``test_build_helpers_path_env_registry`` in ``test_build_cache.py``.
PATH_VALUED_BUILD_ENV = frozenset({"HERALD_PAGES_REPO_ROOT", "PAGES_BUILD_INPUTS_DIR"})

_NODE_IMPORT = re.compile(r"--import=(\S+)")

#: Directories omitted from the build-tree digest (written by builds or install).
_TREE_SKIP = frozenset({"node_modules", "dist", ".astro", "public", "build"})

_CACHE_ROOT_ENV = "HERALD_BUILD_CACHE_ROOT"
_LOG_NAME = "build-cache.log"
_META_NAME = "meta.json"


def _cov_ignored(name: str) -> bool:
    return name in _ENV_IGNORE or name.startswith("COV_CORE_")


def _cache_root() -> Path | None:
    raw = os.environ.get(_CACHE_ROOT_ENV)
    return Path(raw) if raw else None


def _log_line(kind: str, key: str) -> None:
    root = _cache_root()
    if root is None:
        return
    with (_log_path(root)).open("a", encoding="utf-8") as log:
        log.write(f"{kind} key={key}\n")


def _log_path(root: Path) -> Path:
    return root / _LOG_NAME


def build_log_counts() -> tuple[int, int]:
    """How many ``build`` and ``hit`` lines the cache logged this run."""
    root = _cache_root()
    if root is None or not _log_path(root).is_file():
        return 0, 0
    builds = hits = 0
    for line in _log_path(root).read_text(encoding="utf-8").splitlines():
        if line.startswith("build key="):
            builds += 1
        elif line.startswith("hit key="):
            hits += 1
    return builds, hits


def _tree_root() -> Path:
    return build_site_dir().parent


def _neutralize_text(text: str, tree: Path, out: Path) -> str:
    text = text.replace(str(tree), _TREE_PLACEHOLDER)
    text = text.replace(str(out), _OUT_PLACEHOLDER)
    return text


def _digest_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _digest_tree(root: Path) -> str | None:
    if not root.is_dir():
        return None
    digest = hashlib.sha256()
    for path in sorted(p for p in root.rglob("*") if p.is_file()):
        rel = path.relative_to(root)
        if _TREE_SKIP.intersection(rel.parts):
            continue
        digest.update(rel.as_posix().encode("utf-8"))
        digest.update(b"\0")
        digest.update(path.read_bytes())
        digest.update(b"\0")
    return digest.hexdigest()


def _digest_path_input(path: Path) -> str | None:
    if not path.exists():
        return None
    if path.is_file():
        return _digest_file(path)
    return _digest_tree(path)


def _import_path_from_options(value: str) -> Path | None:
    match = _NODE_IMPORT.search(value)
    if not match:
        return None
    raw = match.group(1)
    if raw.startswith("file://"):
        from urllib.parse import unquote, urlparse

        parsed = urlparse(raw)
        return Path(unquote(parsed.path))
    return Path(raw)


def _node_options_key(value: str) -> str | None:
    import_path = _import_path_from_options(value)
    if import_path is None:
        return value
    if import_path.is_file():
        return f"--import={_digest_file(import_path)}"
    return None


def _env_part(env: dict[str, str], *, out: Path) -> dict[str, str] | None:
    tree = _tree_root()
    keyed: dict[str, str] = {}
    for name in sorted(env):
        if _cov_ignored(name):
            continue
        value = env[name]
        if name in _CONTENT_KEYED_ENV:
            digest = _digest_path_input(Path(value))
            if digest is None:
                return None
            keyed[name] = digest
            continue
        if name == "NODE_OPTIONS":
            normalized = _node_options_key(value)
            if normalized is None:
                return None
            keyed[name] = normalized
            continue
        keyed[name] = _neutralize_text(value, tree, out)
    return keyed


def build_key(env: dict[str, str], argv: list[str], *, out: Path) -> str | None:
    """The cache key for a build, or ``None`` when the key cannot be computed."""
    tree = _tree_root()
    env_slice = _env_part(env, out=out)
    if env_slice is None:
        return None
    argv_key: list[str] = []
    skip_next = False
    for part in argv:
        if skip_next:
            argv_key.append(_OUT_PLACEHOLDER)
            skip_next = False
            continue
        if part == "--outDir":
            argv_key.append(part)
            skip_next = True
            continue
        argv_key.append(_neutralize_text(part, tree, out))
    tree_digest = _digest_tree(build_site_dir())
    if tree_digest is None:
        return None
    payload = json.dumps({"env": env_slice, "argv": argv_key, "tree": tree_digest}, sort_keys=True)
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def _entry_dir(root: Path, key: str) -> Path:
    return root / key


def _replace_dir(dest: Path, source: Path) -> None:
    if dest.exists():
        shutil.rmtree(dest)
    shutil.copytree(source, dest)


def _apply_hit(entry: Path, out: Path) -> subprocess.CompletedProcess[str]:
    meta = json.loads((entry / _META_NAME).read_text(encoding="utf-8"))
    site = build_site_dir()
    if out.exists():
        shutil.rmtree(out)
    shutil.copytree(entry / "out", out)
    for name in ("public", "build"):
        _replace_dir(site / name, entry / name)
    return subprocess.CompletedProcess(
        args=meta.get("argv", []),
        returncode=int(meta["returncode"]),
        stdout=meta.get("stdout", ""),
        stderr=meta.get("stderr", ""),
    )


def _store_hit(entry: Path, out: Path, done: subprocess.CompletedProcess[str], argv: list[str]) -> None:
    site = build_site_dir()
    entry.mkdir(parents=True, exist_ok=True)
    if (entry / "out").exists():
        shutil.rmtree(entry / "out")
    shutil.copytree(out, entry / "out")
    for name in ("public", "build"):
        src = site / name
        if src.is_dir():
            _replace_dir(entry / name, src)
        else:
            (entry / name).mkdir(exist_ok=True)
    (entry / _META_NAME).write_text(
        json.dumps(
            {
                "returncode": done.returncode,
                "stdout": done.stdout,
                "stderr": done.stderr,
                "argv": argv,
            },
            sort_keys=True,
        ),
        encoding="utf-8",
    )


def run_cached_build(
    run: Callable[[], subprocess.CompletedProcess[str]],
    *,
    env: dict[str, str],
    argv: list[str],
    out: Path,
) -> subprocess.CompletedProcess[str]:
    """Run ``run()`` once per key, copying stored output (and ``public/`` / ``build/`` side effects) on later hits."""
    root = _cache_root()
    key = build_key(env, argv, out=out)
    if root is None or key is None:
        return run()

    entry = _entry_dir(root, key)
    lock_path = root / f"{key}.lock"
    lock_path.parent.mkdir(parents=True, exist_ok=True)
    with lock_path.open("wb") as lock_file:
        fcntl.flock(lock_file.fileno(), fcntl.LOCK_EX)
        if (entry / _META_NAME).is_file():
            _log_line("hit", key)
            return _apply_hit(entry, out)
        done = run()
        if done.returncode != 0:
            return done
        _store_hit(entry, out, done, argv)
        _log_line("build", key)
        return done
