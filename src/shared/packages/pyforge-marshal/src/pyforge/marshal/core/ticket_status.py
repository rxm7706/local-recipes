"""The one table of ticket statuses (marshal Story 139.11, MARSHL-CAP-312).

v7's ticket tree gives a ticket one of eight plan statuses -- ``draft``, ``ready-for-dev``, ``in-progress``,
``in-review``, ``built``, ``done``, ``blocked`` and ``dropped``, the ``STATUSES`` of the installed ticket script
(``pyforge.core.planning_store.tickets_script``) -- and a ticket with no plan one of two board states: ``backlog`` when
a story file exists and ``planned`` when none does (``pyforge.core.ticket_tree.read_statuses``). ``TABLE`` maps each
of the ten to what marshal does with it, in one row; every marshal module that decides on a ticket's status reads the
row, and a status the table lacks is unevaluable: ``evaluate`` answers it with ``MRS-STATUS-019``, which classifies
``unevaluable`` (exit 1).

Two rules of the move live in the rows (Epic 139's HARD boundary; operator ruling 2026-12-07 (aw): 'Its own count,
never done (Recommended)'): a prerequisite is met only by ``done``, since a dispatch worktree is cut from
``origin/main``, where a ``built`` ticket is not yet; and ``built`` is a count of its own, shown as awaiting its
landing and added to no ``done`` figure. The v6 words the estate's records still hold read through the same table
(``V6_SPELLINGS``): ``superseded``, which v7 does not have, reads as ``dropped`` (operator rulings 2026-12-07 (af):
'To `dropped` (Recommended)' and 2026-12-10 (bm): 'Successor's status (Recommended)'; the conversion,
``steward:S-164.3``, writes the converted store), and ``review``, ``drafted``, ``contexted`` and the ledger's ``ready``
as the lifecycle step each names.

What the ticket tree's script judges stays the script's: which ticket is ready, what an ``after`` holds back, in which
order a station builds. The table says what marshal does with a status it has read; it reads no file and starts no
process (AD-4). Readers import the module (``from pyforge.marshal.core import ticket_status``) and use ``row``,
``evaluate``, ``meets_prerequisite``, ``tally``, ``spellings_where`` and the named spellings; no module keeps a copy of
a row or compares a status literal of its own (``tests/meta/test_ticket_status_literals_stay_in_the_table.py`` holds
the rest of marshal to that, against a pin list that only shrinks).
"""

from __future__ import annotations

from collections.abc import Callable, Iterable, Mapping
from dataclasses import dataclass
from enum import StrEnum
from types import MappingProxyType

from .model import Finding, Severity

# The ten spellings, each named once. A reader uses these names, never the literal.
PLANNED = "planned"
BACKLOG = "backlog"
DRAFT = "draft"
READY_FOR_DEV = "ready-for-dev"
IN_PROGRESS = "in-progress"
IN_REVIEW = "in-review"
BUILT = "built"
DONE = "done"
BLOCKED = "blocked"
DROPPED = "dropped"
#: The v6 words a record written before the move may still hold, each read as the row ``V6_SPELLINGS`` names.
SUPERSEDED = "superseded"
REVIEW = "review"
DRAFTED = "drafted"
CONTEXTED = "contexted"
READY = "ready"

#: The plan statuses, in the order of the script's ``STATUSES`` (a live-tree test holds the two equal).
PLAN_STATUSES: tuple[str, ...] = (DRAFT, READY_FOR_DEV, IN_PROGRESS, IN_REVIEW, BUILT, DONE, BLOCKED, DROPPED)
#: The two states of a ticket that has no plan, as ``pyforge.core.ticket_tree.read_statuses`` reports them.
BOARD_STATES: tuple[str, ...] = (PLANNED, BACKLOG)
#: The v6 words the estate's records still hold, each read as the row it names (CAP-312): ``superseded`` as
#: ``dropped`` (rulings (af) and (bm)); ``review`` as ``in-review``, ``drafted`` as ``draft``, and ``contexted`` and the
#: ledger's ``ready`` as ``ready-for-dev`` (this Story's reading of the v6 lifecycle).
V6_SPELLINGS: Mapping[str, str] = MappingProxyType(
    {SUPERSEDED: DROPPED, REVIEW: IN_REVIEW, DRAFTED: DRAFT, CONTEXTED: READY_FOR_DEV, READY: READY_FOR_DEV}
)

#: The finding an unknown status yields: unevaluable (``core/verdict.py``), never a guess.
UNKNOWN_STATUS_CODE = "MRS-STATUS-019"


class Count(StrEnum):
    """The total a status is counted in. ``BUILT`` is a count of its own and is added to no ``DONE`` figure."""

    NOT_STARTED = "not-started"
    IN_FLIGHT = "in-flight"
    BUILT = "built"
    DONE = "done"
    BLOCKED = "blocked"
    DROPPED = "dropped"


