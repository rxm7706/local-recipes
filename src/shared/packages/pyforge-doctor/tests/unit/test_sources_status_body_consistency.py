"""Unit tests for ``sources.status_body_consistency`` (Story 21.12 / CAP-1)."""

from __future__ import annotations

import json
import shutil
from pathlib import Path

import pytest

from pyforge.doctor.models import DoctorStatus, Source
from pyforge.doctor.sources import status_body_consistency as sbc

# Doctor Story 58.1 (DOCTOR-CAP-97): no test here reads this repository, so the module runs in the
# package half; the tests that do run in test_live_sources_status_body_consistency.py.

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


def _write_roster(target: Path) -> None:
    """A valid ``guild-roster.json`` whose declared terminal/ended-acts values
    derive the same ``{"shipped"}`` Spec-side member ``TERMINAL_STATUSES``
    already carries -- Story 59.2 sources it from this file, read fresh per
    call rather than a hardcoded module constant."""
    path = target / "docs" / "governance" / "guild-roster.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(
            {
                "spec_statuses_terminal": [
                    "shipped",
                    "archived",
                    "absorbed",
                    "superseded",
                ],
                "spec_statuses_ended_acts": [
                    "archived",
                    "absorbed",
                    "superseded",
                ],
            }
        ),
        encoding="utf-8",
    )


def _mini_repo(tmp_path: Path) -> Path:
    """Fixture tree: one firing Dream, one firing Spec, one silent Dream."""
    _write_roster(tmp_path)
    dreams = tmp_path / "docs" / "dreams"
    dreams.mkdir(parents=True)
    shutil.copy(_FIXTURES / "pyforge-scribe-dream.md", dreams / "pyforge-scribe.md")
    shutil.copy(
        _FIXTURES / "complete-realized-dream.md",
        dreams / "complete-station.md",
    )
    shutil.copy(
        _FIXTURES / "unparseable-dream.md",
        dreams / "unparseable.md",
    )
    # Doctor Story 83.5: scribe's Spec is its initiative ticket.
    ROWS.write_ticket(tmp_path, "scribe", (_FIXTURES / "initiative-pyforge-scribe.md").read_text(encoding="utf-8"))
    return tmp_path


def test_scan_body_fires_on_n_of_m_stories_with_n_lt_m():
    matches = sbc.scan_body_for_incomplete_progress("Overall **3 of 9 stories complete** across epics.\n")
    assert len(matches) == 1
    assert matches[0].line_no == 1
    assert matches[0].n == 3
    assert matches[0].m == 9


def test_scan_body_fires_on_hyphenated_n_of_m():
    matches = sbc.scan_body_for_incomplete_progress(
        "A shipped Spec whose § Why described a 3-of-9 station made a reader\n"
    )
    assert len(matches) == 1
    assert matches[0].matched == "3-of-9"


def test_scan_body_fires_on_slash_form_with_context():
    matches = sbc.scan_body_for_incomplete_progress("Progress is 3/9 stories across the backlog.\n")
    assert len(matches) == 1
    assert matches[0].matched == "3/9"


def test_scan_body_silent_on_dotted_story_id_pair():
    # "Stories 20.4/20.5" reads as two dotted epic.story IDs, not a 4/20
    # fraction, even though the bare digits satisfy n < m.
    matches = sbc.scan_body_for_incomplete_progress("Stories 20.4/20.5 are `done`: they park the attempt.\n")
    assert matches == ()


def test_scan_body_silent_on_hyphenated_story_id_pair():
    matches = sbc.scan_body_for_incomplete_progress("for Stories 11-2/11-3/11-4 — Pattern B demonstrated.\n")
    assert matches == ()


def test_scan_body_silent_on_slash_joined_id_list():
    matches = sbc.scan_body_for_incomplete_progress("closes the sibling's own CAP-8/9/10 (Epic 9, in progress).\n")
    assert matches == ()


def test_scan_body_silent_when_n_equals_m():
    assert sbc.scan_body_for_incomplete_progress("All 9 of 9 stories done.\n") == ()


def test_scan_body_silent_when_n_greater_than_m():
    assert sbc.scan_body_for_incomplete_progress("Odd count 10 of 9 stories.\n") == ()


