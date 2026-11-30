"""``sync_all.sync_all`` -- the refresh run's one command (spec-pyforge-herald
CAP-36, as amended 2026-11-28): refresh -> derive, in order, for every deck
under ``presentations/`` or one ``--slug``, composed over hand-written fakes
for both injected seams (no real ``pixi``/``npm``/``git`` subprocess for the
orchestration tests). The pull, push, prove and publish legs and the
``proof_dir`` seam retired with the Claude Design bridge (CAP-4, CAP-31,
CAP-34, CAP-50; herald Story 67.3).

Herald Story 67.5 (CAP-66, CAP-36, CAP-33): behind ``pyforge.herald.deck_refresh``
the derive runs only where an input hash moved. ``test_a_second_run_on_unchanged_inputs_writes_no_file``
and ``test_a_pptx_re_exports_only_when_its_input_moved`` prove it over real files (a
deriver that writes real derived files and stamps): they fail by name when a second
run on unchanged inputs writes a file or re-exports a pptx. Every test pins the flag:
the orchestration tests above the hashed-input section run with it off (the
fallback, every step every run), the section with it on.
"""

from __future__ import annotations

from pathlib import Path

import pytest
from pyforge.testing_kit.flags import flagd_tree

from pyforge.herald import refresh, stamps
from pyforge.herald import sync_all as sync_all_module
from pyforge.herald.errors import HeraldError
from pyforge.herald.sync_all import (
    DeckDeriver,
    DeckSyncReport,
    DeriveResult,
    FactsRefresher,
    PixiDeckDeriver,
    PixiFactsRefresher,
    _run_bounded,
    deck_slugs,
    sync_all,
)

# --- the refresh flag ----------------------------------------------------------


