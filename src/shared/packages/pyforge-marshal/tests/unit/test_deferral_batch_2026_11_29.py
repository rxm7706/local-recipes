"""Small burn-down fixes that do not already have a home in a larger suite."""

from pathlib import Path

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


def test_a_two_state_flag_failure_names_the_shape():
    from pyforge.marshal.core.dispatch_verify_fix import FailedVerifyCommand, build_verify_fix_prompt

    failed = (
        FailedVerifyCommand(
            command="pixi run flag-gate-check",
            stdout="flag-test-not-two-state\n",
            stderr="",
            exit_code=1,
        ),
    )
    prompt = build_verify_fix_prompt(failed, output_tail_bytes=4000)
    assert '@flag_states("the.flag.key")' in prompt
    assert "flagd_tree" in prompt


def test_kit_relpaths_miss_the_manifest_never_write_globs(tmp_path):
    import yaml

    from pyforge.marshal.seed.fs import NeverWrite, never_write_match
    from pyforge.marshal.seed.model import kit as kit_mod
    from pyforge.marshal.seed.model.kit import KIT_ITEMS

    manifest_path = Path(kit_mod.__file__).resolve().parents[1] / "templates" / "manifest.yaml"
    patterns = tuple(yaml.safe_load(manifest_path.read_text(encoding="utf-8"))["never_write"])
    guard = NeverWrite(patterns=patterns)
    for item in KIT_ITEMS:
        target = tmp_path / item.relpath
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text("x", encoding="utf-8")
        assert never_write_match(target, repo_root=tmp_path, never_write=guard) is None
