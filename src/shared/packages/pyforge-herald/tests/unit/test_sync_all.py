"""``sync_all.sync_all`` -- the refresh run's one command (spec-pyforge-herald
CAP-36, as amended 2026-11-28): refresh -> derive, in order, for every deck
under ``presentations/`` or one ``--slug``, composed over hand-written fakes
for both injected seams (no real ``pixi``/``npm``/``git`` subprocess for the
orchestration tests). The pull, push, prove and publish legs and the
``proof_dir`` seam retired with the Claude Design bridge (CAP-4, CAP-31,
CAP-34, CAP-50; herald Story 67.3).
"""

from __future__ import annotations

from pathlib import Path

import pytest

from pyforge.herald import sync_all as sync_all_module
from pyforge.herald.errors import HeraldError
from pyforge.herald.sync_all import (
    DeckDeriver,
    DeckSyncReport,
    FactsRefresher,
    PixiDeckDeriver,
    PixiFactsRefresher,
    _run_bounded,
    deck_slugs,
    sync_all,
)

# --- fakes -----------------------------------------------------------------


class FakeFactsRefresher:
    def __init__(self, *, overrode: int = 0, fails: HeraldError | None = None, fails_for: str | None = None):
        self.calls: list[tuple[str, Path]] = []
        self._overrode = overrode
        self._fails = fails
        self._fails_for = fails_for

    def refresh(self, *, slug: str, repo_root: Path) -> int:
        self.calls.append((slug, repo_root))
        if self._fails is not None and self._fails_for in (None, slug):
            raise self._fails
        return self._overrode


class FakeDeriver:
    def __init__(self, *, changed: bool = False, fails: HeraldError | None = None, log: list | None = None):
        self.calls: list[tuple[str, Path]] = []
        self._changed = changed
        self._fails = fails
        self._log = log

    def derive(self, *, slug: str, repo_root: Path) -> bool:
        self.calls.append((slug, repo_root))
        if self._log is not None:
            self._log.append(("derive", slug))
        if self._fails is not None:
            raise self._fails
        return self._changed


class _OrderedRefresher(FakeFactsRefresher):
    def __init__(self, log: list) -> None:
        super().__init__()
        self._log = log

    def refresh(self, *, slug: str, repo_root: Path) -> int:
        self._log.append(("refresh", slug))
        return super().refresh(slug=slug, repo_root=repo_root)


def _make_deck_dir(tmp_path: Path, slug: str) -> Path:
    deck_dir = tmp_path / "presentations" / slug
    deck_dir.mkdir(parents=True, exist_ok=True)
    (deck_dir / "README.md").write_text(f"# {slug}\n", encoding="utf-8")
    return deck_dir


def test_the_fakes_satisfy_the_seam_protocols():
    assert isinstance(FakeFactsRefresher(), FactsRefresher)
    assert isinstance(FakeDeriver(), DeckDeriver)
    assert isinstance(PixiFactsRefresher(), FactsRefresher)
    assert isinstance(PixiDeckDeriver(), DeckDeriver)


# --- enumerate / unknown-slug ------------------------------------------------


def test_deck_slugs_lists_every_deck_directory_with_a_readme(tmp_path: Path):
    _make_deck_dir(tmp_path, "pyforge-warden")
    _make_deck_dir(tmp_path, "agentic-sdlc")
    (tmp_path / "presentations" / "no-readme").mkdir()
    (tmp_path / "presentations" / "_design-systems").mkdir()
    (tmp_path / "presentations" / "_design-systems" / "README.md").write_text("x", encoding="utf-8")
    (tmp_path / "presentations" / "README.md").write_text("# family\n", encoding="utf-8")

    assert deck_slugs(tmp_path) == ["agentic-sdlc", "pyforge-warden"]


def test_deck_slugs_is_empty_without_a_presentations_directory(tmp_path: Path):
    assert deck_slugs(tmp_path) == []


