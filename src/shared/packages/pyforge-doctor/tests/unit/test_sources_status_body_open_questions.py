"""Unit tests for ``sources.status_body_consistency`` CAP-2 (Story 21.13)."""

from __future__ import annotations

import shutil
from pathlib import Path

import pytest

from pyforge.doctor.models import DoctorStatus, Source
from pyforge.doctor.sources import status_body_consistency as sbc

# Doctor Story 58.1 (DOCTOR-CAP-97): no test here reads this repository, so the module runs in the
# package half; the tests that do run in test_live_sources_status_body_open_questions.py.

_FIXTURES = Path(__file__).resolve().parents[1] / "fixtures" / "status_body"

_ROWS = Path(__file__).resolve().parents[1] / "fixtures" / "plan_ledger" / "rows.py"


def _rows():
    """The fixture that writes a v6 ledger's rows as plans (doctor Story 83.5)."""
    import importlib.util

    spec = importlib.util.spec_from_file_location("doctor_plan_ledger_rows", _ROWS)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


ROWS = _rows()


def _open_questions_repo(tmp_path: Path) -> Path:
    """Three Specs and their memlogs, each an initiative ticket (doctor Story 83.5; ``docs/governance`` before it)."""
    for name, station in (
        ("spec-charter-mismatch", "warden"),
        ("spec-charter-closed", "mason"),
        ("spec-no-memlog", "scribe"),
    ):
        memlog = _FIXTURES / name / ".memlog.md"
        ROWS.write_ticket(
            tmp_path,
            station,
            (_FIXTURES / name / "SPEC.md").read_text(encoding="utf-8"),
            memlog.read_text(encoding="utf-8") if memlog.is_file() else None,
        )
    return tmp_path


def test_unclosed_memlog_questions_returns_open_entry():
    memlog = "- (correction) preamble\n- (open) 2026-07-31 IS `guild` STILL THE RIGHT OWNER VALUE?\n"
    (match,) = sbc.unclosed_memlog_questions(memlog)
    assert match.line_no == 2
    assert match.item is None


def test_unclosed_memlog_questions_clears_on_a_decision_that_names_the_question():
    memlog = (
        "- (open) 2026-07-31 IS `guild` STILL THE RIGHT OWNER VALUE FOR A SINGLE DREAM?\n"
        "- (decision) 2026-09-09 KEEP `guild`: the question that opens '2026-07-31 IS `guild` STILL THE RIGHT' is closed.\n"
    )
    assert sbc.unclosed_memlog_questions(memlog) == ()


def test_unclosed_memlog_questions_tracks_question_tag():
    memlog = "- (question by claude) 2026-09-09 THE GUILDHALL REFERENT?\n"
    (match,) = sbc.unclosed_memlog_questions(memlog)
    assert match.line_no == 1


def test_open_questions_frontmatter_count_inline_empty():
    text = "---\nopen_questions: []\n---\n"
    count, line_no, unparseable = sbc.open_questions_frontmatter_count(text)
    assert count == 0
    assert line_no == 2
    assert unparseable is False


def test_open_questions_frontmatter_count_block_list():
    text = '---\nopen_questions:\n  - "One open question"\n---\n'
    count, line_no, unparseable = sbc.open_questions_frontmatter_count(text)
    assert count == 1
    assert line_no == 2
    assert unparseable is False


def test_gather_open_questions_fires_on_charter_mismatch_fixture(tmp_path: Path):
    repo = _open_questions_repo(tmp_path)
    findings = sbc.gather_open_questions_reconcile(repo)
    hits = [f for f in findings if f.check == sbc._CHECK_OPEN_QUESTIONS]
    assert len(hits) == 1
    hit = hits[0]
    assert hit.status == DoctorStatus.WARN
    assert hit.evidence["spec_line"] == 5
    assert hit.evidence["memlog_line"] == 7
    assert "open_questions: []" in hit.message
    assert hit.evidence["fired"] == 1
    assert hit.evidence["scanned_specs"] == 2


