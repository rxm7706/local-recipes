"""DW-5-1-5 (Story 38.1): --version argv literals live in one constant per engine.

Own module so ``steward preflight prove-row`` can judge a new test without
origin/main's pytest exit-4 (node not found in an existing file).
"""

from __future__ import annotations

import importlib.util
import subprocess
import types
from pathlib import Path

import pytest

from pyforge.warden import engines
from pyforge.warden.engines import DeptryEngine, OsvEngine, run_doctor_checks
from pyforge.warden.inventory import PypiIdentity, ResolvedInventory, merge_components
from pyforge.warden.models import ScannedManifest
from pyforge.warden.vuln import OSV_DB_CACHE_ENV_VAR

TESTS_ROOT = Path(__file__).resolve().parent.parent
FIXTURES = TESTS_ROOT / "fixtures"
OSV_RECORDS_DIR = FIXTURES / "osv-db" / "pypi"

MANIFEST = ScannedManifest(path="pyproject.toml", kind="pyproject.toml")
FIXTURE_PACKAGE = "pdos-vuln-fixture"
FIXTURE_VERSION = "1.0.0"


def _load_builder():
    """Import ``fixtures/osv_db_builder`` by path — same as
    ``test_osv_engine_exit_codes.py``."""
    module_path = FIXTURES / "osv_db_builder.py"
    spec = importlib.util.spec_from_file_location("osv_db_builder", module_path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.fixture(scope="module")
def offline_cache(tmp_path_factory: pytest.TempPathFactory) -> Path:
    """A REAL, content-valid offline DB so ``OsvEngine.run`` reaches its
    version pre-flight (mirrors ``test_osv_engine_exit_codes.py``)."""
    builder = _load_builder()
    cache_root = tmp_path_factory.mktemp("osv-version-argv-cache")
    return builder.build_offline_db(OSV_RECORDS_DIR, cache_root)


def test_version_argv_constants_reach_self_check_and_engine_preflight(monkeypatch, tmp_path):
    """With each engine's --version argv constant monkeypatched to a
    sentinel, the self-check and DeptryEngine's pre-flight pass that
    sentinel to the process runner."""
    seen: list[list[str]] = []

    def fake_run(argv, **kwargs):
        seen.append(list(argv))
        owner = argv[0]
        if "deptry" in owner:
            stdout = b"deptry 0.25.3\n"
        else:
            stdout = b"osv-scanner version: 2.4.1\n"
        return types.SimpleNamespace(returncode=0, stdout=stdout, stderr=b"")

    monkeypatch.setattr(subprocess, "run", fake_run)
    monkeypatch.setattr(engines, "DEPTRY_VERSION_ARGV", ["sentinel-deptry", "--version"])
    monkeypatch.setattr(engines, "OSV_SCANNER_VERSION_ARGV", ["sentinel-osv", "--version"])

    run_doctor_checks(tmp_path)
    assert ["sentinel-deptry", "--version"] in seen
    assert ["sentinel-osv", "--version"] in seen

    seen.clear()
    inventory = ResolvedInventory(
        components=merge_components(()),
        resolved_scan_set=(ScannedManifest(path="pyproject.toml", kind="pyproject.toml"),),
    )
    DeptryEngine().run(tmp_path, inventory)
    assert ["sentinel-deptry", "--version"] in seen


def test_osv_engine_run_preflight_uses_version_argv_constant(monkeypatch, tmp_path, offline_cache, component_factory):
    """W2: ``OsvEngine.run``'s version pre-flight reads ``OSV_SCANNER_VERSION_ARGV``.

    Reuses the offline-DB setup of ``test_osv_engine_exit_codes.py`` so the
    content pre-flight passes and the version check is actually reached.
    """
    seen: list[list[str]] = []
    sentinel = ["sentinel-osv-run", "--version"]

    def fake_run(argv, **kwargs):
        seen.append(list(argv))
        if list(argv) == sentinel or argv[:2] == sentinel[:2]:
            return types.SimpleNamespace(
                returncode=0,
                stdout=b"osv-scanner version: 2.4.1\n",
                stderr=b"",
            )
        # Scan call after a passing version check: write empty JSON.
        if "--output-file" in argv:
            out_path = argv[argv.index("--output-file") + 1]
            Path(out_path).write_text("{}", encoding="utf-8")
        return types.SimpleNamespace(returncode=0, stdout=b"", stderr=b"")

    monkeypatch.setenv(OSV_DB_CACHE_ENV_VAR, str(offline_cache))
    monkeypatch.setattr(subprocess, "run", fake_run)
    monkeypatch.setattr(engines, "OSV_SCANNER_VERSION_ARGV", sentinel)

    inventory = ResolvedInventory(
        components=(
            component_factory(
                name=FIXTURE_PACKAGE,
                version=FIXTURE_VERSION,
                pypi_identity=PypiIdentity(name=FIXTURE_PACKAGE, version=FIXTURE_VERSION),
            ),
        ),
        resolved_scan_set=(MANIFEST,),
    )
    OsvEngine().run(tmp_path, inventory)
    assert sentinel in seen
