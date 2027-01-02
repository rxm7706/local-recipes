"""Story 72.1: herald's test builds, cached for one run by everything a build reads; each test reads its own copy.

Not a test module. ``pages_astro.astro_build`` and ``test_agent_surface_and_changes._astro`` hand their build to
:func:`run_cached_build`. The run's cache directory comes from ``HERALD_BUILD_CACHE_ROOT``, which ``tests/conftest.py``
sets (one directory for every xdist worker); without it every build runs.

A build's key is a digest of three parts:

- the child's environment, less :data:`ENV_IGNORE`. The named path inputs (:data:`PATH_VALUED_BUILD_ENV`) are keyed by
  a digest of what they name, and a ``NODE_OPTIONS`` ``--import=`` file by a digest of the file, never by the path, so
  two tests with the same inputs share a key; every other value is keyed literally. No other path is walked;
- the argv, less the ``--outDir`` value;
- a digest of this process's copy of ``docs-site/``, less what an install or a build writes there
  (:data:`SITE_SKIP`), so a key never depends on what ran before.

In every literal value, in the argv and in the stored streams, the root of this process's copy is a placeholder, so two
workers making the same build share a key. A value the key cannot read leaves the build uncached.
"""

from __future__ import annotations

import fcntl
import hashlib
import json
import os
import re
import shutil
import subprocess
from collections.abc import Callable, Mapping, Sequence
from pathlib import Path
from urllib.parse import unquote, urlparse

from pages_astro import DECK_FACTS_ROOT_ENV, build_site_dir

CACHE_ROOT_ENV = "HERALD_BUILD_CACHE_ROOT"
#: Left out of a key: pytest's and pytest-cov's per-worker and per-test state, the cache's own location and that of the
#: run's deck facts (Story 77.3), and each process's node compile cache (Story 73.1), which changes how fast node loads a
#: module, never what a build writes.
ENV_IGNORE = frozenset(
    {"PYTEST_CURRENT_TEST", "PYTEST_XDIST_WORKER", CACHE_ROOT_ENV, DECK_FACTS_ROOT_ENV, "NODE_COMPILE_CACHE"}
)
ENV_IGNORE_PREFIXES = ("COV_CORE_",)
#: Every path-valued variable the build helpers set; keyed by a digest of what it names.
PATH_VALUED_BUILD_ENV = frozenset({"HERALD_PAGES_REPO_ROOT", "PAGES_BUILD_INPUTS_DIR"})
#: Every other variable the build helpers set; keyed by its value.
LITERAL_BUILD_ENV = frozenset(
    {
        "PYFORGE_STATUS_PAGES",
        "PYFORGE_CI_SURFACES_TILE",
        "PYFORGE_DECK_HISTORY",
        "PYFORGE_GATE_ROADMAP",
        "SITE_URL",
        "PAGES_REUSE_RENDERED_DOCS",
    }
)
#: Top-level entries of the copy's ``docs-site/`` left out of the key: the install, and what builds write.
SITE_SKIP = frozenset({"node_modules", "dist", ".astro", "public", "build"})
#: The directories a build writes into this process's copy; a hit restores them as the build left them.
WRITTEN_DIRS = ("public", "build")
LOG_NAME = "build-cache.log"

_COPY = "{HERALD_BUILD_COPY}"
_OUT = "{HERALD_BUILD_OUT}"
_IMPORT = re.compile(r"--import=(\S+)")
_META = "meta.json"
_ABSENT = ".absent"


class UnregisteredPathInputError(AssertionError):
    """A build was handed a path the key would read only as a string (add it to ``PATH_VALUED_BUILD_ENV``)."""


def cache_root() -> Path | None:
    raw = os.environ.get(CACHE_ROOT_ENV)
    return Path(raw) if raw else None


def _log(kind: str, detail: str) -> None:
    root = cache_root()
    if root is None:
        return
    fd = os.open(root / LOG_NAME, os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o644)
    try:
        os.write(fd, f"{kind} {detail}\n".encode())
    finally:
        os.close(fd)


def log_counts(root: Path | None = None) -> dict[str, int]:
    """The cache log's lines by kind: ``build`` (Astro ran and its output is cached), ``hit`` (copied, Astro did not
    run), ``failed`` (Astro ran and failed; nothing cached) and ``uncached`` (Astro ran without the cache)."""
    root = root or cache_root()
    counts = {"build": 0, "hit": 0, "failed": 0, "uncached": 0}
    if root is None or not (root / LOG_NAME).is_file():
        return counts
    for line in (root / LOG_NAME).read_text(encoding="utf-8").splitlines():
        kind = line.split(" ", 1)[0]
        counts[kind] = counts.get(kind, 0) + 1
    return counts