def test_gather_open_questions_silent_when_question_closed(tmp_path: Path):
    repo = _open_questions_repo(tmp_path)
    findings = sbc.gather_open_questions_reconcile(repo)
    closed_paths = [f for f in findings if "spec-charter-closed" in f.evidence.get("path", "")]
    assert not closed_paths


def test_gather_open_questions_ok_when_no_memlog(tmp_path: Path):
    spec_dir = tmp_path / "docs" / "governance" / "spec-no-memlog"
    spec_dir.mkdir(parents=True)
    shutil.copytree(_FIXTURES / "spec-no-memlog", spec_dir, dirs_exist_ok=True)
    findings = sbc.gather_open_questions_reconcile(tmp_path)
    assert len(findings) == 1
    assert findings[0].status == DoctorStatus.OK
    assert findings[0].evidence["scanned_specs"] == 0


def test_status_body_reader_merges_a_question_from_a_per_story_file(tmp_path: Path) -> None:
    """Story 95.1: ``gather_open_questions_reconcile`` reads a memlog through the
    merge, so a question that lives only in a per-Story bookkeeping file still
    counts against ``open_questions``."""
    from pyforge.core import planning_store

    ROWS.write_ticket(tmp_path, "warden", _ticket(0), _memlog("- (note) shared memlog has no question"))
    folder = planning_store.initiative_dir(tmp_path, "warden")
    tickets = folder / "tickets" / "epic-one" / "tickets"
    tickets.mkdir(parents=True)
    (tickets / "story-alpha.md").write_text("---\nid: 1\ntype: story\n---\n# alpha\n", encoding="utf-8")
    (tickets / "story-alpha-bookkeeping.md").write_text(f"{_QUESTION}\n", encoding="utf-8")
    memlog = folder / ".memlog.md"
    assert "Should the source read the second host" not in memlog.read_text(encoding="utf-8")
    hits = [
        f
        for f in sbc.gather_open_questions_reconcile(tmp_path)
        if f.check == sbc._CHECK_OPEN_QUESTIONS and f.status == DoctorStatus.WARN
    ]
    assert hits, "the per-Story question never reached the status-body reader"


def test_gather_combined_includes_cap2(tmp_path: Path):
    repo = _open_questions_repo(tmp_path)
    findings = sbc.gather(repo)
    assert any(f.check == sbc._CHECK_OPEN_QUESTIONS for f in findings)


def test_gather_degrades_on_exception(monkeypatch: pytest.MonkeyPatch, tmp_path: Path):
    repo = _open_questions_repo(tmp_path)

    def _boom(_target: Path) -> tuple[()]:
        raise RuntimeError("simulated")

    monkeypatch.setattr(sbc, "_gather_all", _boom)
    findings = sbc.gather(repo)
    assert len(findings) == 1
    assert findings[0].source == Source.STATUS_BODY_CONSISTENCY
    assert findings[0].status == DoctorStatus.WARN


# --- Doctor Story 83.13 (DOCTOR-CAP-73): a question closes only on a decision that names it ---------------------


def _ticket(open_questions: int = 0) -> str:
    """An initiative ticket whose ``open_questions`` lists ``open_questions`` questions."""
    listed = (
        "open_questions: []"
        if not open_questions
        else "open_questions:\n" + "".join(f'  - "question {n}"\n' for n in range(open_questions))
    )
    return f"---\nid: fixture\nstatus: in-progress\n{listed.rstrip()}\n---\n\n# Fixture\n"


def _memlog(*entries: str) -> str:
    return "---\ntopic: fixture\n---\n\n" + "\n".join(entries) + "\n"


def _hits(tmp_path: Path, memlog: str, *, open_questions: int = 0):
    ROWS.write_ticket(tmp_path, "warden", _ticket(open_questions), memlog)
    findings = sbc.gather_open_questions_reconcile(tmp_path)
    return [f for f in findings if f.check == sbc._CHECK_OPEN_QUESTIONS and f.status == DoctorStatus.WARN]


