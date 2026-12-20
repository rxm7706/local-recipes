"""The ``derived-context`` layer's pure half (Story 28.8,
SPEC-marshal-token-economy CAP-5; marshal Story 139.13,
MARSHL-CAP-178 as amended 2026-12-06).

Under v6 this module declared two derived artifacts for an epic -- the
``epic-<N>-context.md`` distill and the previous-story continuity distill --
with their sources taken from a listing of the project's
``planning-artifacts/`` folder, and mapped Scribe's ``index refresh`` answer
back onto them, so ``bmad-build-auto``'s step 1 recompiled a distill only
when its sources moved.

**From the cutover the layer declares nothing.** v7's build reads the
ticket's story file, its epic file and the plans of its prerequisites; it
compiles no epic-context distill and keeps no previous-story extract, so
there is nothing left to keep fresh. ``marshal context refresh`` reports
``MODE_NONE_DECLARED`` and exits 0, writes no manifest and starts no scribe
process; a policy that turns the layer on is a WARN finding naming that,
never an error (``cli/context.py``). The declaration over the v6 listing and
its freshness mapping are gone.

What stays: the layer's name and its two reads (``layer_enabled``,
``layer_aggressiveness``), which the policy, the bundle and the advisory
resolve; ``DerivedArtifactDeclaration`` and ``manifest_payload``, the shape
``core/context_bundle.py`` hashes (now with no declaration in it); the scribe
``index refresh --declare`` grammar ``adapters/scribe_cli.py`` binds; and the
Tier-3 paths of the two distills, which doctor's Tier-3 table
(``pyforge.doctor.sources.factory``) cites as marshal's writers.

Pure -- no filesystem, no ``os``, no subprocess (AD-4).
"""

from __future__ import annotations

import re
from collections.abc import Mapping, Sequence
from dataclasses import dataclass

__all__ = (
    "DERIVED_CONTEXT_LAYER",
    "MODE_NONE_DECLARED",
    "SCRIBE_DECLARE_OPTION",
    "SCRIBE_REFRESH_ARGV",
    "DerivedArtifactDeclaration",
    "continuity_output_relpath",
    "epic_context_output_relpath",
    "implementation_artifacts_relpath",
    "layer_aggressiveness",
    "layer_enabled",
    "manifest_payload",
    "parse_refresh_report",
    "render_scribe_refresh_argv",
    "valid_epic",
)

#: The ``CONTEXT_LAYER_NAMES`` member (``core/policy.py``) this story makes
#: load-bearing. Spelled here rather than imported as a bare index so a
#: reader of this module sees which of the five layers it implements; the
#: binding to the closed vocabulary is asserted by this story's own tests.
DERIVED_CONTEXT_LAYER = "derived-context"

#: The one mode ``marshal context refresh`` reports from the cutover: v7's
#: build reads no distill, so no derived artifact is declared, whatever the
#: layer's flag says (MARSHL-CAP-178 as amended).
MODE_NONE_DECLARED = "none-declared"

#: The scribe CLI grammar marshal binds to, in ONE place (pyforge-scribe
#: SKILL.md, "Index" section). ``--declare`` hands the engine a caller's
#: own ``DerivedArtifact`` registrations instead of scribe's own two: the
#: generic "declare sources -> derived artifact" surface scribe Story 6.2
#: exposed and whose Design Notes name marshal Story 28.8 as its next
#: consumer. ``adapters/scribe_cli.py`` reports a scribe that does not
#: accept it as an ordinary layer degradation, never a crash.
SCRIBE_REFRESH_ARGV: tuple[str, ...] = ("index", "refresh")
SCRIBE_DECLARE_OPTION = "--declare"

#: An epic identifier is the plain integer the skill's own "Identify the
#: epic number {epic_num}" step resolves. Anything else is a caller error
#: rather than a source set -- it would interpolate into an artifact name
#: and a glob.
_EPIC_PATTERN = re.compile(r"[0-9]+")

#: Scribe's own reported output grammar (``cli.py::index_refresh``):
#: ``refreshed: <names>; skipped (unchanged): <names> -> <index path>``.
#: The trailing ``-> path`` is optional here so the off-mode line (which
#: has none) parses through the same expression.
_REPORT_PATTERN = re.compile(
    r"refreshed:\s*(?P<refreshed>.*?);\s*"
    r"skipped\s*\(unchanged\):\s*(?P<skipped>.*?)\s*(?:->.*)?$"
)

#: Scribe prints this for an empty side of the report line.
_EMPTY_LIST_TOKEN = "(none)"

#: A refreshed entry may carry a per-artifact count in parentheses
#: (``graphify-ingest (1 node(s))``) -- marshal's declarations carry none,
#: but the grammar allows it, so the suffix is stripped rather than
#: producing a name no declaration can match.
_COUNT_SUFFIX = re.compile(r"\s*\(.*\)\s*$")


