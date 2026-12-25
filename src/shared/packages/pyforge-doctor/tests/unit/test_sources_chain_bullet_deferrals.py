"""A deferral written as a bullet reaches the deferred-work check (marshal Story 142.2, MARSHL-REQ-269).

A BMAD v7.3.0 build has no ``deferred:`` list. The team's build settings give it one form for a problem it leaves, a
bullet under ``## Follow-ups`` of its ``-result.md``, or of the Story's ``-plan.md`` where it has one; a plan with the
key ``review`` or ``blocked_reason`` is one such a build wrote into (marshal Story 142.6). An initiative's
``deferred-work.md`` holds nothing but deferrals, so each of its bullets is one. ``chain.parse_bullet_deferrals`` reads
these files, and ``chain.discover_plan_deferrals`` hands the bullets to the ``deferred-work`` check and to the intake
beside the frontmatter items. ``bmad-code-review`` appends its deferred findings to that ``deferred-work.md`` when
``core.active_initiative`` is set, and to a file no reader takes when it is not (``DW-marshal-142-2-1``). Each tree
here is a program store the testing kit builds; the intake script's own tests are in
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
_EARLIER = '---\ntitle: "Canary"\nticket: 1\nstatus: built\n---\n\n'
_ITEM = '---\ntitle: "Canary"\nticket: 1\nstatus: built\ndeferred:\n  - summary: "an old item"\n    location: "src/a.py"\n---\n\n'


def _build(target: Path, *, result: str | None = None, notes: str | None = None, plan: str | None = None) -> Path:
    """A store whose doctor initiative holds the entry 14.1 with a story file, ``result`` as its result file (or
    ``plan`` as its plan), ``notes`` as the initiative's ``deferred-work.md``, and six files a bullet may name.
    Returns the initiative's folder."""
    for name in ("src/a.py", "src/b.py", "Makefile", "scripts/tool", "web/Footer.astro", "web/Header.astro"):
        path = target / name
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
    """Append the ledger block of each finding that has none, as the intake renders it; the ledger's text."""
    ledger = store.deferred_work_ledger_path(target, "doctor")
    for finding in _found(target):
        if chain.frontmatter_deferral_in_tracked(finding, ledger.read_text(encoding="utf-8")):
            continue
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


def test_a_bullet_a_review_appends_to_the_initiative_s_deferred_work_file_is_a_deferral(tmp_path: Path) -> None:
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


def test_each_bullet_of_the_initiative_s_deferred_work_file_is_a_deferral_under_any_heading_or_none(
    tmp_path: Path,
) -> None:
    """A v7.3.0 build that is asked to defer writes to that file and is given no heading for it. The row says where the
    bullet stood."""
    _build(
        tmp_path,
        notes="- With no heading. `src/a.py`\n\n# Deferred work\n\n- Under the title. `src/a.py`\n\n"
        "## Follow-ups\n\n1. Under other words. `src/b.py`\n   - a nested point\n\n"
        "### 2026-12-24 ###\n\n* Under a level-3 heading. `src/b.py`\n\n```text\n- Quoted. `src/a.py`\n```\n",
    )

    ledger = _ingest(tmp_path)

    assert [line.partition(": ")[2] for line in ledger.splitlines() if line.startswith("### DW-")] == [
        "With no heading.",
        "Under the title.",
        "Under other words.",
        "Under a level-3 heading.",
    ]
    assert [line.partition(" — ")[2] for line in ledger.splitlines() if line.startswith("  origin:")] == [
        "ingested from a bullet (marshal Story 142.2)",
        "ingested from a bullet under `# Deferred work` (marshal Story 142.2)",
        "ingested from a bullet under `## Follow-ups` (marshal Story 142.2)",
        "ingested from a bullet under `### 2026-12-24` (marshal Story 142.2)",
    ]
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
        {"plan": f"{_EARLIER}## Follow-ups\n\n- In a plan. `src/a.py`\n", "notes": _READ_NOTES},
        {"result": f"{_HEAD}## Deferred from: code review\n\n- Wrong file. `src/a.py`\n", "notes": _READ_NOTES},
        {"result": f"{_HEAD}## Review\n\n- Another section. `src/a.py`\n", "notes": _READ_NOTES},
        {"result": f"{_HEAD}### Follow-ups\n\n- A level-3 heading. `src/a.py`\n", "notes": _READ_NOTES},
        {"result": f"{_HEAD}## Follow-ups\n\nNone.\n", "notes": _READ_NOTES},
    ],
    ids=["an-earlier-plan", "a-result-s-deferred-from", "another-section", "level-3", "no-bullet"],
)
def test_no_other_place_is_read(tmp_path: Path, files: dict[str, str]) -> None:
    _build(tmp_path, **files)
    assert [f.summary for f in _found(tmp_path)] == ["This one is read."]


# -- a plan a v7.3.0 build wrote into (marshal Story 142.6) --------------------------------------------------------

_KEPT = "## Follow-ups\n\n- A problem left. `src/a.py:3` Severity: low\n"


def _plan(keys: str, body: str = _KEPT) -> str:
    return _EARLIER.replace("status: built\n", f"status: built\n{keys}") + body