def _unclosed(hit) -> list[tuple[int, str | None]]:
    return [(entry["line"], entry["item"]) for entry in hit.evidence["unclosed"]]


_QUESTION = "- (question by claude) 2026-12-01 Should the source read the second host when it is configured?"
_NAMES_IT = (
    "- (decision by claude) 2026-12-03 closes the question entry that opens "
    "'2026-12-01 Should the source read the second host'. Answer: yes."
)
_UNRELATED = "- (decision by claude) 2026-12-02 KEEP `guild` as the owner value; nothing else moves."


def test_a_question_followed_by_an_unrelated_decision_is_still_reported(tmp_path: Path):
    (hit,) = _hits(tmp_path, _memlog(_QUESTION, _UNRELATED))
    assert hit.status == DoctorStatus.WARN
    assert _unclosed(hit) == [(5, None)]
    assert hit.evidence["memlog_line"] == 5


def test_the_same_question_followed_by_a_decision_that_quotes_its_opening_words_is_not_reported(tmp_path: Path):
    other = "- (question) 2026-12-04 Which of the nine initiatives takes the guild's capabilities?"
    # the other question stays, so the old reader (a decision clears everything before it) fails here too
    (hit,) = _hits(tmp_path, _memlog(_QUESTION, other, _UNRELATED, _NAMES_IT))
    assert _unclosed(hit) == [(6, None)]
    assert _hits(tmp_path, _memlog(_QUESTION, _UNRELATED, _NAMES_IT)) == []


def test_a_decision_before_the_question_does_not_close_it(tmp_path: Path):
    (hit,) = _hits(tmp_path, _memlog(_NAMES_IT, _QUESTION))
    assert _unclosed(hit) == [(6, None)]


def test_only_a_decision_closes_a_question(tmp_path: Path):
    naming = _NAMES_IT.replace("(decision by claude)", "(correction by claude)")
    (hit,) = _hits(tmp_path, _memlog(_QUESTION, naming))
    assert _unclosed(hit) == [(5, None)]


def test_an_open_entry_is_a_question_too(tmp_path: Path):
    entry = "- (open) 2026-12-01 Is the second host in scope for this chain?"
    (hit,) = _hits(tmp_path, _memlog(entry, _UNRELATED))
    assert _unclosed(hit) == [(5, None)]


_SIX = (
    "- (question by claude) Epic 9 (2026-12-06), each the operator's: (1) does a gap fail a pull request? "
    "(2) does a rule gate? (3) which id does new work cite? (4) how is drift reconciled? "
    "(5) which edges survive? (6) are converted plans judged?"
)


def _closes(item: int) -> str:
    return (
        f"- (decision by claude) 2026-12-07: closes question ({item}) of the question entry that opens "
        "'Epic 9 (2026-12-06), each the operator's'. Answer: yes."
    )


def test_a_question_of_six_numbered_items_with_five_named_reports_the_sixth(tmp_path: Path):
    memlog = _memlog(_SIX, *(_closes(item) for item in (1, 2, 3, 4, 5)))
    (hit,) = _hits(tmp_path, memlog)
    assert _unclosed(hit) == [(5, "6")]
    assert hit.evidence["unclosed_count"] == 1


def test_every_item_left_is_reported_with_its_item(tmp_path: Path):
    (hit,) = _hits(tmp_path, _memlog(_SIX, _closes(2), _closes(5)))
    assert _unclosed(hit) == [(5, "1"), (5, "3"), (5, "4"), (5, "6")]


def test_a_decision_that_names_a_numbered_entry_and_no_item_closes_none_of_it(tmp_path: Path):
    whole = "- (decision by claude) 2026-12-07: answers the question entry that opens 'Epic 9 (2026-12-06), each the operator's'."
    (hit,) = _hits(tmp_path, _memlog(_SIX, whole))
    assert hit.evidence["unclosed_count"] == 6


