"""A deferral written as a bullet reaches the deferred-work check (marshal Story 142.2, MARSHL-REQ-269).

A BMAD v7.3.0 build has no ``deferred:`` list. The team's build settings give it one form for a problem it leaves, a
bullet under ``## Follow-ups`` of its ``-result.md``, and ``bmad-code-review`` appends a bullet under ``## Deferred
from: ...`` of the initiative's ``deferred-work.md``. ``chain.parse_bullet_deferrals`` reads both, and
``chain.discover_plan_deferrals`` hands them to the ``deferred-work`` check and to the intake beside the frontmatter
items. Each tree here is a program store the testing kit builds; the intake script's own tests are in
``tests/scripts/test_deferred_work_intake.py``.
"""

from __future__ import annotations

import json
from datetime import date
from pathlib import Path

import pytest
from pyforge.testing_kit import ticket_store as kit

from pyforge.doctor.models import DoctorStatus
from pyforge.doctor.sources import chain, store

_KIND = "spec-frontmatter-only-deferral"
_RESULT = "tickets/story-canary-result.md"
_HEAD = '---\ntitle: "Canary"\nticket: 1\nstatus: built\nreview: "medium"\n---\n\n'
_ITEM = '---\ntitle: "Canary"\nticket: 1\nstatus: built\ndeferred:\n  - summary: "an old item"\n    location: "src/a.py"\n---\n\n'


def _build(target: Path, *, result: str | None = None, notes: str | None = None, plan: str | None = None) -> Path:
    """A store whose doctor initiative holds the entry 14.1 with a story file, ``result`` as its result file (or
    ``plan`` as its plan), ``notes`` as the initiative's ``deferred-work.md``, and two source files a bullet may name.
    Returns the initiative's folder."""
    for name in ("a", "b"):
        path = target / "src" / f"{name}.py"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("X = 1\n", encoding="utf-8")
    files = {_RESULT: result} if result is not None else {}
    if plan is not None:
        files["tickets/story-canary-plan.md"] = plan
    epic = kit.Epic(id=14, title="Canary fixture", entries=(kit.Entry(id=1, title="Canary", story={}),), files=files)
    initiative = kit.Initiative(
        name="doctor",
        epics=(epic,),
        deferred_work="# ledger\n",
        files={"deferred-work.md": notes} if notes is not None else {},
    )
    baseline = target / "scripts" / ".deferred-work-baseline.json"
    baseline.parent.mkdir(parents=True, exist_ok=True)
    baseline.write_text(json.dumps({}), encoding="utf-8")
    return kit.build_store(target, (initiative,)).initiatives["doctor"]


def _found(target: Path) -> tuple[chain.SpecDeferredFinding, ...]:
    return chain.discover_plan_deferrals(target, "doctor")


def _one(target: Path, bullet: str) -> chain.SpecDeferredFinding:
    _build(target, result=f"{_HEAD}## Follow-ups\n\n{bullet}\n")
    (finding,) = _found(target)
    return finding


def _open(target: Path) -> list[str]:
    """The files whose deferral the ``deferred-work`` check fails for want of a ledger row."""
    checked = [f for f in chain.gather_deferred_work(target) if f.check == _KIND]
    assert all(f.status is DoctorStatus.FAIL for f in checked)
    return [f.evidence["tier3"] for f in checked]


def _ingest(target: Path) -> str:
    """Append every finding's ledger block, as the intake renders it; the ledger's text."""
    ledger = store.deferred_work_ledger_path(target, "doctor")
    for finding in _found(target):
        new_id = chain.mint_id_for_entry(
            chain.legacy_entry_for_frontmatter_deferral(finding), "doctor", target / "no-tier3.md", ledger
        )
        block = chain.format_frontmatter_intake_entry(new_id, finding, promoted_date=date(2026, 12, 24))
        ledger.write_text(ledger.read_text(encoding="utf-8") + "\n" + block, encoding="utf-8")
    return ledger.read_text(encoding="utf-8")


# -- the two places ------------------------------------------------------------------------------------------------


