"""Story dependency graph helpers (Story 28.12 CAP-14, shared with 28.16).

Pure ordering over an already-read dependency graph (feed story key ->
declared dependency keys) and status pairs -- no I/O (AD-4).

Marshal Story 139.5 (MARSHL-CAP-308): the ONE grammar of a
ticket's ``needs: <station>:<epic>.<entry>`` note line, a dependency on
another station's ticket, lives here too (``parse_needs_line``).
"""

from __future__ import annotations

import re
from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass

from . import ticket_status
from .identity import MalformedStoryKeyError, StoryKey, normalize, render_feed_key, station_name


def _done_keys(statuses: Iterable[tuple[str, str]]) -> frozenset[StoryKey]:
    done: set[StoryKey] = set()
    for raw_key, raw_status in statuses:
        if str(raw_status).strip().lower() != "done":
            continue
        try:
            done.add(normalize(raw_key))
        except MalformedStoryKeyError:
            continue
    return frozenset(done)


def deps_satisfied(
    story_raw: str,
    *,
    done: frozenset[StoryKey],
    graph: Mapping[str, tuple[StoryKey, ...]],
) -> bool:
    """True when every declared dependency of ``story_raw`` is ``done``."""
    try:
        feed = render_feed_key(normalize(story_raw))
    except MalformedStoryKeyError:
        return False
    for dep in graph.get(feed, ()):
        if dep not in done:
            return False
    return True


def ready_backlog(
    backlog: Sequence[str],
    statuses: Iterable[tuple[str, str]],
    graph: Mapping[str, tuple[StoryKey, ...]],
) -> tuple[str, ...]:
    """Backlog stories whose dependencies are satisfied, in backlog order."""
    done = _done_keys(statuses)
    return tuple(story for story in backlog if deps_satisfied(story, done=done, graph=graph))


def story_transitively_depends_on(
    candidate_raw: str,
    in_flight_raw: str,
    graph: Mapping[str, tuple[StoryKey, ...]],
) -> bool:
    """True when ``candidate_raw`` declares a dependency on ``in_flight_raw``."""
    try:
        candidate = render_feed_key(normalize(candidate_raw))
        target = normalize(in_flight_raw)
    except MalformedStoryKeyError:
        return False
    seen: set[str] = set()
    stack = list(graph.get(candidate, ()))
    while stack:
        dep = stack.pop()
        if dep == target:
            return True
        dep_feed = render_feed_key(dep)
        if dep_feed in seen:
            continue
        seen.add(dep_feed)
        stack.extend(graph.get(dep_feed, ()))
    return False


# --- a dependency on another station's ticket (marshal Story 139.5, MARSHL-CAP-308) -----------------
#
# v7's ``after`` names tickets of the entry's own initiative only. A dependency on another station's ticket is one
# line of the entry's ``notes``, ``needs: <station>:<epic>.<entry>``, which the tree's script accepts and never reads.
# This is the ONE
# grammar of that line. ``<station>:<epic>.*`` names every ticket of that epic. A
# target is met only when it is ``done`` (``ticket_status.meets_prerequisite``); a line that names no ticket is never
# met.

NEEDS_PREFIX = "needs:"
#: The status of a ``needs:`` target no ticket answers: a station no initiative is, a reference its rows lack, or a
#: line that is no ``<station>:<epic>.<entry>``.
UNRESOLVED_STATUS = "unresolved"
_NEEDS_REFERENCE_RE = re.compile(r"(?P<epic>[0-9]+)\.(?P<entry>[0-9]+[A-Za-z]?|\*)")


@dataclass(frozen=True)
class Need:
    """One ``needs:`` line: the target's station (its short form) and its reference in that station's initiative,
    ``<epic>.<entry>`` or ``<epic>.*`` (every ticket of the epic)."""

    station: str
    reference: str

    @property
    def target(self) -> str:
        """The one-string form ``<station>:<reference>``."""
        return f"{self.station}:{self.reference}"

    @property
    def whole_epic(self) -> str | None:
        """The epic's id when the line names every ticket of an epic, else ``None``."""
        epic, _sep, entry = self.reference.partition(".")
        return epic if entry == "*" else None


def is_needs_line(note: object) -> bool:
    """Whether ``note`` (one item of an entry's ``notes``) is a ``needs:`` line."""
    return isinstance(note, str) and note.strip().startswith(NEEDS_PREFIX)


def parse_needs_line(note: str) -> Need:
    """The one parser of a ``needs:`` line. A line whose rest is not one ``<station>:<epic>.<entry>`` or
    ``<station>:<epic>.*`` raises ``MalformedStoryKeyError`` (``MRS-IDENT-001``); the station is not judged here (the
    caller knows which initiatives exist)."""
    text = note.strip() if isinstance(note, str) else ""
    if not text.startswith(NEEDS_PREFIX):
        raise MalformedStoryKeyError(f"{note!r} is no `needs:` line")
    station, sep, reference = text[len(NEEDS_PREFIX) :].strip().partition(":")
    match = _NEEDS_REFERENCE_RE.fullmatch(reference)
    if not sep or match is None:
        raise MalformedStoryKeyError(f"{note!r} names no <station>:<epic>.<entry>")
    short = station_name(station)
    if match.group("entry") == "*":
        return Need(short, f"{int(match.group('epic'))}.*")
    return Need(short, render_feed_key(normalize(reference)))


def ticket_needs(notes: Iterable[object]) -> tuple[tuple[Need, ...], tuple[str, ...]]:
    """The ``needs:`` lines among one entry's ``notes``: those that parse, in order, and those that name no ticket
    (stripped). Any other note is not a dependency and is left out."""
    needs: list[Need] = []
    unreadable: list[str] = []
    for note in notes:
        if not is_needs_line(note):
            continue
        assert isinstance(note, str)
        try:
            needs.append(parse_needs_line(note))
        except MalformedStoryKeyError:
            unreadable.append(note.strip())
    return tuple(needs), tuple(unreadable)


def need_status(need: Need, statuses: Mapping[str, Mapping[str, str]]) -> str:
    """The status of ``need``'s target, read from ``statuses`` (a station's short name, then each of its references
    and the ticket's status, as ``pyforge.core.ticket_tree.read_statuses`` reads them): the ticket's status; for a
    whole epic ``done`` when every ticket of it meets a prerequisite, else how many do; ``UNRESOLVED_STATUS`` when
    the station has no rows or no ticket answers the reference."""
    rows = statuses.get(need.station)
    if not rows:
        return UNRESOLVED_STATUS
    epic = need.whole_epic
    if epic is None:
        return str(rows.get(need.reference, UNRESOLVED_STATUS))
    members = [status for ref, status in rows.items() if ref.partition(".")[0] == epic]
    if not members:
        return UNRESOLVED_STATUS
    met = sum(1 for status in members if ticket_status.meets_prerequisite(status))
    return ticket_status.DONE if met == len(members) else f"{met} of {len(members)} done"


def unmet_needs(needs: Iterable[Need], statuses: Mapping[str, Mapping[str, str]]) -> tuple[tuple[Need, str], ...]:
    """Each of ``needs`` whose target is not ``done``, with the status it reads (``need_status``)."""
    unmet: list[tuple[Need, str]] = []
    for need in needs:
        status = need_status(need, statuses)
        if not ticket_status.meets_prerequisite(status):
            unmet.append((need, status))
    return tuple(unmet)
