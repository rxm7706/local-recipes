"""``marshal context`` (Story 28.8, SPEC-marshal-token-economy CAP-5) --
the ``[context]`` layers' operator- and skill-facing surface.

``refresh`` answered, under v6, whether an epic's derived planning context
(the ``epic-<N>-context.md`` distill and the previous-story continuity
distill) was still valid. From the cutover (marshal Story 139.13,
MARSHL-CAP-178 as amended) v7's build reads the ticket's story
file, its epic file and the plans of its prerequisites and compiles no
distill, so ``refresh`` declares no artifact: it reports
``mode=none-declared`` and exits 0, reads no planning document, writes no
manifest and starts no scribe process. A policy that turns the
``derived-context`` layer on is one WARN ``MRS-CTX-002`` saying the layer has
nothing left to keep -- a finding, never an error.

``retrieve`` (Story 28.9; CAP-179 as amended) answers for one ticket,
``<station>:<epic>.<entry>``, whose sources are the documents of the station's
initiative folder (``pyforge.core.planning_store.initiative_dir``). With the
layer off or the seam degraded, its fallback names what v7's build reads
without it: the ticket's story file and its epic file, as the ticket tree
joins them (``pyforge.core.ticket_tree.read_statuses``, no process).

Story 46.1
(MARSHL-CAP-192) adds ``bootstrap`` and ``pack`` -- a bare
clone fetches or rebuilds the shared substrate, and a producer writes the
deterministic pair it fetches. Both live in ``cli/context_bootstrap.py``;
this module only registers them; their members are the structure graph and
scribe's files under ``.claude/data/pyforge-scribe/``, never a planning-store
path, so the ticket tree changes nothing in them. Story 46.2
(MARSHL-CAP-192) adds ``bundle`` -- the canonical,
digest-pinned context bundle extending Story 28.8's declaration half
(``core/context_bundle.py``): no scribe subprocess, so two harnesses on the
same commit produce byte-identical bundles deterministically. From Story
139.13 it takes the station's initiative folder through
``pyforge.core.planning_store`` and carries the empty declaration ``refresh``
makes.

Story 46.6 (MARSHL-CAP-193, fold-remint of spec-marshal-
token-economy CAP-20) adds ``advisory`` -- a persistence advisory naming
which declared-active ``[context]`` layers have lapsed (a kit item gone
``MISSING``/``STALE`` -- ``UNAVAILABLE`` is deliberately excluded, see
``_lapsed_layer_findings`` -- or an enabled derived-context/planning-graph
layer whose ``scribe`` binary no longer resolves on PATH), so an
interactive session's silent savings do not silently stop. Never
blocks: an unresolvable session, or a session where every declared-active
layer still resolves, both emit no findings and write no journal entry.
When something has lapsed, exactly one ``Phase.OBSERVATION`` journal entry
is appended naming every lapsed layer, under a fresh ``session-advisories/
<run_id>/`` run directory -- a sibling of, never inside, ``dispatch-runs/``,
so every existing dispatch-run reader (``core/layer_savings_sources.py``,
``cli/status.py``) stays unaffected.
"""

from __future__ import annotations

import argparse
import json
import os
import secrets
from datetime import datetime, timezone
from pathlib import Path

from pyforge.core import planning_store, ticket_tree
from pyforge.core.process import PosixProcess
from pyforge.core.roster import STATIONS, long_form

from ..adapters.fs_local import FsError, LocalFs
from ..adapters.scribe_cli import ScribeCli
from ..core import context_bundle
from ..core import derived_context as derived
from ..core import planning_graph as planning
from ..core.identity import MalformedStoryKeyError, StoryKey, normalize
from ..core.journal import JournalEntryId, Phase, build_entry, mint_run_id, prepare_for_write
from ..core.model import Finding, Severity, build_envelope
from ..core.policy import is_valid_project_slug
from ..core.verdict import compute_verdict, exit_code_for
from ..ports.fs import FsPort
from ..seed.detect.kit import KitStatus, kit_checks
from .config import _suppress_downstream_pipe_close, repo_root
from .context_bootstrap import add_substrate_parsers
from .seed import _resolve_project_slug, resolve_context_layers

#: The request could not be resolved at all (malformed slug or epic, or a
#: station with no initiative folder). UNEVALUABLE.
_MRS_CTX_UNEVALUABLE = "MRS-CTX-001"
#: The ``derived-context`` layer is declared on, and it has nothing to keep
#: (marshal Story 139.13). WARN, never blocking.
_MRS_CTX_DEGRADED = "MRS-CTX-002"
#: Planning-graph retrieval degraded (Story 28.9). WARN, never blocking.
_MRS_PLAN_DEGRADED = "MRS-PLAN-001"
#: A declared-active [context] layer's instrument/binary no longer resolves
#: (Story 46.6, MARSHL-CAP-193). WARN, never blocking.
_MRS_CTX_LAPSED = "MRS-CTX-009"