@dataclass(frozen=True)
class DerivedArtifactDeclaration:
    """One "these sources -> this derived artifact" registration.

    ``name`` is the identity the scribe extra fingerprints against, so it
    must be stable across iterations (it is derived from the project slug
    and epic, never from a timestamp or a run id). ``sources`` are
    repo-relative POSIX paths, sorted, and may name a file that does not
    exist -- the extra's own source signature records an absent path as
    absent, so a DELETED planning document still changes the signature
    instead of silently vanishing. ``output`` is the derived file this
    artifact produces, or ``None`` for a distill that is loaded into a
    session's context rather than written (the continuity distill)."""

    name: str
    sources: tuple[str, ...]
    output: str | None = None


def valid_epic(epic: object) -> bool:
    """Whether ``epic`` is usable as an epic identifier -- a plain,
    non-empty run of digits. Checked before it is interpolated into an
    artifact name or a glob."""
    return isinstance(epic, str) and _EPIC_PATTERN.fullmatch(epic) is not None


def implementation_artifacts_relpath(project_slug: str) -> str:
    """The project's Tier-3 implementation-artifacts directory, repo-relative
    (``core/recall_feedback.py`` writes its cache there)."""
    return f"_bmad-output/projects/{project_slug}/implementation-artifacts"


def epic_context_output_relpath(project_slug: str, epic: str) -> str:
    """Where v6's build wrote an epic's context distill, in the Tier-3
    folder. v7's build writes none (marshal Story 139.13); the path stays
    because doctor's Tier-3 table names this function as its writer."""
    return f"{implementation_artifacts_relpath(project_slug)}/epic-{epic}-context.md"


def continuity_output_relpath(project_slug: str, epic: str) -> str:
    """Where an enabled v6 layer kept the previous-story continuity extract,
    beside the epic-context distill. Nothing writes it from the cutover
    (marshal Story 139.13); kept for doctor's Tier-3 table, as above."""
    return f"{implementation_artifacts_relpath(project_slug)}/epic-{epic}-continuity.md"


def manifest_payload(
    declarations: Sequence[DerivedArtifactDeclaration],
) -> dict[str, object]:
    """The JSON body marshal hands the scribe grammar's ``--declare``.

    Plain, JSON-safe data only, sorted by artifact name: the manifest is
    written on every invocation, and an unstable ordering would churn a
    file for no reason. ``output`` is carried through as ``null`` for the
    continuity distill rather than omitted, so every entry has the same
    key set."""
    return {
        "artifacts": [
            {
                "name": declaration.name,
                "sources": list(declaration.sources),
                "output": declaration.output,
            }
            for declaration in sorted(declarations, key=lambda item: item.name)
        ]
    }


def render_scribe_refresh_argv(binary_path: str, manifest_path: str) -> tuple[str, ...]:
    """The one place the scribe grammar's argv is spelled."""
    return (binary_path, *SCRIBE_REFRESH_ARGV, SCRIBE_DECLARE_OPTION, manifest_path)


def parse_refresh_report(text: str) -> tuple[tuple[str, ...], tuple[str, ...]] | None:
    """Scribe's ``refreshed: ...; skipped (unchanged): ...`` report line,
    split into the two name tuples -- ``None`` when no such line is
    present.

    Reads the LAST matching line, not the first: the grammar emits
    ``warning: ...`` lines to stderr but a caller may hand this combined
    output, and a future scribe that prints a preamble must not shadow the
    real report."""
    match = None
    for line in text.splitlines():
        candidate = _REPORT_PATTERN.search(line.strip())
        if candidate is not None:
            match = candidate
    if match is None:
        return None
    return (
        _split_names(match.group("refreshed")),
        _split_names(match.group("skipped")),
    )


def _split_names(segment: str) -> tuple[str, ...]:
    stripped = segment.strip()
    if not stripped or stripped == _EMPTY_LIST_TOKEN:
        return ()
    names = []
    for chunk in stripped.split(","):
        name = _COUNT_SUFFIX.sub("", chunk.strip()).strip()
        if name and name != _EMPTY_LIST_TOKEN:
            names.append(name)
    return tuple(names)


def layer_enabled(layer: Mapping[str, object] | None) -> bool:
    """Whether the declared ``derived-context`` layer is on. ``None`` (no
    layer resolved at all) reads as off -- the same "layer absent = off"
    rule ``policy.resolve_context_layers`` composes, never re-derived."""
    return bool((layer or {}).get("enabled", False))


def layer_aggressiveness(layer: Mapping[str, object] | None) -> str | None:
    """The declared aggressiveness rung, or ``None`` when the layer
    declares none. This story shapes and reports it; CAP-8's graduated
    ladder is the story that escalates it."""
    value = (layer or {}).get("aggressiveness")
    return value if isinstance(value, str) else None
