"""Shared fixtures + the egress-deny harness (Story 1.2).

Herald's suite is offline by construction: an autouse fixture patches every
socket primitive an outbound call has to go through -- the three connect
paths (``socket.socket.connect``, ``socket.socket.connect_ex``,
``socket.create_connection``), the datagram path (``socket.socket.sendto``,
which needs no connect at all), and both resolvers
(``socket.getaddrinfo``, ``socket.gethostbyname``) -- so any accidental
network reach is a loud failure rather than a slow, flaky,
credential-dependent test.

The fixture also points the operator-role config file (``auth``'s
``DEFAULT_CONFIG_PATH``) at a path under ``tmp_path`` that does not exist,
so no test reads the developer's real ``~/.herald/config``.

Two deliberate differences from warden's harness
(``pyforge-warden/tests/conftest.py``), which patches at import time and
never unpatches:

* This one is a **fixture**, so the ``live_webhook`` marker carves a test
  out (``test_webhook_live_smoke.py`` binds a real loopback socket). Being a
  fixture also means ``monkeypatch`` restores the real primitives at
  teardown, so collecting this suite alongside another one cannot poison
  it.
* The denial error subclasses ``RuntimeError``, **not** ``OSError``: code
  that maps connection failures to a tidy "unreachable" error by catching
  ``OSError`` broadly would otherwise swallow the denial, and the escape
  hatch would look exactly like a passing test.

The ``live`` carve-out, the ``HERALD_DESIGN_CREDENTIALS`` guard and the
``FakeCaller``/``credentials_file`` fixtures retired with the Claude Design
transport (HERALD-CAP-4, HERALD-CAP-25; herald Story 67.3).
"""

from __future__ import annotations

import functools
import os
import re
import shutil
import socket
import tempfile
from collections.abc import Iterator
from pathlib import Path

import pytest

from pyforge.herald import auth


class NetworkDeniedError(RuntimeError):
    """Raised when a test attempts outbound network egress."""

    def __init__(self, primitive: str, destination: object) -> None:
        super().__init__(f"outbound network egress denied by the herald test harness: {primitive} -> {destination!r}")
        self.primitive = primitive
        self.destination = destination


def _denied_connect(self: socket.socket, address: object, *args: object) -> None:
    raise NetworkDeniedError("socket.socket.connect", address)


def _denied_connect_ex(self: socket.socket, address: object, *args: object) -> None:
    raise NetworkDeniedError("socket.socket.connect_ex", address)


def _denied_sendto(self: socket.socket, data: object, *args: object, **kwargs: object) -> None:
    raise NetworkDeniedError("socket.socket.sendto", args[-1] if args else None)


def _denied_create_connection(address: object, *args: object, **kwargs: object) -> None:
    raise NetworkDeniedError("socket.create_connection", address)


def _denied_getaddrinfo(host: object, port: object, *args: object, **kwargs: object) -> None:
    raise NetworkDeniedError("socket.getaddrinfo", (host, port))


def _denied_gethostbyname(host: object, *args: object, **kwargs: object) -> None:
    raise NetworkDeniedError("socket.gethostbyname", host)


@pytest.fixture(autouse=True)
def deny_network(
    request: pytest.FixtureRequest,
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
):
    """Deny egress -- and real operator-config reads -- for every test not
    marked ``live_webhook`` (Story 13.6: a real daphne subprocess bound to a
    real loopback socket, never reaching an external host)."""
    if request.node.get_closest_marker("live_webhook") is not None:
        return
    monkeypatch.setattr(socket.socket, "connect", _denied_connect)
    monkeypatch.setattr(socket.socket, "connect_ex", _denied_connect_ex)
    monkeypatch.setattr(socket.socket, "sendto", _denied_sendto)
    monkeypatch.setattr(socket, "create_connection", _denied_create_connection)
    monkeypatch.setattr(socket, "getaddrinfo", _denied_getaddrinfo)
    monkeypatch.setattr(socket, "gethostbyname", _denied_gethostbyname)
    # Story 6.3's operator-role config file: a CLI-level
    # test that calls `auth.resolve_auth_context()` with no explicit
    # `config_path` (exactly what `cli.py`'s write-command handlers do) must
    # never read the developer's real `~/.herald/config` -- point the
    # module-level default at a tmp_path location that does not exist.
    monkeypatch.setattr(auth, "DEFAULT_CONFIG_PATH", tmp_path / "no-herald-config")