#: Story 46.6's Tier-3 run directory -- a SIBLING of `core/dispatch.py`'s
#: `_DISPATCH_RUNS_DIRNAME` ("dispatch-runs"), never that same dirname.
#: Deliberately not reused from `core/dispatch.py` (Design Notes): a
#: provably-disjoint glob target keeps a synthetic advisory run invisible to
#: every reader that globs `dispatch-runs/*/journal.jsonl` specifically
#: (`core/layer_savings_sources.py`, `cli/status.py`) by construction,
#: rather than by auditing every present and future reader for tolerance of
#: a run with no `dispatch-launch` entry.
_SESSION_ADVISORIES_DIRNAME = "session-advisories"
# CAP-4: loop-home FILE read -- marshal's own file: the journal marshal writes in its own run dir, not bmad-loop run state
_ADVISORY_JOURNAL_FILENAME = "journal.jsonl"

#: Story 46.6 review triage fix 2 -- the distinguishing marker `data`
#: carries when findings exist but there is no usable project slug to mint
#: a run under (no `--project`, no `BMAD_ACTIVE_PROJECT`): a common state, and repo-default `[context]` layers can
#: still produce real findings in it, so a silent `journal: null` would be
#: indistinguishable from "nothing lapsed".
_NO_ACTIVE_PROJECT_REASON = "no active project; findings not journaled"