@pytest.mark.parametrize(
    "keys",
    [
        'review: "medium"\n',
        "review: none\n",
        "review:\n",
        '"review": "low"\n',
        'blocked_at: "2026-12-24"\nblocked_reason: "waits on a ruling"\n',
        "blocked_reason: |\n  the ticket contradicts the code\n",
    ],
    ids=["review", "review-none", "review-empty", "quoted-key", "blocked", "block"],
)
def test_a_plan_a_v7_3_0_build_wrote_into_gives_its_follow_ups_once(tmp_path: Path, keys: str) -> None:
    """The row is the one the same bullet of a result file gets."""
    _build(tmp_path, plan=_plan(keys))

    (finding,) = _found(tmp_path)

    assert (finding.summary, finding.location, finding.severity) == ("A problem left.", "src/a.py:3", "low")
    assert finding.spec_rel.endswith("/tickets/story-canary-plan.md")
    assert _open(tmp_path) == [finding.spec_rel]
    ledger = _ingest(tmp_path)
    assert "### DW-doctor-14-1: A problem left.\n" in ledger
    assert "ingested from a bullet under `## Follow-ups`" in ledger
    assert _open(tmp_path) == []
    assert _ingest(tmp_path) == ledger


def test_such_a_plan_gives_its_deferred_list_and_its_follow_ups_and_no_other_bullet(tmp_path: Path) -> None:
    listed = 'review: "medium"\ndeferred:\n  - summary: "an old item"\n    location: "src/b.py"\n'
    body = f"## Tasks\n\n- A task. `src/b.py`\n\n{_KEPT}\n## Review\n\n- A finding. `src/b.py`\n"
    _build(tmp_path, plan=_plan(listed, body))
    assert [f.summary for f in _found(tmp_path)] == ["an old item", "A problem left."]


@pytest.mark.parametrize(
    "plan",
    [
        _plan('x:\n  review: "medium"\n'),
        _plan("review_model: opus\n"),
        _plan("", f'review: "medium"\nblocked_reason: "in the body"\n\n{_KEPT}'),
        _KEPT,
    ],
    ids=["nested", "another-key", "in-the-body", "no-frontmatter"],
)
def test_a_plan_without_either_key_gives_no_bullet(tmp_path: Path, plan: str) -> None:
    _build(tmp_path, plan=plan, notes=_READ_NOTES)
    assert [f.summary for f in _found(tmp_path)] == ["This one is read."]


def test_the_two_keys_make_no_other_file_a_plan(tmp_path: Path) -> None:
    folder = _build(tmp_path, notes=_READ_NOTES)
    (folder / "tickets/epic-canary-fixture/tickets/notes.md").write_text(_plan('review: "medium"\n'), encoding="utf-8")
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


@pytest.mark.parametrize("line", ["* * *", "- - -", "_ _ _", " *  *  * ", "- - - - -", "***", "---", "___"])
def test_a_thematic_break_is_no_bullet_and_ends_the_one_above_it(tmp_path: Path, line: str) -> None:
    _build(
        tmp_path,
        result=f"{_HEAD}## Follow-ups\n\n- One. `src/a.py` Severity: low\n{line}\nProse.\n\n{line}\n\n- Two. `src/b.py`\n",
    )
    assert [(f.evidence, f.severity) for f in _found(tmp_path)] == [
        ("One. `src/a.py` Severity: low", "low"),
        ("Two. `src/b.py`", ""),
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
        ("the `Makefile`", "Makefile"),
        ("scripts/tool:7", "scripts/tool:7"),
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
        (". Severity: low", "low"),
        (". severity: HIGH.", "high"),
        (". **Severity: medium**", "medium"),
        (". **Severity**: medium", "medium"),
        (". **Severity:** medium.", "medium"),
        (". _Severity_: medium", "medium"),
        (". Severity: *high*", "high"),
        (". Severity: `low`.", "low"),
        (". `Severity: medium`", "medium"),
        (". `Severity`: medium", "medium"),
        (". (Severity: medium)", "medium"),
        (". (Severity: medium.)", "medium"),
        (". Severity: medium, since the cell is lost.", "medium"),
        (".\n  - Severity: medium", "medium"),
        (" (severity: medium)", "medium"),
        (", **severity**: low", "low"),
        ("", ""),
        (". It printed `severity: high`.", ""),
        (". It printed `severity: high` and went on.", ""),
        (". Severity: low is what it had. It is worse now.", ""),
    ],
)
def test_a_severity_is_what_the_bullet_ends_with(tmp_path: Path, ending: str, severity: str) -> None:
    """The marks around the word or the value are free. With no severity the row has no
    ``severity:`` line, as a ``deferred:`` item without one gives no such line."""
    finding = _one(tmp_path, f"- A thing in `src/a.py`{ending}")
    assert finding.severity == severity
    block = chain.format_frontmatter_intake_entry("DW-x-1", finding)
    assert [line for line in block.splitlines() if line.startswith("  severity:")] == (
        [f"  severity: {severity}"] if severity else []
    )


