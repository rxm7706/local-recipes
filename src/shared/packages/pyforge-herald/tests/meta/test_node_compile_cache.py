"""Story 73.1: every node process herald's tests start shares one compile cache for the run (``NODE_COMPILE_CACHE``).

``tests/conftest.py``'s session fixture points ``NODE_COMPILE_CACHE`` at a directory under the process's own base
temporary directory, so each xdist worker keeps its own; ``pytest_sessionfinish`` removes it; the build cache's key
leaves it out (``herald_build_cache.ENV_IGNORE``), and ``HERALD_NODE_COMPILE_CACHE=0`` turns it off."""

from __future__ import annotations

import os
import types
from pathlib import Path

import herald_build_cache
import pytest
from herald_build_cache import build_key
from pages_astro import PAGES_MTS, needs_astro, ts

# Story 52.1 (STEWRD-CAP-175): this module runs node on docs-site/ sources, so it runs in the station's
# live-tree half.
pytestmark = pytest.mark.live_tree

TESTS = Path(__file__).resolve().parent.parent


def _herald_conftest(config: pytest.Config) -> types.ModuleType:
    """The loaded ``tests/conftest.py`` module, as pytest registered it (its ``__file__`` may name a symlinked path)."""
    path = TESTS / "conftest.py"
    for plugin in config.pluginmanager.get_plugins():
        file = getattr(plugin, "__file__", None)
        if file and Path(file).resolve() == path:
            return plugin
    raise AssertionError(f"{path} is not a registered conftest")


@needs_astro
def test_each_node_child_reads_the_processs_own_compile_cache(tmp_path_factory: pytest.TempPathFactory) -> None:
    """AC1: two ``ts()`` children of one process see one directory under its own base temporary directory, and their
    module compiles land there; under ``HERALD_NODE_COMPILE_CACHE=0`` they see none and nothing is written."""
    expected = tmp_path_factory.getbasetemp() / "node-compile-cache"
    seen = [ts(PAGES_MTS, "return process.env.NODE_COMPILE_CACHE ?? null;") for _ in range(2)]
    if os.environ.get("HERALD_NODE_COMPILE_CACHE") == "0":
        assert seen == [None, None]
        assert not expected.exists()
        return
    assert seen == [str(expected), str(expected)]
    assert any(path.is_file() for path in expected.rglob("*")), f"no compile cache entries under {expected}"


def _session(basetemp: Path, *, worker: bool) -> types.SimpleNamespace:
    factory = types.SimpleNamespace(getbasetemp=lambda: basetemp)
    config = types.SimpleNamespace(_tmp_path_factory=factory)
    if worker:
        config.workerinput = {"workerid": "gw0"}
    return types.SimpleNamespace(config=config)


def _filled(directory: Path) -> Path:
    directory.mkdir(parents=True)
    (directory / "entry").write_text("x", encoding="utf-8")
    return directory


def test_the_sessions_finish_removes_its_compile_cache(request: pytest.FixtureRequest, tmp_path: Path) -> None:
    """AC1: a lone process removes its own compile cache and the build cache; an xdist worker removes its own compile
    cache and leaves the controller's build cache to the controller."""
    finish = _herald_conftest(request.config).pytest_sessionfinish
    lone = tmp_path / "lone"
    compile_cache, build_cache = _filled(lone / "node-compile-cache"), _filled(lone / "herald-build-cache")
    finish(_session(lone, worker=False))
    assert not compile_cache.exists() and not build_cache.exists()

    controller = tmp_path / "controller"
    worker = controller / "popen-gw0"
    compile_cache, build_cache = _filled(worker / "node-compile-cache"), _filled(controller / "herald-build-cache")
    finish(_session(worker, worker=True))
    assert not compile_cache.exists()
    assert build_cache.is_dir()


def test_a_builds_key_leaves_the_compile_cache_out(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """AC2: two workers' compile caches are two paths; one build keeps one key."""
    site = tmp_path / "copy" / "repo" / "docs-site"
    (site / "src").mkdir(parents=True)
    (site / "src" / "index.astro").write_text("<h1>home</h1>\n", encoding="utf-8")
    monkeypatch.setattr(herald_build_cache, "build_site_dir", lambda: site)
    inputs = tmp_path / "in"
    inputs.mkdir()
    (inputs / "changes.json").write_text("[]", encoding="utf-8")
    env = {"SITE_URL": "https://example.test/", "PAGES_BUILD_INPUTS_DIR": str(inputs)}
    argv = ["node", str(site / "node_modules" / "astro" / "astro.js"), "build", "--outDir", str(tmp_path / "out")]
    one = build_key({**env, "NODE_COMPILE_CACHE": str(tmp_path / "popen-gw0" / "node-compile-cache")}, argv)
    two = build_key({**env, "NODE_COMPILE_CACHE": str(tmp_path / "popen-gw1" / "node-compile-cache")}, argv)
    assert one is not None
    assert one == two