def test_sync_all_runs_every_deck_when_no_slug_given(tmp_path: Path):
    _make_deck_dir(tmp_path, "pyforge-warden")
    _make_deck_dir(tmp_path, "pyforge-doctor")
    refresher = FakeFactsRefresher()
    deriver = FakeDeriver()

    report = sync_all(repo_root=tmp_path, facts_refresher=refresher, deriver=deriver)

    assert [d.slug for d in report.decks] == ["pyforge-doctor", "pyforge-warden"]
    assert [slug for slug, _ in refresher.calls] == ["pyforge-doctor", "pyforge-warden"]
    assert [slug for slug, _ in deriver.calls] == ["pyforge-doctor", "pyforge-warden"]


def test_sync_all_runs_only_the_named_slug(tmp_path: Path):
    _make_deck_dir(tmp_path, "pyforge-warden")
    _make_deck_dir(tmp_path, "pyforge-doctor")
    deriver = FakeDeriver()

    report = sync_all(slug="pyforge-warden", repo_root=tmp_path, facts_refresher=FakeFactsRefresher(), deriver=deriver)

    assert [d.slug for d in report.decks] == ["pyforge-warden"]
    assert deriver.calls == [("pyforge-warden", tmp_path)]


def test_sync_all_raises_for_a_slug_with_no_presentations_directory_at_all(tmp_path: Path):
    with pytest.raises(HeraldError, match="presentations/pyforge-nope not found"):
        sync_all(slug="pyforge-nope", repo_root=tmp_path, facts_refresher=FakeFactsRefresher(), deriver=FakeDeriver())


def test_sync_all_with_no_decks_reports_nothing(tmp_path: Path):
    report = sync_all(repo_root=tmp_path, facts_refresher=FakeFactsRefresher(), deriver=FakeDeriver())

    assert report.decks == ()


# --- refresh / derive composition and ordering ---------------------------------


def test_sync_all_refreshes_before_it_derives(tmp_path: Path):
    _make_deck_dir(tmp_path, "pyforge-warden")
    log: list[tuple[str, str]] = []

    sync_all(repo_root=tmp_path, facts_refresher=_OrderedRefresher(log), deriver=FakeDeriver(log=log))

    assert log == [("refresh", "pyforge-warden"), ("derive", "pyforge-warden")]


def test_sync_all_reports_overrode_count_from_the_refresher(tmp_path: Path):
    _make_deck_dir(tmp_path, "pyforge-warden")

    report = sync_all(repo_root=tmp_path, facts_refresher=FakeFactsRefresher(overrode=3), deriver=FakeDeriver())

    (deck,) = report.decks
    assert deck.overrode == 3
    assert deck.labels() == ("overrode",)


def test_sync_all_reports_derived_from_the_deriver(tmp_path: Path):
    _make_deck_dir(tmp_path, "pyforge-warden")

    report = sync_all(repo_root=tmp_path, facts_refresher=FakeFactsRefresher(), deriver=FakeDeriver(changed=True))

    (deck,) = report.decks
    assert deck.derived is True
    assert deck.labels() == ("derived",)


# --- per-deck failure isolation ------------------------------------------------


def test_sync_all_isolates_one_decks_refresh_failure_from_the_rest(tmp_path: Path):
    _make_deck_dir(tmp_path, "pyforge-warden")
    _make_deck_dir(tmp_path, "pyforge-doctor")
    deriver = FakeDeriver(changed=True)

    report = sync_all(
        repo_root=tmp_path,
        facts_refresher=FakeFactsRefresher(fails=HeraldError("deck-facts broke"), fails_for="pyforge-doctor"),
        deriver=deriver,
    )

    by_slug = {d.slug: d for d in report.decks}
    assert by_slug["pyforge-doctor"].error == "deck-facts broke"
    assert by_slug["pyforge-doctor"].labels() == ("failed",)
    assert by_slug["pyforge-warden"].labels() == ("derived",)
    # The failed deck never reached its derive step.
    assert [slug for slug, _ in deriver.calls] == ["pyforge-warden"]