def test_a_result_file_s_follow_up_bullet_is_a_deferral(tmp_path: Path) -> None:
    """The first sentence is the summary, the whole bullet the evidence, and the file it names the location; the id is
    minted from the ticket, as a ``deferred:`` item's is."""
    folder = _build(
        tmp_path,
        result=f"{_HEAD}## Follow-ups\n\n- The reader drops a tab. Seen at `src/a.py:12`,\n  where it splits on a blank."
        " Severity: medium\n",
    )

    (finding,) = _found(tmp_path)

    assert finding.summary == "The reader drops a tab."
    assert finding.evidence == (
        "The reader drops a tab. Seen at `src/a.py:12`, where it splits on a blank. Severity: medium"
    )
    assert (finding.location, finding.severity) == ("src/a.py:12", "medium")
    assert chain.finding_has_resolvable_location(finding)
    result = (folder / "tickets" / "epic-canary-fixture" / _RESULT).relative_to(tmp_path).as_posix()
    assert _open(tmp_path) == [result]
    assert "### DW-doctor-14-1: The reader drops a tab.\n" in _ingest(tmp_path)
    assert _open(tmp_path) == []


def test_a_review_s_bullet_in_the_initiative_s_deferred_work_file_is_a_deferral(tmp_path: Path) -> None:
    folder = _build(
        tmp_path,
        notes="# Deferred work\n\n## Deferred from: code review (2026-12-24) of story-canary-result.md\n\n"
        "- [x] [Review][Defer] The writer keeps no lock [src/b.py:3] — deferred: it was so before.\n",
    )

    (finding,) = _found(tmp_path)

    assert finding.location == "src/b.py:3"
    assert finding.spec_rel == (folder / "deferred-work.md").relative_to(tmp_path).as_posix()
    assert _open(tmp_path) == [finding.spec_rel]
    ledger = _ingest(tmp_path)
    assert "under `## Deferred from: code review (2026-12-24) of story-canary-result.md`" in ledger
    assert _open(tmp_path) == []


def test_a_result_file_gives_its_deferred_list_and_its_bullets(tmp_path: Path) -> None:
    _build(tmp_path, result=f"{_ITEM}## Follow-ups\n\n- A second thing. `src/b.py`\n")
    assert [(f.summary, f.location) for f in _found(tmp_path)] == [
        ("an old item", "src/a.py"),
        ("A second thing.", "src/b.py"),
    ]


_READ = "- This one is read. `src/b.py`\n"
_READ_NOTES = f"## Deferred from: code review (2026-12-24)\n\n{_READ}"


@pytest.mark.parametrize(
    "files",
    [
        {"plan": f"{_HEAD}## Follow-ups\n\n- In a plan. `src/a.py`\n", "notes": _READ_NOTES},
        {"result": f"{_HEAD}## Deferred from: code review\n\n- Wrong file. `src/a.py`\n", "notes": _READ_NOTES},
        {"result": f"{_HEAD}## Review\n\n- Another section. `src/a.py`\n", "notes": _READ_NOTES},
        {"result": f"{_HEAD}### Follow-ups\n\n- A level-3 heading. `src/a.py`\n", "notes": _READ_NOTES},
        {"result": f"{_HEAD}## Follow-ups\n\nNone.\n", "notes": _READ_NOTES},
        {"result": f"{_HEAD}## Follow-ups\n\n{_READ}", "notes": "## Follow-ups\n\n- Wrong file. `src/a.py`\n"},
    ],
    ids=["a-plan", "a-result-s-deferred-from", "another-section", "level-3", "no-bullet", "notes-follow-ups"],
)
def test_no_other_place_is_read(tmp_path: Path, files: dict[str, str]) -> None:
    _build(tmp_path, **files)
    assert [f.summary for f in _found(tmp_path)] == ["This one is read."]


# -- the bullet ----------------------------------------------------------------------------------------------------


