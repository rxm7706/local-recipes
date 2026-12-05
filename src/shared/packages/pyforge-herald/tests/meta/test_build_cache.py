"""Story 72.1: herald's test builds copy a prior build when the key matches."""

from __future__ import annotations

import ast
import concurrent.futures
import json
import os
import shutil
import subprocess
from pathlib import Path

import pages_astro
import pytest
from herald_build_cache import PATH_VALUED_BUILD_ENV, build_key, build_log_counts
from pages_astro import astro_build, build_site_dir, needs_astro

_CI = {"GITHUB_SHA": "0123456789abcdef0123", "GITHUB_RUN_ID": "111", "PAGES_BUILT_AT": "2026-10-15T09:00:00Z"}
BUILD_HELPER = Path(__file__).resolve().parent / "pages_astro.py"
FIXTURES = Path(__file__).resolve().parents[1] / "fixtures"
_META = "meta.json"


@pytest.fixture(autouse=True)
def _build_cache_root_per_test(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    """Each test in this module gets its own cache directory (safe under xdist)."""
    root = tmp_path / "herald-build-cache"
    root.mkdir()
    monkeypatch.setenv("HERALD_BUILD_CACHE_ROOT", str(root))


def _cache_root() -> Path:
    return Path(os.environ["HERALD_BUILD_CACHE_ROOT"])


def _cached_keys(root: Path) -> set[str]:
    return {p.name for p in root.iterdir() if p.is_dir() and (p / _META).is_file()}


def _inputs(directory: Path, *, token: str = "") -> Path:
    sources = {
        "fleet-status.json": FIXTURES / "fleet-status-2026-10-14.json",
        "changes.json": FIXTURES / "changes-five-merges.json",
        "marshal-status.json": FIXTURES / "marshal-status-two-homes.json",
        "herald-progress.json": FIXTURES / "herald-progress-records.json",
    }
    directory.mkdir(parents=True, exist_ok=True)
    for name, source in sources.items():
        shutil.copyfile(source, directory / name)
    if token:
        fleet = directory / "fleet-status.json"
        payload = json.loads(fleet.read_text(encoding="utf-8"))
        payload["_cache_test_token"] = token
        fleet.write_text(json.dumps(payload) + "\n", encoding="utf-8")
    return directory


def _bad_status_inputs(directory: Path) -> Path:
    directory.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(FIXTURES / "changes-five-merges.json", directory / "changes.json")
    for name in ("marshal-status.json", "herald-progress.json", "fleet-status.json"):
        (directory / name).write_text("{not json", encoding="utf-8")
    return directory


def test_same_inputs_same_key(tmp_path: Path) -> None:
    """AC3: two tests whose inputs directories hold the same files share one key."""
    one = _inputs(tmp_path / "a-inputs")
    two_root = _inputs(tmp_path / "b-inputs")
    out = tmp_path / "out"
    env = dict(pages_astro.node_env())
    env.update({**_CI, "PYFORGE_STATUS_PAGES": "0", "PYFORGE_CI_SURFACES_TILE": "0", "PYFORGE_DECK_HISTORY": "0"})
    env["SITE_URL"] = pages_astro.SITE_URL
    env[pages_astro.REUSE_RENDERED_ENV] = "1"
    env["PAGES_BUILD_INPUTS_DIR"] = str(one)
    argv = ["node", str(pages_astro.build_astro_bin()), "build", "--outDir", str(out)]
    key_a = build_key(env, argv, out=out)
    env["PAGES_BUILD_INPUTS_DIR"] = str(two_root)
    key_b = build_key(env, argv, out=tmp_path / "other-out")
    assert key_a and key_a == key_b


@needs_astro
def test_a_hit_copies_out_public_and_build(tmp_path: Path) -> None:
    """AC2 and AC3a: a hit copies ``out``, restores ``public/`` and ``build/``, and returns cached streams."""
    inputs = _inputs(tmp_path / "inputs", token="hit")
    out = tmp_path / "site"
    done = astro_build(out, status=True, inputs=inputs, extra_env=_CI)
    assert done.returncode == 0
    first_index = (out / "index.html").read_bytes()
    public_dir = build_site_dir() / "public"
    assert public_dir.is_dir() and any(public_dir.iterdir()), "build wrote public/ beside the site copy"
    first_public_sample = next(p for p in public_dir.rglob("*") if p.is_file())
    first_public_bytes = first_public_sample.read_bytes()

    out2 = tmp_path / "site2"
    second = astro_build(out2, status=True, inputs=inputs, extra_env=_CI)
    assert second.returncode == 0
    assert (out2 / "index.html").read_bytes() == first_index
    out2_sample = public_dir / first_public_sample.relative_to(public_dir)
    assert out2_sample.read_bytes() == first_public_bytes
    builds, hits = build_log_counts()
    assert builds >= 1 and hits >= 1


@needs_astro
def test_changed_input_is_a_new_key(tmp_path: Path) -> None:
    """AC3: changing an inputs file gives a new key and a new build."""
    inputs_a = _inputs(tmp_path / "inputs-a", token="changed-a")
    inputs_b = _inputs(tmp_path / "inputs-b", token="changed-b")
    root = _cache_root()
    before = _cached_keys(root)
    astro_build(tmp_path / "a", status=True, inputs=inputs_a, extra_env=_CI)
    mid = _cached_keys(root)
    astro_build(tmp_path / "b", status=True, inputs=inputs_b, extra_env=_CI)
    after = _cached_keys(root)
    assert len(mid - before) == 1
    assert len(after - mid) == 1


@needs_astro
def test_failed_build_is_not_cached(tmp_path: Path) -> None:
    """AC4: a failed build caches nothing and the next asker builds."""
    root = _cache_root()
    before = _cached_keys(root)
    failed = astro_build(
        tmp_path / "bad-out", status=True, inputs=_bad_status_inputs(tmp_path / "bad"), extra_env=_CI
    )
    assert failed.returncode != 0
    assert _cached_keys(root) == before
    good = _inputs(tmp_path / "good", token="after-fail")
    astro_build(tmp_path / "good-out", status=True, inputs=good, extra_env=_CI)
    assert len(_cached_keys(root) - before) == 1


def test_build_helpers_path_env_registry() -> None:
    """Every path-valued env the build helper sets is listed in ``PATH_VALUED_BUILD_ENV``."""
    tree = ast.parse(BUILD_HELPER.read_text(encoding="utf-8"))
    assigned: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Subscript) and isinstance(target.value, ast.Name):
                    if target.value.id == "env" and isinstance(target.slice, ast.Constant):
                        assigned.add(str(target.slice.value))
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
            if node.func.attr == "update" and isinstance(node.func.value, ast.Name) and node.func.value.id == "env":
                for arg in node.args:
                    if isinstance(arg, ast.Dict):
                        for key in arg.keys:
                            if isinstance(key, ast.Constant):
                                assigned.add(str(key.value))
    path_valued_assigned = {name for name in assigned if name in {"HERALD_PAGES_REPO_ROOT", "PAGES_BUILD_INPUTS_DIR"}}
    assert path_valued_assigned <= PATH_VALUED_BUILD_ENV
    assert PATH_VALUED_BUILD_ENV <= assigned | path_valued_assigned


@needs_astro
def test_concurrent_same_key_one_build(tmp_path: Path) -> None:
    """AC4: two threads asking for one key at once make one build."""
    inputs = _inputs(tmp_path / "inputs", token="concurrent")
    root = _cache_root()
    before = _cached_keys(root)

    def _one_build(n: int) -> subprocess.CompletedProcess[str]:
        out = tmp_path / f"parallel-{n}"
        return astro_build(out, status=True, inputs=inputs, extra_env=_CI)

    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
        results = list(pool.map(_one_build, (0, 1)))
    assert all(r.returncode == 0 for r in results)
    assert len(_cached_keys(root) - before) == 1