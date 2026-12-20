"""Story 73.1 (amended 2026-12-05): herald's tests make their temporary files where Astro can build.

Each process's copy of ``docs-site/`` sits under ``TMPDIR``, beside the tests' temporary directories (Story 117.13), and
links its ``node_modules/`` entries to the checkout's install, which Vite loads by their real paths. Astro's
``isPathInRoot`` reads a path that shares no directory with the project root but ``/`` as relative to the root, so with
``/tmp`` on its own filesystem and the checkout under ``/home``, every built-site test failed with ``No cached compile
metadata found``. ``tests/conftest.py`` moves such a session's ``TMPDIR`` to ``~/.cache/pyforge-preflight-tmp``."""

from __future__ import annotations

import os
import tempfile
import types
from pathlib import Path

import pytest

TESTS = Path(__file__).resolve().parent.parent


def _herald_conftest(config: pytest.Config) -> types.ModuleType:
    """The loaded ``tests/conftest.py`` module, as pytest registered it (its ``__file__`` may name a symlinked path)."""
    path = TESTS / "conftest.py"
    for plugin in config.pluginmanager.get_plugins():
        file = getattr(plugin, "__file__", None)
        if file and Path(file).resolve() == path:
            return plugin
    raise AssertionError(f"{path} is not a registered conftest")


def test_a_temp_root_that_shares_only_the_filesystem_root_moves_to_the_documented_one(
    request: pytest.FixtureRequest,
) -> None:
    choose = _herald_conftest(request.config).build_temp_root
    inside, fallback = Path("/home/u/src/repo/pkg/tests"), Path("/home/u/.cache/pyforge-preflight-tmp")
    assert choose(Path("/home/u/.cache/elsewhere"), inside, fallback) == Path("/home/u/.cache/elsewhere")
    assert choose(Path("/tmp"), inside, fallback) == fallback
    assert choose(Path("/tmp"), Path("/srv/repo/pkg/tests"), fallback) is None


# The built-site tests' guard: it runs in the live-tree half beside them, since the npm-free package half builds
# nothing and passes wherever no candidate shares a directory with the checkout (a Codespace, a container).
@pytest.mark.live_tree
def test_this_sessions_temporary_files_share_a_directory_with_the_checkout(
    tmp_path_factory: pytest.TempPathFactory,
) -> None:
    """These tests sit inside the checkout, so a temporary root that shares a directory with them shares one with it."""
    temp = Path(os.path.realpath(tempfile.gettempdir()))
    assert os.path.commonpath([temp, Path(os.path.realpath(TESTS))]) != os.path.sep, (temp, TESTS)
    assert Path(os.path.realpath(tmp_path_factory.getbasetemp())).is_relative_to(temp)