def _copy_root() -> Path:
    return build_site_dir().parent


def _neutral(text: str) -> str:
    return text.replace(str(_copy_root()), _COPY)


def _stream_paths(env: Mapping[str, str], out: Path) -> list[tuple[str, str]]:
    """The asker's own paths a build's streams may name, each with its placeholder: the output, the named path inputs,
    then the copy's root."""
    pairs = [(_OUT, str(out))]
    pairs += [("{" + name + "}", env[name]) for name in sorted(PATH_VALUED_BUILD_ENV) if env.get(name)]
    return [*pairs, (_COPY, str(_copy_root()))]


def _neutral_stream(text: str, env: Mapping[str, str], out: Path) -> str:
    for placeholder, path in _stream_paths(env, out):
        text = text.replace(path, placeholder)
    return text


def _restore_stream(text: str, env: Mapping[str, str], out: Path) -> str:
    for placeholder, path in _stream_paths(env, out):
        text = text.replace(placeholder, path)
    return text


def _digest_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _link_target(link: Path, root: Path) -> str:
    """A link is keyed by where it resolves: relative to ``root`` inside it, else the resolved path."""
    target = Path(os.path.realpath(link))
    if target.is_relative_to(root.resolve()):
        return "root:" + target.relative_to(root.resolve()).as_posix()
    return _neutral(str(target))


def digest_tree(root: Path, *, skip: frozenset[str] = frozenset()) -> str | None:
    """A digest of ``root``: each directory's name, each file's name and contents, and each link's name and where it
    resolves (a linked directory is not walked). ``skip`` names top-level entries left out. ``None`` when an entry
    cannot be read or is neither a directory, a regular file nor a link (a pipe or a socket): when in doubt, build."""
    try:
        return _digest_tree(root, skip=skip)
    except OSError:
        return None


def _digest_tree(root: Path, *, skip: frozenset[str]) -> str | None:
    if not root.is_dir():
        return None
    digest = hashlib.sha256()
    for dirpath, dirnames, filenames in os.walk(root):
        here = Path(dirpath)
        if here == root:
            dirnames[:] = [name for name in dirnames if name not in skip]
            filenames = [name for name in filenames if name not in skip]
        dirnames.sort()
        for name in sorted([*dirnames, *filenames]):
            path = here / name
            rel = path.relative_to(root).as_posix()
            if path.is_symlink():
                entry = f"L {rel} {_link_target(path, root)}"
            elif path.is_dir():
                entry = f"D {rel}"
            elif path.is_file():
                entry = f"F {rel} {_digest_file(path)}"
            else:
                return None
            digest.update(entry.encode("utf-8") + b"\0")
    return digest.hexdigest()


def _digest_path_input(path: Path) -> str | None:
    if path.is_file():
        try:
            return _digest_file(path)
        except OSError:
            return None
    return digest_tree(path)


def _node_options(value: str) -> str | None:
    """``NODE_OPTIONS`` with each ``--import=`` file replaced by its digest; ``None`` when a file cannot be read."""
    parts = []
    for match in _IMPORT.finditer(value):
        raw = match.group(1)
        path = Path(unquote(urlparse(raw).path)) if raw.startswith("file://") else Path(raw)
        digest = _digest_path_input(path) if path.is_file() else None
        if digest is None:
            return None
        parts.append(digest)
    return _neutral(_IMPORT.sub("--import=<file>", value)) + "|" + ",".join(parts)


def _ignored(name: str) -> bool:
    return name in ENV_IGNORE or name.startswith(ENV_IGNORE_PREFIXES)


def unregistered_path_inputs(env: Mapping[str, str]) -> list[str]:
    """Variables a helper or a caller set (their value is not this process's own) that name an existing path but are
    not in :data:`PATH_VALUED_BUILD_ENV`: the key would read them as a string, so a file changed under one between
    two builds would give a stale hit."""
    return sorted(
        name
        for name, value in env.items()
        if not _ignored(name)
        and name not in PATH_VALUED_BUILD_ENV
        and name != "NODE_OPTIONS"
        and os.environ.get(name) != value
        and os.path.isabs(value)
        and os.path.exists(value)
    )


