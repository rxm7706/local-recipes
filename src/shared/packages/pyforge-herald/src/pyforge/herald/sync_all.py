"""``herald deck sync-all`` -- the refresh run's one command (spec-pyforge-herald
CAP-36, as amended 2026-11-28): for every deck under ``presentations/``, or one
``--slug``, re-derive the facts and the derived files from the deck's tracked
sources, in order, and print a per-deck report.

Two steps run per deck, each through an injectable seam whose real
implementation shells the same pixi task an operator would run by hand
(spec-pyforge-herald CAP-51: the Guild env, never ``-e local-recipes``):

* **refresh** -- ``deck-facts <slug> --refresh`` (``FactsRefresher``,
  ``PixiFactsRefresher``), which reads only tracked repository sources and
  re-applies the ledger over every marked surface (CAP-15, CAP-21, CAP-32); a
  deck with no ``facts.yaml`` has no ledger to re-apply and skips this step;
* **derive** -- ``deck-trio <slug> --head --deck`` when the deck has a poster,
  then ``select_exporter(...).export(...)`` (``DeckDeriver``,
  ``PixiDeckDeriver``; CAP-20, CAP-22).

The command has no pull, push or publish leg: the Design bridge (CAP-4) and
everything built only on it -- the pull sweep (CAP-31), the push-and-prove
(CAP-34) and the live Design proof (CAP-50) -- retired on 2026-11-28, and
publishing to claude.ai is the operator's act (herald Story 67.3).

**Per-deck failure isolation.** One deck's own failure (a broken subprocess
call, an unreadable export) is caught and recorded on that deck's own
``DeckSyncReport.error`` rather than aborting the run: this command REPORTS the
fleet, it does not gate it, mirroring ``herald scheduler run``'s advisory
exit-0 convention. Only a problem outside any one deck (an unknown ``--slug``
naming no deck directory at all) propagates as an ordinary ``HeraldError``
through ``dispatch`` (AD-6).

**``--dry-run`` writes nothing.** Neither script behind the two steps has a
dry-run mode of its own, so ``--dry-run`` calls neither: it reports each
targeted deck as ``would-sync``, since a live run re-derives every step on
every run.
"""

from __future__ import annotations

import re
import subprocess
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path
from typing import Protocol, runtime_checkable

from . import errors
from .deck_pipeline import DeckExporter, _discover_export_files, select_exporter

_POSTER_SUFFIX = " Infographic standalone.html"
"""Mirrors ``scripts/deck_trio.py``'s own ``POSTER_SUFFIX`` -- duplicated,
not imported: that module lives under ``scripts/``, not this package, and
this package has no scripts -> package dependency anywhere else either
(``stamps.py``'s module docstring records the identical reasoning for its
own duplicated ``tree`` computation)."""

_SUMMARY_REFRESHED_RE = re.compile(r"^summary\s+\S+:\s+(\d+) refreshed", re.MULTILINE)
"""Matches ``scripts/deck_facts.py``'s own ``--refresh`` summary line
(``f"summary   {slug}: {n_refreshed} refreshed, {n_skipped} skipped"``)."""

_WROTE_MARKER = ": wrote "
"""Matches ``scripts/deck_trio.py``'s own ``_write_if_changed`` convention
(``f"{slug}: wrote {path}"`` vs. ``f"{slug}: unchanged {path}"``)."""

_SUBPROCESS_TIMEOUT = 300.0


# --- report shape -------------------------------------------------------


@dataclass(frozen=True)
class DeckSyncReport:
    """One deck's sync-all outcome. ``labels()`` is the human-readable
    vocabulary: ``overrode`` / ``derived`` / ``unchanged`` -- additive labels
    describing what happened this run, not a single mutually-exclusive status
    (a deck can be ``overrode, derived`` at once); ``unchanged`` appears alone,
    only when nothing else applies. A dry run reports ``would-sync``; a deck
    whose run failed reports ``failed``."""

    slug: str
    dry_run: bool = False
    overrode: int = 0
    derived: bool = False
    would_sync: bool = False
    error: str | None = None

    @property
    def unchanged(self) -> bool:
        if self.error is not None:
            return False
        if self.dry_run:
            return not self.would_sync
        return not (self.overrode or self.derived)

    def labels(self) -> tuple[str, ...]:
        if self.error is not None:
            return ("failed",)
        if self.dry_run:
            return ("would-sync",) if self.would_sync else ("unchanged",)
        out: list[str] = []
        if self.overrode:
            out.append("overrode")
        if self.derived:
            out.append("derived")
        return tuple(out) if out else ("unchanged",)