def test_a_decision_that_holds_an_item_marker_but_names_no_entry_closes_nothing(tmp_path: Path):
    (hit,) = _hits(tmp_path, _memlog(_SIX, "- (decision) 2026-12-07: closes question (1) of the one above."))
    assert hit.evidence["unclosed_count"] == 6


def test_lettered_items_are_closed_item_by_item(tmp_path: Path):
    entry = (
        "- (question) Epics 83 and 84 (2026-12-07), each the operator's: (a) what does ruling (am) ask? "
        "(b) is a cover counted? (c) which edges stay?"
    )
    closes = (
        "- (decision) 2026-12-08: closes question (b) of the question entry that opens "
        "'Epics 83 and 84 (2026-12-07), each the operator's'."
    )
    (hit,) = _hits(tmp_path, _memlog(entry, closes))
    assert _unclosed(hit) == [(5, "a"), (5, "c")]


def test_two_unclosed_questions_are_two_entries_of_the_findings_evidence(tmp_path: Path):
    second = "- (question) 2026-12-04 Which of the nine initiatives takes the guild's capabilities?"
    (hit,) = _hits(tmp_path, _memlog(_QUESTION, second, _UNRELATED))
    assert _unclosed(hit) == [(5, None), (6, None)]
    assert hit.evidence["unclosed_count"] == 2
    assert hit.evidence["unclosed"][1]["text"].startswith("- (question) 2026-12-04 Which of the nine")


def test_a_ticket_that_lists_as_many_questions_as_its_memlog_leaves_open_is_silent(tmp_path: Path):
    second = "- (question) 2026-12-04 Which of the nine initiatives takes the guild's capabilities?"
    memlog = _memlog(_QUESTION, second, _UNRELATED)
    assert _hits(tmp_path, memlog, open_questions=2) == []
    (hit,) = _hits(tmp_path, memlog, open_questions=1)
    assert hit.evidence["open_questions_count"] == 1
    assert "declares 1 open_questions" in hit.message


def test_an_item_counts_as_one_question_against_the_tickets_list(tmp_path: Path):
    memlog = _memlog(_SIX, *(_closes(item) for item in (1, 2, 3)))
    assert _hits(tmp_path, memlog, open_questions=3) == []
    assert len(_hits(tmp_path, memlog, open_questions=2)) == 1


def test_a_name_is_lengthened_while_another_question_opens_with_the_same_words(tmp_path: Path):
    head = "- (question by claude) Open question 2026-12-06 (the move; the operator's): "
    first, second = (
        head + "**What does challenge resolve write?**",
        head + "**Does Tier 3 move under the program folder?**",
    )
    common = "- (decision) 2026-12-07: closes the question entry that opens 'Open question 2026-12-06 (the move; the operator's)'."
    (hit,) = _hits(tmp_path, _memlog(first, second, common))
    assert _unclosed(hit) == [(5, None), (6, None)]
    names_second = (
        "- (decision) 2026-12-07: closes the question entry that opens "
        "'Open question 2026-12-06 (the move; the operator's): Does Tier 3 move under'."
    )
    (hit,) = _hits(tmp_path, _memlog(first, second, names_second))
    assert _unclosed(hit) == [(5, None)]


def test_an_entry_that_wraps_is_one_text_and_a_quote_may_cross_the_wrap(tmp_path: Path):
    wrapped = "- (question) 2026-12-01 Should the source read the\n  second host when it is configured?"
    (hit,) = _hits(tmp_path, _memlog(wrapped, _UNRELATED))
    assert _unclosed(hit) == [(5, None)]
    assert _hits(tmp_path, _memlog(wrapped, _UNRELATED, _NAMES_IT)) == []


def test_an_entry_of_fewer_than_six_words_is_named_by_its_whole_text(tmp_path: Path):
    short = "- (question) Who owns the Lexicon?"
    closes = "- (decision) 2026-12-08: closes the question 'Who owns the Lexicon?' (steward)."
    assert _hits(tmp_path, _memlog(short, closes)) == []
    (hit,) = _hits(tmp_path, _memlog(short, _UNRELATED))
    assert _unclosed(hit) == [(5, None)]


