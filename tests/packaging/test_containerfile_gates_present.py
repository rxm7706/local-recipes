"""The root Containerfile's build-time gates stay present and match what the image ships."""

from __future__ import annotations

import re
from pathlib import Path

_REPO = Path(__file__).resolve().parents[2]
_CONTAINERFILE = _REPO / "Containerfile"
_PIXI = _REPO / "pixi.toml"
_STATIONS = frozenset({"marshal", "steward", "atlas", "warden", "doctor", "mason", "herald", "scribe"})


def _runtime_stage(text: str) -> str:
    marker = "FROM --platform=linux/amd64 ubuntu:24.04"
    start = text.index(marker)
    return text[start:]


def _uncommented(stage: str, needle: str) -> bool:
    return any(needle in line and not line.lstrip().startswith("#") for line in stage.splitlines())


def test_the_three_gates_are_present_and_uncommented():
    stage = _runtime_stage(_CONTAINERFILE.read_text(encoding="utf-8"))
    assert _uncommented(stage, "container-gates secrets-scan /pyforge /shell-hook.sh /entrypoint.sh")
    assert _uncommented(stage, "container-gates cli-smoke")
    assert _uncommented(stage, 'VOLUME ["/pyforge/.steward"')


def test_cli_smoke_names_the_pyforge_container_stations():
    stage = _runtime_stage(_CONTAINERFILE.read_text(encoding="utf-8"))
    named = {token.split()[0].removeprefix("pyforge-") for token in re.findall(r"--cli '([^']+)'", stage)}
    features = re.search(r"^pyforge-container = \{ features = \[([^\]]+)\]", _PIXI.read_text(encoding="utf-8"), re.M)
    assert features is not None
    station_features = {
        token.strip().strip('"').removeprefix("pyforge-")
        for token in features.group(1).split(",")
        if token.strip().strip('"').removeprefix("pyforge-") in _STATIONS
    }
    assert named == station_features == _STATIONS


def test_runtime_copy_destinations_sit_under_a_secrets_scan_root():
    stage = _runtime_stage(_CONTAINERFILE.read_text(encoding="utf-8"))
    scan = re.search(r"secrets-scan((?: /[\w./-]+)+)", stage)
    assert scan is not None
    roots = tuple(scan.group(1).split())
    destinations = re.findall(r"^COPY\b.*\s(/[\w./-]+)\s*$", stage, re.M)
    generated = re.findall(r"> (/[\w./-]+)", stage)
    for path in (*destinations, *generated):
        assert any(path == root or path.startswith(root.rstrip("/") + "/") for root in roots), path


def test_scribe_changelog_includes_ascend_by_changeset_number():
    text = (_REPO / "src/platform/db/changelog/db.changelog-master.yaml").read_text(encoding="utf-8")
    includes = re.findall(r"file: changes/(pyforge-scribe-\d+-[^.\n]+)\.sql", text)
    numbers = [int(re.search(r"pyforge-scribe-(\d+)", name).group(1)) for name in includes]
    assert numbers == [1, 2, 3, 4]