def add_context_subparser(subparsers: argparse._SubParsersAction) -> None:
    """Register ``context`` with its nested ``refresh``, ``retrieve``,
    ``bundle``, ``advisory``, ``bootstrap`` and ``pack`` actions."""
    parser = subparsers.add_parser(
        "context",
        help=(
            "Derived planning-context freshness for the declared [context] "
            "pipeline (SPEC-marshal-token-economy CAP-5; Story 28.8)."
        ),
        description=(
            "The [context] layers on the ticket tree. `refresh` reports that "
            "no derived artifact is declared (v7's build compiles no epic "
            "distill); `retrieve` answers for one ticket <station>:<epic>.<entry> "
            "from the station's initiative folder; `bundle` hashes the resolved "
            "layer config; `advisory` names lapsed layers. `bootstrap` / `pack` "
            "(Story 46.1) fetch-or-rebuild the shared substrate into a bare "
            "clone and write the pair it fetches."
        ),
    )
    context_sub = parser.add_subparsers(dest="context_command", required=True)
    refresh = context_sub.add_parser(
        "refresh",
        help="Report the derived-context layer for one epic: no artifact is declared.",
        description=(
            "Resolves the declared [context] derived-context layer and reports "
            "mode none-declared: v7's build reads the ticket's story file, its "
            "epic file and its prerequisites' plans and compiles no distill, "
            "so nothing is declared, no manifest is written and no scribe "
            "process starts. A layer declared on is a WARN finding, never an "
            "error; the exit code stays inside marshal's frozen domain."
        ),
    )
    refresh.add_argument(
        "--project",
        default=None,
        metavar="SLUG",
        help="Project slug (default: BMAD_ACTIVE_PROJECT).",
    )
    refresh.add_argument(
        "--epic",
        required=True,
        metavar="N",
        help="Epic number whose derived context is being checked.",
    )
    refresh.add_argument(
        "--root",
        default=None,
        metavar="PATH",
        help=("Repo root to operate on (default: this checkout). Fixtures pass an isolated tree; live runs omit this."),
    )
    refresh.add_argument(
        "--format",
        choices=("text", "json"),
        default="text",
        help="Output format (default: text).",
    )
    refresh.set_defaults(handler=run_context_refresh)

    retrieve = context_sub.add_parser(
        "retrieve",
        help="Retrieve scoped planning context for one ticket (Story 28.9).",
        description=(
            "The planning-graph layer: answer for the ticket "
            "<station>:<epic>.<entry> with a bounded graph query over the "
            "station's initiative folder when Scribe's recall grammar is "
            "available, or report epic-context-fallback, naming the ticket's "
            "story file and its epic file for the session to read. The "
            "ticket's plan is never substituted -- retrieval scopes planning "
            "context only."
        ),
    )
    retrieve.add_argument(
        "--project",
        default=None,
        metavar="SLUG",
        help="Project slug (default: BMAD_ACTIVE_PROJECT).",
    )
    retrieve.add_argument(
        "--epic",
        required=True,
        metavar="N",
        help="Epic number of the ticket whose planning context is being retrieved.",
    )
    retrieve.add_argument(
        "--story",
        default=None,
        metavar="M",
        help="Optional entry number within the epic: the ticket <station>:<epic>.<entry>.",
    )
    retrieve.add_argument(
        "--root",
        default=None,
        metavar="PATH",
        help=("Repo root to operate on (default: this checkout). Fixtures pass an isolated tree; live runs omit this."),
    )
    retrieve.add_argument(
        "--format",
        choices=("text", "json"),
        default="text",
        help="Output format (default: text).",
    )
    retrieve.set_defaults(handler=run_context_retrieve)

    bundle = context_sub.add_parser(
        "bundle",
        help="Assemble the canonical, digest-pinned context bundle for one epic (Story 46.2).",
        description=(
            "Assembles the declared derived-context artifacts (none from the "
            "cutover) plus the resolved derived-context/planning-graph layer "
            "config for a station whose initiative folder exists into one "
            "canonical, JSON-safe bundle, sha256-hashed over its sorted-key "
            "serialization. No scribe subprocess: two harnesses on the same "
            "commit produce byte-identical bundles deterministically. "
            "`--expect-digest` compares against a prior harness's recorded "
            "digest; a mismatch is a named MRS-CTX-008 WARN finding, never "
            "silent."
        ),
    )
    bundle.add_argument(
        "--project",
        default=None,
        metavar="SLUG",
        help="Project slug (default: BMAD_ACTIVE_PROJECT).",
    )
    bundle.add_argument(
        "--epic",
        required=True,
        metavar="N",
        help="Epic number whose context bundle is being assembled.",
    )
    bundle.add_argument(
        "--root",
        default=None,
        metavar="PATH",
        help=("Repo root to operate on (default: this checkout). Fixtures pass an isolated tree; live runs omit this."),
    )
    bundle.add_argument(
        "--expect-digest",
        default=None,
        metavar="SHA256",
        help="A prior harness's recorded bundle digest to compare against (optional).",
    )
    bundle.add_argument(
        "--format",
        choices=("text", "json"),
        default="text",
        help="Output format (default: text).",
    )
    bundle.set_defaults(handler=run_context_bundle)

    advisory = context_sub.add_parser(
        "advisory",
        help="Persistence advisory: which declared-active [context] layers have lapsed (Story 46.6).",
        description=(
            "Scans every declared-active [context] layer for whether it is "
            "still resolvable -- a kit item (output/wire/structure-graph) "
            "gone MISSING/STALE (UNAVAILABLE is deliberately excluded), or "
            "an enabled derived-context/planning-graph layer whose scribe "
            "binary no longer resolves on "
            "PATH. Emits one MRS-CTX-009 WARN finding per lapsed layer and "
            "appends exactly one Phase.OBSERVATION journal entry naming "
            "every lapsed layer, so a session's silent savings do not "
            "silently stop. Never blocks: an unresolvable session, or a "
            "session where every declared-active layer still resolves, both "
            "emit no findings and write no journal entry."
        ),
    )
    advisory.add_argument(
        "--project",
        default=None,
        metavar="SLUG",
        help="Project slug (default: BMAD_ACTIVE_PROJECT).",
    )
    advisory.add_argument(
        "--root",
        default=None,
        metavar="PATH",
        help=("Repo root to operate on (default: this checkout). Fixtures pass an isolated tree; live runs omit this."),
    )
    advisory.add_argument(
        "--format",
        choices=("text", "json"),
        default="text",
        help="Output format (default: text).",
    )
    advisory.set_defaults(handler=run_context_advisory)

    # Story 46.1 (MARSHL-CAP-192): the substrate bootstrap and
    # its producer, owned by cli/context_bootstrap.py.
    add_substrate_parsers(context_sub)


def run_context_refresh(args: argparse.Namespace) -> int:
    """CLI entry for ``marshal context refresh``: the ``none-declared`` mode,
    whatever the layer says (marshal Story 139.13). Reads no planning
    document, writes no manifest, starts no scribe process; a layer declared
    on is one WARN finding, so the exit code is 0 either way."""
    findings: list[Finding] = []
    root = Path(args.root).resolve() if args.root else repo_root()
    epic = str(args.epic).strip()

    layers = resolve_context_layers(root, args.project)
    layer = layers.get(derived.DERIVED_CONTEXT_LAYER)
    enabled = derived.layer_enabled(layer)
    data: dict[str, object] = {
        "epic": epic,
        "layer": {
            "name": derived.DERIVED_CONTEXT_LAYER,
            "enabled": enabled,
            "aggressiveness": derived.layer_aggressiveness(layer),
        },
        "mode": derived.MODE_NONE_DECLARED,
        "artifacts": [],
    }
    if enabled:
        findings.append(
            Finding(
                code=_MRS_CTX_DEGRADED,
                severity=Severity.WARN,
                message=(
                    f"the {derived.DERIVED_CONTEXT_LAYER} layer is declared on, but no artifact is declared: "
                    "v7's build reads the ticket's story file, its epic file and the plans of its "
                    "prerequisites and compiles no epic-context or continuity distill, so the layer has "
                    f"nothing to keep; declare [context.{derived.DERIVED_CONTEXT_LAYER}] enabled = false"
                ),
                path=str(root),
            )
        )
    return _emit(args, findings, data)


