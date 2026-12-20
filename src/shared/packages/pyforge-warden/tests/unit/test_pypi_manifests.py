"""Story 36.1 -- requirements.txt and the PyPI lockfiles reach osv-scanner's own parsers (CAP-2).

Every format is a planted fixture pinning ``pdos-vuln-fixture-high==1.0.0`` (the ambient offline
database's ``PDOS-FIXTURE-0002``, conftest's ``_osv_ambient_db_env``) and ``pdos-clean-alpha==2.0.0``
(no advisory). The flag ``pyforge.warden.pypi_manifests`` is read from a flagd tree written per test,
once ``"on"`` and once ``"off"``.
"""

from __future__ import annotations

import json
import shutil
import sys
from io import StringIO
from pathlib import Path

import pytest
from pyforge.core import flags as core_flags

from pyforge.warden.cli import main as warden_main
from pyforge.warden.discovery import _DISCOVERED_KINDS, discover, discovered_manifest_names
from pyforge.warden.models import (
    ErrorKind,
    ErrorRecord,
    ExtractionMode,
    IdentitySource,
    ScannedManifest,
    WithholdReason,
)
from pyforge.warden.pypi_manifests import (
    PYPI_LOCKFILE_KINDS,
    PYPI_MANIFEST_KINDS,
    PYPI_MANIFESTS_FLAG,
    REQUIREMENTS_TXT_KIND,
    _read_requirements,
    editable_project_root_names,
    lockfile_components,
    osv_packages,
    parse_pypi_manifest,
    requirements_components,
)

FIXTURES = Path(__file__).resolve().parents[1] / "fixtures"
VULN = "pdos-vuln-fixture-high"
CLEAN = "pdos-clean-alpha"
VULN_FINDING = "vuln:PDOS-FIXTURE-0002:pdos-vuln-fixture-high@1.0.0"

_PLANTED: dict[str, str] = {
    "requirements.txt": f"{VULN}==1.0.0\n{CLEAN}==2.0.0\n",
    "poetry.lock": (
        f'[[package]]\nname = "{VULN}"\nversion = "1.0.0"\ndescription = ""\noptional = false\n'
        'python-versions = "*"\nfiles = []\n\n'
        f'[[package]]\nname = "{CLEAN}"\nversion = "2.0.0"\ndescription = ""\noptional = false\n'
        'python-versions = "*"\nfiles = []\n\n'
        '[metadata]\nlock-version = "2.0"\npython-versions = "^3.11"\ncontent-hash = "0000"\n'
    ),
    "pdm.lock": (
        '[metadata]\ngroups = ["default"]\nstrategy = ["cross_platform"]\nlock_version = "4.4"\n'
        'content_hash = "sha256:0000"\n\n'
        f'[[package]]\nname = "{VULN}"\nversion = "1.0.0"\nsummary = ""\ngroups = ["default"]\n\n'
        f'[[package]]\nname = "{CLEAN}"\nversion = "2.0.0"\nsummary = ""\ngroups = ["default"]\n'
    ),
    "uv.lock": (
        'version = 1\nrequires-python = ">=3.11"\n\n'
        f'[[package]]\nname = "{VULN}"\nversion = "1.0.0"\nsource = {{ registry = "https://pypi.org/simple" }}\n\n'
        f'[[package]]\nname = "{CLEAN}"\nversion = "2.0.0"\nsource = {{ registry = "https://pypi.org/simple" }}\n'
    ),
    "Pipfile.lock": json.dumps(
        {
            "_meta": {"hash": {"sha256": "0000"}, "pipfile-spec": 6, "requires": {}, "sources": []},
            "default": {VULN: {"version": "==1.0.0"}, CLEAN: {"version": "==2.0.0"}},
            "develop": {},
        }
    ),
    "pylock.toml": (
        'lock-version = "1.0"\ncreated-by = "warden-fixture"\n\n'
        f'[[packages]]\nname = "{VULN}"\nversion = "1.0.0"\n\n'
        f'[[packages]]\nname = "{CLEAN}"\nversion = "2.0.0"\n'
    ),
}