_LONG = "2026-12-01 Should the source read the second host when it is configured?"


@pytest.mark.parametrize("quoted", range(1, len(_LONG.split()) + 1))
def test_a_name_is_the_first_six_words_of_a_long_question(tmp_path: Path, quoted: int):
    """A decision that quotes fewer than six opening words of a question of twelve closes nothing; six or more close it."""
    words = _LONG.split()[:quoted]
    closes = f"- (decision) 2026-12-03: closes the entry that opens '{' '.join(words)}'. Answer: yes."
    hits = _hits(tmp_path, _memlog(f"- (question) {_LONG}", closes))
    if quoted < 6:
        (hit,) = hits
        assert _unclosed(hit) == [(5, None)]
    else:
        assert hits == []


def test_a_quote_differing_in_case_and_edge_punctuation_still_names_the_entry(tmp_path: Path):
    other = "- (question) 2026-12-04 Which of the nine initiatives takes the guild's capabilities?"
    closes = "- (decision) 2026-12-08: closed. **2026-12-01, SHOULD the source read the second host**: yes."
    (hit,) = _hits(tmp_path, _memlog(_QUESTION, other, closes))
    assert _unclosed(hit) == [(6, None)]


def test_an_item_marker_is_no_part_of_a_name(tmp_path: Path):
    entry = "- (question) CAP-101: (1) should the source split the report? (2) is the script's path stable?"
    other = "- (question) 2026-12-04 Which of the nine initiatives takes the guild's capabilities?"
    plain = "- (decision) 2026-12-08: closes question (1) of the question entry that opens 'CAP-101: should the source split the'."
    marked = "- (decision) 2026-12-08: closes question (2) of the question entry that opens 'CAP-101: (1) should the source split the'."
    (hit,) = _hits(tmp_path, _memlog(entry, other, plain))
    assert _unclosed(hit) == [(5, "2"), (6, None)]
    (hit,) = _hits(tmp_path, _memlog(entry, other, plain, marked))
    assert _unclosed(hit) == [(6, None)]


def test_a_marker_inside_the_quoted_opening_does_not_close_that_item(tmp_path: Path):
    entry = "- (question) CAP-101: (1) should the source split the report? (2) is the script's path stable?"
    quotes = "of the question entry that opens 'CAP-101: (1) should the source split the'."
    names_two = f"- (decision) 2026-12-08: closes question (2) {quotes}"
    (hit,) = _hits(tmp_path, _memlog(entry, names_two))
    assert _unclosed(hit) == [(5, "1")]
    names_both = f"- (decision) 2026-12-08: closes questions (1) and (2) {quotes}"
    assert _hits(tmp_path, _memlog(entry, names_both)) == []
    names_one_after = f"- (decision) 2026-12-08: {quotes} Item (1): yes."
    (hit,) = _hits(tmp_path, _memlog(entry, names_one_after))
    assert _unclosed(hit) == [(5, "2")]


def test_the_marker_an_entry_opens_with_is_its_own_when_a_decision_quotes_it(tmp_path: Path):
    """Doctor Story 84.5 (DW-doctor-83-13-3): an entry that opens with its own item marker has it before the first word
    of its name, so a decision that quotes the opening with that marker holds the entry's marker, which is no answer;
    a marker the decision names itself still closes its item."""
    entry = "- (question) (1) should the source split the report? (2) is the script's path stable?"
    quotes = "of the question entry that opens '(1) should the source split the report'."
    names_two = f"- (decision) 2026-12-08: closes question (2) {quotes}"
    (hit,) = _hits(tmp_path, _memlog(entry, names_two))
    assert _unclosed(hit) == [(5, "1")]
    names_both = f"- (decision) 2026-12-08: closes questions (1) and (2) {quotes}"
    assert _hits(tmp_path, _memlog(entry, names_both)) == []