def test_each_bullet_is_one_finding_with_its_continuation_lines(tmp_path: Path) -> None:
    _build(
        tmp_path,
        result=f"{_HEAD}## follow-ups ##\n\nTwo problems and a third.\n\n"
        "- One. `src/a.py`\n  - a nested point\n\n  a second paragraph\nnot of it: a line after a blank would be\n"
        "* Two. `src/b.py`\n\nProse between bullets.\n\n"
        "### A part of the section\n\n"
        "1. Three. `src/a.py:7`\n   ```text\n   ## Review\n   - not a bullet\n   ```\n"
        "+ Four. `src/b.py:8`\n\n"
        "```markdown\n- Quoted. `src/a.py`\n## Review\n```\n\n"
        "- Five. `src/b.py:9`\n\n"
        "## Review\n\n- Not a follow-up. `src/a.py`\n",
    )

    found = _found(tmp_path)

    assert [f.summary for f in found] == ["One.", "Two.", "Three.", "Four.", "Five."]
    assert found[0].evidence == (
        "One. `src/a.py` - a nested point a second paragraph not of it: a line after a blank would be"
    )
    assert found[1].evidence == "Two. `src/b.py`"
    assert found[2].evidence == "Three. `src/a.py:7` ```text ## Review - not a bullet ```"


def test_a_fence_a_bullet_opens_with_ends_where_it_closes(tmp_path: Path) -> None:
    """The closing line of such a fence opens no second one, which would hide the bullets below it."""
    _build(
        tmp_path,
        result=f"{_HEAD}## Follow-ups\n\n- ```text\n  ## Review\n  ```\n  printed by `src/a.py`.\n- Two. `src/b.py`\n",
    )
    assert [(f.evidence, f.location) for f in _found(tmp_path)] == [
        ("```text ## Review ``` printed by `src/a.py`.", "src/a.py"),
        ("Two. `src/b.py`", "src/b.py"),
    ]


@pytest.mark.parametrize(
    ("bullet", "summary"),
    [
        ("Since v7.3.0 `a. b` is read as two. `src/a.py`", "Since v7.3.0 `a. b` is read as two."),
        ("**The lock is not held.** See `src/a.py`.", "**The lock is not held.**"),
        ("A short word, e.g. `x`, is lost (see src/a.py). More.", "A short word, e.g. `x`, is lost (see src/a.py)."),
        ("No full stop in src/a.py at all", "No full stop in src/a.py at all"),
        ("Is it held? No: `src/a.py`", "Is it held?"),
    ],
)
def test_the_summary_is_the_first_sentence(tmp_path: Path, bullet: str, summary: str) -> None:
    finding = _one(tmp_path, f"- {bullet}")
    assert (finding.summary, finding.evidence, finding.location) == (summary, bullet, "src/a.py")


@pytest.mark.parametrize(
    ("named", "location"),
    [
        ("`src/a.py`", "src/a.py"),
        ("`src/a.py:12`", "src/a.py:12"),
        ("`src/a.py:12-20`", "src/a.py:12-20"),
        ("src/a.py:12.", "src/a.py:12"),
        ("**src/a.py:12**", "src/a.py:12"),
        ("[src/a.py:12]", "src/a.py:12"),
        ("[the reader](src/a.py#L12)", "src/a.py"),
        ("`./src/a.py`", "src/a.py"),
        ("`tests/test_a.py::test_x` over `src/a.py::f`", "src/a.py"),
        ("read/write in `src/gone.py:3`, then `src/b.py:4`", "src/b.py:4"),
        ("`os.replace`", ""),
        ("`src/gone.py:3`", ""),
        ("`src/`", ""),
        ("`src/*.py`", ""),
        ("`../outside.py`", ""),
        ("`{absolute}`", ""),
        ("https://example.com/src/a.py", ""),
        ("no file", ""),
    ],
)
def test_the_location_is_the_first_file_named_that_is_in_the_repository(
    tmp_path: Path, named: str, location: str
) -> None:
    root = tmp_path / "repo"
    (tmp_path / "outside.py").write_text("", encoding="utf-8")
    finding = _one(root, f"- A thing in {named.replace('{absolute}', str(root / 'src' / 'a.py'))}")
    assert finding.location == location
    assert chain.finding_has_resolvable_location(finding) is bool(location)


def test_a_bullet_that_names_no_file_is_refused_with_the_message_and_stays_a_finding(tmp_path: Path) -> None:
    """The refusal opens as a ``deferred:`` item's does and says what a bullet can do about it; the check goes on
    failing, so the bullet is not lost."""
    finding = _one(tmp_path, "- The gate is slow. It reads `src/gone.py` twice.")
    refusal = chain.format_intake_location_refusal(finding)
    assert refusal.startswith(f"refused {finding.spec_rel!r} ('The gate is slow.'): missing resolvable `location:` — ")
    assert "path from the repository root" in refusal
    assert _open(tmp_path) == [finding.spec_rel]


