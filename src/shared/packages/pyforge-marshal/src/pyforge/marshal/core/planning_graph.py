"""The ``planning-graph`` layer's pure half (Story 28.9,
SPEC-marshal-token-economy CAP-6/CAP-13).

This layer replaces a wholesale planning-document load with a bounded
graph query when Scribe's UNIFY-CAP-18 seam is available. From the cutover
(marshal Story 139.13, MARSHL-CAP-179 as amended) a retrieval
answers for one ticket, ``<station>:<epic>.<entry>``, whose sources are the
documents of the station's initiative folder; when the layer is off, the
grammar degrades, or ``scribe recall`` finds no grounded, non-stale answer
(CAP-13: stale nodes are excluded by scribe itself, so an ungrounded result
is the consumer-side stale signal), the session reads what v7's build reads
without it: the ticket's story file and its epic file. The fallback mode
keeps its name, ``epic-context-fallback``, which the build-auto override
names.

Pure -- no filesystem, no subprocess (AD-4). ``cli/context.py`` owns the
boundary I/O; ``adapters/scribe_cli.py`` owns the subprocess.
"""

from __future__ import annotations

import re
from collections.abc import Mapping
from dataclasses import dataclass
from fnmatch import fnmatchcase

from . import identity

__all__ = (
    "MODE_EPIC_CONTEXT_FALLBACK",
    "MODE_GRAPH",
    "NO_GROUNDED_ANSWER",
    "PLANNING_GRAPH_LAYER",
    "SCRIBE_RECALL_ARGV",
    "WHOLESALE_PLANNING_DOC_PATTERNS",
    "ParsedRecallAnswer",
    "build_routing_query",
    "story_key",
    "ticket_name",
    "estimate_tokens_saved",
    "is_wholesale_planning_doc",
    "layer_aggressiveness",
    "layer_enabled",
    "parse_recall_output",
    "RECALL_MODE_MEMORY",
    "RECALL_MODE_PLANNING",
    "render_scribe_recall_argv",
    "resolve_retrieval_mode",
)

#: The ``CONTEXT_LAYER_NAMES`` member this story makes load-bearing.
PLANNING_GRAPH_LAYER = "planning-graph"

#: Retrieval succeeded through the graph seam.
MODE_GRAPH = "graph"

#: The degradation target: the session reads the ticket's story file and its
#: epic file (marshal Story 139.13). The value is the name the build
#: skill's override (``_bmad/custom/bmad-agent-dev.toml``) reads, so it stays.
MODE_EPIC_CONTEXT_FALLBACK = "epic-context-fallback"

#: Scribe's explicit miss string (``cli.py::recall_cmd``).
NO_GROUNDED_ANSWER = "no grounded answer found"

#: The scribe CLI grammar marshal binds to for scoped retrieval.
SCRIBE_RECALL_ARGV: tuple[str, ...] = ("recall",)

#: Planning documents step-01 must never load wholesale when graph mode
#: succeeds. Matched case-insensitively against a basename -- v6's two
#: heaviest planning documents, the two named in CAP-6.
WHOLESALE_PLANNING_DOC_PATTERNS: tuple[str, ...] = ("*epic*", "*prd*")

#: Rough token budget for a successful graph answer vs loading both
#: wholesale docs (~111k tokens combined in the integration matrix).
_WHOLESALE_TOKEN_ESTIMATE = 111_000
_GRAPH_ANSWER_TOKEN_ESTIMATE = 1_500

_SOURCE_LINE = re.compile(r"^\[source:\s*(?P<citation>.+)\]\s*$")


@dataclass(frozen=True)
class ParsedRecallAnswer:
    """One ``scribe recall`` parse. ``grounded=False`` is the explicit miss
    -- never fabricated prose (AD-8), including when the only candidates
    were stale (CAP-13)."""

    grounded: bool
    text: str
    citation: str | None = None


def story_key(epic: str, story: str) -> identity.StoryKey:
    """Entry ``story`` of epic ``epic`` as the story key ``core/identity.py`` owns (AD-23): the ticket tree's entry
    ids name a sibling through ``identity.sibling_key``. ``epic`` is a run of digits (``valid_epic``)."""
    return identity.sibling_key(identity.StoryKey(epic=int(epic), seq=0), story)


def ticket_name(*, station: str, epic: str, story: str | None = None) -> str:
    """The ticket a retrieval answers for: identity's ``<station>:<epic>.<entry>``, or ``<station>:<epic>`` for an
    epic alone (``station`` in its short form)."""
    if story:
        return identity.render_ticket_key(identity.TicketKey(station=station, key=story_key(epic, story)))
    return f"{station}:{int(epic)}"


def build_routing_query(*, project_slug: str, ticket: str) -> str:
    """Natural-language query for one ticket's scoped planning context.

    Deliberately names the ticket and the project so a lexical recall over
    the compiled graph can bind to the right slice without marshal
    importing graph internals."""
    return f"Ticket {ticket} planning context requirements constraints for {project_slug}"