def test_sync_all_preserves_the_refresh_count_when_derive_fails(tmp_path: Path):
    _make_deck_dir(tmp_path, "pyforge-warden")

    report = sync_all(
        repo_root=tmp_path,
        facts_refresher=FakeFactsRefresher(overrode=2),
        deriver=FakeDeriver(fails=HeraldError("deck-export failed")),
    )

    (deck,) = report.decks
    assert deck.overrode == 2
    assert deck.error == "deck-export failed"
    assert deck.labels() == ("failed",)


def test_sync_all_lets_a_non_herald_error_propagate(tmp_path: Path):
    """Only ``HeraldError`` is a deck's own failure; anything else is a bug,
    not something to fold into a report."""
    _make_deck_dir(tmp_path, "pyforge-warden")

    with pytest.raises(ZeroDivisionError):
        sync_all(
            repo_root=tmp_path, facts_refresher=FakeFactsRefresher(fails=ZeroDivisionError()), deriver=FakeDeriver()
        )


# --- --dry-run -------------------------------------------------------------------


def test_sync_all_dry_run_never_calls_either_seam(tmp_path: Path):
    _make_deck_dir(tmp_path, "pyforge-warden")
    refresher = FakeFactsRefresher()
    deriver = FakeDeriver()

    report = sync_all(repo_root=tmp_path, dry_run=True, facts_refresher=refresher, deriver=deriver)

    assert refresher.calls == []
    assert deriver.calls == []
    (deck,) = report.decks
    assert deck.dry_run is True
    assert deck.labels() == ("would-sync",)


def test_sync_all_dry_run_still_refuses_an_unknown_slug(tmp_path: Path):
    with pytest.raises(HeraldError, match="not found"):
        sync_all(
            slug="nope", repo_root=tmp_path, dry_run=True, facts_refresher=FakeFactsRefresher(), deriver=FakeDeriver()
        )


# --- idempotent second run --------------------------------------------------------


def test_sync_all_second_run_with_nothing_moved_reports_every_deck_unchanged(tmp_path: Path):
    _make_deck_dir(tmp_path, "pyforge-warden")
    _make_deck_dir(tmp_path, "pyforge-doctor")

    first = sync_all(
        repo_root=tmp_path, facts_refresher=FakeFactsRefresher(overrode=1), deriver=FakeDeriver(changed=True)
    )
    second = sync_all(repo_root=tmp_path, facts_refresher=FakeFactsRefresher(), deriver=FakeDeriver())

    assert all(not d.unchanged for d in first.decks)
    assert [d.labels() for d in second.decks] == [("unchanged",), ("unchanged",)]


# --- labels() vocabulary -------------------------------------------------------


def test_deck_sync_report_labels_combine_additively():
    assert DeckSyncReport(slug="x", overrode=1, derived=True).labels() == ("overrode", "derived")


def test_deck_sync_report_is_unchanged_when_nothing_happened():
    report = DeckSyncReport(slug="x")
    assert report.unchanged is True
    assert report.labels() == ("unchanged",)


def test_deck_sync_report_error_takes_priority_over_every_other_label():
    report = DeckSyncReport(slug="x", overrode=1, derived=True, error="boom")
    assert report.unchanged is False
    assert report.labels() == ("failed",)


def test_deck_sync_report_dry_run_without_a_pending_sync_reads_unchanged():
    assert DeckSyncReport(slug="x", dry_run=True).labels() == ("unchanged",)


# --- _run_bounded (shared subprocess wrapper) ---------------------------------


def test_run_bounded_raises_on_nonzero_exit_with_a_tail(tmp_path: Path):
    with pytest.raises(HeraldError, match="exited 1"):
        _run_bounded(
            ["python", "-c", "import sys; print('boom', file=sys.stderr); sys.exit(1)"],
            cwd=tmp_path,
            timeout=30,
            what="test step",
        )


def test_run_bounded_raises_on_missing_executable(tmp_path: Path):
    with pytest.raises(HeraldError, match="could not run"):
        _run_bounded(
            ["definitely-not-a-real-binary-xyz123"],
            cwd=tmp_path,
            timeout=30,
            what="test step",
        )


