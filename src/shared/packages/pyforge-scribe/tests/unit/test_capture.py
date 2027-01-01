"""Unit tests for pyforge.scribe.capture — the direct-capture write path.

Every test uses `tmp_path` as the injected memory root (never the real repo
`.agents/memory/` tree) — matching the I/O & Edge-Case Matrix in
spec-1-1-package-scaffold-direct-capture-into-team-memory.md.
"""

from __future__ import annotations

import concurrent.futures
import re
from pathlib import Path

import pytest

from pyforge.scribe.capture import capture, read_hub
from pyforge.scribe.models import CaptureRecord, parse_capture_file

_MEMORY_MD_STARTER = """# Team Memory Index

## Feedback

## Project

## Reference
"""


@pytest.fixture()
def memory_root(tmp_path: Path) -> Path:
    root = tmp_path / ".agents" / "memory"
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

    hub = read_hub(memory_root, "project")
    assert hub.count(result.memory_index_line) == 1
    assert result.memory_index_line.startswith("- [adr-005b-in-house-gateway-replaces-litellm](../project/")
    # Exactly one listing line belongs to the project hub, and no other hub lists the record.
    assert hub.split("## Entries", 1)[1].count("- [") == 1
    for other in ("feedback", "reference"):
        assert "- [" not in read_hub(memory_root, other)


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

    hub = read_hub(memory_root, "feedback")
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

    hub = read_hub(memory_root, "project")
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
    missing_root = tmp_path / "nope" / ".agents" / "memory"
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

    assert feedback_result.memory_index_line in read_hub(memory_root, "feedback")
    assert project_result.memory_index_line in read_hub(memory_root, "project")
    assert reference_result.memory_index_line in read_hub(memory_root, "reference")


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
    (memory_root / "feedback").mkdir(exist_ok=True)
    (memory_root / "feedback" / "old.md").write_text(
        CaptureRecord(
            type="feedback", name="old", description="Old.", text="Old body.", hub="ci-workflows"
        ).to_frontmatter()
        + "\nOld body.\n",
        encoding="utf-8",
    )
    result = capture(memory_root, "feedback", "Pin the runner image.", hub="ci-workflows")
    hub = read_hub(memory_root, "ci-workflows")
    assert result.memory_index_line in hub
    assert hub.count("- [") == 2
    assert "- [" not in read_hub(memory_root, "feedback")


