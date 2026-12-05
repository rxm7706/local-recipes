"""Story 72.1: herald's test builds copy a build already made from the same inputs (``herald_build_cache``).

Most tests here hand :func:`run_cached_build` a stand-in build over a stand-in copy of ``docs-site/``, so they judge the
cache without Astro; one builds the real site twice. Each test gets its own cache directory."""

from __future__ import annotations

import ast
import os
import shutil
import subprocess
import threading
import time
from collections.abc import Callable
from pathlib import Path

import herald_build_cache
import pages_astro
import pytest
from herald_build_cache import (
    LITERAL_BUILD_ENV,
    PATH_VALUED_BUILD_ENV,
    UnregisteredPathInputError,
    build_key,
    log_counts,
    run_cached_build,
)
from pages_astro import astro_build, build_site_dir, needs_astro

# Story 52.1 (spec-pyforge-steward:CAP-175): this module builds docs-site/ and reads the build helpers' source, so it
# runs in the station's live-tree half.
pytestmark = pytest.mark.live_tree

META = Path(__file__).resolve().parent
FIXTURES = META.parent / "fixtures"
_CI = {"GITHUB_SHA": "0123456789abcdef0123", "GITHUB_RUN_ID": "111", "PAGES_BUILT_AT": "2026-10-15T09:00:00Z"}

Build = tuple[Callable[[], subprocess.CompletedProcess[str]], list[str]]


