"""Unit tests for ``sources.status_body_consistency`` CAP-4 (Story 21.15)."""

from __future__ import annotations

import shutil
from pathlib import Path

import pytest

from pyforge.doctor.models import DoctorStatus, Source
from pyforge.doctor.sources import status_body_consistency as sbc

# Doctor Story 58.1 (DOCTOR-CAP-97): no test here reads this repository, so the module runs in the
# package half; the tests that do run in test_live_sources_status_body_status_comment.py.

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


def _write_ledger(repo: Path, project: str, statuses: dict[str, str]) -> None:
    """``statuses`` as ``project``'s plans and epic tickets (doctor Story 83.5; its sprint ledger before it)."""
    ROWS.write(repo, project, statuses)


def _status_comment_repo(tmp_path: Path) -> Path:
    dreams = tmp_path / "docs" / "dreams"
    dreams.mkdir(parents=True)
    shutil.copy(_FIXTURES / "contradiction-dream.md", dreams / "contradiction.md")
    shutil.copy(_FIXTURES / "no-key-dream.md", dreams / "no-key.md")
    shutil.copy(_FIXTURES / "unresolvable-dream.md", dreams / "unresolvable.md")
    shutil.copy(_FIXTURES / "agreement-dream.md", dreams / "agreement.md")
    _write_ledger(
        tmp_path,
        "pyforge-doctor",
        {
            "epic-10": "done",
            "epic-14": "done",
            "21-15-fixture-story": "backlog",
        },
    )
    return tmp_path


def test_status_comment_text_collects_continuation_lines():
    text = "---\nstatus: realized   # first line\n                   # → Epic 14 backlog\n---\n"
    comment, line_no = sbc.status_comment_text(text)
    assert line_no == 2
    assert "Epic 14 backlog" in comment


def test_parse_status_comment_references_epic_and_story():
    refs = sbc.parse_status_comment_references("suite extension → Epic 14 backlog; Story 21.15 backlog")
    assert len(refs) == 2
    assert refs[0].ledger_key == "epic-14"
    assert refs[0].claimed_status == "backlog"
    assert refs[1].ledger_key == "21-15"
    assert refs[1].claimed_status == "backlog"


def test_parse_status_comment_references_ignores_keyless_comment():
    assert sbc.parse_status_comment_references("2026-08-22 — decomposed into the station backlog same day") == ()


def test_gather_status_comment_fires_on_contradiction(tmp_path: Path):
    repo = _status_comment_repo(tmp_path)
    findings = sbc.gather_status_comment_reconcile(repo)
    hits = [f for f in findings if f.check == sbc._CHECK_STATUS_COMMENT]
    assert len(hits) == 1
    hit = hits[0]
    assert hit.status == DoctorStatus.WARN
    assert hit.evidence["ledger_key"] == "epic-14"
    assert hit.evidence["claimed_status"] == "backlog"
    assert hit.evidence["ledger_status"] == "done"
    assert "Epic 14 backlog" in hit.message
    assert "epic-14" in hit.message


def test_gather_status_comment_ignores_no_key_comment(tmp_path: Path):
    repo = _status_comment_repo(tmp_path)
    findings = sbc.gather_status_comment_reconcile(repo)
    no_key_paths = [f for f in findings if f.evidence.get("path", "").endswith("no-key.md")]
    assert not no_key_paths


def test_gather_status_comment_reports_unresolvable_key(tmp_path: Path):
    repo = _status_comment_repo(tmp_path)
    findings = sbc.gather_status_comment_reconcile(repo)
    hits = [f for f in findings if f.check == sbc._CHECK_STATUS_COMMENT_UNRESOLVABLE]
    assert len(hits) == 1
    assert hits[0].evidence["ledger_key"] == "epic-99"
    assert "epic-99" in hits[0].message


def test_gather_status_comment_silent_when_comment_agrees(tmp_path: Path):
    repo = _status_comment_repo(tmp_path)
    findings = sbc.gather_status_comment_reconcile(repo)
    agreement_paths = [f for f in findings if f.evidence.get("path", "").endswith("agreement.md")]
    assert not agreement_paths