def test_the_line_lands_inside_entries_when_a_section_follows(
    memory_root: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr("pyforge.scribe.capture.bmad_estate_hubs_derived", lambda: False)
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


def test_a_grouped_hub_keeps_every_line_and_gains_one_at_the_end(
    memory_root: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Review m1: blank lines that group entries stay, so the landing heal reads the change as an append."""
    monkeypatch.setattr("pyforge.scribe.capture.bmad_estate_hubs_derived", lambda: False)
    hub_path = memory_root / "hubs" / "feedback.md"
    before = "# Feedback\n\n## Entries\n\n- [a](../feedback/a.md) — A.\n\n- [b](../feedback/b.md) — B.\n\n"
    hub_path.write_text(before, encoding="utf-8")
    result = capture(memory_root, "feedback", "A third rule.")
    after = hub_path.read_text(encoding="utf-8")
    assert after == before.rstrip("\n") + "\n" + result.memory_index_line + "\n"


# --- a secret-shaped value is refused before any write (Story 46.2, SCRIBE-CAP-40, AC5) ----------------------------


def _token() -> str:
    """A secret-shaped value assembled at run time, so no file of the repository holds one."""
    return "gh" + "p_" + "aB1" * 14


def _tree(root: Path) -> dict[str, bytes]:
    return {str(p.relative_to(root)): p.read_bytes() for p in sorted(root.rglob("*")) if p.is_file()}


def test_a_secret_in_the_text_is_refused_before_any_write(memory_root: Path) -> None:
    before = _tree(memory_root)

    with pytest.raises(ValueError, match="github-token") as raised:
        capture(memory_root, "feedback", f"Use {_token()} to log in.", description="Log in with the token.")

    assert _token() not in str(raised.value)
    assert _tree(memory_root) == before


def test_a_secret_in_the_description_is_refused_before_any_write(memory_root: Path) -> None:
    before = _tree(memory_root)

    with pytest.raises(ValueError, match="description matches the 'github-token'") as raised:
        capture(memory_root, "feedback", "Log in with the token.", description=f"Token {_token()}")

    assert _token() not in str(raised.value)
    assert _tree(memory_root) == before


# --- the Enforcement line of a feedback record (Story 46.2 review round; the line Story 46.3's check reads) ----------

_ENFORCEMENT_LINE = "Enforcement: "


def _enforcement_lines(path: Path) -> list[str]:
    return [line for line in path.read_text(encoding="utf-8").splitlines() if line.startswith(_ENFORCEMENT_LINE)]


def test_a_feedback_record_without_an_enforcement_gets_a_prose_line_naming_its_description(memory_root: Path) -> None:
    result = capture(memory_root, "feedback", "Run the tests first.", description="Run tests first")

    body = result.path.read_text(encoding="utf-8")
    assert body.endswith("Run the tests first.\n\nEnforcement: prose — Run tests first\n")
    assert _enforcement_lines(result.path) == ["Enforcement: prose — Run tests first"]
    assert result.record.text.endswith("Enforcement: prose — Run tests first")


def test_a_feedback_record_without_a_description_names_the_derived_one(memory_root: Path) -> None:
    result = capture(memory_root, "feedback", "Run the tests first.")

    assert _enforcement_lines(result.path) == ["Enforcement: prose — Run the tests first."]


def test_a_given_enforcement_is_written_instead_of_the_prose_default(memory_root: Path) -> None:
    result = capture(
        memory_root,
        "feedback",
        "Never merge with --rebase.",
        enforcement="hook — gh-pr-merge-rebase in guild-roster.json",
    )

    assert _enforcement_lines(result.path) == ["Enforcement: hook — gh-pr-merge-rebase in guild-roster.json"]


@pytest.mark.parametrize("given", ["hook -- a denial row", "hook - a denial row", "  hook   —   a denial row  "])
def test_an_enforcement_is_normalized_to_the_em_dash_form(memory_root: Path, given: str) -> None:
    result = capture(memory_root, "feedback", "A rule.", enforcement=given)

    assert _enforcement_lines(result.path) == ["Enforcement: hook — a denial row"]


@pytest.mark.parametrize("capture_type", ["project", "reference"])
def test_a_project_or_reference_record_gets_no_enforcement_line_unless_given(
    memory_root: Path, capture_type: str
) -> None:
    plain = capture(memory_root, capture_type, "A fact.")  # type: ignore[arg-type]
    given = capture(memory_root, capture_type, "Another fact.", enforcement="prose — this record")  # type: ignore[arg-type]

    assert _enforcement_lines(plain.path) == []
    assert _enforcement_lines(given.path) == ["Enforcement: prose — this record"]


@pytest.mark.parametrize(
    "bad",
    ["prose", "prose —", "prose —   ", "advice — a thing", "— a thing", "detector — a\nb", ""],
)
def test_an_enforcement_that_is_not_a_tier_and_an_enforcer_is_refused_before_any_write(
    memory_root: Path, bad: str
) -> None:
    before = _tree(memory_root)

    with pytest.raises(ValueError, match="detector, hook, prose"):
        capture(memory_root, "feedback", "A rule.", enforcement=bad)

    assert _tree(memory_root) == before


def test_a_text_that_already_carries_one_valid_enforcement_line_is_not_given_a_second(memory_root: Path) -> None:
    result = capture(memory_root, "feedback", "A rule.\n\nEnforcement: detector — scripts/detectors.py")

    assert _enforcement_lines(result.path) == ["Enforcement: detector — scripts/detectors.py"]


@pytest.mark.parametrize(
    "text",
    [
        "A rule.\n\nEnforcement: prose — a\nEnforcement: prose — b",  # two
        "A rule.\n\nEnforcement: advice — a",  # not a tier
        "A rule.\n\nEnforcement: prose",  # no enforcer
    ],
)
def test_a_text_whose_enforcement_lines_are_not_exactly_one_valid_line_is_refused(memory_root: Path, text: str) -> None:
    before = _tree(memory_root)

    with pytest.raises(ValueError, match="Enforcement"):
        capture(memory_root, "feedback", text)

    assert _tree(memory_root) == before


def test_an_enforcement_argument_and_an_enforcement_line_in_the_text_are_refused_together(memory_root: Path) -> None:
    before = _tree(memory_root)

    with pytest.raises(ValueError, match="both"):
        capture(memory_root, "feedback", "A rule.\n\nEnforcement: prose — a", enforcement="prose — b")

    assert _tree(memory_root) == before


def test_a_secret_in_the_enforcement_is_refused_before_any_write(memory_root: Path) -> None:
    before = _tree(memory_root)

    with pytest.raises(ValueError, match="enforcement matches the 'github-token'") as raised:
        capture(memory_root, "feedback", "A rule.", enforcement=f"prose — token {_token()}")

    assert _token() not in str(raised.value)
    assert _tree(memory_root) == before


# --- a text's own Enforcement line lands in the one form Story 46.3's check reads (re-review, MEDIUM-A.1) --------------

#: What the check reads: one space either side of an em dash, a tier with no space in it.
_CANONICAL_LINE = re.compile(r"(?m)^Enforcement: (?P<tier>\S+) \u2014 (?P<enforcer>\S.*)$")


@pytest.mark.parametrize(
    "line",
    [
        "Enforcement: prose - x",
        "Enforcement: prose -- x",
        "Enforcement: prose  \u2014  x",
        "Enforcement:prose \u2014 x",
        "Enforcement:   prose   -   x",
    ],
)
def test_a_text_enforcement_line_lands_in_canonical_form(memory_root: Path, line: str) -> None:
    result = capture(memory_root, "feedback", f"A rule that stays as written.\n\n{line}\n\nAnd a closing paragraph.")

    body = result.path.read_text(encoding="utf-8")
    assert [m.group(0) for m in _CANONICAL_LINE.finditer(body)] == ["Enforcement: prose \u2014 x"]
    assert _enforcement_lines(result.path) == ["Enforcement: prose \u2014 x"]
    assert body.endswith("A rule that stays as written.\n\nEnforcement: prose \u2014 x\n\nAnd a closing paragraph.\n")
    assert result.record.text.count("Enforcement:") == 1


def test_a_canonical_text_line_is_written_unchanged_and_not_doubled(memory_root: Path) -> None:
    text = "A rule.\n\nEnforcement: detector \u2014 scripts/detectors.py"

    result = capture(memory_root, "feedback", text)

    assert result.path.read_text(encoding="utf-8").endswith("\n" + text + "\n")
    assert _enforcement_lines(result.path) == ["Enforcement: detector \u2014 scripts/detectors.py"]


def test_a_text_line_of_a_project_record_is_canonicalized_too(memory_root: Path) -> None:
    result = capture(memory_root, "project", "A ruling.\n\nEnforcement: hook - a denial row")

    assert _enforcement_lines(result.path) == ["Enforcement: hook \u2014 a denial row"]