def _station_short(slug: str) -> str | None:
    """The roster station ``slug`` names, in its short form (``pyforge-marshal`` or ``marshal`` is ``marshal``),
    else ``None``."""
    return next((station for station in STATIONS if slug in (station, long_form(station))), None)


def _repo_relative(root: Path, path: Path) -> str:
    try:
        return path.resolve().relative_to(root).as_posix()
    except ValueError:
        return path.as_posix()


def _row_key(ref: str) -> StoryKey | None:
    """A ticket row's reference as identity's story key; ``None`` for one that is no story key."""
    try:
        return normalize(ref)
    except MalformedStoryKeyError:
        return None


def _ticket_reads(root: Path, slug: str, epic: str, story: str | None) -> list[str]:
    """What v7's build reads for the ticket without the graph: its story file (or, with none yet, its plan) and its
    epic file, repo-relative, as the ticket tree joins them; for an epic alone, its epic file. Starts no process
    (``pyforge.core.ticket_tree.read_statuses``); an unreadable tree reads as nothing found."""
    try:
        rows = ticket_tree.read_statuses(root, slug)
    except ticket_tree.TicketTreeError, planning_store.PlanningStoreError:
        return []
    keyed = [(key, row) for row in rows if (key := _row_key(row.ref)) is not None]
    reads: list[str] = []
    if story is not None:
        wanted = planning.story_key(epic, story)
        row = next((row for key, row in keyed if key == wanted), None)
        own = (row.story or row.plan) if row is not None else None
        if own is not None:
            reads.append(_repo_relative(root, root / own))
    homes = [(row.story or row.plan) for key, row in keyed if key.epic == int(epic)]
    home = next((path for path in homes if path is not None), None)
    if home is not None:
        folder = (root / home).parent.parent
        epic_file = folder / f"{folder.name}.md"
        if epic_file.is_file():
            reads.append(_repo_relative(root, epic_file))
    return reads


def run_context_retrieve(args: argparse.Namespace, *, scribe: ScribeCli | None = None) -> int:
    """CLI entry for ``marshal context retrieve``: answers for the ticket ``<station>:<epic>.<entry>`` (or the epic
    alone without ``--story``) from the station's initiative folder (marshal Story 139.13). ``scribe`` is an injection
    seam so tests drive the grammar without a real install."""
    findings: list[Finding] = []
    root = Path(args.root).resolve() if args.root else repo_root()
    epic = str(args.epic).strip()
    story = str(args.story).strip() if args.story else None

    layers = resolve_context_layers(root, args.project)
    layer = layers.get(planning.PLANNING_GRAPH_LAYER)
    enabled = planning.layer_enabled(layer)
    slug = _resolve_project_slug(root, args.project)
    station = _station_short(slug)
    resolvable = station is not None and derived.valid_epic(epic) and (story is None or derived.valid_epic(story))
    ticket = planning.ticket_name(station=station, epic=epic, story=story) if resolvable and station else None
    data: dict[str, object] = {
        "epic": epic,
        "story": story,
        "ticket": ticket,
        "layer": {
            "name": planning.PLANNING_GRAPH_LAYER,
            "enabled": enabled,
            "aggressiveness": planning.layer_aggressiveness(layer),
        },
        "mode": planning.MODE_EPIC_CONTEXT_FALLBACK,
        "grounded": False,
        "text": None,
        "citation": None,
        "fallback": (
            {"ticket": ticket, "reads": _ticket_reads(root, slug, epic, story)} if ticket is not None else None
        ),
        "tokens_saved": None,
        "contract_note": (
            "The ticket's plan and acceptance criteria must still be read "
            "verbatim -- retrieval scopes planning context only."
        ),
    }

    if not enabled:
        return _emit_retrieve(args, findings, data)

    if ticket is None or not planning_store.initiative_dir(root, slug).is_dir():
        findings.append(
            Finding(
                code=_MRS_CTX_UNEVALUABLE,
                severity=Severity.ERROR,
                message=(
                    f"cannot retrieve planning context for project {slug!r} "
                    f"epic {epic!r} story {story!r} -- a station with an initiative "
                    "folder and a plain epic (and entry) number are required; the "
                    "session reads the ticket's story and epic files"
                ),
                path=str(root),
            )
        )
        return _emit_retrieve(args, findings, data)

    data["project"] = slug
    query = planning.build_routing_query(project_slug=slug, ticket=ticket)
    data["query"] = query

    outcome = (scribe if scribe is not None else ScribeCli()).recall(repo_root=root, query=query, scope=slug)
    if not outcome.ok:
        findings.append(
            Finding(
                code=_MRS_PLAN_DEGRADED,
                severity=Severity.WARN,
                message=str(outcome.reason),
                path=str(root),
            )
        )
        return _emit_retrieve(args, findings, data)

    mode = planning.resolve_retrieval_mode(layer_enabled=True, recall_ok=True, grounded=outcome.grounded)
    data["mode"] = mode
    data["grounded"] = outcome.grounded
    if outcome.grounded:
        data["text"] = outcome.text
        data["citation"] = outcome.citation
        data["tokens_saved"] = planning.estimate_tokens_saved(mode=mode)
    else:
        findings.append(
            Finding(
                code=_MRS_PLAN_DEGRADED,
                severity=Severity.WARN,
                message=(
                    "scribe recall returned no grounded answer (including "
                    "when the only candidates were stale) -- the session reads "
                    "the ticket's story and epic files"
                ),
                path=str(root),
            )
        )
    return _emit_retrieve(args, findings, data)