@dataclass(frozen=True)
class TicketStatus:
    """What marshal does with one status.

    ``kind`` is ``"plan"`` for a plan status and ``"board"`` for the state of a ticket with no plan. ``count`` is the
    total it is counted in and ``shows_as`` what a view shows. ``meets_prerequisite`` is true only for ``done``: a
    ticket waiting on this one may start. ``build_finished``: a build session ended on it, so no further
    ``bmad-build-auto`` starts unless its plan asks for one more review (``done``; ``built``). ``land_only``: a
    re-dispatch may verify and land its work without a new session (``in-review``, ``built``, ``done``). ``final``:
    a landing leaves it as it is and never marks it ``done`` (``done``, ``blocked``, ``dropped``)."""

    status: str
    kind: str
    count: Count
    shows_as: str
    meets_prerequisite: bool = False
    build_finished: bool = False
    land_only: bool = False
    final: bool = False


_ROWS: tuple[TicketStatus, ...] = (
    TicketStatus(PLANNED, "board", Count.NOT_STARTED, "planned"),
    TicketStatus(BACKLOG, "board", Count.NOT_STARTED, "backlog"),
    TicketStatus(DRAFT, "plan", Count.NOT_STARTED, "draft"),
    TicketStatus(READY_FOR_DEV, "plan", Count.NOT_STARTED, "ready for dev"),
    TicketStatus(IN_PROGRESS, "plan", Count.IN_FLIGHT, "in progress"),
    TicketStatus(IN_REVIEW, "plan", Count.IN_FLIGHT, "in review", land_only=True),
    TicketStatus(BUILT, "plan", Count.BUILT, "awaiting landing", build_finished=True, land_only=True),
    TicketStatus(
        DONE, "plan", Count.DONE, "landed", meets_prerequisite=True, build_finished=True, land_only=True, final=True
    ),
    TicketStatus(BLOCKED, "plan", Count.BLOCKED, "blocked", final=True),
    TicketStatus(DROPPED, "plan", Count.DROPPED, "dropped", final=True),
)

#: Every status marshal knows, one row each: the two board states, then the plan statuses in the script's order.
TABLE: Mapping[str, TicketStatus] = MappingProxyType({r.status: r for r in _ROWS})
#: Every spelling the table reads: its rows', then the v6 words'.
KNOWN_SPELLINGS: tuple[str, ...] = (*TABLE, *V6_SPELLINGS)


def row(status: str | None) -> TicketStatus | None:
    """The row of ``status`` (a v6 spelling read as the row it names), or ``None`` when the table lacks it. A status
    is matched as written after surrounding blanks are dropped and letters lowered, as the frontmatter readers do."""
    if not isinstance(status, str):
        return None
    key = status.strip().lower()
    return TABLE.get(V6_SPELLINGS.get(key, key))


def spellings_where(predicate: Callable[[TicketStatus], bool]) -> frozenset[str]:
    """Every spelling the table reads, the v6 words among them, whose row satisfies ``predicate``: the one way a
    reader that must hold a set of spellings (a frontmatter check, a script's filter) derives it from the table."""
    return frozenset(
        spelling for spelling in KNOWN_SPELLINGS if (found := row(spelling)) is not None and predicate(found)
    )


def unknown_status_finding(status: object, *, where: str | None = None) -> Finding:
    """``MRS-STATUS-019``: ``status`` is no status the table maps, so what marshal does with the ticket cannot be
    judged. ``where`` names the ticket or the file it was read from."""
    subject = f"{where}: " if where else ""
    return Finding(
        code=UNKNOWN_STATUS_CODE,
        severity=Severity.ERROR,
        message=(
            f"{subject}status {status!r} is not a ticket status marshal maps "
            f"(known: {', '.join(TABLE)}; v6 words: {', '.join(V6_SPELLINGS)})"
        ),
    )


def evaluate(status: object, *, where: str | None = None) -> tuple[TicketStatus | None, tuple[Finding, ...]]:
    """The row of ``status`` and no finding, or ``None`` and the one ``MRS-STATUS-019`` finding naming it."""
    found = row(status) if isinstance(status, str) else None
    if found is None:
        return None, (unknown_status_finding(status, where=where),)
    return found, ()


def meets_prerequisite(status: str | None) -> bool:
    """True only when ``status`` is ``done``: a ``built`` or ``in-review`` ticket has not landed on ``origin/main``."""
    found = row(status)
    return found is not None and found.meets_prerequisite


@dataclass(frozen=True)
class StatusTally:
    """Counts by ``Count``, each status in one count; ``unknown`` lists the statuses the table lacks, in the order met,
    which are in no count."""

    counts: Mapping[Count, int]
    unknown: tuple[str, ...] = ()

    def __getitem__(self, count: Count) -> int:
        return self.counts.get(count, 0)

    @property
    def total(self) -> int:
        """Every status tallied, the unknown ones among them."""
        return sum(self.counts.values()) + len(self.unknown)


def tally(statuses: Iterable[str]) -> StatusTally:
    """The totals marshal prints: one count per ``Count``, ``built`` in its own and never in ``done``."""
    counts = dict.fromkeys(Count, 0)
    unknown: list[str] = []
    for status in statuses:
        found = row(status)
        if found is None:
            unknown.append(status)
        else:
            counts[found.count] += 1
    return StatusTally(counts=MappingProxyType(counts), unknown=tuple(unknown))