def test_run_bounded_raises_on_timeout(tmp_path: Path):
    with pytest.raises(HeraldError, match="exceeded"):
        _run_bounded(
            ["python", "-c", "import time; time.sleep(5)"],
            cwd=tmp_path,
            timeout=0.05,
            what="test step",
        )


def test_run_bounded_returns_the_completed_process_on_success(tmp_path: Path):
    completed = _run_bounded(["python", "-c", "print('ok')"], cwd=tmp_path, timeout=30, what="test step")
    assert completed.stdout.strip() == "ok"


# --- real seam logic: PixiFactsRefresher / PixiDeckDeriver
# (subprocess.run monkeypatched -- these parse real subprocess output shapes,
# never invoke a real pixi/npm process) -----------------------------------------


class _FakeCompleted:
    def __init__(self, *, returncode=0, stdout="", stderr=""):
        self.returncode = returncode
        self.stdout = stdout
        self.stderr = stderr


def _deck_with_facts(tmp_path: Path, slug: str = "pyforge-warden") -> Path:
    deck_dir = _make_deck_dir(tmp_path, slug)
    (deck_dir / "facts.yaml").write_text("facts: []\n", encoding="utf-8")
    return deck_dir


def test_pixi_facts_refresher_shells_deck_facts_in_the_guild_env_and_parses_the_count(monkeypatch, tmp_path: Path):
    """spec-pyforge-herald CAP-51: the refresh shells ``-e pyforge-guild``, never ``-e local-recipes``."""
    _deck_with_facts(tmp_path)
    calls: list[list[str]] = []

    def fake_run(cmd, **kwargs):
        calls.append(cmd)
        return _FakeCompleted(
            stdout="pyforge-warden: wrote presentations/pyforge-warden/facts.yaml (5 facts)\n"
            "summary   pyforge-warden: 2 refreshed, 1 skipped\n"
        )

    monkeypatch.setattr(sync_all_module.subprocess, "run", fake_run)

    assert PixiFactsRefresher().refresh(slug="pyforge-warden", repo_root=tmp_path) == 2
    assert calls == [["pixi", "run", "-e", "pyforge-guild", "deck-facts", "pyforge-warden", "--refresh"]]


def test_pixi_facts_refresher_returns_zero_when_the_summary_line_is_absent(monkeypatch, tmp_path: Path):
    _deck_with_facts(tmp_path)
    monkeypatch.setattr(sync_all_module.subprocess, "run", lambda cmd, **kw: _FakeCompleted(stdout=""))

    assert PixiFactsRefresher().refresh(slug="pyforge-warden", repo_root=tmp_path) == 0


def test_pixi_facts_refresher_skips_a_deck_with_no_facts_ledger(monkeypatch, tmp_path: Path):
    _make_deck_dir(tmp_path, "agentic-sdlc")

    def fake_run(cmd, **kwargs):
        raise AssertionError(f"deck-facts must not run for a deck with no facts.yaml: {cmd}")

    monkeypatch.setattr(sync_all_module.subprocess, "run", fake_run)

    assert PixiFactsRefresher().refresh(slug="agentic-sdlc", repo_root=tmp_path) == 0


def test_pixi_facts_refresher_raises_on_a_nonzero_exit(monkeypatch, tmp_path: Path):
    _deck_with_facts(tmp_path)
    monkeypatch.setattr(
        sync_all_module.subprocess,
        "run",
        lambda cmd, **kw: _FakeCompleted(returncode=1, stderr="boom"),
    )

    with pytest.raises(HeraldError, match="deck-facts --refresh failed"):
        PixiFactsRefresher().refresh(slug="pyforge-warden", repo_root=tmp_path)


