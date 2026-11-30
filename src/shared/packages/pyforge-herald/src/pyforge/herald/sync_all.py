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
* **derive** -- ``deck-trio <slug> --deck`` when the deck has a poster, then
  ``select_exporter(...).export(...)`` (``DeckDeriver``, ``PixiDeckDeriver``;
  CAP-20, CAP-22).

**Hashed inputs (CAP-66, CAP-33; herald Story 67.5).** Behind the flag
``pyforge.herald.deck_refresh`` (``refresh.DECK_REFRESH_FLAG``), the derive step
runs only for a deck with a stale target (``refresh.stale_steps``: a derived
file whose stamp no longer records its inputs' hashes and the tool versions),
and passes the derive only those steps; a deck whose every target is current
is not derived at all, so a second run on unchanged inputs writes nothing and
re-exports no pptx. The facts step always runs: ``deck-facts --refresh``
compares its fresh rows with the ledger and writes nothing when none moved.
With the flag off, every step runs on every run, as before (the scripts get
``--force``). Each deck's ``presentations/<slug>/published.json`` (``published``)
is read and its artifacts named on the report: the run's hand merge of their
edits comes first, and publishing the result is the operator's act.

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
targeted deck as ``would-sync`` (with the flag on, a deck whose every target
is current reports ``unchanged``). The one read it adds is ``deck-facts <slug>
--check`` (``FactsRefresher.facts_would_move``): a deck whose derived files
are current but whose marked facts would move reports ``would-sync (facts)``.
"""

from __future__ import annotations

import re
import subprocess
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path
from typing import Protocol, runtime_checkable

from pyforge.core.flags import read_boolean

from . import errors, published, refresh
from .deck_pipeline import DeckExporter, _discover_export_files, select_exporter

_SUMMARY_REFRESHED_RE = re.compile(r"^summary\s+\S+:\s+(\d+) refreshed", re.MULTILINE)
"""Matches ``scripts/deck_facts.py``'s own ``--refresh`` summary line
(``f"summary   {slug}: {n_refreshed} refreshed, {n_skipped} skipped"``)."""

# ``deck-facts --check`` ends with ``summary   <slug>: N unmarked, M mismatch, D drifted, ...``; a
# refresh rewrites a mark that mismatches its ledger row and re-derives a drifted row, nothing else.
_SUMMARY_CHECK_RE = re.compile(r"^summary\s+\S+:\s+\d+ unmarked, (\d+) mismatch, (\d+) drifted", re.MULTILINE)

_WROTE_MARKER = ": wrote "
"""Matches ``scripts/deck_trio.py``'s own ``_write_if_changed`` convention
(``f"{slug}: wrote {path}"`` vs. ``f"{slug}: unchanged {path}"``)."""

_SKIPPED_MARKER = "derive-skipped: no chrome"
"""Matches ``scripts/deck_trio.py``'s line when the pinned headless shell is absent."""

_SUBPROCESS_TIMEOUT = 300.0


# --- report shape -------------------------------------------------------


@dataclass(frozen=True)
class DeriveResult:
    """What one deck's derive changed: the Infographic Deck (``derived``), an
    export (``exported``), and the steps skipped for want of the pinned headless
    shell (``skipped``)."""

    derived: bool = False
    exported: bool = False
    skipped: tuple[str, ...] = ()


@dataclass(frozen=True)
class DeckSyncReport:
    """One deck's sync-all outcome. ``labels()`` is the human-readable
    vocabulary: ``overrode`` / ``derived`` / ``exported`` / ``unchanged`` --
    additive labels describing what happened this run, not a single
    mutually-exclusive status (a deck can be ``overrode, derived, exported`` at
    once), plus ``skipped: no chrome (<steps>)`` when a step had no pinned
    headless shell; ``unchanged`` appears alone, only when nothing else applies.
    A dry run reports ``would-sync``; a deck whose run failed reports ``failed``.
    ``published`` lists the artifacts ``published.json`` records for the deck."""

    slug: str
    dry_run: bool = False
    overrode: int = 0
    derived: bool = False
    would_sync: bool = False
    error: str | None = None
    exported: bool = False
    skipped: tuple[str, ...] = ()
    facts_only: bool = False
    published: tuple[published.PublishedArtifact, ...] = ()

    @property
    def unchanged(self) -> bool:
        if self.error is not None:
            return False
        if self.dry_run:
            return not self.would_sync
        return not (self.overrode or self.derived or self.exported or self.skipped)

    def labels(self) -> tuple[str, ...]:
        if self.error is not None:
            return ("failed",)
        if self.dry_run:
            if self.facts_only:
                return ("would-sync (facts)",)
            return ("would-sync",) if self.would_sync else ("unchanged",)
        out: list[str] = []
        if self.overrode:
            out.append("overrode")
        if self.derived:
            out.append("derived")
        if self.exported:
            out.append("exported")
        if self.skipped:
            out.append(f"skipped: no chrome ({', '.join(self.skipped)})")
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

    def facts_would_move(self, *, slug: str, repo_root: Path) -> bool:
        """Run ``deck-facts <slug> --check`` (writes nothing); return whether a
        refresh would move a marked value or a ledger row. Raise
        ``errors.HeraldError`` naming what failed."""
        ...


@runtime_checkable
class DeckDeriver(Protocol):
    def derive(self, *, slug: str, repo_root: Path, steps: frozenset[str] | None = None) -> DeriveResult | bool:
        """Regenerate the deck's derived artifact set (``deck-trio`` +
        ``deck-export``/``pptx-fill``) -- every step when ``steps`` is ``None``,
        else only those named (``trio`` and the export target names); return
        what changed (a bare ``bool`` reads as ``derived``). Raise
        ``errors.HeraldError`` naming what failed."""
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

    def facts_would_move(self, *, slug: str, repo_root: Path) -> bool:
        # ``deck-facts --check`` is advisory and exits 0 whatever it finds, so the verdict is read
        # from its summary line, not its exit code.
        if not (repo_root / "presentations" / slug / "facts.yaml").is_file():
            return False
        completed = _run_bounded(
            ["pixi", "run", "-e", "pyforge-guild", "deck-facts", slug, "--check"],
            cwd=repo_root,
            timeout=self._timeout,
            what="deck-facts --check",
        )
        match = _SUMMARY_CHECK_RE.search(completed.stdout)
        if match is None:
            raise errors.HeraldError(f"deck-facts --check printed no summary line for {slug!r} in {repo_root}")
        return int(match.group(1)) > 0 or int(match.group(2)) > 0


class PixiDeckDeriver:
    """The real ``DeckDeriver``: ``deck-trio --deck`` (only when the deck has a
    poster at ``project/*Infographic standalone.html`` -- ``deck-trio`` itself
    refuses on a missing poster, so this is skipped rather than treated as a
    failure for a deck that has not adopted one yet) followed by
    ``select_exporter(...).export(...)``, each run only when ``steps`` names it
    (``None``: both). ``derived`` is true when ``deck-trio`` reported writing a
    file (its own ``": wrote "`` convention), ``exported`` when the discovered
    export set's filename/hash fingerprint moved, and ``skipped`` names a step
    that had no pinned headless shell. ``force`` passes ``--force`` (the refresh
    flag's fallback). Never invoked by this package's own tests (every
    ``sync_all`` test injects a fake, including for ``exporter_factory`` -- a
    bare monkeypatch of this module's own ``subprocess`` would not reach
    ``select_exporter(...).export(...)``'s OWN subprocess call, which lives in
    ``deck_pipeline``'s module namespace, not this one)."""

    def __init__(
        self,
        *,
        timeout: float = _SUBPROCESS_TIMEOUT,
        exporter_factory: Callable[[str, Path], DeckExporter] | None = None,
        force: bool = False,
    ) -> None:
        self._timeout = timeout
        self._force = force
        self._exporter_factory = exporter_factory or (lambda slug, root: select_exporter(slug, root, force=force))

    def derive(self, *, slug: str, repo_root: Path, steps: frozenset[str] | None = None) -> DeriveResult:
        deck_dir = repo_root / "presentations" / slug
        before = self._export_fingerprint(deck_dir, slug)
        trio_changed = False
        skipped: list[str] = []
        project_dir = deck_dir / "project"
        has_poster = project_dir.is_dir() and any(project_dir.glob(f"*{refresh.POSTER_SUFFIX}"))
        if has_poster and (steps is None or "trio" in steps):
            completed = _run_bounded(
                [
                    "pixi",
                    "run",
                    "-e",
                    "pyforge-guild",
                    "deck-trio",
                    slug,
                    "--deck",
                    *(["--force"] if self._force else []),
                ],
                cwd=repo_root,
                timeout=self._timeout,
                what="deck-trio",
            )
            trio_changed = _WROTE_MARKER in completed.stdout
            if _SKIPPED_MARKER in completed.stdout:
                skipped.append("trio")
        if steps is None or steps - {"trio"}:
            exporter = self._exporter_factory(slug, repo_root)
            exporter.export(slug=slug, repo_root=repo_root)
            skipped.extend(getattr(exporter, "skipped", ()))
        after = self._export_fingerprint(deck_dir, slug)
        return DeriveResult(derived=trio_changed, exported=before != after, skipped=tuple(skipped))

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
    gated: bool,
    facts_refresher: FactsRefresher,
    deriver: DeckDeriver,
) -> DeckSyncReport:
    record = published.read_record(repo_root, slug) or () if gated else ()
    if dry_run:
        would = not gated or bool(refresh.stale_steps(repo_root, slug))
        facts_only = False
        if facts_refresher.facts_would_move(slug=slug, repo_root=repo_root):
            facts_only = not would
            would = True
        return DeckSyncReport(slug=slug, dry_run=True, would_sync=would, facts_only=facts_only, published=record)
    overrode = facts_refresher.refresh(slug=slug, repo_root=repo_root)
    try:
        if gated:
            # Judged after the facts step: a refresh that rewrote the poster or a
            # Marp source makes its derived files stale in this same run.
            stale = refresh.stale_steps(repo_root, slug)
            outcome: DeriveResult | bool = (
                deriver.derive(slug=slug, repo_root=repo_root, steps=stale) if stale else DeriveResult()
            )
        else:
            outcome = deriver.derive(slug=slug, repo_root=repo_root)
    except errors.HeraldError as exc:
        # A derive failure must not discard the refresh fact already
        # gathered above -- the outer per-deck catch in `sync_all` would
        # otherwise replace the whole report with a bare error.
        return DeckSyncReport(slug=slug, overrode=overrode, error=str(exc), published=record)
    result = outcome if isinstance(outcome, DeriveResult) else DeriveResult(derived=bool(outcome))
    return DeckSyncReport(
        slug=slug,
        overrode=overrode,
        derived=result.derived,
        exported=result.exported,
        skipped=result.skipped,
        published=record,
    )


