"""Story 73.1 (SCRIBE-CAP-53): hub listings are derived from the records.

WHEN a hub is read, the listing comes from the records. WHEN capture writes a
record, it writes only that new record. WHILE ``pyforge.scribe.gate.bmad_estate``
is off, a capture still edits the shared hub listing.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from pyforge.testing_kit.flags import flagd_tree
from typer.testing import CliRunner

from pyforge.scribe.capture import capture, read_hub
from pyforge.scribe.cli import app
from pyforge.scribe.models import CaptureRecord

runner = CliRunner()

_BMAD_ESTATE_FLAG = "pyforge.scribe.gate.bmad_estate"


@pytest.fixture()
def memory_root(tmp_path: Path) -> Path:
    root = tmp_path / ".agents" / "memory"
    root.mkdir(parents=True)
    (root / "MEMORY.md").write_text("# Team Memory Index\n", encoding="utf-8")
    (root / "hubs").mkdir()
    for hub in ("feedback", "project", "reference"):
        (root / "hubs" / f"{hub}.md").write_text(f"# {hub.title()}\n\n## Entries\n", encoding="utf-8")
    (root / "feedback").mkdir()
    (root / "project").mkdir()
    (root / "reference").mkdir()
    return root


def _write_record(memory_root: Path, capture_type: str, slug: str, description: str, hub: str) -> None:
    record = CaptureRecord(type=capture_type, name=slug, description=description, text=f"The {slug} body.", hub=hub)  # type: ignore[arg-type]
    path = memory_root / capture_type / f"{slug}.md"
    path.write_text(record.to_frontmatter() + "\n" + record.text + "\n", encoding="utf-8")


def test_a_hub_read_derives_its_listing_from_the_records(memory_root: Path) -> None:
    _write_record(memory_root, "feedback", "run-tests-first", "Run the tests first.", "feedback")
    hub_path = memory_root / "hubs" / "feedback.md"
    before = hub_path.read_bytes()
    # A stale line on the hub file is not the listing a read returns.
    hub_path.write_text(
        hub_path.read_text(encoding="utf-8") + "- [stale](../feedback/stale.md) — A leftover line.\n",
        encoding="utf-8",
    )

    text = read_hub(memory_root, "feedback")

    assert "- [run-tests-first](../feedback/run-tests-first.md) — Run the tests first." in text
    assert "stale.md" not in text
    assert hub_path.read_bytes() != before  # the plant wrote the leftover; the read did not rewrite the hub
    assert "stale.md" in hub_path.read_text(encoding="utf-8")


def test_a_capture_writes_only_the_new_record(memory_root: Path) -> None:
    hubs_before = {path.name: path.read_bytes() for path in (memory_root / "hubs").glob("*.md")}

    result = capture(
        memory_root, "project", "ADR-73: listings come from the records.", description="Listings come from records."
    )

    assert result.path.is_file()
    assert result.path.parent == memory_root / "project"
    for name, payload in hubs_before.items():
        assert (memory_root / "hubs" / name).read_bytes() == payload
    listing = read_hub(memory_root, "project")
    assert result.memory_index_line in listing


def test_flag_off_a_capture_still_edits_the_shared_hub_listing(
    memory_root: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    tree = flagd_tree(tmp_path, {_BMAD_ESTATE_FLAG: "off"})
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(tree))
    hub_path = memory_root / "hubs" / "feedback.md"
    before = hub_path.read_text(encoding="utf-8")

    result = capture(memory_root, "feedback", "Keep the shared listing.", description="Keep the shared listing.")

    after = hub_path.read_text(encoding="utf-8")
    assert after != before
    assert result.memory_index_line in after


def test_the_documented_hub_read_lists_a_flag_on_capture(
    memory_root: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """WHEN a hub is read through the public CLI, the listing comes from the records."""
    monkeypatch.chdir(tmp_path)
    hubs_before = {path.name: path.read_bytes() for path in (memory_root / "hubs").glob("*.md")}

    written = capture(
        memory_root,
        "feedback",
        "A flag-on capture writes only the record.",
        description="A flag-on capture writes only the record.",
        hub="feedback",
    )

    for name, payload in hubs_before.items():
        assert (memory_root / "hubs" / name).read_bytes() == payload
    assert written.record.name not in (memory_root / "hubs" / "feedback.md").read_text(encoding="utf-8")

    result = runner.invoke(app, ["hub", "feedback"])

    assert result.exit_code == 0, result.output
    assert written.memory_index_line in result.stdout
    assert written.record.name in result.stdout


def test_hub_help_and_root_help_list_the_hub_read_verb() -> None:
    root = runner.invoke(app, ["--help"])
    verb = runner.invoke(app, ["hub", "--help"])

    assert root.exit_code == 0, root.output
    assert "hub" in root.stdout
    assert verb.exit_code == 0, verb.output
    assert "derived" in verb.stdout.lower() or "listing" in verb.stdout.lower()


def test_an_unknown_hub_read_exits_2(memory_root: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)

    result = runner.invoke(app, ["hub", "nowhere"])

    assert result.exit_code == 2
    assert result.stdout == ""
    assert "unknown hub" in (result.output + getattr(result, "stderr", "")).lower() or "nowhere" in result.output


@pytest.mark.parametrize("spelling", [["--format", "json"], ["--json"]])
def test_hub_read_in_json_names_the_derived_listing(
    memory_root: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch, spelling: list[str]
) -> None:
    monkeypatch.chdir(tmp_path)
    written = capture(
        memory_root, "project", "JSON hub read lists the record.", description="JSON hub read lists the record."
    )

    result = runner.invoke(app, ["hub", "project", *spelling])

    assert result.exit_code == 0, result.output
    payload = json.loads(result.stdout)
    assert payload["hub"] == "project"
    assert written.memory_index_line in payload["listing"]


def test_capture_help_does_not_claim_every_capture_appends_a_hub_line() -> None:
    result = runner.invoke(app, ["capture", "--help"])
    text = " ".join(result.stdout.split())

    assert result.exit_code == 0, result.output
    assert "its index line under a hub" not in text
    assert "writes only" in text.lower() or "only the new record" in text.lower()
