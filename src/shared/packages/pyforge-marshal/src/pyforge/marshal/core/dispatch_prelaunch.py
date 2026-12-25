"""Pure pre-launch predicates (Story 65.1, MARSHL-CAP-274).

Everything in this module is a question a drain can answer about a queued
story WITHOUT launching it: does its tracked spec bind, is it parked only in
prose, does an ``order_overrides`` list do anything, are its declared Deps
``done``. No I/O (AD-4) -- ``cli/drain_plan.py`` does the reads and hands the
text in; ``marshal factory drain --plan`` reports the answers, and Story 65.2
reuses ``spec_binding_findings`` to refuse the same story inside
``dispatch_once`` before it provisions anything.

The predicates never decide anything the launch path does not already decide:
``spec_binding_findings`` holds the commands ``spec_binding.read_story_file`` reads
to the policy (the post-session gate also holds a proof to its table),
``unmet_deps`` reads the same ``**Deps:**`` graph ``spec_deps`` builds for the
parallel wave. Only the prose-park detector and the inert-override check are
new -- and both only REPORT: the declared skip (``skip_policies``) stays the one
park mechanism, and a prose park is never honoured by the drain.
"""

from __future__ import annotations

import re
from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass

from . import gate, spec_binding
from .dispatch_fleet import DONE_STATUS, WaveBatch
from .identity import MalformedStoryKeyError, StoryKey, normalize, render_feed_key
from .model import Finding, Severity
from .spec_deps import STORY_HEADING_RE

# Story 65.2: pre-launch refusal in ``dispatch_once`` (distinct from drain --plan's
# raw ``MRS-GATE-010``/``011`` findings and from the post-session gate).
SPEC_BINDING_REFUSAL_CODE = "MRS-DISP-050"

# --- spec binding (shared with Story 65.2) -----------------------------------


def spec_binding_findings(
    spec_text: str | None,
    policy_commands: Sequence[str],
    *,
    file_name: str | None = None,
) -> tuple[Finding, ...]:
    """The ``MRS-GATE-010`` / ``MRS-GATE-011`` findings the post-session gate
    would report for ``spec_text`` against ``policy_commands`` (pure).

    ``spec_text is None`` -- no tracked spec could be read -- and a spec with no
    ``## Verification`` heading both bind against nothing (``MRS-GATE-010``);
    a declared command missing from ``policy_commands`` is ``MRS-GATE-011``.
    ``policy_commands`` must be the commands the gate itself runs, i.e. the
    station's ``verify_commands`` widened with the derived surface guard
    (``dispatch_verify._verify_commands_with_surface_guard``) -- the caller owns
    that widening because the guard constant lives in an adapter, which core may
    not import (AD-4).

    Marshal Story 142.4: a proof table is what an earlier session ran, and the session to come writes it again. So a
    ``-result.md`` (told by ``file_name``) and a file with a proof section and no declared command bind to nothing
    before a launch (``spec_binding.read_story_file``)."""
    declared, proof = spec_binding.read_story_file(spec_text, file_name) if spec_text is not None else (None, None)
    if proof is not None and declared is None:
        return ()
    return gate.check_spec_binding(declared, tuple(policy_commands))


def spec_binding_refusal_finding(binding_findings: Iterable[Finding]) -> Finding | None:
    """One ERROR ``MRS-DISP-050`` when ``spec_binding_findings`` reported ``010``/``011`` (Story 65.2).

    The message names each gate code; for ``MRS-GATE-011`` it repeats that finding's
    message so every missing command is visible. Pure."""
    relevant = tuple(f for f in binding_findings if f.code in ("MRS-GATE-010", "MRS-GATE-011"))
    if not relevant:
        return None
    parts: list[str] = []
    for finding in relevant:
        if finding.code == "MRS-GATE-011":
            parts.append(f"{finding.code}: {finding.message}")
        else:
            parts.append(finding.code)
    message = "tracked spec cannot bind before launch -- " + "; ".join(parts)
    return Finding(code=SPEC_BINDING_REFUSAL_CODE, severity=Severity.ERROR, message=message)


