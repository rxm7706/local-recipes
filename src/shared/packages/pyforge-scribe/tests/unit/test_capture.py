"""Unit tests for pyforge.scribe.capture — the direct-capture write path.

Every test uses `tmp_path` as the injected memory root (never the real repo
`.claude/memory/` tree) — matching the I/O & Edge-Case Matrix in
spec-1-1-package-scaffold-direct-capture-into-team-memory.md.
"""

from __future__ import annotations

import concurrent.futures
from pathlib import Path

import pytest

from pyforge.scribe.capture import capture
from pyforge.scribe.models import CaptureRecord, parse_capture_file

_MEMORY_MD_STARTER = """# Team Memory Index

## Feedback

## Project

## Reference
"""


@pytest.fixture()
def memory_root(tmp_path: Path) -> Path:
    root = tmp_path / ".claude" / "memory"
    root.mkdir(parents=True)
    (root / "MEMORY.md").write_text(_MEMORY_MD_STARTER, encoding="utf-8")
    (root / "hubs").mkdir()
    for hub in ("feedback", "project", "reference"):
        (root / "hubs" / f"{hub}.md").write_text(f"# {hub.title()}\n\n## Entries\n", encoding="utf-8")
    return root


def _other_files(root: Path, exclude: Path) -> list[Path]:
    """Every file under tmp_path's parent that is NOT under `root` or `exclude`."""
    tmp_root = root.parent.parent  # tmp_path
    return [p for p in tmp_root.rglob("*") if p.is_file() and root not in p.parents and p != exclude]


def test_happy_path_writes_file_and_one_index_line(memory_root: Path) -> None:
    result = capture(memory_root, "project", "ADR-005b: in-house gateway replaces LiteLLM")

    assert result.path.exists()
    assert result.path.parent == memory_root / "project"

    content = result.path.read_text(encoding="utf-8")
    assert content.startswith("---\n")
    assert "name: " in content
    assert "metadata:\n  type: project\n" in content
    assert "ADR-005b: in-house gateway replaces LiteLLM" in content

    hub = (memory_root / "hubs" / "project.md").read_text(encoding="utf-8")
    assert hub.count(result.memory_index_line) == 1
    assert result.memory_index_line.startswith("- [adr-005b-in-house-gateway-replaces-litellm](../project/")
    # Exactly one new line landed in the project hub, and no other hub grew.
    assert hub.split("## Entries", 1)[1].count("- [") == 1
    for other in ("feedback", "reference"):
        assert "- [" not in (memory_root / "hubs" / f"{other}.md").read_text(encoding="utf-8")


def test_frontmatter_round_trips_through_from_frontmatter(memory_root: Path) -> None:
    result = capture(memory_root, "reference", "some reference note")
    content = result.path.read_text(encoding="utf-8")
    frontmatter, _, body = content.partition("---\n")[2].partition("---\n")
    parsed = CaptureRecord.from_frontmatter("---\n" + frontmatter + "---\n", text=body.strip())

    assert parsed.type == "reference"
    assert parsed.name == result.record.name
    assert parsed.description == result.record.description


def test_slug_collision_appends_numeric_suffix_without_clobbering(memory_root: Path) -> None:
    first = capture(memory_root, "feedback", "same text every time")
    second = capture(memory_root, "feedback", "same text every time")

    assert first.path != second.path
    assert second.path.name.endswith("-2.md")
    assert first.path.exists()
    assert second.path.exists()

    # Original untouched.
    original_content = first.path.read_text(encoding="utf-8")
    assert "same text every time" in original_content

    hub = (memory_root / "hubs" / "feedback.md").read_text(encoding="utf-8")
    assert hub.count(first.record.name) >= 1
    assert hub.count(second.record.name) >= 1
    assert hub.split("## Entries", 1)[1].count("- [") == 2


def test_write_boundary_touches_only_memory_root(memory_root: Path) -> None:
    memory_md_path = memory_root / "MEMORY.md"
    capture(memory_root, "project", "write-boundary check")

    # Nothing outside memory_root itself was created (the only writes are the
    # new capture file and its hub, both inside memory_root).
    assert _other_files(memory_root, memory_md_path) == []


def test_concurrent_captures_lose_no_entries(memory_root: Path) -> None:
    """Regression: 20 threads racing capture() must produce 20 files AND
    20 surviving index lines, with no exception -- the unlocked
    read-modify-write of the index previously dropped entries and could
    corrupt the section heading under this exact load."""

    def _do(i: int) -> None:
        capture(memory_root, "project", f"entry number {i}")

    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
        list(pool.map(_do, range(20)))

    written = list((memory_root / "project").glob("*.md"))
    assert len(written) == 20

    hub = (memory_root / "hubs" / "project.md").read_text(encoding="utf-8")
    assert hub.split("## Entries", 1)[1].count("- [") == 20


def test_frontmatter_name_is_quoted_and_survives_type_coercing_content(memory_root: Path) -> None:
    """Regression: text that slugifies to a bare '404'/'2026-07-25'/etc.
    must not parse back as a YAML int/date -- name must always be str.

    No PyYAML dependency is available in this lean env by design (see
    models.py's docstring), so this asserts the on-disk shape directly
    (quoted) rather than round-tripping through a YAML parser.
    """
    result = capture(memory_root, "project", "404")
    content = result.path.read_text(encoding="utf-8")
    assert 'name: "404"' in content
    assert "name: 404\n" not in content  # the unquoted, type-coercing form

    parsed = parse_capture_file(result.path)
    assert parsed.name == "404"