@dataclass(frozen=True)
class SyncAllReport:
    """The whole run: every targeted deck's own report, in slug order."""

    decks: tuple[DeckSyncReport, ...]


# --- injectable seams (mirroring deck_pipeline.DeckExporter) -------------


@runtime_checkable
class FactsRefresher(Protocol):
    def refresh(self, *, slug: str, repo_root: Path) -> int:
        """Run ``deck-facts <slug> --refresh``; return the count of literals
        overridden this run (0 == no-op). Raise ``errors.HeraldError``
        naming what failed; never partially apply."""
        ...


@runtime_checkable
class DeckDeriver(Protocol):
    def derive(self, *, slug: str, repo_root: Path) -> bool:
        """Regenerate the deck's derived artifact set (``deck-trio`` +
        ``deck-export``/``pptx-fill``); return whether any derived artifact's
        bytes actually changed. Raise ``errors.HeraldError`` naming what
        failed."""
        ...


def _run_bounded(cmd: list[str], *, cwd: Path, timeout: float, what: str) -> subprocess.CompletedProcess[str]:
    """Shared bounded-subprocess wrapper -- mirrors
    ``deck_pipeline.PixiDeckExporter``'s own shape exactly (capture output,
    bounded timeout, never ``check=True``, a tail of stderr/stdout on a
    non-zero exit)."""
    try:
        completed = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout, check=False)
    except subprocess.TimeoutExpired as exc:
        raise errors.HeraldError(f"{what} failed: {' '.join(cmd)!r} in {cwd} exceeded {timeout}s ({exc})") from exc
    except OSError as exc:
        raise errors.HeraldError(f"{what} failed: could not run {' '.join(cmd)!r} in {cwd} ({exc})") from exc
    if completed.returncode != 0:
        tail = (completed.stderr or completed.stdout or "").strip()[-2000:]
        raise errors.HeraldError(f"{what} failed: {' '.join(cmd)!r} in {cwd} exited {completed.returncode}: {tail}")
    return completed


class PixiFactsRefresher:
    """The real ``FactsRefresher``: ``pixi run -e pyforge-guild deck-facts
    <slug> --refresh``, one bounded subprocess call, skipped (0 overridden)
    for a deck with no ``facts.yaml`` -- ``deck-facts --refresh`` refuses a
    deck without a ledger, and such a deck has nothing to re-apply. Never
    invoked by this package's own tests (every ``sync_all`` test injects a
    fake)."""

    def __init__(self, *, timeout: float = _SUBPROCESS_TIMEOUT) -> None:
        self._timeout = timeout

    def refresh(self, *, slug: str, repo_root: Path) -> int:
        if not (repo_root / "presentations" / slug / "facts.yaml").is_file():
            return 0
        completed = _run_bounded(
            ["pixi", "run", "-e", "pyforge-guild", "deck-facts", slug, "--refresh"],
            cwd=repo_root,
            timeout=self._timeout,
            what="deck-facts --refresh",
        )
        match = _SUMMARY_REFRESHED_RE.search(completed.stdout)
        return int(match.group(1)) if match else 0