def build_cache_root(basetemp: Path, *, xdist_worker: str | None) -> Path:
    """Story 72.1: the directory a run's test builds share. Under xdist it is the controller's base temporary directory
    (each worker's is ``<controller>/popen-gwN``), so every worker reads one cache; without xdist it is the process's
    own. Never ``pytest-of-<user>/``, which outlives the run and concurrent runs share."""
    return (basetemp.parent if xdist_worker else basetemp) / "herald-build-cache"


#: Story 73.1 (amended 2026-12-05): a directory inside the checkout (these tests'), and where a session's temporary
#: files go when ``TMPDIR`` shares no directory with it -- the laptop path Story 117.13 names. A temporary root shares a
#: directory below ``/`` with this one exactly when it shares one with the checkout and its install, and the package
#: half reads nothing outside its package.
TESTS_DIR = Path(__file__).resolve().parent
FALLBACK_TMPDIR = Path.home() / ".cache" / "pyforge-preflight-tmp"


def shares_a_directory(path: Path, other: Path) -> bool:
    """Do the real paths of ``path`` and ``other`` share a directory below the filesystem root?"""
    return os.path.commonpath([os.path.realpath(path), os.path.realpath(other)]) != os.path.sep


def build_temp_root(current: Path, inside: Path, fallback: Path) -> Path | None:
    """Story 73.1 (amended 2026-12-05): where this session's temporary files go so Astro can build -- ``current`` when it
    shares a directory with ``inside`` (a directory inside the checkout), else ``fallback`` when that does, else
    ``None`` (left as it is).

    Each process's copy of ``docs-site/`` sits under ``TMPDIR`` beside the tests' temporary directories (Story 117.13)
    and links ``node_modules/`` to the checkout's install, which Vite loads by real path. Astro's ``isPathInRoot`` reads
    a path sharing only ``/`` with the project root as relative to the root, so its compile metadata is then missed."""
    for candidate in (current, fallback):
        if shares_a_directory(candidate, inside):
            return candidate
    return None


def pytest_configure(config: pytest.Config) -> None:
    """Story 73.1 (amended 2026-12-05): before any temporary directory is made, a session whose ``TMPDIR`` (``/tmp``
    when unset) shares no directory with the checkout moves it to :data:`FALLBACK_TMPDIR`; xdist workers and every
    child inherit it. The full preflight's documented ``TMPDIR`` and CI's ``runner.temp`` on the built-site step already
    share one; a CI job with ``TMPDIR`` unset moves to the runner's own ``~/.cache``. ``--basetemp`` and
    ``PYTEST_DEBUG_TEMPROOT`` are not read here."""
    current = Path(tempfile.gettempdir())
    root = build_temp_root(current, TESTS_DIR, FALLBACK_TMPDIR)
    if root is None or root == current:
        return
    root.mkdir(parents=True, exist_ok=True)
    os.environ["TMPDIR"] = str(root)
    tempfile.tempdir = None


#: Story 73.1: ``HERALD_NODE_COMPILE_CACHE=0`` leaves node's compile cache off, for a parity run.
NODE_COMPILE_CACHE_SWITCH = "HERALD_NODE_COMPILE_CACHE"


def node_compile_cache_dir(basetemp: Path) -> Path:
    """Story 73.1: the node compile cache of one process's run, under its own base temporary directory, so each xdist
    worker keeps its own and no two processes write one cache at once."""
    return basetemp / "node-compile-cache"