def _pypi_flagd_tree(directory: Path, variant: str) -> Path:
    """A flagd tree holding only the PyPI manifest flag, ``variant`` in every environment."""
    directory.mkdir(parents=True, exist_ok=True)
    tree = directory / "flags.json"
    entry = {
        "state": "ENABLED",
        "variants": {"on": True, "off": False},
        "defaultVariant": variant,
        "metadata": {
            "owner": "warden",
            "story": "36-1-warden-discovers-requirements-txt-and-the-pypi-lockfiles",
            "created": "2026-11-29",
            # The clock runs only while the key renders ON everywhere (pyforge.core.flags.check_metadata).
            "on_everywhere": "2026-11-29" if variant == "on" else "",
            "cleanup_by": "2027-02-27" if variant == "on" else "",
        },
    }
    tree.write_text(json.dumps({"flags": {PYPI_MANIFESTS_FLAG: entry}}), encoding="utf-8")
    overlays = {environment: {PYPI_MANIFESTS_FLAG: variant} for environment in ("dev", "staging", "production")}
    (directory / core_flags.OVERLAYS_FILE_NAME).write_text(json.dumps(overlays), encoding="utf-8")
    return tree


def _use_flag(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, *, on: bool) -> None:
    tree = _pypi_flagd_tree(tmp_path / "flags-on", "on") if on else _pypi_flagd_tree(tmp_path / "flags-off", "off")
    monkeypatch.setenv("PYFORGE_ENVIRONMENT", "dev")
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(tree))


def _plant(directory: Path, *kinds: str) -> Path:
    directory.mkdir(parents=True, exist_ok=True)
    for kind in kinds:
        (directory / kind).write_text(_PLANTED[kind], encoding="utf-8")
    return directory


def _scan(project: Path, monkeypatch: pytest.MonkeyPatch, *extra: str) -> tuple[int, str]:
    buffer = StringIO()
    monkeypatch.setattr(sys, "stdout", buffer)
    exit_code = warden_main(["scan", str(project), "--format", "json", *extra])
    return exit_code, buffer.getvalue()


def _scan_json(project: Path, monkeypatch: pytest.MonkeyPatch, *extra: str) -> tuple[int, dict]:
    exit_code, text = _scan(project, monkeypatch, *extra)
    return exit_code, json.loads(text)


# --- discovery follows the flag --------------------------------------------------------------


def test_flag_off_discovery_reads_no_pypi_manifest(tmp_path: Path) -> None:
    project = _plant(tmp_path / "repo", *PYPI_MANIFEST_KINDS)
    assert discover(project) == ()
    assert discover(project, include_pypi_manifests=False) == ()


def test_flag_on_discovery_reads_every_pypi_manifest_in_order(tmp_path: Path) -> None:
    project = _plant(tmp_path / "repo", *PYPI_MANIFEST_KINDS)
    _plant(project / "nested", REQUIREMENTS_TXT_KIND)
    manifests = discover(project, include_pypi_manifests=True)
    assert tuple(m.kind for m in manifests) == (*PYPI_MANIFEST_KINDS, REQUIREMENTS_TXT_KIND)
    assert manifests[-1].path == "nested/requirements.txt"