def test_gather_fires_on_fixture_dream_and_spec_and_records_silent_count(tmp_path: Path):
    repo = _mini_repo(tmp_path)
    findings = sbc.gather_progress_phrase(repo)

    progress = [f for f in findings if f.check == sbc._CHECK_PROGRESS]
    assert len(progress) == 2

    dream_hit = next(f for f in progress if f.evidence["path"].endswith("pyforge-scribe.md"))
    assert dream_hit.status == DoctorStatus.WARN
    assert "3 of 9 stories" in dream_hit.evidence["matched"]
    assert "3 of 9 stories" in dream_hit.message
    assert dream_hit.evidence["status"] == "realized"
    assert "wrong" not in dream_hit.message.casefold()
    assert "broken" not in dream_hit.message.casefold()

    spec_hit = next(f for f in progress if f.evidence["path"].endswith("initiative-pyforge-scribe.md"))
    assert spec_hit.evidence["status"] == "shipped"
    assert "3-of-9" in spec_hit.message

    unparseable = [f for f in findings if f.check == sbc._CHECK_UNPARSEABLE]
    assert len(unparseable) == 1
    assert unparseable[0].evidence["path"].endswith("unparseable.md")

    assert progress[0].evidence["scanned_terminal"] == 3
    assert progress[0].evidence["silent"] == 1
    assert progress[0].evidence["fired"] == 2


def test_gather_ok_when_no_terminal_docs(tmp_path: Path):
    repo = tmp_path / "empty"
    repo.mkdir()
    _write_roster(repo)
    (repo / "docs" / "dreams").mkdir(parents=True)
    findings = sbc.gather_progress_phrase(repo)
    assert len(findings) == 1
    assert findings[0].status == DoctorStatus.OK
    assert findings[0].evidence["scanned_terminal"] == 0
    # Positive proof the live roster was actually read, not a silent
    # degrade-to-fallback that happens to produce the same OK result.
    assert not any(f.check == "spec-status-roster-degraded" for f in findings)


def test_gather_missing_roster_degrades_to_fallback_and_warns(tmp_path: Path):
    """No ``docs/governance/guild-roster.json`` at all still classifies
    terminal statuses correctly -- via ``TERMINAL_STATUSES``, the module's own
    fallback -- and surfaces a ``spec-status-roster-degraded`` WARN rather
    than crashing or degrading silently (Story 59.2)."""
    repo = tmp_path / "no-roster"
    repo.mkdir()
    (repo / "docs" / "dreams").mkdir(parents=True)
    findings = sbc.gather_progress_phrase(repo)
    assert len(findings) == 1
    assert findings[0].check == "spec-status-roster-degraded"
    assert findings[0].status == DoctorStatus.WARN
    assert findings[0].source == Source.STATUS_BODY_CONSISTENCY


def test_gather_degrades_on_exception(monkeypatch: pytest.MonkeyPatch, tmp_path: Path):
    repo = _mini_repo(tmp_path)

    def _boom(_target: Path) -> tuple[()]:
        raise RuntimeError("simulated")

    monkeypatch.setattr(sbc, "gather_progress_phrase", _boom)
    findings = sbc.gather(repo)
    assert len(findings) == 1
    assert findings[0].source == Source.STATUS_BODY_CONSISTENCY
    assert findings[0].status == DoctorStatus.WARN
    assert "status-body-consistency" in findings[0].message


# Fold exemption (2026-12-19 ruling in docs/dreams/pyforge-doctor.md): a progress phrase inside a dated
# "(folded from X)" section is history when X's archive copy carries that paragraph verbatim, the same
# boundary fold-complete checks. Own text in the same Dream still fires.

_FOLD_OWN_LINE = "Overall **3 of 9 stories complete** across epics, in the Dream's own words."
_FOLD_PARAGRAPH = "The archived prose reads 3 of 9 stories complete and is long enough to be a paragraph."


def _fold_repo(tmp_path: Path, dream_body: str, archive_body: str | None) -> Path:
    _write_roster(tmp_path)
    dreams = tmp_path / "docs" / "dreams"
    dreams.mkdir(parents=True)
    (dreams / "pyforge-scribe.md").write_text(
        "---\ntitle: Fixture\ntype: dream\nowner: scribe\nstatus: realized\n---\n\n" + dream_body,
        encoding="utf-8",
    )
    if archive_body is not None:
        archive = tmp_path / "archive" / "docs" / "dreams"
        archive.mkdir(parents=True)
        (archive / "fixture-fold.md").write_text(
            "---\ntitle: Fixture fold\ntype: dream\nowner: scribe\nstatus: realized\n---\n\n" + archive_body,
            encoding="utf-8",
        )
    return tmp_path


def _progress_line_texts(findings) -> list[str]:
    return [f.evidence["line_text"].strip() for f in findings if f.check == sbc._CHECK_PROGRESS]


def test_gather_silent_on_progress_phrase_in_verbatim_fold_but_not_own_text(tmp_path: Path):
    body = (
        "# Fixture\n\n## The Dream\n\n" + _FOLD_OWN_LINE + "\n\n"
        "## 2026-10-26 — A folded section (folded from fixture-fold)\n\n"
        "*Folded 2026-10-26. The body below is verbatim.*\n\n"
        "## A folded section\n\n" + _FOLD_PARAGRAPH + "\n"
    )
    archive = "# Fixture fold\n\n## A folded section\n\n" + _FOLD_PARAGRAPH + "\n"
    findings = sbc.gather_progress_phrase(_fold_repo(tmp_path, body, archive))
    assert _progress_line_texts(findings) == [_FOLD_OWN_LINE]