@pytest.fixture(scope="session", autouse=True)
def herald_build_cache_root(tmp_path_factory: pytest.TempPathFactory) -> Iterator[Path]:
    """Story 72.1: hands the run's build cache to ``tests/meta/herald_build_cache.py`` through the environment, so this
    conftest imports nothing that reads ``docs-site/`` (the package half runs it too).

    Story 73.1: it also points ``NODE_COMPILE_CACHE`` at this process's :func:`node_compile_cache_dir`, so every node
    process the tests start -- ``ts()``, the other module calls and the Astro builds -- reads one compile cache for the
    run; ``HERALD_NODE_COMPILE_CACHE=0`` removes the variable, set here or inherited. Node 24 treats
    ``NODE_DISABLE_COMPILE_CACHE=1`` as a hard off, so enabling the cache clears that switch too; otherwise the
    directory is created and nothing is written.

    Story 77.3: it names the directory the run's deck facts are kept in too, inside the cache, so each deck's facts are
    derived once for every worker and go with the run (``pages_astro.derived_facts_file``)."""
    basetemp = tmp_path_factory.getbasetemp()
    root = build_cache_root(basetemp, xdist_worker=os.environ.get("PYTEST_XDIST_WORKER"))
    root.mkdir(parents=True, exist_ok=True)
    with pytest.MonkeyPatch.context() as patch:
        patch.setenv("HERALD_BUILD_CACHE_ROOT", str(root))
        patch.setenv("HERALD_DECK_FACTS_ROOT", str(root / "deck-facts"))
        if os.environ.get(NODE_COMPILE_CACHE_SWITCH) == "0":
            patch.delenv("NODE_COMPILE_CACHE", raising=False)
        else:
            compile_cache = node_compile_cache_dir(basetemp)
            compile_cache.mkdir(exist_ok=True)
            patch.delenv("NODE_DISABLE_COMPILE_CACHE", raising=False)
            patch.setenv("NODE_COMPILE_CACHE", str(compile_cache))
        yield root


def pytest_sessionfinish(session: pytest.Session) -> None:
    """Story 72.1: the run's build cache goes with the run. The controller (or the lone process) removes it once every
    worker is done, so pytest's kept base temporary directories do not keep a cache no later run reads.

    Story 73.1: every process, an xdist worker too, removes its own node compile cache the same way."""
    factory = getattr(session.config, "_tmp_path_factory", None)
    if factory is None or getattr(factory, "_basetemp", True) is None:  # no base temporary directory was made
        return
    basetemp = factory.getbasetemp()
    shutil.rmtree(node_compile_cache_dir(basetemp), ignore_errors=True)
    if hasattr(session.config, "workerinput"):
        return
    shutil.rmtree(build_cache_root(basetemp, xdist_worker=None), ignore_errors=True)


@pytest.fixture(autouse=True)
def status_pages_off_unless_asked(monkeypatch: pytest.MonkeyPatch) -> None:
    """Story 42.1: the Pages build reads ``PYFORGE_STATUS_PAGES`` from the environment, so a shell
    that exported it on would change every menu and artifact test; a test that wants it sets it."""
    monkeypatch.delenv("PYFORGE_STATUS_PAGES", raising=False)


# ---------------------------------------------------------------------------
# Stories 58.1 and 59.1: under pytest-xdist, a module fixture that builds the site is built in one worker
# ---------------------------------------------------------------------------

#: The prefix of the xdist groups of the modules that build the site or read a build. Story 58.1 put every such test
#: in one group, because every Astro build wrote the one ``docs-site/``. Since Story 59.1 each worker builds in its
#: own copy (``pages_astro.build_site_dir``), so builds in different workers run side by side, and a group only keeps
#: the tests that share a module-scoped fixture on one worker, so that fixture's build runs once.
DOCS_SITE_XDIST_GROUP = "docs-site"