def test_discovered_manifest_names_follow_the_flag(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """The compliance upload admits exactly what a scan reads (Story 29.1's accessor)."""
    _use_flag(tmp_path, monkeypatch, on=False)
    assert discovered_manifest_names() == _DISCOVERED_KINDS
    _use_flag(tmp_path, monkeypatch, on=True)
    assert discovered_manifest_names() == _DISCOVERED_KINDS + PYPI_MANIFEST_KINDS


# --- each format is parsed by osv-scanner's own parser ----------------------------------------


@pytest.mark.parametrize("kind", PYPI_MANIFEST_KINDS)
def test_osv_scanner_parses_each_format(kind: str, tmp_path: Path) -> None:
    project = _plant(tmp_path / "repo", kind)
    parsed = parse_pypi_manifest(project, ScannedManifest(path=kind, kind=kind))
    assert parsed.errors == ()
    assert [(c.name, c.version, c.vuln_matchable) for c in parsed.components] == [
        (CLEAN, "2.0.0", True),
        (VULN, "1.0.0", True),
    ]
    expected_source = IdentitySource.NATIVE if kind == REQUIREMENTS_TXT_KIND else IdentitySource.LOCK
    assert {c.identity_source for c in parsed.components} == {expected_source}
    assert {c.provenance[0].manifest for c in parsed.components} == {kind}


@pytest.mark.parametrize("kind", PYPI_MANIFEST_KINDS)
def test_flag_on_scan_assesses_each_format(kind: str, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    project = _plant(tmp_path / "repo", kind)
    _use_flag(tmp_path, monkeypatch, on=True)
    exit_code, report = _scan_json(project, monkeypatch, "--warn-only")
    assert exit_code == 0
    assert report["errors"] == []
    assert report["resolved_scan_set"] == [{"kind": kind, "path": kind}]
    assert report["inventory_count"] == 2
    assert VULN_FINDING in {finding["id"] for finding in report["findings"]}
    vulnerability = next(row for row in report["coverage"] if row["axis"] == "vulnerability")
    assert vulnerability["deps_total"] == vulnerability["deps_assessed"] == 2
    expected_depth = "locked-closure" if kind in PYPI_LOCKFILE_KINDS else "direct-only"
    assert vulnerability["resolution_depth"] == expected_depth


def test_requirements_only_folder_exits_2_with_the_flag_off_and_scans_with_it_on(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The deferred row's probe: a folder holding only requirements.txt and app.py."""
    project = tmp_path / "app"
    project.mkdir()
    (project / "app.py").write_text("import requests\n", encoding="utf-8")
    (project / "requirements.txt").write_text("requests==2.31.0\n", encoding="utf-8")

    _use_flag(tmp_path, monkeypatch, on=False)
    exit_code, report = _scan_json(project, monkeypatch, "--warn-only")
    assert exit_code == 2
    assert [error["kind"] for error in report["errors"]] == ["unparsable-manifest"]
    assert "no recognized manifest found" in report["errors"][0]["message"]

    _use_flag(tmp_path, monkeypatch, on=True)
    exit_code, report = _scan_json(project, monkeypatch, "--warn-only")
    assert exit_code == 0
    assert report["errors"] == []
    assert report["resolved_scan_set"] == [{"kind": "requirements.txt", "path": "requirements.txt"}]
    assert report["inventory_count"] == 1


def test_flag_off_report_is_byte_identical_with_or_without_pypi_manifests(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    base = shutil.copytree(FIXTURES / "projects" / "vuln_high", tmp_path / "a" / "proj")
    planted = _plant(shutil.copytree(base, tmp_path / "b" / "proj"), *PYPI_MANIFEST_KINDS)
    _use_flag(tmp_path, monkeypatch, on=False)
    assert _scan(base, monkeypatch) == _scan(planted, monkeypatch)


def test_a_pyproject_project_keeps_its_path_with_the_flag_on(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    project = shutil.copytree(FIXTURES / "projects" / "vuln_high", tmp_path / "proj")
    _use_flag(tmp_path, monkeypatch, on=False)
    off = _scan(project, monkeypatch)
    _use_flag(tmp_path, monkeypatch, on=True)
    assert _scan(project, monkeypatch) == off


def test_a_lockfile_beside_pyproject_is_scanned_too(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Union coverage: the pyproject entry and the lock's exact version fold into one component."""
    project = _plant(shutil.copytree(FIXTURES / "projects" / "vuln_high", tmp_path / "proj"), "uv.lock")
    _use_flag(tmp_path, monkeypatch, on=True)
    _exit_code, report = _scan_json(project, monkeypatch, "--warn-only")
    assert [entry["kind"] for entry in report["resolved_scan_set"]] == ["pyproject.toml", "uv.lock"]
    assert report["inventory_count"] == 2
    vulnerability = next(row for row in report["coverage"] if row["axis"] == "vulnerability")
    assert vulnerability["resolution_depth"] == "locked-closure"


# --- requirements.txt: a version only from an exact pin, and no line dropped -------------------


def test_requirements_keeps_only_exact_pins_and_drops_no_line(tmp_path: Path) -> None:
    project = tmp_path / "repo"
    project.mkdir()
    (project / "base.txt").write_text("pdos-included==9.9\n", encoding="utf-8")
    (project / "constraints.txt").write_text("pdos-constrained==7.7\n", encoding="utf-8")
    (project / "requirements.txt").write_text(
        "# a comment\n"
        "-r base.txt\n"
        "-c constraints.txt\n"
        "-e .\n"
        "-e git+https://example.invalid/r.git#egg=pdos-vcs\n"
        "--index-url https://example.invalid/simple\n"
        "pdos-exact==1.0.0 \\\n"
        "    --hash=sha256:00\n"
        "pdos-ranged>=2.0\n"
        "zope.interface==5.0\n"
        "pdos-url @ https://example.invalid/x.whl\n"
        "./local/path\n",
        encoding="utf-8",
    )
    parsed = parse_pypi_manifest(project, ScannedManifest(path=REQUIREMENTS_TXT_KIND, kind=REQUIREMENTS_TXT_KIND))
    assert parsed.errors == ()
    by_name = {c.name: c for c in parsed.components}
    assert (by_name["pdos-exact"].version, by_name["pdos-exact"].vuln_matchable) == ("1.0.0", True)
    assert by_name["pdos-included"].version == "9.9"  # osv-scanner follows the include; its line pins it
    ranged = by_name["pdos-ranged"]  # osv-scanner 2.4.0 returns the bound "2.0" as a version
    assert (ranged.version, ranged.vuln_matchable, ranged.indeterminate_reason) == (
        None,
        False,
        WithholdReason.RANGE_ONLY,
    )
    assert "zope.interface" in by_name  # osv-scanner 2.4.0 drops dotted names; the line stays visible
    raw = {c.name for c in parsed.components if c.extraction_mode is ExtractionMode.RAW_MALFORMED}
    assert raw == {"-e git+https://example.invalid/r.git#egg=pdos-vcs", "pdos-url @ https://example.invalid/x.whl"}
    assert "pdos-constrained" not in by_name
    assert len(parsed.components) == 6


def test_a_line_the_parser_dropped_stays_visible_and_withheld(tmp_path: Path) -> None:
    requirements = tmp_path / "requirements.txt"
    requirements.write_text("zope.interface==5.0\npdos-a~=1.4\npdos-b\n", encoding="utf-8")
    read = _read_requirements(requirements, tmp_path)
    # osv-scanner listed only pdos-a, at its lower bound, and pdos-b with no version.
    components = requirements_components([("pdos-a", "1.4"), ("pdos-b", "")], read, "requirements.txt")
    by_name = {c.name: c for c in components}
    assert set(by_name) == {"zope.interface", "pdos-a", "pdos-b"}
    assert all(c.version is None and not c.vuln_matchable for c in components)
    assert by_name["zope.interface"].indeterminate_reason is WithholdReason.NO_VERSION
    assert by_name["pdos-a"].indeterminate_reason is WithholdReason.RANGE_ONLY
    assert by_name["pdos-b"].indeterminate_reason is WithholdReason.NO_VERSION
    assert by_name["zope.interface"].pypi_identity is not None
    assert by_name["zope.interface"].pypi_identity.name == "zope-interface"


def test_an_include_outside_the_scan_target_confirms_nothing(tmp_path: Path) -> None:
    (tmp_path / "outside.txt").write_text("pdos-out==1.0\n", encoding="utf-8")
    project = tmp_path / "repo"
    project.mkdir()
    requirements = project / "requirements.txt"
    requirements.write_text("-r ../outside.txt\n-r requirements.txt\n", encoding="utf-8")
    read = _read_requirements(requirements, project)
    assert read.lines == () and read.raw == ()
    components = requirements_components([("pdos-out", "1.0")], read, "requirements.txt")
    assert [(c.name, c.version, c.indeterminate_reason) for c in components] == [
        ("pdos-out", None, WithholdReason.NO_VERSION)
    ]


# --- nothing outside the scan target is read, by Warden or by osv-scanner ----------------------
#
# osv-scanner 2.4.0 follows a ``-r`` include itself (measured under strace 2026-11-29): an include
# that left the target put the outside file's package into the report. Each case below plants
# ``tmp/outside/secret.txt`` and an include reaching it; the manifest is refused before osv-scanner
# runs, and the outside package appears nowhere.

SECRET = "pdos-secret-outside"


def _outside_secret(tmp_path: Path) -> Path:
    outside = tmp_path / "outside"
    outside.mkdir()
    secret = outside / "secret.txt"
    secret.write_text(f"{SECRET}==9.9.9\n", encoding="utf-8")
    return secret


def _no_engine(monkeypatch: pytest.MonkeyPatch) -> None:
    def _refuse(*_args: object, **_kwargs: object) -> None:
        raise AssertionError("osv-scanner ran on a manifest whose include leaves the scan target")

    monkeypatch.setattr("pyforge.warden.engines._engine_env", _refuse)
    monkeypatch.setattr("pyforge.warden.engines._check_engine_version", _refuse)


def _assert_refused(parsed: object, *needles: str) -> None:
    assert parsed.components == ()  # type: ignore[attr-defined]
    [error] = parsed.errors  # type: ignore[attr-defined]
    assert (error.kind, error.owner) == (ErrorKind.UNPARSABLE_MANIFEST, "pypi-manifests")
    for needle in needles:
        assert needle in error.message
    assert SECRET not in error.message


_ESCAPING_INCLUDES: dict[str, str] = {
    "dot-dot": "-r ../outside/secret.txt",
    "requirement-equals": "--requirement=../outside/secret.txt",
    "requirement-space": "--requirement ../outside/secret.txt",
    "constraint": "-c ../outside/secret.txt",
    "constraint-equals": "--constraint=../outside/secret.txt",
    # osv-scanner keeps the "=" in a path component ("=..") that the next ".." cleans away.
    "short-equals": "-r=../../../outside/secret.txt",
    # osv-scanner splits lines on "\n" only and drops the whitespace in a path: "ok.txt/../../outside/...".
    "form-feed": "-r ok.txt\x0c/../../outside/secret.txt",
    "split-path": "-r ../out side/secret.txt",
}


@pytest.mark.parametrize("include", list(_ESCAPING_INCLUDES.values()), ids=list(_ESCAPING_INCLUDES))
def test_an_include_that_leaves_the_target_refuses_the_manifest(
    include: str, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    _outside_secret(tmp_path)
    project = tmp_path / "repo"
    project.mkdir()
    (project / "requirements.txt").write_text(f"requests==2.31.0\n{include}\n", encoding="utf-8")
    _no_engine(monkeypatch)
    parsed = parse_pypi_manifest(project, ScannedManifest(path=REQUIREMENTS_TXT_KIND, kind=REQUIREMENTS_TXT_KIND))
    _assert_refused(parsed, "leaves the scan target", "in requirements.txt")


def test_an_absolute_include_refuses_the_manifest(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    secret = _outside_secret(tmp_path)
    project = tmp_path / "repo"
    project.mkdir()
    (project / "requirements.txt").write_text(f"-r {secret}\n", encoding="utf-8")
    _no_engine(monkeypatch)
    parsed = parse_pypi_manifest(project, ScannedManifest(path=REQUIREMENTS_TXT_KIND, kind=REQUIREMENTS_TXT_KIND))
    _assert_refused(parsed, "leaves the scan target", "'-r /")


def test_an_include_through_a_symlink_refuses_the_manifest(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    secret = _outside_secret(tmp_path)
    project = tmp_path / "repo"
    project.mkdir()
    (project / "vendor").symlink_to(secret.parent, target_is_directory=True)
    (project / "requirements.txt").write_text("-r vendor/secret.txt\n", encoding="utf-8")
    _no_engine(monkeypatch)
    parsed = parse_pypi_manifest(project, ScannedManifest(path=REQUIREMENTS_TXT_KIND, kind=REQUIREMENTS_TXT_KIND))
    _assert_refused(parsed, "'-r vendor/secret.txt' in requirements.txt leaves the scan target")


def test_a_nested_include_that_escapes_refuses_the_manifest(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    _outside_secret(tmp_path)
    project = tmp_path / "repo"
    (project / "reqs").mkdir(parents=True)
    (project / "requirements.txt").write_text("-r reqs/base.txt\nrequests==2.31.0\n", encoding="utf-8")
    (project / "reqs" / "base.txt").write_text("-r ../../outside/secret.txt\n", encoding="utf-8")
    _no_engine(monkeypatch)
    parsed = parse_pypi_manifest(project, ScannedManifest(path=REQUIREMENTS_TXT_KIND, kind=REQUIREMENTS_TXT_KIND))
    _assert_refused(parsed, "'-r ../../outside/secret.txt' in reqs/base.txt leaves the scan target")


def test_an_escaping_include_fails_the_scan_and_names_no_outside_package(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The review's probe, end to end: the escape is an error (exit 2), never a quiet report."""
    _outside_secret(tmp_path)
    project = tmp_path / "repo"
    project.mkdir()
    (project / "base.txt").write_text("urllib3==1.26.0\n", encoding="utf-8")
    (project / "requirements.txt").write_text(
        "-r ../outside/secret.txt\n-r base.txt\nrequests==2.31.0\n", encoding="utf-8"
    )
    _use_flag(tmp_path, monkeypatch, on=True)
    exit_code, text = _scan(project, monkeypatch, "--warn-only")
    report = json.loads(text)
    assert exit_code == 2
    assert [(e["kind"], e["owner"]) for e in report["errors"]] == [("unparsable-manifest", "pypi-manifests")]
    assert "leaves the scan target" in report["errors"][0]["message"]
    assert SECRET not in text


def test_includes_inside_the_target_still_work(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Inside includes, nested, by ``=`` and through an inside symlink, keep working; a missing one is skipped."""
    project = tmp_path / "repo"
    (project / "reqs" / "deep").mkdir(parents=True)
    (project / "linked").symlink_to(project / "reqs", target_is_directory=True)
    (project / "requirements.txt").write_text(
        f"{VULN}==1.0.0\n-r reqs/base.txt\n--requirement=linked/deep/more.txt\n-c reqs/../reqs/c.txt\n-r missing.txt\n",
        encoding="utf-8",
    )
    (project / "reqs" / "base.txt").write_text(f"{CLEAN}==2.0.0\n-r deep/more.txt\n", encoding="utf-8")
    (project / "reqs" / "deep" / "more.txt").write_text("pdos-deeper==3.0\n", encoding="utf-8")
    (project / "reqs" / "c.txt").write_text(f"{CLEAN}==2.0.0\n", encoding="utf-8")
    parsed = parse_pypi_manifest(project, ScannedManifest(path=REQUIREMENTS_TXT_KIND, kind=REQUIREMENTS_TXT_KIND))
    assert parsed.errors == ()
    assert [(c.name, c.version) for c in parsed.components] == [
        (CLEAN, "2.0.0"),
        ("pdos-deeper", "3.0"),
        (VULN, "1.0.0"),
    ]


def test_an_include_chain_deeper_than_the_cap_is_refused(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """A symlink loop (``loop -> .``) nests without end; past the cap the guard cannot vouch for it."""
    project = tmp_path / "repo"
    project.mkdir()
    (project / "loop").symlink_to(project, target_is_directory=True)
    (project / "requirements.txt").write_text("-r loop/requirements.txt\n", encoding="utf-8")
    _no_engine(monkeypatch)
    parsed = parse_pypi_manifest(project, ScannedManifest(path=REQUIREMENTS_TXT_KIND, kind=REQUIREMENTS_TXT_KIND))
    _assert_refused(parsed, "includes nest deeper than 8 levels")


def test_an_include_that_is_no_regular_file_is_refused(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    project = tmp_path / "repo"
    (project / "reqs").mkdir(parents=True)
    (project / "requirements.txt").write_text("-r reqs\n", encoding="utf-8")
    _no_engine(monkeypatch)
    parsed = parse_pypi_manifest(project, ScannedManifest(path=REQUIREMENTS_TXT_KIND, kind=REQUIREMENTS_TXT_KIND))
    _assert_refused(parsed, "include reqs is not a regular file")


def test_an_oversized_include_is_refused(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    project = tmp_path / "repo"
    project.mkdir()
    (project / "requirements.txt").write_text("-r big.txt\n", encoding="utf-8")
    (project / "big.txt").write_bytes(b"# padding\n" * 100_001)
    _no_engine(monkeypatch)
    parsed = parse_pypi_manifest(project, ScannedManifest(path=REQUIREMENTS_TXT_KIND, kind=REQUIREMENTS_TXT_KIND))
    _assert_refused(parsed, "big.txt exceeds the 1000000-byte size cap")


@pytest.mark.parametrize("kind", [REQUIREMENTS_TXT_KIND, "uv.lock"])
def test_a_manifest_symlinked_outside_the_target_is_refused(
    kind: str, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    outside = _plant(tmp_path / "outside", kind)
    project = tmp_path / "repo"
    project.mkdir()
    (project / kind).symlink_to(outside / kind)
    _no_engine(monkeypatch)
    parsed = parse_pypi_manifest(project, ScannedManifest(path=kind, kind=kind))
    _assert_refused(parsed, f"unparsable manifest {kind}: it resolves outside the scan target")


def test_the_parse_run_reads_no_osv_scanner_config_of_the_target(tmp_path: Path) -> None:
    """osv-scanner reads an ``osv-scanner.toml`` beside the file it parses; through a symlink that is a
    file outside the target, and its ``PackageOverrides`` would drop a package from the listing."""
    outside = tmp_path / "outside"
    outside.mkdir()
    (outside / "osv-scanner.toml").write_text(
        f'[[PackageOverrides]]\nname = "{VULN}"\necosystem = "PyPI"\nignore = true\n', encoding="utf-8"
    )
    project = _plant(tmp_path / "repo", "uv.lock")
    (project / "osv-scanner.toml").symlink_to(outside / "osv-scanner.toml")
    parsed = parse_pypi_manifest(project, ScannedManifest(path="uv.lock", kind="uv.lock"))
    assert parsed.errors == ()
    assert [c.name for c in parsed.components] == [CLEAN, VULN]


def test_uv_lock_editable_project_root_is_not_a_dependency(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """DW-warden-36-1-2: source.editable = "." is the project, not a PyPI component."""
    project = tmp_path / "repo"
    project.mkdir()
    (project / "uv.lock").write_text(
        'version = 1\nrequires-python = ">=3.11"\n\n'
        '[[package]]\nname = "the-root"\nversion = "0.1.0"\nsource = { editable = "." }\n\n'
        '[[package]]\nname = "pdos-clean-alpha"\nversion = "2.0.0"\n'
        'source = { registry = "https://pypi.org/simple" }\n',
        encoding="utf-8",
    )
    document = {
        "results": [
            {
                "packages": [
                    {"package": {"name": "the-root", "version": "0.1.0"}},
                    {"package": {"name": "pdos-clean-alpha", "version": "2.0.0"}},
                ]
            }
        ]
    }
    monkeypatch.setattr("pyforge.warden.engines._check_engine_version", lambda **_kwargs: None)
    monkeypatch.setattr(
        "pyforge.warden.engines._engine_env",
        lambda *_args, **_kwargs: (json.dumps(document), None, 0),
    )
    parsed = parse_pypi_manifest(project, ScannedManifest(path="uv.lock", kind="uv.lock"))
    assert parsed.errors == ()
    assert [c.name for c in parsed.components] == ["pdos-clean-alpha"]
    assert editable_project_root_names(project / "uv.lock") == {"the-root"}


def test_lockfile_components_dedupe_and_withhold_a_versionless_package() -> None:
    components = lockfile_components([("Pdos_A", "1.0"), ("pdos-a", "1.0"), ("pdos-b", "")], "uv.lock")
    assert [(c.pypi_identity.name, c.version) for c in components if c.pypi_identity] == [
        ("pdos-a", "1.0"),
        ("pdos-b", None),
    ]
    assert components[1].indeterminate_reason is WithholdReason.NO_VERSION


def test_osv_packages_skips_malformed_entries() -> None:
    assert osv_packages(None) == []
    assert osv_packages({"results": "nope"}) == []
    document = {
        "results": [
            "skip",
            {"packages": "nope"},
            {"packages": ["skip", {"package": "nope"}, {"package": {"name": ""}}, {"package": {"name": "a"}}]},
        ]
    }
    assert osv_packages(document) == [("a", "")]


# --- failures are typed, never a silent pass ---------------------------------------------------


def test_a_malformed_lockfile_is_an_unparsable_manifest(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    project = tmp_path / "repo"
    project.mkdir()
    (project / "poetry.lock").write_text("this is [not toml\n", encoding="utf-8")
    parsed = parse_pypi_manifest(project, ScannedManifest(path="poetry.lock", kind="poetry.lock"))
    assert [(e.kind, e.owner) for e in parsed.errors] == [(ErrorKind.UNPARSABLE_MANIFEST, "pypi-manifests")]
    _use_flag(tmp_path, monkeypatch, on=True)
    exit_code, report = _scan_json(project, monkeypatch, "--warn-only")
    assert exit_code == 2
    assert [(e["kind"], e["owner"]) for e in report["errors"]] == [("unparsable-manifest", "pypi-manifests")]


def test_an_empty_lockfile_parses_to_no_component(tmp_path: Path) -> None:
    project = tmp_path / "repo"
    project.mkdir()
    (project / "uv.lock").write_text("", encoding="utf-8")
    parsed = parse_pypi_manifest(project, ScannedManifest(path="uv.lock", kind="uv.lock"))
    assert (parsed.components, parsed.errors) == ((), ())


def test_an_untested_osv_scanner_is_refused(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    project = _plant(tmp_path / "repo", "uv.lock")
    refusal = ErrorRecord(kind=ErrorKind.ENGINE_UNAVAILABLE, owner="osv-scanner", message="bad version")
    monkeypatch.setattr("pyforge.warden.engines._check_engine_version", lambda **_kwargs: refusal)
    parsed = parse_pypi_manifest(project, ScannedManifest(path="uv.lock", kind="uv.lock"))
    assert (parsed.components, parsed.errors) == ((), (refusal,))


def test_an_unexpected_exit_code_is_an_engine_failure(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    project = _plant(tmp_path / "repo", "uv.lock")
    monkeypatch.setattr("pyforge.warden.engines._engine_env", lambda *_args, **_kwargs: ("", None, 3))
    parsed = parse_pypi_manifest(project, ScannedManifest(path="uv.lock", kind="uv.lock"))
    assert [e.kind for e in parsed.errors] == [ErrorKind.ENGINE_EXECUTION_FAILED]


def test_an_unreadable_requirements_file_is_an_unparsable_manifest(tmp_path: Path) -> None:
    project = tmp_path / "repo"
    project.mkdir()
    (project / "requirements.txt").write_bytes(b"\xff\xfe not utf-8\n")
    parsed = parse_pypi_manifest(project, ScannedManifest(path="requirements.txt", kind="requirements.txt"))
    assert [e.kind for e in parsed.errors] == [ErrorKind.UNPARSABLE_MANIFEST]


def test_a_crash_in_the_parse_is_an_internal_error_report(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    project = _plant(tmp_path / "repo", "uv.lock")
    _use_flag(tmp_path, monkeypatch, on=True)

    def _boom(*_args: object, **_kwargs: object) -> None:
        raise RuntimeError("boom")

    monkeypatch.setattr("pyforge.warden.pypi_manifests.parse_pypi_manifest", _boom)
    exit_code, report = _scan_json(project, monkeypatch, "--warn-only")
    assert exit_code == 2
    assert [(e["kind"], e["owner"]) for e in report["errors"]] == [("internal-error", "pypi-manifests")]