@pytest.mark.parametrize(
    ("ending", "severity"),
    [
        ("Severity: low", "low"),
        ("severity: HIGH.", "high"),
        ("**Severity: medium**", "medium"),
        ("", ""),
        ("Severity: dreadful", ""),
        ("It printed `severity: high` and went on.", ""),
    ],
)
def test_a_severity_is_the_bullet_s_last_words(tmp_path: Path, ending: str, severity: str) -> None:
    """With none the row has no ``severity:`` line, as a ``deferred:`` item without one gives no such line."""
    finding = _one(tmp_path, f"- A thing in `src/a.py`. {ending}".rstrip())
    assert finding.severity == severity
    block = chain.format_frontmatter_intake_entry("DW-x-1", finding)
    assert [line for line in block.splitlines() if line.startswith("  severity:")] == (
        [f"  severity: {severity}"] if severity else []
    )


# -- the ledger ----------------------------------------------------------------------------------------------------


def test_a_row_outlives_the_file_it_names_and_a_reworded_ending(tmp_path: Path) -> None:
    """The row's fingerprint holds the summary and the first path the bullet names, never whether the file is there:
    the fix that removes the file, or a sentence added to the bullet, brings no second row."""
    folder = _build(tmp_path, result=f"{_HEAD}## Follow-ups\n\n- A dead file. `src/a.py:1` has no caller.\n")
    assert "### DW-doctor-14-1: A dead file.\n" in _ingest(tmp_path)
    assert _open(tmp_path) == []

    (tmp_path / "src" / "a.py").unlink()
    assert _open(tmp_path) == []

    result = folder / "tickets" / "epic-canary-fixture" / _RESULT
    result.write_text(result.read_text(encoding="utf-8").replace("no caller.", "no caller. Removed."), encoding="utf-8")
    assert _open(tmp_path) == []


def test_the_row_says_where_the_bullet_stood_and_a_deferred_item_s_row_reads_as_before(tmp_path: Path) -> None:
    _build(tmp_path, result=f"{_ITEM}## Follow-ups\n\n- A second thing. `src/b.py`\n")
    item, bullet = _found(tmp_path)
    day = date(2026, 12, 24)
    rel = item.spec_rel
    assert chain.format_frontmatter_intake_entry("DW-doctor-14-1", item, promoted_date=day) == (
        "### DW-doctor-14-1: an old item\n\n"
        f"- source_spec: `{rel}`\n"
        "  summary: an old item\n"
        "  evidence: an old item\n"
        "  location: src/a.py\n"
        f"  origin: spec-deferred {item.fingerprint} — ingested from spec frontmatter `deferred:` "
        "(hand-driven build-auto; marshal Story 25.6)\n"
        "  promoted: 2026-12-24 — ingested from spec frontmatter by scripts/deferred_work_intake.py\n"
        "  status: open\n"
    )
    assert chain.format_frontmatter_intake_entry("DW-doctor-14-1-2", bullet, promoted_date=day) == (
        "### DW-doctor-14-1-2: A second thing.\n\n"
        f"- source_spec: `{rel}`\n"
        "  summary: A second thing.\n"
        "  evidence: A second thing. `src/b.py`\n"
        "  location: src/b.py\n"
        f"  origin: spec-deferred {bullet.fingerprint} — ingested from a bullet under `## Follow-ups` "
        "(marshal Story 142.2)\n"
        "  promoted: 2026-12-24 — ingested from a bullet by scripts/deferred_work_intake.py\n"
        "  status: open\n"
    )


def test_the_check_s_message_names_a_bullet_as_one(tmp_path: Path) -> None:
    _build(tmp_path, result=f"{_ITEM}## Follow-ups\n\n- A second thing. `src/b.py`\n")
    messages = [f.message for f in chain.gather_deferred_work(tmp_path) if f.check == _KIND]
    assert ["/spec-frontmatter " in message for message in messages] == [True, False]
    assert "/bullet under `## Follow-ups` " in messages[1]