def sync_all(
    *,
    slug: str | None = None,
    repo_root: Path,
    dry_run: bool = False,
    facts_refresher: FactsRefresher | None = None,
    deriver: DeckDeriver | None = None,
) -> SyncAllReport:
    """CAP-36: refresh -> derive, in order, for every deck (``slug is None``,
    ``deck_slugs``) or just ``slug``; behind ``pyforge.herald.deck_refresh`` the
    derive runs only the stale steps (module docstring).

    A ``slug`` naming no directory under ``presentations/`` is a
    ``HeraldError`` (a usage problem, mirroring ``deck_facts.py``'s own
    ``presentations/<slug> not found`` refusal) -- there is nothing to report
    for it. Any other ``HeraldError`` is one deck's own failure, recorded on
    its report while every other deck still runs."""
    gated = read_boolean(refresh.DECK_REFRESH_FLAG, default=False)
    resolved_facts_refresher = facts_refresher or PixiFactsRefresher()
    resolved_deriver = deriver or PixiDeckDeriver(force=not gated)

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
                    gated=gated,
                    facts_refresher=resolved_facts_refresher,
                    deriver=resolved_deriver,
                )
            )
        except errors.HeraldError as exc:
            reports.append(DeckSyncReport(slug=one, dry_run=dry_run, error=str(exc)))
    return SyncAllReport(decks=tuple(reports))