@pytest.fixture(autouse=True)
def refresh_flag_off(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Every test reads a pinned flag tree; the hashed-input section turns it on."""
    tree = flagd_tree(tmp_path, {refresh.DECK_REFRESH_FLAG: "off"}, name="flags-off.json")
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(tree))


@pytest.fixture
def refresh_flag_on(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    tree = flagd_tree(tmp_path, {refresh.DECK_REFRESH_FLAG: "on"}, name="flags-on.json")
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(tree))


# --- fakes -----------------------------------------------------------------


class FakeFactsRefresher:
    def __init__(self, *, overrode: int = 0, fails: HeraldError | None = None, fails_for: str | None = None):
        self.calls: list[tuple[str, Path]] = []
        self.checks: list[tuple[str, Path]] = []
        self._overrode = overrode
        self._fails = fails
        self._fails_for = fails_for

    def facts_would_move(self, *, slug: str, repo_root: Path) -> bool:
        self.checks.append((slug, repo_root))
        return False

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

    def derive(self, *, slug: str, repo_root: Path, steps: frozenset[str] | None = None) -> bool:
        self.calls.append((slug, repo_root))
        self.steps = steps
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


def _check_summary(*, mismatch: int = 0, drifted: int = 0, unmarked: int = 0) -> str:
    return (
        f"summary   pyforge-warden: {unmarked} unmarked, {mismatch} mismatch, {drifted} drifted, "
        "0 unsourced, 0 unshown; facts 5/5\n"
    )


@pytest.mark.parametrize(
    ("summary", "moves"),
    [
        (_check_summary(), False),
        (_check_summary(unmarked=3), False),
        (_check_summary(drifted=2), True),
        (_check_summary(mismatch=1), True),
    ],
)
def test_pixi_facts_refresher_reads_the_check_summary_not_the_exit_code(
    monkeypatch, tmp_path: Path, summary: str, moves: bool
):
    """``deck-facts --check`` exits 0 whatever it finds; the summary line is the verdict (herald 67-5-2)."""
    _deck_with_facts(tmp_path)
    calls: list[list[str]] = []

    def fake_run(cmd, **kwargs):
        calls.append(cmd)
        return _FakeCompleted(returncode=0, stdout='drifted   x  ledger "1", fresh "2"\n' + summary)

    monkeypatch.setattr(sync_all_module.subprocess, "run", fake_run)

    assert PixiFactsRefresher().facts_would_move(slug="pyforge-warden", repo_root=tmp_path) is moves
    assert calls == [["pixi", "run", "-e", "pyforge-guild", "deck-facts", "pyforge-warden", "--check"]]


def test_pixi_facts_refresher_check_skips_a_deck_with_no_facts_ledger(monkeypatch, tmp_path: Path):
    _make_deck_dir(tmp_path, "agentic-sdlc")

    def fake_run(cmd, **kwargs):
        raise AssertionError(f"deck-facts must not run for a deck with no facts.yaml: {cmd}")

    monkeypatch.setattr(sync_all_module.subprocess, "run", fake_run)

    assert PixiFactsRefresher().facts_would_move(slug="agentic-sdlc", repo_root=tmp_path) is False


def test_pixi_facts_refresher_check_raises_when_the_summary_line_is_absent(monkeypatch, tmp_path: Path):
    _deck_with_facts(tmp_path)
    monkeypatch.setattr(sync_all_module.subprocess, "run", lambda cmd, **kw: _FakeCompleted(stdout=""))

    with pytest.raises(HeraldError, match="printed no summary line"):
        PixiFactsRefresher().facts_would_move(slug="pyforge-warden", repo_root=tmp_path)


def test_pixi_facts_refresher_check_raises_on_a_nonzero_exit(monkeypatch, tmp_path: Path):
    _deck_with_facts(tmp_path)
    monkeypatch.setattr(
        sync_all_module.subprocess,
        "run",
        lambda cmd, **kw: _FakeCompleted(returncode=2, stderr="no ledger"),
    )

    with pytest.raises(HeraldError, match="deck-facts --check failed"):
        PixiFactsRefresher().facts_would_move(slug="pyforge-warden", repo_root=tmp_path)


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

    result = PixiDeckDeriver(exporter_factory=lambda slug, repo_root: _NoopExporter()).derive(
        slug="pyforge-warden", repo_root=tmp_path
    )

    assert result == DeriveResult()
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

    result = PixiDeckDeriver(exporter_factory=lambda slug, repo_root: _NoopExporter()).derive(
        slug="pyforge-warden", repo_root=tmp_path
    )

    assert result.derived is True
    # The Design-wrapped head retired (CAP-20 as amended; herald Story 67.7): no --head.
    assert calls == [["pixi", "run", "-e", "pyforge-guild", "deck-trio", "pyforge-warden", "--deck"]]


def test_pixi_deck_deriver_forces_every_step_when_the_refresh_flag_is_off(monkeypatch, tmp_path: Path):
    project_dir = tmp_path / "presentations" / "pyforge-warden" / "project"
    project_dir.mkdir(parents=True)
    (project_dir / "PyForge Warden Infographic standalone.html").write_text("x", encoding="utf-8")
    calls: list[list[str]] = []
    monkeypatch.setattr(
        sync_all_module.subprocess, "run", lambda cmd, **kw: calls.append(cmd) or _FakeCompleted(stdout="")
    )
    PixiDeckDeriver(force=True, exporter_factory=lambda slug, repo_root: _NoopExporter()).derive(
        slug="pyforge-warden", repo_root=tmp_path
    )
    assert calls == [["pixi", "run", "-e", "pyforge-guild", "deck-trio", "pyforge-warden", "--deck", "--force"]]


def test_pixi_deck_deriver_runs_only_the_named_steps(monkeypatch, tmp_path: Path):
    project_dir = tmp_path / "presentations" / "pyforge-warden" / "project"
    project_dir.mkdir(parents=True)
    (project_dir / "PyForge Warden Infographic standalone.html").write_text("x", encoding="utf-8")
    calls: list[list[str]] = []
    exported: list[str] = []

    class _Recording:
        skipped = ("deck-pptx",)

        def export(self, *, slug: str, repo_root: Path) -> None:
            exported.append(slug)

    monkeypatch.setattr(
        sync_all_module.subprocess, "run", lambda cmd, **kw: calls.append(cmd) or _FakeCompleted(stdout="")
    )
    deriver = PixiDeckDeriver(exporter_factory=lambda slug, repo_root: _Recording())
    result = deriver.derive(slug="pyforge-warden", repo_root=tmp_path, steps=frozenset({"deck-pptx"}))
    assert calls == [] and exported == ["pyforge-warden"]
    assert result.skipped == ("deck-pptx",)
    calls.clear()
    exported.clear()
    deriver.derive(slug="pyforge-warden", repo_root=tmp_path, steps=frozenset({"trio"}))
    assert len(calls) == 1 and exported == []


def test_pixi_deck_deriver_reports_a_trio_skipped_for_want_of_the_pinned_shell(monkeypatch, tmp_path: Path):
    project_dir = tmp_path / "presentations" / "pyforge-warden" / "project"
    project_dir.mkdir(parents=True)
    (project_dir / "PyForge Warden Infographic standalone.html").write_text("x", encoding="utf-8")
    monkeypatch.setattr(
        sync_all_module.subprocess,
        "run",
        lambda cmd, **kw: _FakeCompleted(stdout="pyforge-warden: derive-skipped: no chrome (deck): absent\n"),
    )
    result = PixiDeckDeriver(exporter_factory=lambda slug, repo_root: _NoopExporter()).derive(
        slug="pyforge-warden", repo_root=tmp_path, steps=frozenset({"trio"})
    )
    assert result.skipped == ("trio",)
    assert DeckSyncReport(slug="x", skipped=result.skipped).labels() == ("skipped: no chrome (trio)",)


def test_pixi_deck_deriver_reports_unchanged_when_deck_trio_wrote_nothing(monkeypatch, tmp_path: Path):
    project_dir = tmp_path / "presentations" / "pyforge-warden" / "project"
    project_dir.mkdir(parents=True)
    (project_dir / "PyForge Warden Infographic standalone.html").write_text("x", encoding="utf-8")
    monkeypatch.setattr(
        sync_all_module.subprocess,
        "run",
        lambda cmd, **kw: _FakeCompleted(stdout="pyforge-warden: unchanged project/foo.dc.html\n"),
    )

    result = PixiDeckDeriver(exporter_factory=lambda slug, repo_root: _NoopExporter()).derive(
        slug="pyforge-warden", repo_root=tmp_path
    )

    assert result == DeriveResult()


def test_pixi_deck_deriver_detects_a_changed_export_fingerprint(tmp_path: Path):
    marp_dir = tmp_path / "presentations" / "pyforge-warden" / "src" / "marp"
    marp_dir.mkdir(parents=True)
    export_path = marp_dir / "pyforge-warden-infographic-standalone-2026-09-18.html"
    export_path.write_text("<html>v1</html>", encoding="utf-8")

    class _RewritingExporter:
        def export(self, *, slug: str, repo_root: Path) -> None:
            # Simulate `deck-export` rewriting the export file.
            export_path.write_text("<html>v2</html>", encoding="utf-8")

    result = PixiDeckDeriver(exporter_factory=lambda slug, repo_root: _RewritingExporter()).derive(
        slug="pyforge-warden", repo_root=tmp_path
    )

    assert result.exported is True and result.derived is False


def test_pixi_deck_deriver_propagates_an_exporter_failure(tmp_path: Path):
    class _FailingExporter:
        def export(self, *, slug: str, repo_root: Path) -> None:
            raise HeraldError("deck-export failed")

    with pytest.raises(HeraldError, match="deck-export failed"):
        PixiDeckDeriver(exporter_factory=lambda slug, repo_root: _FailingExporter()).derive(
            slug="pyforge-warden", repo_root=tmp_path
        )


# --- hashed inputs (herald Story 67.5; CAP-66, CAP-36, CAP-33) ----------------------


class RealFilesDeriver:
    """A deriver that writes real derived files and real stamps, the way
    ``deck-trio`` and ``deck-export`` do: the Infographic Deck from the poster, the
    standalone HTML and the two pptx from their Marp sources. It records every file
    it writes, so a test sees exactly what a run re-derived."""

    def __init__(self) -> None:
        self.written: list[str] = []
        self.steps: list[frozenset[str] | None] = []

    def derive(self, *, slug: str, repo_root: Path, steps: frozenset[str] | None = None) -> DeriveResult:
        self.steps.append(steps)
        derived = exported = False
        trio = refresh.trio_target(repo_root, slug)
        if trio is not None and (steps is None or "trio" in steps):
            trio.output.write_bytes(b"deck:" + trio.inputs[0].read_bytes())
            stamps.write_stamp(
                trio.output, repo_root=repo_root, slug=slug, inputs=trio.inputs, tools=refresh.trio_tools(repo_root)
            )
            self.written.append(trio.output.name)
            derived = True
        for target in refresh.export_targets(repo_root, slug):
            if steps is not None and target.name not in steps:
                continue
            target.output.parent.mkdir(parents=True, exist_ok=True)
            target.output.write_bytes(b"export:" + target.inputs[0].read_bytes())
            stamps.write_stamp(
                target.output,
                repo_root=repo_root,
                slug=slug,
                inputs=target.inputs,
                tools=refresh.target_tools(repo_root, target.name),
            )
            self.written.append(target.output.name)
            exported = True
        return DeriveResult(derived=derived, exported=exported)


def _real_deck(tmp_path: Path, slug: str = "pyforge-warden") -> Path:
    deck = _make_deck_dir(tmp_path, slug)
    (deck / "project").mkdir()
    (deck / "project" / "PyForge Warden Infographic standalone.html").write_text("<p>poster</p>", encoding="utf-8")
    marp = deck / "src" / "marp"
    marp.mkdir(parents=True)
    (marp / f"{slug}-deck-2026-09-15.md").write_text("# deck\n", encoding="utf-8")
    (marp / f"{slug}-infographic-2026-09-15.md").write_text("# infographic\n", encoding="utf-8")
    return deck


def _snapshot(root: Path) -> dict[Path, tuple[bytes, int]]:
    return {p: (p.read_bytes(), p.stat().st_mtime_ns) for p in (root / "presentations").rglob("*") if p.is_file()}


def test_a_second_run_on_unchanged_inputs_writes_no_file(tmp_path: Path, refresh_flag_on: None) -> None:
    _real_deck(tmp_path)
    deriver = RealFilesDeriver()
    first = sync_all(repo_root=tmp_path, facts_refresher=FakeFactsRefresher(), deriver=deriver)
    assert first.decks[0].labels() == ("derived", "exported")
    assert sorted(deriver.written) == [
        "PyForge Warden - Infographic Deck.dc.html",
        "pyforge-warden-deck-2026-09-15.pptx",
        "pyforge-warden-infographic-standalone-2026-09-15.html",
        "pyforge-warden_infographic_deck-2026-09-15.pptx",
    ]
    before = _snapshot(tmp_path)
    deriver.written.clear()

    second = sync_all(repo_root=tmp_path, facts_refresher=FakeFactsRefresher(), deriver=deriver)

    assert second.decks[0].labels() == ("unchanged",)
    assert deriver.written == []
    assert deriver.steps == [frozenset({"trio", "html", "infographic-pptx", "deck-pptx"})]  # the first run only
    assert _snapshot(tmp_path) == before


def test_a_pptx_re_exports_only_when_its_input_moved(tmp_path: Path, refresh_flag_on: None) -> None:
    deck = _real_deck(tmp_path)
    deriver = RealFilesDeriver()
    sync_all(repo_root=tmp_path, facts_refresher=FakeFactsRefresher(), deriver=deriver)
    deriver.written.clear()
    (deck / "src" / "marp" / "pyforge-warden-deck-2026-09-15.md").write_text("# deck, edited\n", encoding="utf-8")

    report = sync_all(repo_root=tmp_path, facts_refresher=FakeFactsRefresher(), deriver=deriver)

    assert deriver.steps[-1] == frozenset({"deck-pptx"})
    assert deriver.written == ["pyforge-warden-deck-2026-09-15.pptx"]
    assert report.decks[0].labels() == ("exported",)


def test_a_poster_edit_re_derives_the_infographic_deck_alone(tmp_path: Path, refresh_flag_on: None) -> None:
    deck = _real_deck(tmp_path)
    deriver = RealFilesDeriver()
    sync_all(repo_root=tmp_path, facts_refresher=FakeFactsRefresher(), deriver=deriver)
    deriver.written.clear()
    (deck / "project" / "PyForge Warden Infographic standalone.html").write_text("<p>edited</p>", encoding="utf-8")

    sync_all(repo_root=tmp_path, facts_refresher=FakeFactsRefresher(), deriver=deriver)

    assert deriver.steps[-1] == frozenset({"trio"})
    assert deriver.written == ["PyForge Warden - Infographic Deck.dc.html"]


def test_a_legacy_tree_and_etag_stamp_re_derives(tmp_path: Path, refresh_flag_on: None) -> None:
    deck = _real_deck(tmp_path)
    deriver = RealFilesDeriver()
    sync_all(repo_root=tmp_path, facts_refresher=FakeFactsRefresher(), deriver=deriver)
    sidecar = deck / "project" / "PyForge Warden - Infographic Deck.dc.html.stamp.json"
    sidecar.write_text('{"tree": "abc", "etag": null, "derived_at": "2026-09-15"}', encoding="utf-8")
    sync_all(repo_root=tmp_path, facts_refresher=FakeFactsRefresher(), deriver=deriver)
    assert deriver.steps[-1] == frozenset({"trio"})


def test_the_flag_off_fallback_derives_every_step_every_run(tmp_path: Path) -> None:
    _real_deck(tmp_path)
    deriver = RealFilesDeriver()
    sync_all(repo_root=tmp_path, facts_refresher=FakeFactsRefresher(), deriver=deriver)
    deriver.written.clear()
    sync_all(repo_root=tmp_path, facts_refresher=FakeFactsRefresher(), deriver=deriver)
    assert deriver.steps == [None, None]
    assert len(deriver.written) == 4


def test_the_default_deriver_forces_only_when_the_flag_is_off(tmp_path: Path, monkeypatch, refresh_flag_on) -> None:
    _make_deck_dir(tmp_path, "pyforge-warden")
    built: list[bool] = []
    monkeypatch.setattr(sync_all_module, "PixiDeckDeriver", lambda *, force: built.append(force) or FakeDeriver())
    sync_all(repo_root=tmp_path, facts_refresher=FakeFactsRefresher())
    assert built == [False]
    monkeypatch.setenv(
        "PYFORGE_FLAGS_PATH", str(flagd_tree(tmp_path, {refresh.DECK_REFRESH_FLAG: "off"}, name="flags-off-2.json"))
    )
    sync_all(repo_root=tmp_path, facts_refresher=FakeFactsRefresher())
    assert built == [False, True]


def test_a_dry_run_reports_unchanged_for_a_current_deck(tmp_path: Path, refresh_flag_on: None) -> None:
    _real_deck(tmp_path)
    sync_all(repo_root=tmp_path, facts_refresher=FakeFactsRefresher(), deriver=RealFilesDeriver())
    report = sync_all(repo_root=tmp_path, dry_run=True, facts_refresher=FakeFactsRefresher(), deriver=FakeDeriver())
    assert report.decks[0].labels() == ("unchanged",)


def test_a_facts_only_dry_run_is_named(tmp_path: Path, refresh_flag_on: None) -> None:
    class _Facts(FakeFactsRefresher):
        def facts_would_move(self, *, slug: str, repo_root: Path) -> bool:
            return True

    _real_deck(tmp_path)
    sync_all(repo_root=tmp_path, facts_refresher=FakeFactsRefresher(), deriver=RealFilesDeriver())
    report = sync_all(repo_root=tmp_path, dry_run=True, facts_refresher=_Facts(), deriver=FakeDeriver())
    assert report.decks[0].labels() == ("would-sync (facts)",)


def test_the_default_dry_run_names_a_facts_only_move_through_the_real_refresher(
    monkeypatch, tmp_path: Path, refresh_flag_on: None
) -> None:
    """The row's defect: the dry run's default refresher never asked, so a facts-only move read ``unchanged``."""
    _real_deck(tmp_path)
    sync_all(repo_root=tmp_path, facts_refresher=FakeFactsRefresher(), deriver=RealFilesDeriver())
    (tmp_path / "presentations" / "pyforge-warden" / "facts.yaml").write_text("facts: []\n", encoding="utf-8")
    monkeypatch.setattr(
        sync_all_module.subprocess,
        "run",
        lambda cmd, **kw: _FakeCompleted(stdout=_check_summary(drifted=1)),
    )

    report = sync_all(repo_root=tmp_path, dry_run=True, deriver=FakeDeriver())

    assert report.decks[0].labels() == ("would-sync (facts)",)


def test_the_report_names_each_published_artifact(tmp_path: Path, refresh_flag_on: None) -> None:
    """The run starts with the hand merge of what ``published.json`` records."""
    deck = _real_deck(tmp_path)
    (deck / "published.json").write_text(
        '{"artifacts": [{"name": "poster", "source": "presentations/pyforge-warden/project/'
        'PyForge Warden Infographic standalone.html", "url": "https://claude.ai/artifact/x", "version": "v7"}]}',
        encoding="utf-8",
    )
    report = sync_all(repo_root=tmp_path, facts_refresher=FakeFactsRefresher(), deriver=RealFilesDeriver())
    assert [(a.name, a.version) for a in report.decks[0].published] == [("poster", "v7")]


def test_a_published_record_without_a_version_fails_that_deck_by_name(tmp_path: Path, refresh_flag_on) -> None:
    deck = _real_deck(tmp_path)
    (deck / "published.json").write_text(
        '{"artifacts": [{"name": "poster", "source": "x", "url": "https://claude.ai/artifact/x"}]}', encoding="utf-8"
    )
    report = sync_all(repo_root=tmp_path, facts_refresher=FakeFactsRefresher(), deriver=RealFilesDeriver())
    assert report.decks[0].labels() == ("failed",)
    assert "lacks a version" in report.decks[0].error
