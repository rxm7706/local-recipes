"""A deck's derive path: the exporters that turn its tracked sources into its exports.

Every deck's sources are tracked under ``presentations/<slug>/`` and every
derived file derives from them in the repository (spec-pyforge-herald CAP-1,
CAP-30; pyforge-herald:AD-1). This module holds the export half of that
derivation, which ``herald deck sync-all`` (``sync_all.py``) composes:

* ``DeckExporter`` -- the injectable ``deck-export`` seam, with its real
  implementation ``PixiDeckExporter`` (``pixi run -e pyforge-guild
  deck-export <slug>``, spec-pyforge-herald CAP-51);
* ``PptxTemplateExporter`` -- CAP-41's ``.potx`` template-fill path for a deck
  whose README declares a template (``registry.read_potx_template``);
* ``select_exporter`` -- routes a deck to one of the two;
* ``_discover_export_files`` -- the newest ISO-dated file of each export kind
  on disk, which ``sync_all`` fingerprints to tell whether a derive changed
  anything.

The Design round trip that used to live here (seed, pull, status, push and the
windowed Design read) retired on 2026-11-28 with spec-pyforge-herald CAP-4:
standalone Claude Design closes on 2026-12-14, and the repository is the only
source of every deck (herald Story 67.3).
"""

from __future__ import annotations

import hashlib
import re
import subprocess
from collections.abc import Callable
from dataclasses import dataclass
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Protocol, runtime_checkable

from . import deck_versions, errors, pptx_pipeline, refresh, registry, stamps

_DEFAULT_EXPORT_TIMEOUT = 300.0

_SKIPPED_RE = re.compile(r"derive-skipped: no chrome \(([a-z-]+)\)")
"""Matches ``scripts/deck_export.py``'s own skip line
(``f"{slug}: derive-skipped: no chrome ({target})"``)."""


def skipped_targets(output: str) -> tuple[str, ...]:
    """The export targets a ``deck-export`` run skipped for want of the pinned headless
    shell, in the order it reported them."""
    return tuple(_SKIPPED_RE.findall(output or ""))


@runtime_checkable
class DeckExporter(Protocol):
    """The injectable ``deck-export`` seam (``pixi run -e pyforge-guild
    deck-export <slug>``): a real implementation shells a bounded
    subprocess; every test injects a hand-written fake."""

    def export(self, *, slug: str, repo_root: Path) -> None:
        """Raise ``errors.HeraldError`` naming what failed; return normally
        on success."""
        ...


class PixiDeckExporter:
    """The real ``DeckExporter``: ``pixi run -e pyforge-guild deck-export
    <slug>`` in ``repo_root``, one bounded subprocess call; ``--force`` when
    ``force`` (the refresh flag's fallback re-exports every target). After a run,
    ``skipped`` names the targets it skipped for want of the pinned headless
    shell. Never invoked by this package's own tests (every test injects a fake)."""

    def __init__(self, *, timeout: float = _DEFAULT_EXPORT_TIMEOUT, force: bool = False) -> None:
        self._timeout = timeout
        self._force = force
        self.skipped: tuple[str, ...] = ()

    def export(self, *, slug: str, repo_root: Path) -> None:
        try:
            completed = subprocess.run(
                ["pixi", "run", "-e", "pyforge-guild", "deck-export", slug, *(["--force"] if self._force else [])],
                cwd=repo_root,
                capture_output=True,
                text=True,
                timeout=self._timeout,
                check=False,
            )
        except subprocess.TimeoutExpired as exc:
            raise errors.HeraldError(
                f"deck-export failed: 'pixi run -e pyforge-guild deck-export "
                f"{slug}' in {repo_root} exceeded {self._timeout}s ({exc})"
            ) from exc
        except OSError as exc:
            raise errors.HeraldError(
                f"deck-export failed: could not run 'pixi run -e "
                f"pyforge-guild deck-export {slug}' in {repo_root} ({exc})"
            ) from exc
        if completed.returncode != 0:
            tail = (completed.stderr or completed.stdout or "").strip()[-2000:]
            raise errors.HeraldError(
                f"deck-export failed: 'pixi run -e pyforge-guild deck-export "
                f"{slug}' in {repo_root} exited {completed.returncode}: {tail}"
            )
        self.skipped = skipped_targets(completed.stdout)