@pytest.mark.parametrize(
    "last",
    [
        "Severity: dreadful",
        "**Severity**: critical.",
        "_Severity_: ?",
        "(Severity: none)",
        "- Severity:",
        "Severity: low to medium",
        "severity unknown",
    ],
)
def test_a_last_sentence_that_begins_with_severity_and_gives_none_is_refused(tmp_path: Path, last: str) -> None:
    """The message quotes the sentence and names the three values, and the check goes on failing."""
    finding = _one(tmp_path, f"- A thing in `src/a.py`. {last}")
    assert finding.severity == ""
    refusal = chain.intake_refusal(finding)
    assert refusal.startswith(f"refused {finding.spec_rel!r} ('A thing in `src/a.py`.'): ")
    assert last in refusal
    assert "`Severity: low`, `Severity: medium` or `Severity: high`" in refusal
    assert _open(tmp_path) == [finding.spec_rel]


@pytest.mark.parametrize("ending", ["", ". Severity: low", ". It printed `severity: dreadful`.", ", severity unknown"])
def test_no_other_ending_is_refused(tmp_path: Path, ending: str) -> None:
    assert chain.intake_refusal(_one(tmp_path, f"- A thing in `src/a.py`{ending}")) == ""


# -- the ledger ----------------------------------------------------------------------------------------------------


def _rewrite(target: Path, old: str, new: str) -> None:
    [result] = target.rglob("story-canary-result.md")
    text = result.read_text(encoding="utf-8")
    assert old in text
    result.write_text(text.replace(old, new), encoding="utf-8")


def _locations(ledger: str) -> list[str]:
    return [line.partition(": ")[2] for line in ledger.splitlines() if line.startswith("  location:")]


@pytest.mark.parametrize("name", ["src/a.py:1", "Makefile", "scripts/tool", "web/Footer.astro:1"])
def test_a_row_outlives_the_file_it_names_and_new_blanks(tmp_path: Path, name: str) -> None:
    """A row is known by the text of its bullet, so neither the fix that removes the file nor a text with other line
    breaks and blanks brings a second one."""
    _build(tmp_path, result=f"{_HEAD}## Follow-ups\n\n- A dead file. `{name}` has no caller.\n")
    assert "### DW-doctor-14-1: A dead file.\n" in _ingest(tmp_path)
    assert _open(tmp_path) == []

    (tmp_path / name.partition(":")[0]).unlink()
    assert _open(tmp_path) == []

    _rewrite(tmp_path, " has no caller.", "\n  has  no\n  caller.")
    assert _open(tmp_path) == []


def test_a_bullet_whose_words_change_is_a_finding_again(tmp_path: Path) -> None:
    """A changed bullet cannot be told from another problem, so the check fails on it and does not pass over it."""
    _build(tmp_path, result=f"{_HEAD}## Follow-ups\n\n- A dead file. `src/a.py:1` has no caller.\n")
    _ingest(tmp_path)
    _rewrite(tmp_path, "no caller", "no caller but one")
    assert len(_open(tmp_path)) == 1


_PAIRS = [
    ("lost in `src/a.py:3`.", "lost in `src/b.py:9`."),
    ("lost in `src/a.py:3`.", "lost in `src/a.py:9`."),
    ("a row lost in `src/a.py:3`.", "a column lost in `src/a.py:3`."),
    ("`self.lock` is lost in `src/a.py`.", "`self.lock` is lost in `src/b.py`."),
    ("lost in `Makefile`.", "lost in `scripts/tool:7`."),
    ("lost in `web/Footer.astro`. See `src/b.py`.", "lost in `web/Header.astro`. See `src/b.py`."),
    (f"lost in `src/a.py`. {'x ' * 4000}one.", f"lost in `src/a.py`. {'x ' * 4000}two."),
]


@pytest.mark.parametrize(("first", "second"), [*_PAIRS, *((second, first) for first, second in _PAIRS)])
@pytest.mark.parametrize("above", [False, True])
def test_two_bullets_with_one_first_sentence_are_two_rows(tmp_path: Path, first: str, second: str, above: bool) -> None:
    """The second is written after the first has its row, below it or above it, and stays a finding when the first is
    deleted: another bullet's row is never taken for its own."""
    one, two = (f"- The writer takes no lock. {rest}\n" for rest in (first, second))
    _build(tmp_path, result=f"{_HEAD}## Follow-ups\n\n{one}")
    _ingest(tmp_path)
    assert _open(tmp_path) == []

    _rewrite(tmp_path, one, two + one if above else one + two)
    assert len(_open(tmp_path)) == 1

    _rewrite(tmp_path, one, "")
    assert len(_open(tmp_path)) == 1

    assert _ingest(tmp_path).count("\n### DW-") == 2
    assert _open(tmp_path) == []


def test_one_bullet_written_twice_is_one(tmp_path: Path) -> None:
    bullet = "- The writer takes no lock. `src/a.py:3` loses a row.\n"
    _build(tmp_path, result=f"{_HEAD}## Follow-ups\n\n{bullet}{bullet}")
    assert len(_found(tmp_path)) == 1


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