@pytest.fixture(autouse=True)
def cache(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> Path:
    root = tmp_path / "herald-build-cache"
    root.mkdir()
    monkeypatch.setenv("HERALD_BUILD_CACHE_ROOT", str(root))
    return root


def _copy(at: Path) -> Path:
    """A stand-in for a process's copy of ``docs-site/``: ``<at>/repo/docs-site``."""
    site = at / "repo" / "docs-site"
    (site / "src").mkdir(parents=True)
    (site / "src" / "index.astro").write_text("<h1>home</h1>\n", encoding="utf-8")
    (site / "node_modules" / "astro").mkdir(parents=True)
    (site / "node_modules" / "astro" / "astro.js").write_text("", encoding="utf-8")
    return site


@pytest.fixture
def site(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    copy = _copy(tmp_path / "copy-a")
    monkeypatch.setattr(herald_build_cache, "build_site_dir", lambda: copy)
    return copy


def _inputs(directory: Path, *, fleet: str = "{}") -> Path:
    directory.mkdir(parents=True)
    (directory / "fleet-status.json").write_text(fleet, encoding="utf-8")
    (directory / "changes.json").write_text("[]", encoding="utf-8")
    return directory


def _argv(site: Path, out: Path) -> list[str]:
    return ["node", str(site / "node_modules" / "astro" / "astro.js"), "build", "--outDir", str(out)]


def _build(site: Path, out: Path, *, returncode: int = 0, calls: list[Path] | None = None, pause: float = 0) -> Build:
    """A stand-in build: writes ``out`` and the copy's ``public/`` and ``build/``, and names both paths on stdout."""
    argv = _argv(site, out)

    def run() -> subprocess.CompletedProcess[str]:
        if calls is not None:
            calls.append(out)
        time.sleep(pause)
        if returncode == 0:
            out.mkdir(parents=True, exist_ok=True)
            (out / "index.html").write_text("<p>page</p>", encoding="utf-8")
            for name, file in (("public", "logo.svg"), ("build", "graph.json")):
                (site / name).mkdir(exist_ok=True)
                (site / name / file).write_text(f"{name} as built", encoding="utf-8")
        return subprocess.CompletedProcess(argv, returncode, f"built {out} in {site.parent}\n", "warn\n")

    return run, argv


def _env(inputs: Path, **extra: str) -> dict[str, str]:
    return {"SITE_URL": "https://example.test/", "PAGES_BUILD_INPUTS_DIR": str(inputs), **extra}


def _cached(root: Path) -> set[str]:
    return {p.name for p in root.iterdir() if (p / "meta.json").is_file()}


# --- where the cache lives -------------------------------------------------------------------------------------------


def test_the_run_cache_is_one_directory_for_every_worker(
    herald_build_cache_root: Path, tmp_path_factory: pytest.TempPathFactory
) -> None:
    """AC4: under xdist the cache is the controller's base temporary directory (each worker's base temporary
    directory's parent), so every worker reads one cache; without xdist it is the process's own base temporary
    directory, never ``pytest-of-<user>/``."""
    basetemp = tmp_path_factory.getbasetemp()
    worker = os.environ.get("PYTEST_XDIST_WORKER")
    if worker:
        assert basetemp.name == f"popen-{worker}", "xdist no longer gives each worker <controller>/popen-<id>"
        assert herald_build_cache_root == basetemp.parent / "herald-build-cache"
    else:
        assert herald_build_cache_root == basetemp / "herald-build-cache"
    assert not herald_build_cache_root.parent.name.startswith("pytest-of-")
    assert herald_build_cache_root.is_dir()


# --- the key ---------------------------------------------------------------------------------------------------------


def test_two_inputs_directories_holding_the_same_files_share_a_key(site: Path, tmp_path: Path) -> None:
    """AC3: a named path input is keyed by its contents, and the output path is not in the key."""
    one = _env(_inputs(tmp_path / "a"))
    two = _env(_inputs(tmp_path / "b"))
    assert build_key(one, _argv(site, tmp_path / "out-a")) == build_key(two, _argv(site, tmp_path / "out-b"))


def test_two_copies_of_the_site_share_a_key(site: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """AC3: the same build asked for by two workers gives one key; each copy's root is a placeholder."""
    env = _env(_inputs(tmp_path / "in"), PYFORGE_NOTE=f"made in {site.parent}")
    first = build_key(env, _argv(site, tmp_path / "out"))
    other = _copy(tmp_path / "copy-b")
    monkeypatch.setattr(herald_build_cache, "build_site_dir", lambda: other)
    env["PYFORGE_NOTE"] = f"made in {other.parent}"
    assert first is not None and build_key(env, _argv(other, tmp_path / "out")) == first


def test_what_builds_and_the_install_write_leave_the_key(site: Path, tmp_path: Path) -> None:
    """AC3: a build after another in the same copy keeps its key."""
    env, argv = _env(_inputs(tmp_path / "in")), _argv(site, tmp_path / "out")
    before = build_key(env, argv)
    for name in herald_build_cache.SITE_SKIP:
        (site / name / "written").mkdir(parents=True, exist_ok=True)
        (site / name / "written" / "file").write_text("x", encoding="utf-8")
    assert build_key(env, argv) == before


def test_pytest_and_cache_variables_leave_the_key(site: Path, tmp_path: Path) -> None:
    env, argv = _env(_inputs(tmp_path / "in")), _argv(site, tmp_path / "out")
    before = build_key(env, argv)
    noisy = {
        "PYTEST_CURRENT_TEST": "t.py::x (call)",
        "PYTEST_XDIST_WORKER": "gw3",
        "COV_CORE_DATAFILE": "/tmp/.coverage.gw3",
        "HERALD_BUILD_CACHE_ROOT": str(tmp_path / "elsewhere"),
    }
    assert build_key({**env, **noisy}, argv) == before


def _edit_env(env: dict[str, str], tmp_path: Path, site: Path) -> None:
    env["GITHUB_SHA"] = "fedcba"


def _edit_input_file(env: dict[str, str], tmp_path: Path, site: Path) -> None:
    (Path(env["PAGES_BUILD_INPUTS_DIR"]) / "changes.json").write_text('[{"sha": "1"}]', encoding="utf-8")


def _edit_input_dir_named_build(env: dict[str, str], tmp_path: Path, site: Path) -> None:
    """A named path input is walked whole: a ``public/`` or ``build/`` inside it is an input, not a build's output."""
    (Path(env["PAGES_BUILD_INPUTS_DIR"]) / "build").mkdir()
    (Path(env["PAGES_BUILD_INPUTS_DIR"]) / "build" / "graph.json").write_text("{}", encoding="utf-8")


def _edit_root_link(env: dict[str, str], tmp_path: Path, site: Path) -> None:
    link = Path(env["HERALD_PAGES_REPO_ROOT"]) / "docs"
    link.unlink()
    link.symlink_to(tmp_path / "docs-two", target_is_directory=True)


def _edit_import_file(env: dict[str, str], tmp_path: Path, site: Path) -> None:
    (tmp_path / "clock.mjs").write_text("globalThis.now = 2;\n", encoding="utf-8")


def _edit_site_file(env: dict[str, str], tmp_path: Path, site: Path) -> None:
    (site / "src" / "index.astro").write_text("<h1>changed</h1>\n", encoding="utf-8")


@pytest.mark.parametrize(
    "edit",
    [
        _edit_env,
        _edit_input_file,
        _edit_input_dir_named_build,
        _edit_root_link,
        _edit_import_file,
        _edit_site_file,
    ],
)
def test_a_changed_input_is_a_new_key(edit: Callable[..., None], site: Path, tmp_path: Path) -> None:
    """AC3: an environment value outside the ignore list, a file under a named path input, a link's target, the
    ``--import`` file and a file of the site each give a new key."""
    root = tmp_path / "root"
    root.mkdir()
    for docs in ("docs-one", "docs-two"):
        (tmp_path / docs).mkdir()
        (tmp_path / docs / "page.md").write_text(docs, encoding="utf-8")
    (root / "docs").symlink_to(tmp_path / "docs-one", target_is_directory=True)
    (tmp_path / "clock.mjs").write_text("globalThis.now = 1;\n", encoding="utf-8")
    env = _env(
        _inputs(tmp_path / "in"),
        HERALD_PAGES_REPO_ROOT=str(root),
        NODE_OPTIONS=f"--import={(tmp_path / 'clock.mjs').as_uri()}",
        GITHUB_SHA="0123",
    )
    argv = _argv(site, tmp_path / "out")
    before = build_key(env, argv)
    edit(env, tmp_path, site)
    assert before is not None and build_key(env, argv) != before


def test_a_value_the_key_cannot_read_builds_without_the_cache(site: Path, tmp_path: Path, cache: Path) -> None:
    """AC3: an inputs directory that does not exist leaves the build uncached."""
    calls: list[Path] = []
    run, argv = _build(site, tmp_path / "out", calls=calls)
    env = _env(tmp_path / "missing")
    assert build_key(env, argv) is None
    for _ in range(2):
        assert run_cached_build(run, env=env, argv=argv, out=tmp_path / "out").returncode == 0
    assert len(calls) == 2 and _cached(cache) == set()
    assert log_counts()["uncached"] == 2


def test_an_input_the_key_cannot_read_builds_without_the_cache(site: Path, tmp_path: Path, cache: Path) -> None:
    """AC3: a file under a named path input that cannot be read, or that is not a regular file, leaves the build
    uncached instead of failing it or blocking on it."""
    inputs = _inputs(tmp_path / "in")
    secret = inputs / "unreadable.json"
    secret.write_text("{}", encoding="utf-8")
    secret.chmod(0)
    try:
        assert build_key(_env(inputs), _argv(site, tmp_path / "out")) is None
    finally:
        secret.chmod(0o644)
    secret.unlink()
    os.mkfifo(inputs / "pipe")
    assert build_key(_env(inputs), _argv(site, tmp_path / "out")) is None


def test_a_path_input_the_registry_lacks_fails_the_build(site: Path, tmp_path: Path) -> None:
    """A helper or a caller that hands the build a path the key would read only as a string fails, so the variable is
    added to ``PATH_VALUED_BUILD_ENV`` and keyed by its contents."""
    run, argv = _build(site, tmp_path / "out")
    env = _env(_inputs(tmp_path / "in"), PYFORGE_SOME_TREE=str(tmp_path / "in"))
    with pytest.raises(UnregisteredPathInputError, match="PYFORGE_SOME_TREE"):
        run_cached_build(run, env=env, argv=argv, out=tmp_path / "out")


def _assigned_env_names(path: Path, function: str) -> set[str]:
    """The names ``function`` in ``path`` sets in its ``env`` dict (``env[NAME] = ...`` and ``env.update({...})``),
    with a module constant read from ``pages_astro``."""
    tree = ast.parse(path.read_text(encoding="utf-8"))
    body = next(n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name == function)

    def name_of(node: ast.expr) -> str:
        if isinstance(node, ast.Constant):
            return str(node.value)
        assert isinstance(node, ast.Name), ast.dump(node)
        return str(getattr(pages_astro, node.id))

    names: set[str] = set()
    for node in ast.walk(body):
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if (
                    isinstance(target, ast.Subscript)
                    and isinstance(target.value, ast.Name)
                    and target.value.id == "env"
                ):
                    names.add(name_of(target.slice))
        if (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Attribute)
            and node.func.attr == "update"
            and isinstance(node.func.value, ast.Name)
            and node.func.value.id == "env"
        ):
            for arg in node.args:
                if isinstance(arg, ast.Dict):
                    names.update(name_of(key) for key in arg.keys if key is not None)
    return names


def test_every_variable_the_build_helpers_set_is_classified() -> None:
    """Every variable ``astro_build`` and ``_astro`` set is a named path input or a literal; a new one fails here until
    it is classified, and a classified one neither sets fails too."""
    assigned = _assigned_env_names(META / "pages_astro.py", "astro_build") | _assigned_env_names(
        META / "test_agent_surface_and_changes.py", "_astro"
    )
    assert assigned == LITERAL_BUILD_ENV | PATH_VALUED_BUILD_ENV
    assert not LITERAL_BUILD_ENV & PATH_VALUED_BUILD_ENV


# --- hits, copies and side effects -----------------------------------------------------------------------------------


def test_a_hit_is_a_copy_each_test_can_write(site: Path, tmp_path: Path, cache: Path) -> None:
    """AC2: a test that writes into its build's output leaves the cached output and every other copy unchanged."""
    calls: list[Path] = []
    env = _env(_inputs(tmp_path / "in"))
    outs = [tmp_path / "first", tmp_path / "second", tmp_path / "third"]
    for out in outs:
        run, argv = _build(site, out, calls=calls)
        assert run_cached_build(run, env=env, argv=argv, out=out).returncode == 0
    assert calls == [outs[0]] and log_counts() == {"build": 1, "hit": 2, "failed": 0, "uncached": 0}
    (outs[1] / "index.html").write_text("edited by its test", encoding="utf-8")
    (outs[1] / "added.txt").write_text("new", encoding="utf-8")
    (entry,) = _cached(cache)
    for untouched in (outs[0], outs[2], cache / entry / "out"):
        assert (untouched / "index.html").read_text(encoding="utf-8") == "<p>page</p>"
        assert not (untouched / "added.txt").exists()


def test_a_hit_restores_what_the_build_wrote_in_the_copy_and_its_streams(site: Path, tmp_path: Path) -> None:
    """AC3a: on a hit the copy's ``public/`` and ``build/`` hold what the cached build wrote, and the hit returns the
    cached exit code and streams, naming this caller's output and copy."""
    env = _env(_inputs(tmp_path / "in"))
    run, argv = _build(site, tmp_path / "first")
    first = run_cached_build(run, env=env, argv=argv, out=tmp_path / "first")
    shutil.rmtree(site / "build")
    shutil.rmtree(site / "public")
    (site / "public").mkdir()
    (site / "public" / "stale.txt").write_text("another build's", encoding="utf-8")
    run, argv = _build(site, tmp_path / "second", returncode=99)  # would fail if it ran
    second = run_cached_build(run, env=env, argv=argv, out=tmp_path / "second")
    assert sorted(p.name for p in (site / "public").iterdir()) == ["logo.svg"]
    assert (site / "build" / "graph.json").read_text(encoding="utf-8") == "build as built"
    assert (second.returncode, second.stderr) == (first.returncode, first.stderr) == (0, "warn\n")
    assert second.stdout == f"built {tmp_path / 'second'} in {site.parent}\n"
    assert second.args == argv


def test_a_hit_in_another_copy_names_that_copy(site: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """AC3a across workers: the streams a hit returns name the asking worker's copy, not the builder's."""
    env = _env(_inputs(tmp_path / "in"))
    run, argv = _build(site, tmp_path / "first")
    run_cached_build(run, env=env, argv=argv, out=tmp_path / "first")
    other = _copy(tmp_path / "copy-b")
    monkeypatch.setattr(herald_build_cache, "build_site_dir", lambda: other)
    run, argv = _build(other, tmp_path / "second", returncode=99)
    second = run_cached_build(run, env=env, argv=argv, out=tmp_path / "second")
    assert second.returncode == 0 and second.stdout == f"built {tmp_path / 'second'} in {other.parent}\n"
    assert (other / "public" / "logo.svg").is_file()


def test_a_hit_names_the_askers_own_inputs(site: Path, tmp_path: Path) -> None:
    """AC3a: a named path input's value in the cached streams is the asker's, not the first builder's."""
    first_inputs, second_inputs = _inputs(tmp_path / "in-a"), _inputs(tmp_path / "in-b")

    def build(out: Path, inputs: Path) -> Build:
        run, argv = _build(site, out)

        def with_inputs() -> subprocess.CompletedProcess[str]:
            done = run()
            done.stdout += f"read {inputs}\n"
            return done

        return with_inputs, argv

    run, argv = build(tmp_path / "first", first_inputs)
    run_cached_build(run, env=_env(first_inputs), argv=argv, out=tmp_path / "first")
    run, argv = build(tmp_path / "second", second_inputs)
    second = run_cached_build(run, env=_env(second_inputs), argv=argv, out=tmp_path / "second")
    assert log_counts()["hit"] == 1
    assert second.stdout.endswith(f"read {second_inputs}\n")


def test_a_failed_build_caches_nothing_and_the_next_asker_builds(site: Path, tmp_path: Path, cache: Path) -> None:
    """AC4: a build that fails releases the lock and caches nothing."""
    calls: list[Path] = []
    env = _env(_inputs(tmp_path / "in"))
    run, argv = _build(site, tmp_path / "bad", returncode=1, calls=calls)
    assert run_cached_build(run, env=env, argv=argv, out=tmp_path / "bad").returncode == 1
    assert _cached(cache) == set()
    run, argv = _build(site, tmp_path / "good", calls=calls)
    assert run_cached_build(run, env=env, argv=argv, out=tmp_path / "good").returncode == 0
    assert len(calls) == 2 and len(_cached(cache)) == 1
    assert log_counts() == {"build": 1, "hit": 0, "failed": 1, "uncached": 0}


def test_two_askers_at_once_make_one_build(site: Path, tmp_path: Path) -> None:
    """AC4: the first asker holds the key's lock until its build is cached; the other waits and copies."""
    calls: list[Path] = []
    env = _env(_inputs(tmp_path / "in"))
    start = threading.Barrier(2)
    results: dict[int, subprocess.CompletedProcess[str]] = {}

    def ask(n: int) -> None:
        run, argv = _build(site, tmp_path / f"out-{n}", calls=calls, pause=0.5)
        start.wait()
        results[n] = run_cached_build(run, env=env, argv=argv, out=tmp_path / f"out-{n}")

    threads = [threading.Thread(target=ask, args=(n,)) for n in (0, 1)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    assert len(calls) == 1 and all(r.returncode == 0 for r in results.values())
    assert all((tmp_path / f"out-{n}" / "index.html").is_file() for n in (0, 1))
    assert log_counts() == {"build": 1, "hit": 1, "failed": 0, "uncached": 0}


def test_a_build_that_ran_another_argv_than_its_key_fails(site: Path, tmp_path: Path) -> None:
    run, _ = _build(site, tmp_path / "out")
    with pytest.raises(AssertionError, match="not the argv its key names"):
        run_cached_build(run, env=_env(_inputs(tmp_path / "in")), argv=["node", "other"], out=tmp_path / "out")


# --- the real site ---------------------------------------------------------------------------------------------------


def _files(root: Path) -> dict[Path, bytes]:
    return {p.relative_to(root): p.read_bytes() for p in root.rglob("*") if p.is_file()}


@needs_astro
def test_a_real_build_is_built_once_and_copied(tmp_path: Path) -> None:
    """AC3a over Astro: the second build under a key is a hit; its output matches the first's, and the copy's
    ``public/`` is restored after another build's was left there."""
    inputs = tmp_path / "inputs"
    inputs.mkdir()
    for name, fixture in (
        ("fleet-status.json", "fleet-status-2026-10-14.json"),
        ("changes.json", "changes-five-merges.json"),
        ("marshal-status.json", "marshal-status-two-homes.json"),
        ("herald-progress.json", "herald-progress-records.json"),
    ):
        shutil.copyfile(FIXTURES / fixture, inputs / name)
    first = astro_build(tmp_path / "first", status=True, inputs=inputs, extra_env=_CI)
    assert first.returncode == 0, first.stdout[-3000:] + first.stderr[-3000:]
    public = _files(build_site_dir() / "public")
    assert public
    shutil.rmtree(build_site_dir() / "public")
    second = astro_build(tmp_path / "second", status=True, inputs=inputs, extra_env=_CI)
    assert second.returncode == 0 and log_counts() == {"build": 1, "hit": 1, "failed": 0, "uncached": 0}
    assert _files(tmp_path / "second") == _files(tmp_path / "first")
    assert _files(build_site_dir() / "public") == public