# --- prose park --------------------------------------------------------------

# Markdown emphasis is stripped before matching: the real steward wording is
# ``do **not** dispatch``. Underscores are only emphasis at a word edge
# (``_not_``), never inside an identifier (``is_parked``).
_EMPHASIS_RE = re.compile(r"[*`~]+|(?<![A-Za-z0-9])_+|_+(?![A-Za-z0-9])")
# ``parked`` as a word (not inside an identifier); ``unparked`` / ``un-parked``
# are the opposite claim.
_PARKED_RE = re.compile(r"(?<![A-Za-z0-9_])(?<!un-)parked\b", re.IGNORECASE)
_DO_NOT_DISPATCH_RE = re.compile(r"\bdo\s+not\s+dispatch\b", re.IGNORECASE)
_EXCERPT_LIMIT = 200
# A spec's ``<intent-contract>`` block holds the rules of the feature it builds
# ("Do not dispatch a follow-up whose row is closed..."), not a decision to hold
# the story -- so the tracked-spec scan skips it (Story 81.2). Each tag counts
# only as a whole line of its own: a backticked or mid-line mention of either
# tag in prose never opens or closes a block. Non-greedy, so a park between two
# blocks survives. An own-line opening tag with no own-line closing tag after it
# matches nothing, so a malformed spec is still scanned whole rather than
# silenced (AD-8: unevaluable is never clean); a stray own-line opening tag
# before the real block pairs with the next closing line.
_INTENT_CONTRACT_RE = re.compile(
    r"^[ \t]*<intent-contract>[ \t]*$.*?^[ \t]*</intent-contract>[ \t]*$",
    re.MULTILINE | re.DOTALL,
)


# The `N` of `### Story E.N:` -- digits plus an optional lowercase suffix.
_STORY_NUMBER_RE = re.compile(r"(\d+)([a-z]?)")

# An epic-level heading closes the last story of the epic above it; without it
# an epic's preamble would be read as part of that story's block.
_EPIC_HEADING_RE = re.compile(r"^## ", re.MULTILINE)


@dataclass(frozen=True)
class ProsePark:
    """One prose park marker: where it was read and the line that carries it."""

    source: str
    excerpt: str


def story_epics_blocks(epics_text: str) -> dict[StoryKey, str]:
    """``{story: its block of an epics-family document}`` (pure).

    A block runs from the story's ``### Story N.M:`` heading line to the next
    story heading or the next ``## `` (epic) heading. It is the same
    ``### Story`` splitter ``dispatch_fleet.parse_epics_dependencies`` reads
    ``**Deps:**`` from, extended to stop at an epic boundary."""
    headings = list(STORY_HEADING_RE.finditer(epics_text))
    blocks: dict[StoryKey, str] = {}
    for index, match in enumerate(headings):
        end = headings[index + 1].start() if index + 1 < len(headings) else len(epics_text)
        epic_break = _EPIC_HEADING_RE.search(epics_text, match.end())
        if epic_break is not None and epic_break.start() < end:
            end = epic_break.start()
        number = _STORY_NUMBER_RE.fullmatch(match.group("pn"))
        if number is None:
            continue
        key = StoryKey(epic=int(match.group("pe")), seq=int(number.group(1)), suffix=number.group(2))
        block = epics_text[match.start() : end]
        blocks[key] = f"{blocks[key]}\n{block}" if key in blocks else block
    return blocks


def _park_line(text: str) -> str | None:
    stripped = _EMPHASIS_RE.sub("", text)
    for line in stripped.splitlines():
        if _PARKED_RE.search(line) or _DO_NOT_DISPATCH_RE.search(line):
            return line.strip()[:_EXCERPT_LIMIT]
    return None


def _first_park(sources: Iterable[tuple[str, str | None]]) -> ProsePark | None:
    for source, text in sources:
        if not text:
            continue
        line = _park_line(text)
        if line is not None:
            return ProsePark(source=source, excerpt=line)
    return None