class _PixiPartialDeckExporter:
    """``PptxTemplateExporter``'s own subprocess seam: ``pixi run -e
    pyforge-guild deck-export <slug> html infographic-pptx`` -- explicit
    targets that exclude ``deck-pptx`` (Design Notes: "``.potx`` replaces
    only the 'deck' PPTX target"), one bounded subprocess call. Mirrors
    ``PixiDeckExporter``'s subprocess pattern exactly, over a fixed partial
    target list instead of no arguments (which would regenerate all three,
    including the one target this story replaces). A separate class rather
    than a new ``PixiDeckExporter`` parameter, so ``PixiDeckExporter``
    itself (and every existing caller/test of it) stays untouched. Never
    invoked by this package's own tests (every test injects a fake)."""

    def __init__(self, *, timeout: float = _DEFAULT_EXPORT_TIMEOUT, force: bool = False) -> None:
        self._timeout = timeout
        self._force = force
        self.skipped: tuple[str, ...] = ()

    def export(self, *, slug: str, repo_root: Path) -> None:
        cmd = [
            "pixi",
            "run",
            "-e",
            "pyforge-guild",
            "deck-export",
            slug,
            "html",
            "infographic-pptx",
            *(["--force"] if self._force else []),
        ]
        try:
            completed = subprocess.run(
                cmd,
                cwd=repo_root,
                capture_output=True,
                text=True,
                timeout=self._timeout,
                check=False,
            )
        except subprocess.TimeoutExpired as exc:
            raise errors.HeraldError(
                f"deck-export failed: {' '.join(cmd)!r} in {repo_root} exceeded {self._timeout}s ({exc})"
            ) from exc
        except OSError as exc:
            raise errors.HeraldError(
                f"deck-export failed: could not run {' '.join(cmd)!r} in {repo_root} ({exc})"
            ) from exc
        if completed.returncode != 0:
            tail = (completed.stderr or completed.stdout or "").strip()[-2000:]
            raise errors.HeraldError(
                f"deck-export failed: {' '.join(cmd)!r} in {repo_root} exited {completed.returncode}: {tail}"
            )
        self.skipped = skipped_targets(completed.stdout)


class PptxTemplateExporter:
    """CAP-41's ``.potx`` template-fill path (Story 23.3, CAP-33): routed to in
    place of ``PixiDeckExporter`` only for a deck whose README declares a
    ``.potx`` template (``select_exporter``, below). Replaces ONLY the
    "deck" PPTX target -- the one target whose content shape (a linear
    slide list) matches ``content_plan.json`` (Design Notes) -- with a
    genuinely editable PowerPoint via ``pptx_pipeline.run_fill``, never a
    Marp render. ``html``/``infographic-pptx`` still derive from Marp via
    ``deck-export``, shelled here with explicit targets that exclude
    ``deck-pptx`` (``_PixiPartialDeckExporter``); those two are already
    stamped by ``deck_export.py``'s own subprocess, so this class stamps
    only the filled PPTX it wrote itself."""

    def __init__(
        self,
        *,
        html_exporter: DeckExporter | None = None,
        now: Callable[[], datetime] | None = None,
        force: bool = False,
    ) -> None:
        self._html_exporter = html_exporter or _PixiPartialDeckExporter(force=force)
        self._now = now or _default_now
        self._force = force
        self.skipped: tuple[str, ...] = ()

    def export(self, *, slug: str, repo_root: Path) -> None:
        deck_dir = repo_root / "presentations" / slug
        readme_path = deck_dir / "README.md"
        template_rel = registry.read_potx_template(readme_path)
        if template_rel is None:
            raise errors.HeraldError(
                f"cannot export {slug!r} via the .potx path: no PowerPoint template registered in {readme_path}"
            )
        content_plan_path = deck_dir / "src" / "content_plan.json"
        if not content_plan_path.is_file():
            raise errors.HeraldError(
                f"cannot export {slug!r} via the .potx path: no content "
                f"plan at {content_plan_path} (hand-authored, looked up by "
                f"convention -- never auto-generated)"
            )
        template_path = repo_root / template_rel
        tools = refresh.export_tools(repo_root)
        # The refresh run's gate (CAP-22, CAP-33): the filled pptx is re-filled only
        # when its template or content plan moved, or a tool version did.
        current = [t for t in refresh.export_targets(repo_root, slug) if t.name == "deck-pptx"]
        if not self._force and current and refresh.target_current(repo_root, current[0], tools):
            self._html_exporter.export(slug=slug, repo_root=repo_root)
            self.skipped = tuple(getattr(self._html_exporter, "skipped", ()))
            return
        date_str = self._now().strftime("%Y-%m-%d")
        out_path = deck_dir / "src" / "pptx" / f"{slug}-deck-{date_str}.pptx"

        pptx_pipeline.run_fill(template_path, content_plan_path, out_path)
        self._html_exporter.export(slug=slug, repo_root=repo_root)
        self.skipped = tuple(getattr(self._html_exporter, "skipped", ()))
        stamps.write_stamp(
            out_path,
            repo_root=repo_root,
            slug=slug,
            inputs=(template_path, content_plan_path),
            tools=tools,
        )
        deck_versions.retire_superseded(out_path)