class _NoopExporter:
    """A ``DeckExporter`` double that touches nothing -- injected via
    ``PixiDeckDeriver(exporter_factory=...)`` so these tests never reach
    ``select_exporter``'s own real ``PixiDeckExporter``/``PptxTemplateExporter``,
    which would shell a REAL ``pixi``/subprocess call in ``deck_pipeline``'s
    own module namespace (a separate ``subprocess`` binding this file's
    ``sync_all_module.subprocess`` monkeypatch cannot reach)."""

    def export(self, *, slug: str, repo_root: Path) -> None:
        return None


def test_pixi_deck_deriver_skips_deck_trio_when_no_poster_is_present(monkeypatch, tmp_path: Path):
    calls: list[list[str]] = []

    def fake_run(cmd, **kwargs):
        calls.append(cmd)
        return _FakeCompleted(stdout="")

    monkeypatch.setattr(sync_all_module.subprocess, "run", fake_run)

    changed = PixiDeckDeriver(exporter_factory=lambda slug, repo_root: _NoopExporter()).derive(
        slug="pyforge-warden", repo_root=tmp_path
    )

    assert changed is False
    assert all("deck-trio" not in c for c in calls)


def test_pixi_deck_deriver_calls_deck_trio_in_the_guild_env_when_a_poster_is_present(monkeypatch, tmp_path: Path):
    project_dir = tmp_path / "presentations" / "pyforge-warden" / "project"
    project_dir.mkdir(parents=True)
    (project_dir / "PyForge Warden Infographic standalone.html").write_text("x", encoding="utf-8")
    calls: list[list[str]] = []

    def fake_run(cmd, **kwargs):
        calls.append(cmd)
        return _FakeCompleted(stdout="pyforge-warden: wrote project/foo.dc.html\n")

    monkeypatch.setattr(sync_all_module.subprocess, "run", fake_run)

    changed = PixiDeckDeriver(exporter_factory=lambda slug, repo_root: _NoopExporter()).derive(
        slug="pyforge-warden", repo_root=tmp_path
    )

    assert changed is True
    assert calls == [["pixi", "run", "-e", "pyforge-guild", "deck-trio", "pyforge-warden", "--head", "--deck"]]


def test_pixi_deck_deriver_reports_unchanged_when_deck_trio_wrote_nothing(monkeypatch, tmp_path: Path):
    project_dir = tmp_path / "presentations" / "pyforge-warden" / "project"
    project_dir.mkdir(parents=True)
    (project_dir / "PyForge Warden Infographic standalone.html").write_text("x", encoding="utf-8")
    monkeypatch.setattr(
        sync_all_module.subprocess,
        "run",
        lambda cmd, **kw: _FakeCompleted(stdout="pyforge-warden: unchanged project/foo.dc.html\n"),
    )

    changed = PixiDeckDeriver(exporter_factory=lambda slug, repo_root: _NoopExporter()).derive(
        slug="pyforge-warden", repo_root=tmp_path
    )

    assert changed is False


def test_pixi_deck_deriver_detects_a_changed_export_fingerprint(tmp_path: Path):
    marp_dir = tmp_path / "presentations" / "pyforge-warden" / "src" / "marp"
    marp_dir.mkdir(parents=True)
    export_path = marp_dir / "pyforge-warden-infographic-standalone-2026-09-18.html"
    export_path.write_text("<html>v1</html>", encoding="utf-8")

    class _RewritingExporter:
        def export(self, *, slug: str, repo_root: Path) -> None:
            # Simulate `deck-export` rewriting the export file.
            export_path.write_text("<html>v2</html>", encoding="utf-8")

    changed = PixiDeckDeriver(exporter_factory=lambda slug, repo_root: _RewritingExporter()).derive(
        slug="pyforge-warden", repo_root=tmp_path
    )

    assert changed is True


def test_pixi_deck_deriver_propagates_an_exporter_failure(tmp_path: Path):
    class _FailingExporter:
        def export(self, *, slug: str, repo_root: Path) -> None:
            raise HeraldError("deck-export failed")

    with pytest.raises(HeraldError, match="deck-export failed"):
        PixiDeckDeriver(exporter_factory=lambda slug, repo_root: _FailingExporter()).derive(
            slug="pyforge-warden", repo_root=tmp_path
        )