def build_key(env: Mapping[str, str], argv: Sequence[str]) -> str | None:
    """The cache key for a build, or ``None`` when a value it names cannot be read."""
    keyed: dict[str, str] = {}
    for name in sorted(env):
        if _ignored(name):
            continue
        value = env[name]
        if name in PATH_VALUED_BUILD_ENV:
            digest = _digest_path_input(Path(value))
        elif name == "NODE_OPTIONS":
            digest = _node_options(value)
        else:
            digest = _neutral(value)
        if digest is None:
            return None
        keyed[name] = digest
    args = list(argv)
    if "--outDir" in args:
        at = args.index("--outDir")
        args[at + 1 : at + 2] = [_OUT]
    tree = digest_tree(build_site_dir(), skip=SITE_SKIP)
    if tree is None:
        return None
    payload = json.dumps({"env": keyed, "argv": [_neutral(a) for a in args], "tree": tree}, sort_keys=True)
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def _replace_tree(dest: Path, source: Path) -> None:
    if dest.is_symlink() or dest.is_file():
        dest.unlink()
    elif dest.exists():
        shutil.rmtree(dest)
    shutil.copytree(source, dest, symlinks=True)


def _store(entry: Path, *, out: Path, env: Mapping[str, str], done: subprocess.CompletedProcess[str]) -> None:
    """Writes the entry; ``meta.json`` last, by rename, so an entry with one is whole."""
    if entry.exists():
        shutil.rmtree(entry)
    entry.mkdir(parents=True)
    shutil.copytree(out, entry / "out", symlinks=True)
    site = build_site_dir()
    for name in WRITTEN_DIRS:
        if (site / name).exists():
            shutil.copytree(site / name, entry / name, symlinks=True)
        else:
            (entry / (name + _ABSENT)).touch()
    meta = {
        "returncode": done.returncode,
        "stdout": _neutral_stream(done.stdout, env, out),
        "stderr": _neutral_stream(done.stderr, env, out),
    }
    (entry / (_META + ".tmp")).write_text(json.dumps(meta), encoding="utf-8")
    os.replace(entry / (_META + ".tmp"), entry / _META)


def _hit(entry: Path, *, out: Path, env: Mapping[str, str], argv: Sequence[str]) -> subprocess.CompletedProcess[str]:
    meta = json.loads((entry / _META).read_text(encoding="utf-8"))
    _replace_tree(out, entry / "out")
    site = build_site_dir()
    for name in WRITTEN_DIRS:
        if (entry / (name + _ABSENT)).exists():
            if (site / name).exists():
                shutil.rmtree(site / name)
        else:
            _replace_tree(site / name, entry / name)
    return subprocess.CompletedProcess(
        args=list(argv),
        returncode=int(meta["returncode"]),
        stdout=_restore_stream(meta["stdout"], env, out),
        stderr=_restore_stream(meta["stderr"], env, out),
    )


def run_cached_build(
    run: Callable[[], subprocess.CompletedProcess[str]],
    *,
    env: Mapping[str, str],
    argv: Sequence[str],
    out: Path,
) -> subprocess.CompletedProcess[str]:
    """``run()`` (the build of ``argv`` under ``env`` into ``out``) once per key in the run; a later build under the
    key copies the cached ``out`` into its own ``out``, restores this copy's ``public/`` and ``build/`` as the build
    left them, and returns the cached exit code and streams. The first build under a key holds a file lock until it is
    cached, so another asker waits and copies; a failed build caches nothing."""
    unregistered = unregistered_path_inputs(env)
    if unregistered:
        raise UnregisteredPathInputError(f"path-valued build variables not in PATH_VALUED_BUILD_ENV: {unregistered}")
    root = cache_root()
    key = build_key(env, argv) if root is not None else None
    if root is None or key is None:
        _log("uncached", "no-cache" if root is None else "unreadable-input")
        return _checked(run(), argv)
    entry = root / key
    if (entry / _META).is_file():
        _log("hit", key)
        return _hit(entry, out=out, env=env, argv=argv)
    with (root / f"{key}.lock").open("wb") as lock:
        fcntl.flock(lock.fileno(), fcntl.LOCK_EX)
        if (entry / _META).is_file():
            _log("hit", key)
            return _hit(entry, out=out, env=env, argv=argv)
        done = _checked(run(), argv)
        if done.returncode != 0:
            _log("failed", key)
            return done
        _store(entry, out=out, env=env, done=done)
        _log("build", key)
        return done


def _checked(done: subprocess.CompletedProcess[str], argv: Sequence[str]) -> subprocess.CompletedProcess[str]:
    if [str(a) for a in done.args] != [str(a) for a in argv]:
        raise AssertionError(f"the build ran {done.args!r}, not the argv its key names ({list(argv)!r})")
    return done
