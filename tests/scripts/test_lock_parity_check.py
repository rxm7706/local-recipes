"""steward Story 159.5 (spec-pyforge-steward CAP-189): `scripts/lock_parity_check.py` holds the solve-groups to one
version of every package per platform, and fails on a planted lock where one member differs or a platform is absent."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import pytest

yaml = pytest.importorskip("yaml")

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = REPO_ROOT / "scripts" / "lock_parity_check.py"


def _load():
    spec = importlib.util.spec_from_file_location("lock_parity_check", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    sys.modules["lock_parity_check"] = module
    spec.loader.exec_module(module)
    return module


MANIFEST = """
[environments]
a = { features = ["x"], solve-group = "estate" }
b = { features = ["y"], solve-group = "estate" }
c = { features = ["z"] }
"""


def _lock(b_numpy: str, platforms: tuple[str, ...] = ("linux-64", "osx-arm64-min", "win-64")) -> dict:
    url = "https://conda.anaconda.org/conda-forge/linux-64/numpy-{v}-py314h0_0.conda"
    return {
        "version": 7,
        "platforms": [{"name": p} for p in platforms],
        "environments": {
            "a": {"packages": {"linux-64": [{"conda": url.format(v="2.3.1")}]}},
            "b": {"packages": {"linux-64": [{"conda": url.format(v=b_numpy)}]}},
            "c": {"packages": {"linux-64": [{"conda": url.format(v="1.26.4")}]}},
        },
        "packages": [
            {"conda": url.format(v="2.3.1")},
            {"conda": url.format(v=b_numpy)},
            {"conda": url.format(v="1.26.4")},
        ],
    }


def _run(tmp_path: Path, lock: dict, *extra: str) -> tuple[int, str]:
    module = _load()
    (tmp_path / "pixi.toml").write_text(MANIFEST, encoding="utf-8")
    (tmp_path / "pixi.lock").write_text(yaml.safe_dump(lock), encoding="utf-8")
    import io
    from contextlib import redirect_stdout

    buffer = io.StringIO()
    with redirect_stdout(buffer):
        rc = module.main(["--manifest", str(tmp_path / "pixi.toml"), "--lock", str(tmp_path / "pixi.lock"), *extra])
    return rc, buffer.getvalue()


def test_the_live_lock_holds_parity_on_the_three_platforms() -> None:
    assert _load().main([]) == 0


def test_one_member_at_another_version_fails_naming_the_package_and_the_environments(tmp_path: Path) -> None:
    rc, out = _run(tmp_path, _lock(b_numpy="2.2.6"))
    assert rc == 1
    assert "estate linux-64: conda numpy resolves to two versions: 2.2.6 in b; 2.3.1 in a" in out


def test_an_environment_outside_the_group_may_differ(tmp_path: Path) -> None:
    rc, out = _run(tmp_path, _lock(b_numpy="2.3.1"))
    assert rc == 0, out


def test_a_named_platform_absent_from_the_lock_fails(tmp_path: Path) -> None:
    rc, out = _run(tmp_path, _lock(b_numpy="2.3.1", platforms=("linux-64",)), "--platform", "linux-64", "--platform", "win-64")
    assert rc == 1
    assert "platform win-64 is absent from the lock" in out


def test_a_conda_url_names_its_package_and_version() -> None:
    module = _load()
    parse = module._name_version_from_url
    assert parse("https://x/noarch/conda-forge-pinning-2026.12.01.12.00.00-hd8ed1ab_0.conda") == (
        "conda-forge-pinning",
        "2026.12.01.12.00.00",
    )
    assert parse("https://x/linux-64/libgcc-15.2.0-h767d61c_7.tar.bz2") == ("libgcc", "15.2.0")
    assert parse("src/shared/packages/pyforge-core") is None


@pytest.mark.parametrize("text", ["version: [unclosed\n", "- a list, not a lock\n"])
def test_a_lock_it_cannot_read_exits_2(tmp_path: Path, text: str) -> None:
    """The review of steward Epic 159: an unparseable lock, or one that is not a mapping, is exit 2 (could not read),
    never a traceback and never a finding."""
    module = _load()
    (tmp_path / "pixi.toml").write_text(MANIFEST, encoding="utf-8")
    (tmp_path / "pixi.lock").write_text(text, encoding="utf-8")
    assert module.main(["--manifest", str(tmp_path / "pixi.toml"), "--lock", str(tmp_path / "pixi.lock")]) == 2