RECALL_MODE_PLANNING = "planning"
RECALL_MODE_MEMORY = "memory"
_ALLOWED_RECALL_MODES = frozenset({RECALL_MODE_PLANNING, RECALL_MODE_MEMORY})


def render_scribe_recall_argv(
    binary_path: str,
    query: str,
    *,
    scope: str | None = None,
    mode: str = RECALL_MODE_PLANNING,
) -> tuple[str, ...]:
    """The one place the recall grammar's argv is spelled.

    ``scope`` (Story 28.27, live incident 2026-09-10): binds ``--scope
    <project_slug>`` so scribe's own lexical/semantic candidate filtering
    excludes other projects' citations before scoring -- without it, a
    generic-vocabulary query naming a project slug can still be outscored
    by another project's more lexically-dense document (``pyforge`` alone
    matches every project; the slug's own discriminating suffix is one
    token among several). Always passed when the caller has a resolved
    project slug -- ``run_context_retrieve`` never calls this unscoped.
    Story 12.1: never pass ``--kind``; inherit scribe's default bag.
    Story 18.1: default ``--mode planning`` so retrieve does not compete
    with memory and commits. Story 47.1: dev-pass feedback uses
    ``--mode memory`` with no ``--scope`` (team memory is repo-wide)."""
    if mode not in _ALLOWED_RECALL_MODES:
        msg = f"unrecognized scribe recall mode {mode!r} (allowed: {sorted(_ALLOWED_RECALL_MODES)!r})"
        raise ValueError(msg)
    argv = (binary_path, *SCRIBE_RECALL_ARGV, query, "--mode", mode)
    if scope:
        argv = (*argv, "--scope", scope)
    return argv


def parse_recall_output(text: str) -> ParsedRecallAnswer:
    """Scribe's ``recall`` stdout: answer body plus optional ``[source: …]``
    line, or the explicit miss string -- ``None``-safe on empty input."""
    stripped = text.strip()
    if not stripped:
        return ParsedRecallAnswer(grounded=False, text=NO_GROUNDED_ANSWER, citation=None)
    lines = [line.rstrip() for line in stripped.splitlines()]
    while lines and not lines[-1].strip():
        lines.pop()
    if not lines:
        return ParsedRecallAnswer(grounded=False, text=NO_GROUNDED_ANSWER, citation=None)
    if len(lines) == 1 and lines[0].strip() == NO_GROUNDED_ANSWER:
        return ParsedRecallAnswer(grounded=False, text=NO_GROUNDED_ANSWER, citation=None)
    citation: str | None = None
    body_lines = lines
    source_match = _SOURCE_LINE.match(lines[-1].strip())
    if source_match is not None:
        citation = source_match.group("citation").strip()
        body_lines = lines[:-1]
    body = "\n".join(body_lines).strip()
    if not body:
        return ParsedRecallAnswer(grounded=False, text=NO_GROUNDED_ANSWER, citation=citation)
    return ParsedRecallAnswer(grounded=True, text=body, citation=citation)


def is_wholesale_planning_doc(path: str) -> bool:
    """Whether ``path`` names a wholesale planning document (basename match).

    Used by tests and telemetry to assert step-01 never touched these when
    graph mode succeeded."""
    basename = path.rsplit("/", 1)[-1].lower()
    return any(fnmatchcase(basename, pattern.lower()) for pattern in WHOLESALE_PLANNING_DOC_PATTERNS)


def resolve_retrieval_mode(
    *,
    layer_enabled: bool,
    recall_ok: bool,
    grounded: bool,
) -> str:
    """Which context path step-01 should take.

    Graph mode requires all three: layer on, grammar answered, grounded hit.
    Every other shape degrades to the ticket's story and epic files."""
    if layer_enabled and recall_ok and grounded:
        return MODE_GRAPH
    return MODE_EPIC_CONTEXT_FALLBACK


def estimate_tokens_saved(*, mode: str) -> int | None:
    """Conservative savings estimate when graph mode succeeded.

    Returns ``None`` for fallback mode -- no savings to meter."""
    if mode != MODE_GRAPH:
        return None
    return max(0, _WHOLESALE_TOKEN_ESTIMATE - _GRAPH_ANSWER_TOKEN_ESTIMATE)


def layer_enabled(layer: Mapping[str, object] | None) -> bool:
    """Whether the declared ``planning-graph`` layer is on."""
    return bool((layer or {}).get("enabled", False))


def layer_aggressiveness(layer: Mapping[str, object] | None) -> str | None:
    """The declared aggressiveness rung, or ``None`` when omitted."""
    value = (layer or {}).get("aggressiveness")
    return value if isinstance(value, str) else None