def _emit_retrieve(args: argparse.Namespace, findings: list[Finding], data: dict[str, object]) -> int:
    verdict = compute_verdict(findings)
    envelope = build_envelope(
        command="context retrieve",
        verdict=verdict,
        data=data,
        findings=tuple(findings),
    )
    try:
        if args.format == "json":
            print(
                json.dumps(envelope.to_json_dict(), indent=2, sort_keys=True),
                flush=True,
            )
        else:
            _print_retrieve_text(data, findings, envelope.verdict)
    except OSError:
        _suppress_downstream_pipe_close()
    return exit_code_for(envelope.verdict)


def _print_retrieve_text(data: dict[str, object], findings: list[Finding], verdict: object) -> None:
    layer = data.get("layer") or {}
    print(
        f"context retrieve epic={data.get('epic')} story={data.get('story')} "
        f"ticket={data.get('ticket')} "
        f"layer={planning.PLANNING_GRAPH_LAYER} "
        f"enabled={layer.get('enabled') if isinstance(layer, dict) else None} "
        f"mode={data.get('mode')} grounded={data.get('grounded')} "
        f"verdict={verdict}"
    )
    if data.get("mode") == planning.MODE_GRAPH and data.get("text"):
        print("context:")
        print(data["text"])
        if data.get("citation"):
            print(f"[source: {data['citation']}]")
    elif isinstance(fallback := data.get("fallback"), dict):
        print(f"fallback: the session reads ticket {fallback.get('ticket')}'s story and epic files")
        for path in fallback.get("reads") or []:
            print(f"reads: {path}")
    if data.get("tokens_saved") is not None:
        print(f"tokens_saved: {data['tokens_saved']}")
    for finding in findings:
        print(f"{finding.code} {finding.severity.value}: {finding.message}")


def _resolvable(slug: str, epic: str) -> bool:
    """Whether a declaration can be built at all. The slug check is
    ``core/policy.py``'s own single-path-segment rule (the SAME one every
    other command applies before interpolating a slug into a path); the
    epic check is ``core/derived_context.py``'s."""
    return bool(slug) and is_valid_project_slug(slug) and derived.valid_epic(epic)


def _emit(args: argparse.Namespace, findings: list[Finding], data: dict[str, object]) -> int:
    verdict = compute_verdict(findings)
    envelope = build_envelope(
        command="context refresh",
        verdict=verdict,
        data=data,
        findings=tuple(findings),
    )
    try:
        if args.format == "json":
            print(
                json.dumps(envelope.to_json_dict(), indent=2, sort_keys=True),
                flush=True,
            )
        else:
            _print_text(data, findings, envelope.verdict)
    except OSError:
        _suppress_downstream_pipe_close()
    return exit_code_for(envelope.verdict)


