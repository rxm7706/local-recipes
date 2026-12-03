"""Story dependency graph helpers (Story 28.12 CAP-14, shared with 28.16).

Pure parsing and ordering over already-read epics text and ledger status
pairs -- no I/O (AD-4). Reads ``**Deps:**`` / ``**Depends on:**`` fields
from structured ``### Story E.N:`` sections in a station's epics-family
document. ``parse_deps_field`` is the ONE place marshal's grammar for a Deps
field lives: the gate (``ready_backlog``) and a serial queue's order
(``dispatch_fleet.parse_epics_dependencies``) both read through it. Doctor's
forward-dependency source keeps its own, stricter grammar (the ``S-`` prefix
required; a bare id is ``partial`` there) and never imports this one.
"""

from __future__ import annotations

import re
from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass

from .identity import MalformedStoryKeyError, StoryKey, normalize, render_feed_key

STORY_HEADING_RE = re.compile(
    r"^### Story (?P<pe>\d+)\.(?P<pn>\d+[a-z]?): ?"
    r"(?P<title>.*?)(?:\s*\*\(.*?\)\*)?\s*$",
    re.M,
)

DEPS_FIELD_RE = re.compile(r"\*\*(?:Deps|Depends on):\*\* ?(.*?)(?:\s*•|\n|$)")

# ``S-28.12`` (genesis form) or bare ``28.12`` (marshal epics form).
DEP_RE = re.compile(
    r"(?:(?P<station>[a-z][a-z0-9-]*):)?(?:S-)?(?P<epic>\d+)\.(?P<num>\d+[a-z]?|\*)",
    re.I,
)

NO_DEP_RE = re.compile(r"^\s*(?:—|–|-|none|nothing|n/?a)(?![\w-])", re.I)

# A station named in front of an id (``steward 102.2``, ``Steward Story 158.5``) says the id is that
# station's, not the epics file's own. Only the eight stations are read; a station's own name in
# front of its own ids (``herald 58.1`` in herald's epics) is an own dependency.
_STATION_NAMES = "atlas|doctor|herald|marshal|mason|scribe|steward|warden"
_FOREIGN_LEAD_RE = re.compile(
    rf"(?<![\w-])(?P<name>(?:pyforge-)?(?:{_STATION_NAMES}))\s+(?:Stor(?:y|ies)\s+)?$",
    re.I,
)


@dataclass(frozen=True)
class ParsedDeps:
    """One story's machine-readable dependency declaration."""

    story_keys: tuple[StoryKey, ...] = ()
    whole_epics: tuple[int, ...] = ()


def _short_station(name: str) -> str:
    text = name.strip().lower()
    return text.removeprefix("pyforge-")


def _names_another_station(deps_text: str, match: re.Match[str], station: str | None) -> bool:
    """Whether the id ``match`` belongs to a station other than ``station``.

    A ``station:`` qualifier always means another station. A station named in front of the id counts
    only when the caller says which station owns the epics file; without it the id is read as the
    file's own, as the gate always did.
    """
    if match.group("station"):
        return True
    if station is None:
        return False
    lead = _FOREIGN_LEAD_RE.search(deps_text[: match.start()])
    return lead is not None and _short_station(lead.group("name")) != _short_station(station)


def parse_deps_field(deps_text: str, *, station: str | None = None) -> ParsedDeps:
    """The ONE grammar for a story's ``**Deps:**`` text, shared by the gate and the fleet's queue order.

    ``S-12.3`` and bare ``12.3`` are the same dependency; ``S-12.*`` is a whole-epic dependency kept
    apart from the story keys; an id that belongs to another station is skipped.
    """
    text = str(deps_text).strip()
    if not text or NO_DEP_RE.match(text):
        return ParsedDeps()
    keys: list[StoryKey] = []
    whole_epics: set[int] = set()
    for match in DEP_RE.finditer(text):
        if _names_another_station(text, match, station):
            continue
        if match.group("num") == "*":
            whole_epics.add(int(match.group("epic")))
            continue
        try:
            keys.append(normalize(match.group("epic") + "." + match.group("num")))
        except MalformedStoryKeyError:
            continue
    return ParsedDeps(story_keys=tuple(keys), whole_epics=tuple(sorted(whole_epics)))


def parse_deps_text(deps_text: str, *, station: str | None = None) -> tuple[StoryKey, ...]:
    """Machine-readable dependency keys from one story's Deps field text."""
    return parse_deps_field(deps_text, station=station).story_keys


def story_deps_from_epics(epics_text: str, *, station: str | None = None) -> dict[str, tuple[StoryKey, ...]]:
    """Map feed story key -> declared dependency keys from epics text."""
    headings = list(STORY_HEADING_RE.finditer(epics_text))
    graph: dict[str, tuple[StoryKey, ...]] = {}
    for index, match in enumerate(headings):
        block_end = headings[index + 1].start() if index + 1 < len(headings) else len(epics_text)
        block = epics_text[match.end() : block_end]
        dep_match = DEPS_FIELD_RE.search(block)
        deps_text = dep_match.group(1).strip() if dep_match else ""
        story_key = match.group("pe") + "." + match.group("pn")
        try:
            feed = render_feed_key(normalize(story_key))
        except MalformedStoryKeyError:
            continue
        graph[feed] = parse_deps_text(deps_text, station=station)
    return graph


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