#: What marks a test module as one that builds: it names the build helper, ``tests/meta/pages_astro.py``, the one
#: module that runs Astro. A module that only reads ``docs-site/``'s tracked sources, or only names its pixi tasks,
#: builds nothing and stays out. ``tests/meta/test_site_builders_share_a_worker.py`` holds the rule.
DOCS_SITE_BUILDER_RE = re.compile(r"\bpages_astro\b")


@functools.cache
def module_builds_the_site(path: str) -> bool:
    """Does the test module at ``path`` name the build helper?"""
    try:
        return bool(DOCS_SITE_BUILDER_RE.search(Path(path).read_text(encoding="utf-8")))
    except OSError:
        return False


def module_fixtures_of(item: pytest.Item) -> tuple[str, ...]:
    """The module-scoped fixtures ``item`` uses that its own module defines, sorted (Story 59.1).

    Those are what a test of a builder module shares with its neighbours: a fixture of that scope builds once per
    worker that runs one of its tests. A fixture from a conftest, or of function scope, is no reason to share a worker.
    """
    info = getattr(item, "_fixtureinfo", None)
    module = getattr(getattr(item, "module", None), "__name__", None)
    if info is None or module is None:
        return ()
    shared = set()
    for name, defs in info.name2fixturedefs.items():
        definition = defs[-1]
        if definition.scope == "module" and getattr(definition.func, "__module__", None) == module:
            shared.add(name)
    return tuple(sorted(shared))


def docs_site_groups(items: list[pytest.Item]) -> dict[str, str]:
    """The xdist group of each test that has one, by node id (Story 59.1).

    In a module that builds, the tests that share a module fixture of that module share a group, and so, through them,
    do the tests that share any fixture with those: the groups are the connected parts of the module's tests joined by
    the module fixtures they use, so each such fixture is built in one worker. A test that uses none has no group and
    goes where a worker is free. A group is named ``docs-site:<module file>:<its fixtures, sorted, joined by +>``.
    """
    by_module: dict[str, list[tuple[pytest.Item, tuple[str, ...]]]] = {}
    for item in items:
        if module_builds_the_site(str(item.path)):
            fixtures = module_fixtures_of(item)
            if fixtures:
                by_module.setdefault(str(item.path), []).append((item, fixtures))
    groups: dict[str, str] = {}
    for path, members in by_module.items():
        parent: dict[str, str] = {}

        def find(name: str) -> str:
            while parent.setdefault(name, name) != name:
                name = parent[name]
            return name

        for _item, fixtures in members:
            for other in fixtures[1:]:
                parent[find(other)] = find(fixtures[0])
        components: dict[str, set[str]] = {}
        for _item, fixtures in members:
            for name in fixtures:
                components.setdefault(find(name), set()).add(name)
        for item, fixtures in members:
            joined = "+".join(sorted(components[find(fixtures[0])]))
            groups[item.nodeid] = f"{DOCS_SITE_XDIST_GROUP}:{Path(path).name}:{joined}"
    return groups


@pytest.hookimpl(tryfirst=True)
def pytest_collection_modifyitems(items: list[pytest.Item]) -> None:
    """Put each test of a site-building module that shares a module fixture in its group (:func:`docs_site_groups`;
    ``--dist loadgroup`` reads the mark).

    ``tryfirst``: xdist appends the group to each node id in its own collection hook, so the mark must be there first,
    and pytest-split's deselection comes later, so the groups are those of the whole collection. Decided from the
    module's text and the tests' fixtures, not a hand-kept list, so a new built-site test is placed by being written.
    """
    groups = docs_site_groups(items)
    for item in items:
        group = groups.get(item.nodeid)
        if group is not None:
            item.add_marker(pytest.mark.xdist_group(group))


def pytest_sessionstart(session: pytest.Session) -> None:
    """Story 245.1: skip the suite when ``station_suites`` is off on origin/main."""
    del session
    try:
        from pyforge.core.gate_flags import skip_script_if_off
    except ImportError:
        return
    skipped = skip_script_if_off("station_suites")
    if skipped is not None:
        pytest.exit("skipped station_suites: switch off", returncode=0)
