"""Small burn-down fixes that do not already have a home in a larger suite."""

from pyforge.marshal.adapters.fs_local import DirectoryAlreadyExistsError
from pyforge.marshal.cli.deploy import (
    _BATCH_PR_WRITE_KIND,
    _EVIDENCE_LEDGER_DONE,
    _EVIDENCE_MERGED_ON_MAIN,
    _EVIDENCE_OPEN_PR,
    _EVIDENCE_SPEC_COMMITTED,
    _LAND_MERGE_KIND,
    _unconfirmed_intent_message,
)
from pyforge.marshal.cli.init import _journal_abandonments
from pyforge.marshal.core.journal import JournalEntryId, Phase, build_entry


def _intent(kind: str):
    return build_entry(
        id=JournalEntryId("w", 1),
        ts="2026-11-29T00:00:00.000Z",
        run_id="r",
        kind=kind,
        phase=Phase.INTENT,
        payload={"story_keys": ["1.1"]},
        intent_id=None,
    )


def test_batch_pr_warning_omits_the_idempotence_reassurance():
    batch = _unconfirmed_intent_message(_BATCH_PR_WRITE_KIND, _intent(_BATCH_PR_WRITE_KIND))
    land = _unconfirmed_intent_message(_LAND_MERGE_KIND, _intent(_LAND_MERGE_KIND))
    assert "idempotence check" not in batch
    assert "idempotence check" in land


def test_reconciliation_notes_are_named_next_to_the_kinds():
    assert _EVIDENCE_SPEC_COMMITTED == "tracked spec exists and is git-committed"
    assert _EVIDENCE_MERGED_ON_MAIN == "story key now reachable in main's own commit history"
    assert _EVIDENCE_OPEN_PR == "find_open_pr now shows a PR reflecting this content"
    assert _EVIDENCE_LEDGER_DONE == "ledger row confirmed done"


class _CollidingFs:
    def __init__(self, failures: int) -> None:
        self.failures = failures
        self.creates = 0

    def ensure_dir(self, path) -> None:
        return None

    def create_dir_exclusive(self, path) -> None:
        self.creates += 1
        if self.creates <= self.failures:
            raise DirectoryAlreadyExistsError(str(path))


def test_abandonment_journal_retries_a_colliding_run_id(monkeypatch, tmp_path):
    monkeypatch.setattr(
        "pyforge.marshal.cli.init._append_abandonment_journal_entry",
        lambda *args, **kwargs: None,
    )
    fs = _CollidingFs(failures=2)
    assert _journal_abandonments(fs, tmp_path, "pyforge-marshal", ("1-1",)) is None
    assert fs.creates == 3


def test_abandonment_journal_reports_three_collisions(tmp_path):
    finding = _journal_abandonments(_CollidingFs(failures=3), tmp_path, "pyforge-marshal", ("1-1",))
    assert finding is not None
    assert finding.code == "MRS-TEARDOWN-002"
    assert "collided" in finding.message