def _print_text(data: dict[str, object], findings: list[Finding], verdict: object) -> None:
    layer = data.get("layer") or {}
    print(
        f"context refresh epic={data.get('epic')} "
        f"layer={derived.DERIVED_CONTEXT_LAYER} "
        f"enabled={layer.get('enabled') if isinstance(layer, dict) else None} "
        f"mode={data.get('mode')} verdict={verdict}"
    )
    artifacts = data.get("artifacts")
    if isinstance(artifacts, list) and artifacts:
        print("artifacts:")
        for artifact in artifacts:
            if not isinstance(artifact, dict):
                continue
            print(
                f"  - {artifact.get('state')}: {artifact.get('name')} "
                f"({len(artifact.get('sources') or [])} declared source(s))"
            )
    for finding in findings:
        print(f"{finding.code} {finding.severity.value}: {finding.message}")


def run_context_bundle(args: argparse.Namespace) -> int:
    """CLI entry for ``marshal context bundle`` (Story 46.2, spec-pyforge-
    marshal CAP-192). Assembles the canonical, digest-pinned context bundle
    for one epic from already-declared, already-resolved data only -- no
    scribe subprocess, so two harnesses on the same commit produce
    byte-identical bundles deterministically."""
    findings: list[Finding] = []
    root = Path(args.root).resolve() if args.root else repo_root()
    epic = str(args.epic).strip()
    expect_digest = (args.expect_digest or "").strip() or None

    layers = resolve_context_layers(root, args.project)
    derived_layer = layers.get(derived.DERIVED_CONTEXT_LAYER)
    planning_layer = layers.get(planning.PLANNING_GRAPH_LAYER)
    data: dict[str, object] = {
        "epic": epic,
        "digest": None,
        "expect_digest": expect_digest,
        "match": None,
        "bundle": None,
    }

    slug = _resolve_project_slug(root, args.project)
    data["project"] = slug
    if not _resolvable(slug, epic):
        findings.append(
            Finding(
                code=_MRS_CTX_UNEVALUABLE,
                severity=Severity.ERROR,
                message=(
                    f"cannot assemble a context bundle for project {slug!r} "
                    f"epic {epic!r} -- a usable project slug and a plain "
                    "epic number are both required; no bundle/digest computed"
                ),
                path=str(root),
            )
        )
        return _emit_bundle(args, findings, data)

    initiative = planning_store.initiative_dir(root, slug) if _station_short(slug) is not None else None
    if initiative is None or not initiative.is_dir():
        findings.append(
            Finding(
                code=_MRS_CTX_UNEVALUABLE,
                severity=Severity.ERROR,
                message=(
                    f"project {slug!r} names no station whose initiative folder "
                    f"exists ({initiative!s}); no bundle/digest computed"
                ),
                path=str(initiative or root),
            )
        )
        return _emit_bundle(args, findings, data)

    # Marshal Story 139.13: the derived-context layer declares nothing, so the bundle's declaration is empty.
    declarations: tuple[derived.DerivedArtifactDeclaration, ...] = ()
    bundle = context_bundle.assemble_bundle(
        epic=epic,
        derived_context_layer=derived_layer,
        planning_graph_layer=planning_layer,
        declarations=declarations,
    )
    digest = context_bundle.bundle_digest(bundle)
    data["bundle"] = bundle
    data["digest"] = digest

    if expect_digest:
        match = expect_digest.lower() == digest.lower()
        data["match"] = match
        if not match:
            findings.append(context_bundle.digest_mismatch_finding(epic=epic, expected=expect_digest, computed=digest))
    return _emit_bundle(args, findings, data)


def _emit_bundle(args: argparse.Namespace, findings: list[Finding], data: dict[str, object]) -> int:
    verdict = compute_verdict(findings)
    envelope = build_envelope(
        command="context bundle",
        verdict=verdict,
        data=data,
        findings=tuple(findings),
    )
    try:
        if args.format == "json":
            print(
                json.dumps(envelope.to_json_dict(), indent=2, sort_keys=True),
                flush=True,
            )
        else:
            _print_bundle_text(data, findings, envelope.verdict)
    except OSError:
        _suppress_downstream_pipe_close()
    return exit_code_for(envelope.verdict)


def _print_bundle_text(data: dict[str, object], findings: list[Finding], verdict: object) -> None:
    print(
        f"context bundle epic={data.get('epic')} digest={data.get('digest')} "
        f"expect_digest={data.get('expect_digest')} match={data.get('match')} "
        f"verdict={verdict}"
    )
    bundle = data.get("bundle")
    if isinstance(bundle, dict):
        derived_ctx = bundle.get("derived_context") or {}
        planning_ctx = bundle.get("planning_graph") or {}
        if isinstance(derived_ctx, dict):
            print(
                f"derived_context: enabled={derived_ctx.get('enabled')} "
                f"aggressiveness={derived_ctx.get('aggressiveness')}"
            )
            declarations = derived_ctx.get("declarations")
            if isinstance(declarations, list) and declarations:
                print("declarations:")
                for declaration in declarations:
                    if not isinstance(declaration, dict):
                        continue
                    print(f"  - {declaration.get('name')} ({len(declaration.get('sources') or [])} declared source(s))")
        if isinstance(planning_ctx, dict):
            print(
                f"planning_graph: enabled={planning_ctx.get('enabled')} "
                f"aggressiveness={planning_ctx.get('aggressiveness')}"
            )
    for finding in findings:
        print(f"{finding.code} {finding.severity.value}: {finding.message}")