def test_gather_fires_on_fold_paragraph_that_is_not_verbatim_in_archive(tmp_path: Path):
    body = (
        "# Fixture\n\n## The Dream\n\n" + _FOLD_OWN_LINE + "\n\n"
        "## 2026-10-26 — A folded section (folded from fixture-fold)\n\n"
        "## A folded section\n\n" + _FOLD_PARAGRAPH + "\n"
    )
    archive = (
        "# Fixture fold\n\n## A folded section\n\n"
        "The archived prose was reworded later and reads four of nine stories, long enough to count.\n"
    )
    findings = sbc.gather_progress_phrase(_fold_repo(tmp_path, body, archive))
    assert _progress_line_texts(findings) == [_FOLD_OWN_LINE, _FOLD_PARAGRAPH]


def test_gather_fires_on_phrase_in_dated_own_entry_after_a_fold(tmp_path: Path):
    later = "Later own text reads 3 of 9 stories and is not a fold, so it still fires."
    body = (
        "# Fixture\n\n## The Dream\n\n"
        "## 2026-10-26 — A folded section (folded from fixture-fold)\n\n"
        "## A folded section\n\n" + _FOLD_PARAGRAPH + "\n\n"
        "## 2026-12-19 — A dated entry of the Dream's own\n\n" + later + "\n"
    )
    archive = "# Fixture fold\n\n## A folded section\n\n" + _FOLD_PARAGRAPH + "\n"
    findings = sbc.gather_progress_phrase(_fold_repo(tmp_path, body, archive))
    assert _progress_line_texts(findings) == [later]


def test_gather_fires_on_fold_paragraph_when_archive_file_is_missing(tmp_path: Path):
    body = (
        "# Fixture\n\n## The Dream\n\n"
        "## 2026-10-26 — A folded section (folded from fixture-fold)\n\n"
        "## A folded section\n\n" + _FOLD_PARAGRAPH + "\n"
    )
    findings = sbc.gather_progress_phrase(_fold_repo(tmp_path, body, None))
    assert _progress_line_texts(findings) == [_FOLD_PARAGRAPH]


# The promissory gather takes the same exemption as the progress gather (doctor Story 21.18, DOCTOR-CAP-109): a
# forward-looking phrase inside a verbatim fold is history, the same phrase in the Dream's own text still fires.

_FOLD_PROMISSORY_OWN_LINE = "The Dream's own text says its follow-up is active now, so it still fires."
_FOLD_PROMISSORY_PARAGRAPH = "The archived prose says the fold work is active now and is long enough to be a paragraph."


def _promissory_line_texts(findings) -> list[str]:
    return [
        f.evidence["line_text"].strip()
        for f in findings
        if f.check == sbc._CHECK_PROMISSORY and f.evidence.get("line_text")
    ]


def test_gather_promissory_silent_on_phrase_in_verbatim_fold_but_not_own_text(tmp_path: Path):
    body = (
        "# Fixture\n\n## The Dream\n\n" + _FOLD_PROMISSORY_OWN_LINE + "\n\n"
        "## 2026-10-26 — A folded section (folded from fixture-fold)\n\n"
        "*Folded 2026-10-26. The body below is verbatim.*\n\n"
        "## A folded section\n\n" + _FOLD_PROMISSORY_PARAGRAPH + "\n"
    )
    archive = "# Fixture fold\n\n## A folded section\n\n" + _FOLD_PROMISSORY_PARAGRAPH + "\n"
    findings = sbc.gather_promissory_language(_fold_repo(tmp_path, body, archive))
    assert _promissory_line_texts(findings) == [_FOLD_PROMISSORY_OWN_LINE]


def test_gather_promissory_fires_on_fold_paragraph_that_is_not_verbatim_in_archive(tmp_path: Path):
    body = (
        "# Fixture\n\n## The Dream\n\n" + _FOLD_PROMISSORY_OWN_LINE + "\n\n"
        "## 2026-10-26 — A folded section (folded from fixture-fold)\n\n"
        "## A folded section\n\n" + _FOLD_PROMISSORY_PARAGRAPH + "\n"
    )
    archive = "# Fixture fold\n\n## A folded section\n\nThe archived prose was reworded later and reads differently.\n"
    findings = sbc.gather_promissory_language(_fold_repo(tmp_path, body, archive))
    assert _promissory_line_texts(findings) == [_FOLD_PROMISSORY_OWN_LINE, _FOLD_PROMISSORY_PARAGRAPH]