class PixiDeckDeriver:
    """The real ``DeckDeriver``: ``deck-trio --head --deck`` (only when the
    deck has a poster at ``project/*Infographic standalone.html`` --
    ``deck-trio`` itself refuses on a missing poster, so this is skipped
    rather than treated as a failure for a deck that has not adopted one
    yet) followed by ``select_exporter(...).export(...)``. ``changed`` is
    true when ``deck-trio`` reported writing a file (its own ``": wrote "``
    convention) or the discovered export set's filename/hash fingerprint
    moved. Never invoked by this package's own tests (every ``sync_all``
    test injects a fake, including for ``exporter_factory`` -- a bare
    monkeypatch of this module's own ``subprocess`` would not reach
    ``select_exporter(...).export(...)``'s OWN subprocess call, which lives
    in ``deck_pipeline``'s module namespace, not this one)."""

    def __init__(
        self,
        *,
        timeout: float = _SUBPROCESS_TIMEOUT,
        exporter_factory: Callable[[str, Path], DeckExporter] | None = None,
    ) -> None:
        self._timeout = timeout
        self._exporter_factory = exporter_factory or select_exporter

    def derive(self, *, slug: str, repo_root: Path) -> bool:
        deck_dir = repo_root / "presentations" / slug
        before = self._export_fingerprint(deck_dir, slug)
        trio_changed = False
        project_dir = deck_dir / "project"
        has_poster = project_dir.is_dir() and any(project_dir.glob(f"*{_POSTER_SUFFIX}"))
        if has_poster:
            completed = _run_bounded(
                ["pixi", "run", "-e", "pyforge-guild", "deck-trio", slug, "--head", "--deck"],
                cwd=repo_root,
                timeout=self._timeout,
                what="deck-trio",
            )
            trio_changed = _WROTE_MARKER in completed.stdout
        self._exporter_factory(slug, repo_root).export(slug=slug, repo_root=repo_root)
        after = self._export_fingerprint(deck_dir, slug)
        return trio_changed or before != after

    @staticmethod
    def _export_fingerprint(deck_dir: Path, slug: str) -> tuple[tuple[str, str], ...]:
        return tuple(
            sorted((candidate.filename, candidate.local_hash) for candidate in _discover_export_files(deck_dir, slug))
        )


# --- the loop -------------------------------------------------------------


def deck_slugs(repo_root: Path) -> list[str]:
    """Every deck ``sync-all`` (no ``--slug``) runs over, sorted: each
    ``presentations/<slug>/`` directory carrying a ``README.md``, except a
    name starting with ``_`` or ``.`` (``presentations/_design-systems/``
    holds the design systems, not a deck). An absent ``presentations/``
    yields ``[]``."""
    presentations_dir = repo_root / "presentations"
    if not presentations_dir.is_dir():
        return []
    return sorted(
        entry.name
        for entry in presentations_dir.iterdir()
        if entry.is_dir() and not entry.name.startswith(("_", ".")) and (entry / "README.md").is_file()
    )


def _sync_one_deck(
    *,
    slug: str,
    repo_root: Path,
    dry_run: bool,
    facts_refresher: FactsRefresher,
    deriver: DeckDeriver,
) -> DeckSyncReport:
    if dry_run:
        return DeckSyncReport(slug=slug, dry_run=True, would_sync=True)
    overrode = facts_refresher.refresh(slug=slug, repo_root=repo_root)
    try:
        derived = deriver.derive(slug=slug, repo_root=repo_root)
    except errors.HeraldError as exc:
        # A derive failure must not discard the refresh fact already
        # gathered above -- the outer per-deck catch in `sync_all` would
        # otherwise replace the whole report with a bare error.
        return DeckSyncReport(slug=slug, overrode=overrode, error=str(exc))
    return DeckSyncReport(slug=slug, overrode=overrode, derived=derived)


def sync_all(
    *,
    slug: str | None = None,
    repo_root: Path,
    dry_run: bool = False,
    facts_refresher: FactsRefresher | None = None,
    deriver: DeckDeriver | None = None,
) -> SyncAllReport:
    """CAP-36: refresh -> derive, in order, for every deck (``slug is None``,
    ``deck_slugs``) or just ``slug``.

    A ``slug`` naming no directory under ``presentations/`` is a
    ``HeraldError`` (a usage problem, mirroring ``deck_facts.py``'s own
    ``presentations/<slug> not found`` refusal) -- there is nothing to report
    for it. Any other ``HeraldError`` is one deck's own failure, recorded on
    its report while every other deck still runs."""
    resolved_facts_refresher = facts_refresher or PixiFactsRefresher()
    resolved_deriver = deriver or PixiDeckDeriver()

    if slug is not None:
        if not (repo_root / "presentations" / slug).is_dir():
            raise errors.HeraldError(f"cannot sync-all: presentations/{slug} not found")
        targets = [slug]
    else:
        targets = deck_slugs(repo_root)

    reports: list[DeckSyncReport] = []
    for one in targets:
        try:
            reports.append(
                _sync_one_deck(
                    slug=one,
                    repo_root=repo_root,
                    dry_run=dry_run,
                    facts_refresher=resolved_facts_refresher,
                    deriver=resolved_deriver,
                )
            )
        except errors.HeraldError as exc:
            reports.append(DeckSyncReport(slug=one, dry_run=dry_run, error=str(exc)))
    return SyncAllReport(decks=tuple(reports))