def run_context_advisory(
    args: argparse.Namespace,
    *,
    scribe: ScribeCli | None = None,
    process: PosixProcess | None = None,
    fs: FsPort | None = None,
) -> int:
    """CLI entry for ``marshal context advisory`` (Story 46.6, spec-pyforge-
    marshal CAP-193, fold-remint of spec-marshal-token-economy CAP-20).
    ``scribe``/``process``/``fs`` are injection seams so tests drive kit
    probing, process execution and the journal write without touching a
    real install."""
    root = Path(args.root).resolve() if args.root else repo_root()
    scribe_client = scribe if scribe is not None else ScribeCli()
    layers = resolve_context_layers(root, args.project)
    slug = _resolve_project_slug(root, args.project)

    findings = _lapsed_layer_findings(root, layers, scribe=scribe_client, process=process)
    journal_path, journal_skipped_reason = _write_advisory_journal_entry(root, slug, findings, fs=fs)

    data: dict[str, object] = {
        "project": slug,
        "lapsed": [finding.to_json_dict() for finding in findings],
        "journal": journal_path,
        "journal_skipped_reason": journal_skipped_reason,
    }
    return _emit_advisory(args, findings, data)


def _lapsed_layer_findings(
    root: Path,
    layers: dict[str, dict[str, object]],
    *,
    scribe: ScribeCli,
    process: PosixProcess | None,
) -> list[Finding]:
    """One ``MRS-CTX-009`` WARN per declared-active ``[context]`` layer that
    no longer resolves. The 3 kit-provisioned layers (``output``, ``wire``,
    ``structure-graph``) are answered by ``seed/detect/kit.py``'s own
    ``KitCheck.status`` -- read as plain data here, never through
    ``kit_findings()`` (a structurally separate, unregistered Finding
    vocabulary -- see Design Notes). The remaining two (``derived-context``,
    ``planning-graph``) are answered the way ``run_context_refresh``'s own
    degrade path already does: an enabled layer whose scribe binary no
    longer resolves on PATH is lapsed.

    ``KitStatus.UNAVAILABLE`` is deliberately excluded (Story 46.6 review
    triage): it means the instrument itself cannot exist on this platform
    (e.g. a linux-64-only tool probed on macOS) -- ``kit.py``'s own
    ``_FINDING_FOR_STATUS`` already classifies it ``Severity.INFO``, not
    ``DRIFT``, for exactly that reason. Only ``MISSING``/``STALE`` are a
    real, fixable lapse of a layer the operator asked for; treating
    ``UNAVAILABLE`` the same way would emit a persistent, unfixable WARN
    every single run on a platform that will never have the instrument."""
    findings: list[Finding] = []
    for check in kit_checks(root, layers, process=process):
        if check.status in (KitStatus.MISSING, KitStatus.STALE):
            findings.append(
                Finding(
                    code=_MRS_CTX_LAPSED,
                    severity=Severity.WARN,
                    message=(
                        f"{check.layer!r} context layer's {check.instrument} "
                        f"no longer resolves ({check.status.value}): {check.detail}"
                    ),
                    path=check.path,
                )
            )

    for layer_name, enabled_probe in (
        (derived.DERIVED_CONTEXT_LAYER, derived.layer_enabled),
        (planning.PLANNING_GRAPH_LAYER, planning.layer_enabled),
    ):
        layer = layers.get(layer_name)
        if not enabled_probe(layer):
            continue
        if scribe.resolve_binary(root) is None:
            findings.append(
                Finding(
                    code=_MRS_CTX_LAPSED,
                    severity=Severity.WARN,
                    message=(
                        f"{layer_name!r} context layer is declared active "
                        "but its scribe binary no longer resolves on PATH"
                    ),
                    path=str(root),
                )
            )
    return findings


def _session_advisory_runs_dir(root: Path, slug: str) -> Path:
    """Sibling of ``core/dispatch.py::dispatch_runs_dir`` -- same shape,
    ``session-advisories`` instead of ``dispatch-runs`` -- mirrored rather
    than imported so no existing dispatch-run reader ever globs this
    directory (Design Notes)."""
    return (
        root.resolve() / "_bmad-output" / "projects" / slug / "implementation-artifacts" / _SESSION_ADVISORIES_DIRNAME
    )


