"""Marshal Story 139.17 (MARSHL-CAP-201): this checkout's seeded regions and seed state after the move.

After ``marshal seed update`` the ``model-ignores`` region of ``.gitignore`` and the ``model-badge`` region of
``README.md`` equal their packaged templates, and ``.marshal/seed-state.yml`` records no artifact the manifest retired
(the switch launcher's record goes with the launcher). The state's skips stay as they were, so the five instruction
files and ``_bmad-output/PROJECTS.md`` they name stay outside the tool's writes.

Marked ``live_tree``: it reads this checkout's ``.gitignore``, ``README.md`` and seed state.
"""

from __future__ import annotations

from importlib import resources
from pathlib import Path

import pytest

from pyforge.marshal.seed.detect.hashes import region_body_text
from pyforge.marshal.seed.model.manifest import load_manifest
from pyforge.marshal.seed.regions.markers import RegionFormat, region_sha
from pyforge.marshal.seed.regions.parse import parse_regions
from pyforge.marshal.seed.state.store import read_state

pytestmark = pytest.mark.live_tree

REPO_ROOT = Path(__file__).resolve().parents[6]

# The skips the state recorded at adoption (Story 86.2) and still records: the move changes none of them.
_RECORDED_SKIPS = (
    ".cursor/rules/specs.mdc",
    ".github/copilot-instructions.md",
    "AGENTS.md",
    "CLAUDE.md",
    "GEMINI.md",
    "_bmad-output/PROJECTS.md",
    "_bmad-output/implementation-artifacts",
    "_bmad-output/planning-artifacts",
    "docs/specs/",
)


@pytest.fixture(scope="module")
def manifest():
    manifest_ref = resources.files("pyforge.marshal.seed.templates") / "manifest.yaml"
    with resources.as_file(manifest_ref) as manifest_path:
        return load_manifest(manifest_path)


@pytest.mark.parametrize(
    ("path", "region", "fmt", "fragment"),
    [
        (".gitignore", "model-ignores", RegionFormat.HASH, "model-ignores.gitignore.j2"),
        ("README.md", "model-badge", RegionFormat.HTML, "model-badge.md.j2"),
    ],
)
def test_the_seeded_region_equals_its_template(path: str, region: str, fmt: RegionFormat, fragment: str):
    text = (REPO_ROOT / path).read_text(encoding="utf-8")
    spans = [span for span in parse_regions(text, fmt) if span.name == region]
    assert len(spans) == 1, f"{path} holds {len(spans)} {region} regions"
    template = (resources.files("pyforge.marshal.seed.templates") / "files" / fragment).read_text(encoding="utf-8")
    assert region_body_text(text, spans[0]) == template
    assert spans[0].sha == region_sha(template)


def test_the_seed_state_records_no_artifact_the_manifest_retired(manifest):
    state = read_state(REPO_ROOT)
    assert state is not None
    declared = {entry.id for entry in manifest.entries}
    assert sorted(record.id for record in state.managed if record.id not in declared) == []


def test_the_seed_state_keeps_the_skips_it_recorded():
    state = read_state(REPO_ROOT)
    assert state is not None
    assert tuple(state.skips) == _RECORDED_SKIPS