def select_exporter(slug: str, repo_root: Path, *, force: bool = False) -> DeckExporter:
    """Routes a deck's derive path (Story 23.3): ``PptxTemplateExporter``
    when the deck's README declares a ``.potx`` template
    (``registry.read_potx_template``), else the existing
    ``PixiDeckExporter`` -- routing strictly on that one declaration
    (Boundaries & Constraints: "no other deck's output changes").
    ``sync_all.PixiDeckDeriver`` uses it as its default exporter factory;
    ``force`` re-exports every target whatever its stamp says."""
    readme_path = repo_root / "presentations" / slug / "README.md"
    if registry.read_potx_template(readme_path) is not None:
        return PptxTemplateExporter(force=force)
    return PixiDeckExporter(force=force)


def _default_now() -> datetime:
    return datetime.now(timezone.utc)


# --- the derived export set on disk -------------------------------------------


@dataclass(frozen=True)
class _ExportCandidate:
    """One discovered derived-export file: its basename, its path, and
    ``hashlib.sha256`` of its raw bytes -- what ``sync_all.PixiDeckDeriver``
    fingerprints before and after a derive to tell whether it changed
    anything."""

    filename: str
    local_path: Path
    local_hash: str


def _newest_dated_match(directory: Path, prefix: str, suffix: str) -> Path | None:
    """The most recent ``{prefix}<ISO-date>{suffix}`` file directly under
    ``directory``, or ``None`` when ``directory`` does not exist or holds no
    such file -- the "newest ISO-dated file per kind" rule Story 5.1
    established for the HTML poster, generalized (Story 23.4) so the PPTX
    pair uses the identical rule rather than a second copy of it.

    A candidate whose date segment does not parse as ``YYYY-MM-DD`` is
    excluded rather than risk a plain lexicographic sort silently picking a
    stray same-prefix file (a hand-copied backup, an aborted draft) over
    the genuine newest export -- letters would otherwise sort after
    digits, putting a file like ``-old-backup{suffix}`` last."""
    if not directory.is_dir():
        return None
    dated: list[tuple[str, Path]] = []
    for candidate_path in directory.glob(f"{prefix}*{suffix}"):
        date_segment = candidate_path.name[len(prefix) : -len(suffix)]
        try:
            date.fromisoformat(date_segment)
        except ValueError:
            continue
        dated.append((date_segment, candidate_path))
    if not dated:
        return None
    # ISO 8601 dates compare lexicographically in filename order.
    return max(dated, key=lambda pair: pair[0])[1]


_PPTX_PREFIXES = (
    "{slug}-deck-",
    "{slug}_infographic_deck-",
)
"""The two ``src/pptx/`` filename kinds ``scripts/deck_export.py`` produces
(``deck-pptx`` / ``infographic-pptx``) -- also the kind Story 23.5's
``PptxTemplateExporter`` writes for the ``.potx`` path, since both routes
write the identical ``{slug}-deck-<date>.pptx`` name for the "deck" target.
``_discover_export_files`` below applies ``_newest_dated_match`` to each,
regardless of which exporter produced it."""


def _discover_export_files(deck_dir: Path, slug: str) -> list[_ExportCandidate]:
    """The derived export file(s) currently on disk for ``slug``: the
    standalone HTML poster plus the two PPTX companions -- each the newest
    ISO-dated file of its own kind, discovered independently, so a deck
    with only some of the three exports on disk still reports whichever
    ones exist.

    Returns an empty list when ``deck-export`` has never produced any of
    them yet (nothing to fingerprint, not an error). Raises
    ``errors.HeraldError`` naming the file when one cannot be read."""
    paths: list[Path] = []
    html_path = _newest_dated_match(deck_dir / "src" / "marp", f"{slug}-infographic-standalone-", ".html")
    if html_path is not None:
        paths.append(html_path)
    pptx_dir = deck_dir / "src" / "pptx"
    for prefix_template in _PPTX_PREFIXES:
        pptx_path = _newest_dated_match(pptx_dir, prefix_template.format(slug=slug), ".pptx")
        if pptx_path is not None:
            paths.append(pptx_path)

    candidates: list[_ExportCandidate] = []
    for path in paths:
        try:
            raw_bytes = path.read_bytes()
        except OSError as exc:
            raise errors.HeraldError(f"cannot fingerprint exports for {slug!r}: could not read {path} ({exc})") from exc
        candidates.append(
            _ExportCandidate(
                filename=path.name,
                local_path=path,
                local_hash=hashlib.sha256(raw_bytes).hexdigest(),
            )
        )
    return candidates
