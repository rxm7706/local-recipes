"""pyforge.scribe.promotion_lag -- how long a reusable rule waits in private memory (Story 46.2, SCRIBE-CAP-40).

Operator ruling 2026-12-19 (em): a reusable rule reaches team memory in the session that learns it, and the check that
reports the lag is local and advisory, never blocking. `measure()` reads the private auto-memory folder with the same
classifier `scribe capture --promote` uses (so a landing receipt, spent state, a personal note and a stub are not
counted), and reports each note a promotion would propose, with its age in days. It writes nothing anywhere.

A note's age is the day count since its frontmatter's `modified:` stamp when it carries one (Claude Code writes it, and a
copy or a checkout does not move it), else since the file's modification time.
"""

from __future__ import annotations

import statistics
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

from pyforge.scribe.promote import (
    UNREADABLE_PREFIX,
    _parse_frontmatter_fields,
    _split_frontmatter,
    classify_and_draft,
)

_SECONDS_PER_DAY = 86_400


@dataclass(frozen=True)
class LagEntry:
    """One private note a promotion would propose, and how long it has waited."""

    path: Path
    age_days: int
    capture_type: str
    hub: str


@dataclass(frozen=True)
class LagReport:
    """Every note awaiting promotion in `source_root`, oldest first; `scanned` counts every note read."""

    source_root: Path
    scanned: int
    entries: tuple[LagEntry, ...]
    #: How many notes the classifier left out as a landing receipt or as spent state: a hidden note is countable.
    receipts: int = 0
    spent: int = 0
    #: The notes the scan could not read, by file name: named and skipped, never a failed report.
    unreadable: tuple[str, ...] = ()

    @property
    def median_age_days(self) -> int | None:
        return int(statistics.median(entry.age_days for entry in self.entries)) if self.entries else None


def _modified(path: Path) -> datetime | None:
    """The note's own `modified:` stamp, or `None` when it has none or cannot be read as a date."""
    split = _split_frontmatter(path.read_text(encoding="utf-8"))
    if split is None:
        return None
    stamp = _parse_frontmatter_fields(split[0]).get("modified", "").strip()
    try:
        parsed = datetime.fromisoformat(stamp)
    except ValueError:
        return None
    return parsed if parsed.tzinfo is not None else parsed.replace(tzinfo=timezone.utc)


def age_days(path: Path, now: datetime) -> int:
    """Whole days since `path` was last modified, by its `modified:` stamp or its mtime; never negative."""
    modified = _modified(path) or datetime.fromtimestamp(path.stat().st_mtime, tz=timezone.utc)
    return max(0, int((now - modified).total_seconds() // _SECONDS_PER_DAY))


def measure(source_root: Path, memory_root: Path, repo_root: Path, *, now: datetime | None = None) -> LagReport:
    """The notes of `source_root` a promotion would propose, each with its age, oldest first.

    Raises `ValueError` when `source_root` does not exist, as `classify_and_draft` does.
    """
    moment = now if now is not None else datetime.now(timezone.utc)
    proposal = classify_and_draft(source_root, memory_root, repo_root)
    entries = sorted(
        (
            LagEntry(
                path=entry.source_path,
                age_days=age_days(entry.source_path, moment),
                capture_type=str(entry.capture_type),
                hub=str(entry.hub),
            )
            for entry in proposal.promotable
        ),
        key=lambda entry: (-entry.age_days, entry.path.name),
    )
    return LagReport(
        source_root=source_root,
        scanned=len(proposal.entries),
        entries=tuple(entries),
        receipts=sum(1 for entry in proposal.entries if entry.classification == "receipt"),
        spent=sum(1 for entry in proposal.entries if entry.classification == "spent"),
        unreadable=tuple(
            entry.source_path.name for entry in proposal.entries if entry.reason.startswith(UNREADABLE_PREFIX)
        ),
    )


def render(report: LagReport, *, limit: int = 0) -> str:
    """The report as text: a summary line, then the oldest `limit` notes (every note when `limit` is 0)."""
    left_out = (
        f"left out: {report.receipts} receipt, {report.spent} spent "
        "(a note opts back in with `hub:` or `promote: true` in its frontmatter)"
    )
    if report.unreadable:
        left_out += f"\nunreadable, skipped: {', '.join(report.unreadable)}"
    if not report.entries:
        return (
            f"promotion lag: no private note awaits promotion ({report.scanned} scanned in {report.source_root})\n"
            f"{left_out}"
        )
    shown = report.entries[:limit] if limit > 0 else report.entries
    lines = [
        f"promotion lag: {len(report.entries)} private note(s) await promotion; median age {report.median_age_days} "
        f"days, oldest {report.entries[0].age_days} days ({report.scanned} scanned in {report.source_root})"
    ]
    lines.append(left_out)
    lines += [f"  {entry.age_days:>4}d  {entry.capture_type:<9} {entry.hub:<22} {entry.path.name}" for entry in shown]
    if len(shown) < len(report.entries):
        lines.append(f"  ... and {len(report.entries) - len(shown)} more (--limit 0 lists every note)")
    lines.append("advisory only, never blocking: `scribe capture --promote` proposes each of them")
    return "\n".join(lines)