def test_embedded_horizontal_rule_round_trips_via_parse_capture_file(memory_root: Path) -> None:
    """Regression: a bare '---' line inside the captured body must not be
    mistaken for the frontmatter's closing delimiter."""
    text = "Decision.\n\n---\n\nRationale follows the divider above."
    result = capture(memory_root, "project", text)

    parsed = parse_capture_file(result.path)
    assert parsed.type == "project"
    assert parsed.text.strip() == text.strip()


def test_blank_text_is_rejected(memory_root: Path) -> None:
    with pytest.raises(ValueError, match="blank"):
        capture(memory_root, "feedback", "   ")
    assert list((memory_root / "feedback").glob("*.md")) == []


def test_invalid_capture_type_is_rejected_before_any_write(memory_root: Path) -> None:
    with pytest.raises(ValueError, match="invalid capture type"):
        capture(memory_root, "decision", "some text")  # type: ignore[arg-type]
    # No stray directory materialized for the bogus type.
    assert not (memory_root / "decision").exists()


def test_missing_memory_root_fails_loudly_instead_of_auto_creating(tmp_path: Path) -> None:
    missing_root = tmp_path / "nope" / ".claude" / "memory"
    with pytest.raises(ValueError, match="does not exist"):
        capture(missing_root, "project", "some text")
    assert not missing_root.exists()


def test_different_types_land_in_matching_subdirectory_and_section(memory_root: Path) -> None:
    feedback_result = capture(memory_root, "feedback", "a feedback entry")
    project_result = capture(memory_root, "project", "a project entry")
    reference_result = capture(memory_root, "reference", "a reference entry")

    assert feedback_result.path.parent.name == "feedback"
    assert project_result.path.parent.name == "project"
    assert reference_result.path.parent.name == "reference"

    hubs = memory_root / "hubs"
    assert feedback_result.memory_index_line in (hubs / "feedback.md").read_text(encoding="utf-8")
    assert project_result.memory_index_line in (hubs / "project.md").read_text(encoding="utf-8")
    assert reference_result.memory_index_line in (hubs / "reference.md").read_text(encoding="utf-8")


# ---- Story 37.3 (CAP-1 as amended 2026-11-28): capture files each line under a hub


def test_capture_never_touches_memory_md(memory_root: Path) -> None:
    before = (memory_root / "MEMORY.md").read_bytes()
    capture(memory_root, "feedback", "a rule that belongs to a hub")
    assert (memory_root / "MEMORY.md").read_bytes() == before


def test_a_named_hub_receives_the_line(memory_root: Path) -> None:
    (memory_root / "hubs" / "ci-workflows.md").write_text(
        "# CI workflows\n\nRead when: editing a workflow.\n\n## Entries\n\n- [old](../feedback/old.md) — Old.\n",
        encoding="utf-8",
    )
    result = capture(memory_root, "feedback", "Pin the runner image.", hub="ci-workflows")
    hub = (memory_root / "hubs" / "ci-workflows.md").read_text(encoding="utf-8")
    assert hub.endswith(result.memory_index_line + "\n")
    assert hub.count("- [") == 2
    assert "- [" not in (memory_root / "hubs" / "feedback.md").read_text(encoding="utf-8")


def test_the_line_lands_inside_entries_when_a_section_follows(memory_root: Path) -> None:
    hub_path = memory_root / "hubs" / "project.md"
    hub_path.write_text(
        "# Project\n\n## Entries\n\n- [a](../project/a.md) — A.\n\n## Notes\n\nKept.\n", encoding="utf-8"
    )
    result = capture(memory_root, "project", "A ruling.")
    text = hub_path.read_text(encoding="utf-8")
    entries, notes = text.split("## Notes", 1)
    assert result.memory_index_line in entries
    assert notes == "\n\nKept.\n"


@pytest.mark.parametrize("name", ["no-such-hub", "../project", "Hubs", "", "feedback\n", "a/../feedback"])
def test_an_unknown_hub_is_refused_before_any_write(memory_root: Path, name: str) -> None:
    before = sorted(p.relative_to(memory_root) for p in memory_root.rglob("*"))
    with pytest.raises(ValueError, match="unknown hub") as excinfo:
        capture(memory_root, "feedback", "goes nowhere", hub=name)
    assert "feedback, project, reference" in str(excinfo.value)
    assert sorted(p.relative_to(memory_root) for p in memory_root.rglob("*")) == before


def test_a_hub_without_entries_is_refused_before_any_write(memory_root: Path) -> None:
    (memory_root / "hubs" / "reference.md").write_text("# Reference\n\n## Records\n", encoding="utf-8")
    with pytest.raises(ValueError, match="## Entries"):
        capture(memory_root, "reference", "a fact")
    assert list((memory_root / "reference").glob("*.md")) == []


def test_a_grouped_hub_keeps_every_line_and_gains_one_at_the_end(memory_root: Path) -> None:
    """Review m1: blank lines that group entries stay, so the landing heal reads the change as an append."""
    hub_path = memory_root / "hubs" / "feedback.md"
    before = "# Feedback\n\n## Entries\n\n- [a](../feedback/a.md) — A.\n\n- [b](../feedback/b.md) — B.\n\n"
    hub_path.write_text(before, encoding="utf-8")
    result = capture(memory_root, "feedback", "A third rule.")
    after = hub_path.read_text(encoding="utf-8")
    assert after == before.rstrip("\n") + "\n" + result.memory_index_line + "\n"
