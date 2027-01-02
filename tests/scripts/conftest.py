"""Shared pytest fixtures for repo-root ``scripts/`` tests."""

from __future__ import annotations

import sys
from collections.abc import Callable, Iterator
from pathlib import Path

import pytest

_REPO = Path(__file__).resolve().parents[2]
for _pkg in ("pyforge-core", "pyforge-testing-kit"):
    _src = _REPO / "src" / "shared" / "packages" / _pkg / "src"
    if str(_src) not in sys.path:
        sys.path.insert(0, str(_src))


_PARKED_SCRIPT_GATES = {
    "test_missing_preserve_check.py": "missing_preserve_check",
    "test_bmad_loop_baseline_drift_check.py": "bmad_loop_baseline_drift_check",
}


def pytest_sessionstart(session: pytest.Session) -> None:
    """Story 245.1: skip the scripts suite when ``station_suites`` is off on origin/main."""
    del session
    try:
        from pyforge.core.gate_flags import skip_script_if_off
    except ImportError:
        return
    skipped = skip_script_if_off("station_suites")
    if skipped is not None:
        pytest.exit("skipped station_suites: switch off", returncode=0)


@pytest.fixture(autouse=True)
def _force_parked_loop_checks_on(request: pytest.FixtureRequest) -> Iterator[None]:
    """Story 245.1: a fixture test of a parked-loop check forces that gate on."""
    name = _PARKED_SCRIPT_GATES.get(request.path.name)
    if name is None:
        yield
        return
    from pyforge.core.gate_flags import force_gate_on

    with force_gate_on(name):
        yield


@pytest.fixture(name="flag_provider")
def flag_provider(request: pytest.FixtureRequest) -> Iterator[dict[str, bool]]:
    """OpenFeature ON/OFF values for ``@flag_states`` tests (skipped when openfeature is absent)."""
    pytest.importorskip("openfeature")
    from pyforge.testing_kit.flags import installed_flags

    values = dict(getattr(request, "param", None) or {})
    with installed_flags(values):
        yield values


@pytest.fixture(name="docs_map_row")
def docs_map_row(tmp_path: Path) -> Callable[[str], tuple[Path, bytes]]:
    """Write ``tmp_path/docs/map.yaml`` with one ``kind: generated`` row for a page; return the file and its bytes.

    The row carries no ``stamp:`` and is written in the registry's own hand-authored style, so a test that runs a
    docs generator on ``tmp_path`` can compare the file's bytes before and after (doctor Story 30.6).
    """

    def write(page_rel: str) -> tuple[Path, bytes]:
        quadrant = page_rel.split("/", 1)[0]
        text = (
            "schema_version: 1\n"
            "pages:\n"
            f"  - path: {page_rel}\n"
            f"    quadrant: {quadrant}\n"
            "    owner: doctor\n"
            "    kind: generated\n"
            "    generator: scripts/docs_example.py\n"
            "    sources:\n"
            "      - pixi.toml\n"
        )
        path = tmp_path / "docs" / "map.yaml"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return path, path.read_bytes()

    return write