def find_ticket_prose_park(
    *,
    story: str,
    station_skips: Mapping[str, str],
    story_file_text: str | None,
    entry_text: str | None,
) -> ProsePark | None:
    """The prose park of a ticket on the ticket tree (marshal Story 139.4; steward Story 165.9 removed its v6 twin,
    which no drain called): the ticket's story file, its ``<intent-contract>`` block skipped, then its entry's text (the ``description`` and
    ``notes`` ``tickets.py find`` gives, where the conversion carried the story's block of ``epics.md``). ``None``
    when neither carries a marker or ``station_skips`` names the ticket by its reference. Pure."""
    if story in station_skips:
        return None
    scanned = _INTENT_CONTRACT_RE.sub("\n", story_file_text) if story_file_text else story_file_text
    return _first_park((("story file", scanned), ("entry", entry_text)))


# --- order overrides ---------------------------------------------------------


def inert_override_keys(
    override: Sequence[str] | None,
    statuses: Iterable[tuple[str, str]],
) -> tuple[str, ...]:
    """The keys of an ``order_overrides`` list that changes nothing (pure).

    A non-empty list whose every key is ``done`` in the station's feed, or
    absent from it, moves no story: ``dispatch_fleet.ticket_backlog`` leads
    with the listed keys that are startable, and a done or absent key never is
    (marshal Story 139.26: the ticket tree is the drain's only feed, and the
    v6 ``Deps:`` sort such a list switched off went with its fallback).
    Returns those keys (de-duplicated, in list order) when the WHOLE list is
    inert, and ``()`` for an empty list or one with any live key."""
    if not override:
        return ()
    status_by_key: dict[str, str] = {}
    for raw_key, raw_status in statuses:
        if isinstance(raw_key, str):
            status_by_key[raw_key] = str(raw_status).strip().lower()
    for key in override:
        status = status_by_key.get(key)
        if status is not None and status != DONE_STATUS:
            return ()
    return tuple(dict.fromkeys(override))


# --- deps readiness ----------------------------------------------------------


def unmet_deps(
    story: str,
    statuses: Iterable[tuple[str, str]],
    graph: Mapping[str, tuple[StoryKey, ...]],
) -> tuple[StoryKey, ...]:
    """The declared ``**Deps:**`` of ``story`` that are not ``done`` (pure).

    ``graph`` is feed story key -> declared dependency keys, the shape
    ``spec_deps.story_deps_from_epics`` produces and the parallel wave gates on
    (``spec_deps.ready_backlog``). A malformed ``story`` has no readable Deps."""
    try:
        feed = render_feed_key(normalize(story))
    except MalformedStoryKeyError:
        return ()
    done: set[StoryKey] = set()
    for raw_key, raw_status in statuses:
        if not isinstance(raw_key, str) or str(raw_status).strip().lower() != DONE_STATUS:
            continue
        try:
            done.add(normalize(raw_key))
        except MalformedStoryKeyError:
            continue
    return tuple(dep for dep in graph.get(feed, ()) if dep not in done)


def held_reason(
    story: str,
    statuses: Iterable[tuple[str, str]],
    graph: Mapping[str, tuple[StoryKey, ...]],
    wave: WaveBatch | None,
) -> str:
    """Why the parallel wave holds ``story`` out of this cycle (pure).

    The one wording ``factory drain --plan`` reports in its ``held`` rows and the
    cycle's own ``MRS-DRAIN-016`` repeats: unmet Deps first, then the wave's own
    refusal, else the story simply was not selected."""
    unmet = unmet_deps(story, statuses, graph)
    if unmet:
        return "declared Deps not all done: " + ", ".join(render_feed_key(dep) for dep in unmet)
    if wave is not None:
        for refused in wave.refused:
            if refused.story == story:
                return f"refused from the wave: {refused.reason}"
    return "not selected for this wave"
