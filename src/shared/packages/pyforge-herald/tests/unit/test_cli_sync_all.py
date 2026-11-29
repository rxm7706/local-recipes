"""``herald deck sync-all [--slug SLUG] [--dry-run]`` CLI wiring (Story
23.6; spec-pyforge-herald CAP-36 as amended 2026-11-28): argument parsing,
calling ``sync_all.sync_all``, and routing the result through ``dispatch``
(AD-6).

``sync_all.sync_all`` itself is monkeypatched here -- its own behavior is
``test_sync_all.py``'s job. What's under test is the CLI's own composition:
which arguments it forwards (``--slug``/``--repo-root``/``--dry-run``), what
it prints per deck (one line per deck's ``labels()``, plus an ``error:`` line
when a deck failed), and that a raised ``HeraldError`` reaches ``dispatch``
unchanged. The ``--proof-dir`` flag and its ``HERALD_LIVE_SYNC_PROOF`` gate
retired with spec-pyforge-herald CAP-50 (herald Story 67.3).
"""

from __future__ import annotations

from pyforge.herald import cli
from pyforge.herald import sync_all as sync_all_module
from pyforge.herald.errors import HeraldError
from pyforge.herald.sync_all import DeckSyncReport, SyncAllReport


def test_deck_sync_all_help_exits_zero():
    assert cli.main(["deck", "sync-all", "--help"]) == 0


def test_deck_sync_all_forwards_slug_repo_root_and_dry_run(monkeypatch, tmp_path):
    seen = {}

    def _fake_sync_all(*, slug, repo_root, dry_run):
        seen["slug"] = slug
        seen["repo_root"] = repo_root
        seen["dry_run"] = dry_run
        return SyncAllReport(decks=())

    monkeypatch.setattr(sync_all_module, "sync_all", _fake_sync_all)

    exit_code = cli.main(
        [
            "deck",
            "sync-all",
            "--slug",
            "pyforge-warden",
            "--repo-root",
            str(tmp_path),
            "--dry-run",
        ]
    )

    assert exit_code == 0
    assert seen == {"slug": "pyforge-warden", "repo_root": tmp_path, "dry_run": True}


def test_deck_sync_all_has_no_proof_dir_flag(capsys):
    """spec-pyforge-herald CAP-50 retired: ``--proof-dir`` is an unknown flag (argparse's exit 2)."""
    assert cli.main(["deck", "sync-all", "--proof-dir", "/tmp/proof"]) == 2
    assert "--proof-dir" in capsys.readouterr().err


def test_deck_sync_all_default_slug_is_none_and_dry_run_is_false(monkeypatch, tmp_path):
    seen = {}

    def _fake_sync_all(*, slug, repo_root, dry_run):
        seen["slug"] = slug
        seen["dry_run"] = dry_run
        return SyncAllReport(decks=())

    monkeypatch.setattr(sync_all_module, "sync_all", _fake_sync_all)
    monkeypatch.chdir(tmp_path)

    cli.main(["deck", "sync-all"])

    assert seen["slug"] is None
    assert seen["dry_run"] is False


def test_deck_sync_all_default_repo_root_is_cwd(monkeypatch, tmp_path):
    seen = {}

    def _fake_sync_all(*, slug, repo_root, dry_run):
        seen["repo_root"] = repo_root
        return SyncAllReport(decks=())

    monkeypatch.setattr(sync_all_module, "sync_all", _fake_sync_all)
    monkeypatch.chdir(tmp_path)

    cli.main(["deck", "sync-all"])

    assert seen["repo_root"] == tmp_path


def test_deck_sync_all_prints_one_line_per_deck_with_its_labels(monkeypatch, capsys):
    def _fake_sync_all(*, slug, repo_root, dry_run):
        return SyncAllReport(
            decks=(
                DeckSyncReport(slug="pyforge-warden", overrode=1, derived=True),
                DeckSyncReport(slug="pyforge-doctor"),
            )
        )

    monkeypatch.setattr(sync_all_module, "sync_all", _fake_sync_all)

    exit_code = cli.main(["deck", "sync-all"])

    assert exit_code == 0
    out = capsys.readouterr().out
    assert "pyforge-warden: overrode, derived" in out
    assert "pyforge-doctor: unchanged" in out


def test_deck_sync_all_dry_run_prints_would_sync(monkeypatch, capsys):
    def _fake_sync_all(*, slug, repo_root, dry_run):
        return SyncAllReport(decks=(DeckSyncReport(slug="pyforge-warden", dry_run=True, would_sync=True),))

    monkeypatch.setattr(sync_all_module, "sync_all", _fake_sync_all)

    assert cli.main(["deck", "sync-all", "--dry-run"]) == 0
    assert capsys.readouterr().out.strip() == "pyforge-warden: would-sync"


def test_deck_sync_all_prints_a_message_when_no_decks_are_found(monkeypatch, capsys):
    """Review fix: an empty ``SyncAllReport`` (e.g. ``--repo-root``/cwd has
    no ``presentations/`` dir) must not print nothing at exit 0 --
    indistinguishable from "everything already synced"."""

    def _fake_sync_all(*, slug, repo_root, dry_run):
        return SyncAllReport(decks=())

    monkeypatch.setattr(sync_all_module, "sync_all", _fake_sync_all)

    exit_code = cli.main(["deck", "sync-all"])

    assert exit_code == 0
    assert capsys.readouterr().out.strip() == "no decks found under presentations/"


def test_deck_sync_all_prints_the_error_line_for_a_failed_deck(monkeypatch, capsys):
    def _fake_sync_all(*, slug, repo_root, dry_run):
        return SyncAllReport(
            decks=(DeckSyncReport(slug="pyforge-warden", error="deck-facts --refresh failed: boom"),),
        )

    monkeypatch.setattr(sync_all_module, "sync_all", _fake_sync_all)

    exit_code = cli.main(["deck", "sync-all"])

    assert exit_code == 0  # per-deck failure is reported, never gates the run
    out = capsys.readouterr().out
    assert "pyforge-warden: failed" in out
    assert "error: deck-facts --refresh failed: boom" in out


def test_deck_sync_all_herald_error_propagates_through_dispatch(monkeypatch, capsys):
    def _fake_sync_all(*, slug, repo_root, dry_run):
        raise HeraldError("presentations/nope not found")

    monkeypatch.setattr(sync_all_module, "sync_all", _fake_sync_all)

    exit_code = cli.main(["deck", "sync-all", "--slug", "nope"])

    assert exit_code == 1
    assert "presentations/nope not found" in capsys.readouterr().err


def test_deck_sync_all_runs_end_to_end_over_a_tree_with_no_decks(tmp_path, capsys):
    """The real ``sync_all`` (no monkeypatch) over a repo root with no
    ``presentations/``: nothing to run, nothing written, exit 0."""
    assert cli.main(["deck", "sync-all", "--repo-root", str(tmp_path)]) == 0
    assert capsys.readouterr().out.strip() == "no decks found under presentations/"
    assert list(tmp_path.iterdir()) == []