def test_gather_status_comment_resolves_within_owning_project_on_key_collision(
    tmp_path: Path,
) -> None:
    """Two projects both define epic-14 with different statuses — the Dream's
    own owner: field must pick its own project's row, not whichever project
    sorts first into the flat cross-project index."""
    dreams = tmp_path / "docs" / "dreams"
    dreams.mkdir(parents=True)
    (dreams / "owned-by-second.md").write_text(
        "---\n"
        "title: collision fixture\n"
        "type: dream\n"
        "owner: herald\n"
        "status: realized   # Epic 14 backlog\n"
        "---\n\n"
        "Body text.\n",
        encoding="utf-8",
    )
    # "pyforge-atlas" sorts before "pyforge-herald" — the pre-fix flat index
    # would resolve epic-14 to pyforge-atlas's `done` regardless of which
    # project actually owns this Dream.
    _write_ledger(tmp_path, "pyforge-atlas", {"epic-14": "done"})
    _write_ledger(tmp_path, "pyforge-herald", {"epic-14": "backlog"})

    findings = sbc.gather_status_comment_reconcile(tmp_path)

    assert not any(f.evidence.get("path", "").endswith("owned-by-second.md") for f in findings), (
        "claimed backlog agrees with pyforge-second's own row — should be silent"
    )


def test_gather_status_comment_fires_within_owning_project_not_the_wrong_one(
    tmp_path: Path,
) -> None:
    """The mirror case: the comment agrees with the WRONG project's epic-14
    and disagrees with its own — must still fire, scoped to its own project."""
    dreams = tmp_path / "docs" / "dreams"
    dreams.mkdir(parents=True)
    (dreams / "owned-by-second.md").write_text(
        "---\n"
        "title: collision fixture\n"
        "type: dream\n"
        "owner: herald\n"
        "status: realized   # Epic 14 done\n"
        "---\n\n"
        "Body text.\n",
        encoding="utf-8",
    )
    _write_ledger(tmp_path, "pyforge-atlas", {"epic-14": "done"})
    _write_ledger(tmp_path, "pyforge-herald", {"epic-14": "backlog"})

    findings = sbc.gather_status_comment_reconcile(tmp_path)

    hits = [
        f
        for f in findings
        if f.check == sbc._CHECK_STATUS_COMMENT and f.evidence.get("path", "").endswith("owned-by-second.md")
    ]
    assert len(hits) == 1
    assert hits[0].evidence["ledger_project"] == "pyforge-herald"
    assert hits[0].evidence["ledger_status"] == "backlog"


def test_gather_combined_includes_cap4(tmp_path: Path):
    repo = _status_comment_repo(tmp_path)
    findings = sbc.gather(repo)
    assert any(f.check == sbc._CHECK_STATUS_COMMENT for f in findings)


def test_gather_degrades_on_exception(monkeypatch: pytest.MonkeyPatch, tmp_path: Path):
    repo = _status_comment_repo(tmp_path)

    def _boom(_target: Path) -> tuple[()]:
        raise RuntimeError("simulated")

    monkeypatch.setattr(sbc, "_gather_all", _boom)
    findings = sbc.gather(repo)
    assert len(findings) == 1
    assert findings[0].source == Source.STATUS_BODY_CONSISTENCY
    assert findings[0].status == DoctorStatus.WARN


@pytest.mark.parametrize(
    ("owner", "expected"),
    [
        ("doctor", "pyforge-doctor"),
        ("pyforge-herald", "pyforge-herald"),
        ("guild", "guild"),
        ("nobody", None),
        ("pyforge-guild", None),
    ],
)
def test_a_dreams_owner_that_names_no_initiative_owns_no_project(
    tmp_path: Path, owner: str, expected: str | None
) -> None:
    """Doctor Story 83.17: the one project-name helper raises for a name no initiative has, so a Dream's free-text
    ``owner:`` that names none owns no project, as a Dream with no ``owner:`` does (its references resolve through the
    cross-project index), where it read ``pyforge-<owner>`` (or ``guild`` for ``pyforge-guild``) before."""
    dream = tmp_path / "docs" / "dreams" / "owned.md"
    text = f"---\nowner: {owner}\nstatus: draft\n---\n\n# owned\n"

    assert sbc.owning_project_for_doc(tmp_path, dream, text) == expected