def _session_advisory_run_dir(root: Path, slug: str, run_id: str) -> Path:
    return _session_advisory_runs_dir(root, slug) / run_id


def _writer_id() -> str:
    return f"context-advisory-{os.getpid()}"


def _now_utc() -> datetime:
    return datetime.now(timezone.utc)


def _format_utc_compact(moment: datetime) -> str:
    return moment.strftime("%Y%m%dT%H%M%S") + f"{moment.microsecond // 1000:03d}Z"


def _format_entry_ts(moment: datetime) -> str:
    return moment.strftime("%Y-%m-%dT%H:%M:%S.") + f"{moment.microsecond // 1000:03d}Z"


def _random_token() -> str:
    return secrets.token_hex(4)


def _write_advisory_journal_entry(
    root: Path,
    slug: str,
    findings: list[Finding],
    *,
    fs: FsPort | None,
) -> tuple[str | None, str | None]:
    """Appends one ``Phase.OBSERVATION`` journal entry naming every lapsed
    layer, under a fresh, isolated ``session-advisories/<run_id>/`` run
    directory. Returns ``(journal_path, journal_skipped_reason)``.

    ``findings`` empty: nothing to report, both ``None`` -- this module's
    existing off/healthy -> no artifact convention (mirrors
    ``run_context_refresh``'s manifest-write branch).

    ``findings`` non-empty but ``slug`` is not a usable single-path-segment
    project (no ``--project``, no ``BMAD_ACTIVE_PROJECT`` -- the same guard
    ``mint_run_id`` itself applies): a common
    state, and repo-default ``[context]`` layers can still produce real
    findings in it (Story 46.6 review triage fix 2), so this is NOT treated
    the same as "nothing to report" -- journal path is ``None`` but
    ``journal_skipped_reason`` names why, so the findings are never silently
    unaccounted for.

    Any ``FsError`` raised anywhere in the write -- directory creation,
    ``build_entry``/``prepare_for_write``, the sidecar write, or the journal
    append itself (Story 46.6 review triage fix 3) -- is caught and
    degrades to ``(None, None)`` rather than propagating: this module's
    findings are WARN, never-blocking, and a filesystem hiccup while
    journaling an advisory must not crash the command that is reporting
    one."""
    if not findings:
        return None, None
    if not is_valid_project_slug(slug):
        return None, _NO_ACTIVE_PROJECT_REASON

    writer = fs if fs is not None else LocalFs()
    writer_id = _writer_id()
    mint_moment = _now_utc()
    run_id = mint_run_id(slug, _format_utc_compact(mint_moment), _random_token())
    run_dir = _session_advisory_run_dir(root, slug, run_id)

    try:
        writer.ensure_dir(run_dir.parent)
        writer.create_dir_exclusive(run_dir)
        entry = build_entry(
            id=JournalEntryId(writer_id, 0),
            ts=_format_entry_ts(mint_moment),
            run_id=run_id,
            kind="context-advisory",
            phase=Phase.OBSERVATION,
            payload={"lapsed": [finding.to_json_dict() for finding in findings]},
        )
        prepared = prepare_for_write(entry)
        journal_path = run_dir / _ADVISORY_JOURNAL_FILENAME
        if prepared.sidecar_relative_path is not None and prepared.sidecar_content is not None:
            writer.write_text_atomic(run_dir / prepared.sidecar_relative_path, prepared.sidecar_content)
        writer.append_line(journal_path, prepared.line, fsync=True)
    except FsError:
        return None, None
    return str(journal_path), None


def _emit_advisory(args: argparse.Namespace, findings: list[Finding], data: dict[str, object]) -> int:
    verdict = compute_verdict(findings)
    envelope = build_envelope(
        command="context advisory",
        verdict=verdict,
        data=data,
        findings=tuple(findings),
    )
    try:
        if args.format == "json":
            print(
                json.dumps(envelope.to_json_dict(), indent=2, sort_keys=True),
                flush=True,
            )
        else:
            _print_advisory_text(data, findings, envelope.verdict)
    except OSError:
        _suppress_downstream_pipe_close()
    return exit_code_for(envelope.verdict)


def _print_advisory_text(data: dict[str, object], findings: list[Finding], verdict: object) -> None:
    line = f"context advisory project={data.get('project')} journal={data.get('journal')} verdict={verdict}"
    reason = data.get("journal_skipped_reason")
    if reason is not None:
        line += f" journal_skipped_reason={reason}"
    print(line)
    for finding in findings:
        print(f"{finding.code} {finding.severity.value}: {finding.message}")
