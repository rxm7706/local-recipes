"""pyforge.scribe.cli — the `scribe` CLI (FR-14, AD-7).

The CLI is the sole public contract: `capture` (direct write, Wave 1,
`--promote` scan-classify-propose-confirm, Story 1.3, or `--transcripts`
scan-propose-confirm over raw session transcripts, Story 3.1), `hub <name>`
(derived listing, Story 73.1), `graph compile [--nightly]` (Story 2.2/2.3 --
rebuilds the compiled graph, unattended), `recall <query>` (Story 2.4 --
grounded, cited retrieval over that compiled graph), and `index
build|report|move-list|refresh` (Story 6.1 -- the graphify extra's ingest +
report verbs; Story 6.2 adds `refresh`, the cocoindex extra's own verb).
Other components integrate with Scribe via this CLI, never by importing
internal modules directly (AD-7).
"""

from __future__ import annotations

import contextlib
import json
import sys
from dataclasses import replace
from enum import Enum
from pathlib import Path

import typer
from pyforge.core.atomic_write import atomic_write_text
from pyforge.core.cutover_root import resolve_flags_path
from pyforge.core.flags import disabled_help, kill_switch_on
from pyforge.core.hooks import PluginError

from pyforge.scribe import __version__
from pyforge.scribe import catalog as estate_catalog
from pyforge.scribe.capture import _DESCRIPTION_MAX_LEN, ENFORCEMENT_LABEL, default_enforcement, text_enforcement_lines
from pyforge.scribe.capture import capture as capture_write
from pyforge.scribe.compile import (
    CompileInProgressError,
    compile_graph,
    default_store_path,
)
from pyforge.scribe.extras.cocoindex_flow import (
    CocoindexUnavailableError,
    DerivedArtifact,
    cocoindex_extra_enabled,
    refresh_incremental,
)
from pyforge.scribe.extras.graphify import (
    DEFAULT_GRAPHIFY_TARGETS,
    GraphifyUnavailableError,
    build_graph_report,
    ingest_repo,
)
from pyforge.scribe.extras.move_list import move_list_sources, scan_move_list
from pyforge.scribe.graph_store_plugins import open_graph_store
from pyforge.scribe.models import TEAM_MEMORY_ROOT, CaptureType
from pyforge.scribe.promote import (
    PromotionProposal,
    apply_promotion,
    classify_and_draft,
    default_user_local_root,
    refuse_secret_notes,
)
from pyforge.scribe.promotion_lag import measure as measure_promotion_lag
from pyforge.scribe.promotion_lag import render as render_promotion_lag
from pyforge.scribe.recall import answer as recall_answer
from pyforge.scribe.secret_scan import scan_text
from pyforge.scribe.transcripts import (
    TranscriptScanProposal,
    default_transcript_root,
    scan_transcripts,
)

app = typer.Typer(
    name="scribe",
    help="Capture decisions directly into checked-in team memory (.agents/memory/).",
    no_args_is_help=True,
)
graph_app = typer.Typer(help="Knowledge-graph projection commands (Epic 2).")
app.add_typer(graph_app, name="graph")
index_app = typer.Typer(
    help=("graphify compile_surface ingest + report verbs (Story 6.1); cocoindex incremental refresh (Story 6.2).")
)
app.add_typer(index_app, name="index")
catalog_app = typer.Typer(
    help=(
        "Derived catalogs (SCRIBE-CAP-32): generated from in-tree sources, never "
        "hand-written; `bmad-estate` renders docs/reference/bmad-estate-llms-full.md."
    )
)
app.add_typer(catalog_app, name="catalog")

# Resolved relative to the current working directory at invocation time —
# `scribe` is always run from the repo root (never a hardcoded absolute
# path), matching capture.py's injectable-memory-root contract.
_MEMORY_ROOT = TEAM_MEMORY_ROOT


def _version_callback(value: bool) -> None:
    if value:
        typer.echo(f"scribe {__version__}")
        raise typer.Exit()


@app.callback()
def _main(
    version: bool = typer.Option(
        False,
        "--version",
        callback=_version_callback,
        is_eager=True,
        help="Show scribe's version and exit.",
    ),
) -> None:
    # No docstring on purpose: `typer.Typer(help=...)` above already sets the
    # app's help text; a callback docstring would shadow it. Purely additive
    # -- this callback exists only to host the eager `--version` option, and
    # `no_args_is_help=True` on `app` still governs bare `scribe` invocation.
    pass


class OutputFormat(str, Enum):
    text = "text"
    json = "json"


_FORMAT_OPTION = typer.Option(OutputFormat.text, "--format", help="Output format; `--format json` is `--json`.")
_JSON_OPTION = typer.Option(False, "--json", help="`--format json`: print one JSON object.")


def _wants_json(output_format: OutputFormat, as_json: bool) -> bool:
    return as_json or output_format is OutputFormat.json


def _library_stdout_to_stderr(json_out: bool) -> contextlib.AbstractContextManager[object]:
    """Under JSON a library's own progress line (graphify prints its AST cache count) goes to stderr,
    so stdout holds the one object; the text is unchanged."""
    return contextlib.redirect_stdout(sys.stderr) if json_out else contextlib.nullcontext()


def _echo_json(payload: dict[str, object]) -> None:
    typer.echo(json.dumps(payload, sort_keys=True))


@app.command("capture")
def capture_cmd(
    capture_type: CaptureType | None = typer.Option(
        None, "--type", help="Capture type: feedback | project | reference."
    ),
    text: str | None = typer.Option(None, "--text", help="Raw text to capture verbatim (FR-1)."),
    promote: bool = typer.Option(
        False,
        "--promote",
        help=(
            "Scan user-local auto-memory, classify each entry, and propose "
            "team-voice promotions -- proposal-then-confirm (Story 1.3)."
        ),
    ),
    transcripts: bool = typer.Option(
        False,
        "--transcripts",
        help=(
            "Scan raw session transcripts for un-curated decision/fact "
            "sentences and propose captures -- proposal-then-confirm "
            "(Story 3.1)."
        ),
    ),
    hub: str | None = typer.Option(
        None,
        "--hub",
        help="Hub the record belongs to (default: the type's own hub). WHILE the flag is on the listing is derived.",
    ),
    description: str | None = typer.Option(
        None,
        "--description",
        help=f"The rule the hub line states, at most {_DESCRIPTION_MAX_LEN} characters (default: the start of --text).",
    ),
    enforcement: str | None = typer.Option(
        None,
        "--enforcement",
        help=(
            "The record's `Enforcement:` line, '<tier> — <enforcer>' with the tier detector, hook or prose "
            "(default for a feedback record: 'prose — <its description>')."
        ),
    ),
    source: Path | None = typer.Option(
        None,
        "--source",
        help=(
            "Override the auto-detected user-local auto-memory directory "
            "(--promote) or session-transcript directory (--transcripts)."
        ),
    ),
    output_format: OutputFormat = _FORMAT_OPTION,
    as_json: bool = _JSON_OPTION,
) -> None:
    """Append a new record directly into `.agents/memory/<type>/` (AD-1). WHILE the
    flag is on a capture writes only the new record; WHILE it is off the hub listing
    is also edited. `--promote` proposes promotions, or `--transcripts` proposes
    captures from session transcripts."""
    if promote and transcripts:
        typer.echo("--transcripts is mutually exclusive with --promote", err=True)
        raise typer.Exit(code=2)
    json_out = _wants_json(output_format, as_json)
    if json_out and (promote or transcripts):
        typer.echo("--format json is for a direct capture: --promote and --transcripts are interactive", err=True)
        raise typer.Exit(code=2)

    if transcripts:
        if (
            capture_type is not None
            or text is not None
            or hub is not None
            or description is not None
            or enforcement is not None
        ):
            typer.echo(
                "--transcripts is mutually exclusive with --type/--text/--hub/--description/--enforcement", err=True
            )
            raise typer.Exit(code=2)
        _run_transcripts(source)
        return

    if promote:
        if (
            capture_type is not None
            or text is not None
            or hub is not None
            or description is not None
            or enforcement is not None
        ):
            typer.echo("--promote is mutually exclusive with --type/--text/--hub/--description/--enforcement", err=True)
            raise typer.Exit(code=2)
        _run_promote(source)
        return

    if capture_type is None or text is None:
        typer.echo(
            "--type and --text are required unless --promote/--transcripts is set",
            err=True,
        )
        raise typer.Exit(code=2)

    try:
        if description is not None:
            description = " ".join(description.split())
            if not description:
                raise ValueError("--description must not be blank")
            if len(description) > _DESCRIPTION_MAX_LEN:
                raise ValueError(
                    f"--description is {len(description)} characters; the hub line holds at most "
                    f"{_DESCRIPTION_MAX_LEN}, and a description is never cut"
                )
        result = capture_write(
            _MEMORY_ROOT, capture_type, text, hub=hub, description=description, enforcement=enforcement
        )
    except (ValueError, TimeoutError) as exc:
        typer.echo(str(exc), err=True)
        raise typer.Exit(code=2) from exc
    if json_out:
        _echo_json({"captured": str(result.path)})
        return
    typer.echo(f"captured: {result.path}")


def _run_promote(source: Path | None) -> None:
    """The `--promote` flow: scan, print the proposal, confirm, apply.

    Zero writes under `.agents/memory/` happen before the user answers the
    `typer.confirm()` prompt -- declining prints a cancellation notice and
    exits 0 with nothing written (FR-3).
    """
    source_root = source if source is not None else default_user_local_root()
    try:
        proposal = classify_and_draft(source_root, memory_root=_MEMORY_ROOT, repo_root=Path.cwd())
    except ValueError as exc:
        typer.echo(str(exc), err=True)
        raise typer.Exit(code=2) from exc

    # A note that holds a secret-shaped value refuses the whole promotion before the proposal, which prints the
    # text, is shown: nothing is written, and the message names each note and pattern, never a value.
    try:
        refuse_secret_notes(proposal)
    except ValueError as exc:
        typer.echo(str(exc), err=True)
        raise typer.Exit(code=2) from exc

    typer.echo(_render_proposal(proposal))

    if not proposal.promotable:
        typer.echo("Nothing to promote.")
        raise typer.Exit(code=0)

    if not typer.confirm("Write these promotions?"):
        typer.echo("Cancelled -- no files written.")
        raise typer.Exit(code=0)

    try:
        results = apply_promotion(_MEMORY_ROOT, proposal)
    except (ValueError, TimeoutError, OSError) as exc:
        typer.echo(str(exc), err=True)
        raise typer.Exit(code=2) from exc
    for result, entry in zip(results, proposal.promotable):
        typer.echo(f"promoted: {result.path}")
        typer.echo(f"pointer-stub: {entry.source_path}")


@app.command("promotion-lag")
def promotion_lag_cmd(
    source: Path | None = typer.Option(
        None,
        "--source",
        help="The user-local auto-memory directory to read (default: the primary checkout's, as `capture --promote`).",
    ),
    limit: int = typer.Option(
        10, "--limit", min=0, help="List the oldest N notes; 0 lists every note (the summary line always counts all)."
    ),
    output_format: OutputFormat = _FORMAT_OPTION,
    as_json: bool = _JSON_OPTION,
) -> None:
    """Report how long each private note awaiting promotion has waited (Story 46.2, SCRIBE-CAP-40).

    Lists the notes `capture --promote` would propose, with their age in days, oldest first. Advisory: it writes
    nothing and exits 0 however long a note has waited, and when this clone has no private auto-memory folder
    there is nothing to report. An explicit `--source` that is not a directory exits 2."""
    source_root = source if source is not None else default_user_local_root()
    if not source_root.is_dir():
        if source is not None:
            typer.echo(
                f"{source_root} does not exist -- pass --source to point at the user-local auto-memory directory",
                err=True,
            )
            raise typer.Exit(code=2)
        if _wants_json(output_format, as_json):
            _echo_json(_lag_payload(source_root, None, limit))
            return
        typer.echo(f"promotion lag: no private auto-memory folder at {source_root}; nothing to report")
        return
    try:
        report = measure_promotion_lag(source_root, _MEMORY_ROOT, Path.cwd())
    except (ValueError, OSError) as exc:
        typer.echo(str(exc), err=True)
        raise typer.Exit(code=2) from exc
    if _wants_json(output_format, as_json):
        _echo_json(_lag_payload(source_root, report, limit))
        return
    typer.echo(render_promotion_lag(report, limit=limit))


def _render_proposal(proposal: PromotionProposal) -> str:
    """Plain-text rendering of a `PromotionProposal` for the confirm prompt:
    every entry's classification + reason, and for `team-relevant` entries,
    the target path, the topic hub it files under and why, full rewritten content, and the line that hub gains."""
    lines = [f"Scanned {proposal.source_root}:"]
    counts: dict[str, int] = {}
    for entry in proposal.entries:
        counts[entry.classification] = counts.get(entry.classification, 0) + 1
        lines.append(f"  [{entry.classification}] {entry.source_path.name} -- {entry.reason}")
        if entry.classification == "team-relevant":
            lines.append(f"      -> {entry.target_path}")
            lines.append(f"      hubs/{entry.hub}.md line: {entry.memory_index_line}")
            lines.append(f"      hub chosen by: {entry.hub_reason}")
            lines.append("      --- rewritten content ---")
            for content_line in (entry.rewritten_text or "").splitlines():
                lines.append(f"      {content_line}")
            if entry.capture_type == "feedback" and not text_enforcement_lines(entry.rewritten_text or ""):
                lines.append(f"      {ENFORCEMENT_LABEL} {default_enforcement(entry.rewritten_description or '')}")
            lines.append("      --------------------------")

    summary = ", ".join(f"{count} {classification}" for classification, count in sorted(counts.items()))
    noun = "entry" if len(proposal.entries) == 1 else "entries"
    lines.append(f"{len(proposal.entries)} {noun} scanned: {summary or 'none'}.")
    return "\n".join(lines)


def _run_transcripts(source: Path | None) -> None:
    """The `--transcripts` flow: scan, print the proposal, confirm, apply.

    Mirrors `_run_promote()` exactly: zero writes under `.agents/memory/`
    happen before the user answers the `typer.confirm()` prompt -- declining
    prints a cancellation notice and exits 0 with nothing written. Each
    accepted candidate is written via the same `capture()` path using the
    FULL sentence (`candidate.text`), never the truncated `candidate.snippet`.
    Unlike `_run_promote()`, there is no pointer-stub write-back: a session
    transcript is a historical log this package does not own and must never
    mutate (see transcripts.py's module docstring).
    """
    transcript_root = source if source is not None else default_transcript_root()
    try:
        proposal = scan_transcripts(transcript_root, memory_root=_MEMORY_ROOT)
    except ValueError as exc:
        typer.echo(str(exc), err=True)
        raise typer.Exit(code=2) from exc

    # Story 3.3 bound warnings (cap skips, per-file timeouts) -- surfaced the
    # same way `graph compile` reports its own, so a capped interactive scan
    # is never mistaken for a complete one. No cache here: the interactive
    # flow has no durable home for one (cache_path stays None).
    for warning in proposal.warnings:
        typer.echo(f"warning: {warning}", err=True)

    # A transcript is a log this package never mutates, so a candidate that holds a secret-shaped value cannot be
    # cleaned at its source (Story 46.2): it is left out, naming its place and the pattern, never the value.
    clean = []
    for candidate in proposal.candidates:
        try:
            found = scan_text(candidate.text, where="text")
        except ValueError as exc:  # the pattern table cannot be read: nothing is scanned, so nothing is written
            typer.echo(str(exc), err=True)
            raise typer.Exit(code=2) from exc
        if found:
            patterns = ", ".join(sorted({finding.pattern for finding in found}))
            typer.echo(
                f"warning: refused {candidate.source_file.name}:L{candidate.line_number} -- its text matches the "
                f"{patterns} secret pattern; left out",
                err=True,
            )
        else:
            clean.append(candidate)
    proposal = replace(proposal, candidates=tuple(clean))

    typer.echo(_render_transcript_proposal(proposal))

    if not proposal.candidates:
        typer.echo("Nothing to promote.")
        raise typer.Exit(code=0)

    if not typer.confirm("Write these captures?"):
        typer.echo("Cancelled -- no files written.")
        raise typer.Exit(code=0)

    for candidate in proposal.candidates:
        try:
            result = capture_write(_MEMORY_ROOT, candidate.capture_type, candidate.text)
        except (ValueError, TimeoutError, OSError) as exc:
            typer.echo(str(exc), err=True)
            raise typer.Exit(code=2) from exc
        typer.echo(f"captured: {result.path}")


def _render_transcript_proposal(proposal: TranscriptScanProposal) -> str:
    """Plain-text rendering of a `TranscriptScanProposal` for the confirm
    prompt: every candidate's transcript+position provenance
    (`<jsonl filename>:L<line number>` plus timestamp) and its truncated
    `snippet` -- never the full `text` (Boundaries & Constraints: "quote
    only a truncated snippet... never the full message")."""
    lines = [f"Scanned {proposal.transcript_root}:"]
    for candidate in proposal.candidates:
        lines.append(
            f"  [{candidate.capture_type}] {candidate.source_file.name}:L{candidate.line_number} "
            f"({candidate.timestamp})"
        )
        lines.append(f"      {candidate.snippet}")
    noun = "candidate" if len(proposal.candidates) == 1 else "candidates"
    lines.append(f"{len(proposal.candidates)} {noun} found.")
    return "\n".join(lines)


@graph_app.command("compile")
def graph_compile(
    nightly: bool = typer.Option(False, "--nightly", help="Run in unattended nightly mode."),
    output_format: OutputFormat = _FORMAT_OPTION,
    as_json: bool = _JSON_OPTION,
) -> None:
    """Rebuild the compiled knowledge graph from `.agents/memory/`, git history,
    CHANGELOGs (Story 2.2/2.3), the planning store read as the BMAD v7 ticket tree
    (Story 44.1: memlogs, epic retrospectives, open initiative tickets, in-flight
    plans and planning pointers), and un-curated session transcripts (Story 3.2;
    bounded per Story 3.3). Never prompts -- safe to run from cron with no human
    present; the nightly trigger is an opt-in operator crontab entry (see
    `docs/how-to/schedule-the-scribe-nightly-compile.md`). An overlapping run skips with exit 0."""
    try:
        with _library_stdout_to_stderr(_wants_json(output_format, as_json)):
            result = compile_graph(memory_root=_MEMORY_ROOT, repo_root=Path.cwd(), nightly=nightly)
    except CompileInProgressError as exc:
        # Benign under a scheduler (Story 3.3): an overlapping cron firing
        # must not produce a non-zero exit / red cron mail -- mirror the
        # runbook cron line's own `flock -n` skip semantics.
        typer.echo(f"skipped: {exc}", err=True)
        if _wants_json(output_format, as_json):
            _echo_json(_compile_payload(None, skipped=str(exc)))
        raise typer.Exit(code=0) from exc
    except (ValueError, PluginError, TimeoutError) as exc:
        typer.echo(str(exc), err=True)
        raise typer.Exit(code=2) from exc
    for warning in result.warnings:
        typer.echo(f"warning: {warning}", err=True)
    if _wants_json(output_format, as_json):
        _echo_json(_compile_payload(result))
        return
    typer.echo(
        f"compiled {result.node_count} node(s), {result.invalidated_count} invalidated, "
        f"{result.stale_count} stale -> {result.store_path}"
    )


@app.command("recall")
def recall_cmd(
    query: str = typer.Argument(..., help="Natural-language question to recall an answer for."),
    semantic: bool = typer.Option(
        False,
        "--semantic",
        help=("Opt-in: rank by SHA-256 bag-of-concepts similarity (pgvector driver only; not embedding-model recall)."),
    ),
    scope: str = typer.Option(
        None,
        "--scope",
        help=(
            "Restrict candidates to one station's initiative in the "
            "program store (the folder pyforge.core.planning_store names "
            "for pyforge-<station>) plus that slug's Herald fact ledger "
            "(presentations/<scope>/facts.yaml). Lexical token-overlap alone has no "
            "notion of project (marshal Story 28.27; scribe Stories 9.1, 44.2)."
        ),
    ),
    kind: list[str] = typer.Option(
        None,
        "--kind",
        help=(
            "Restrict candidates to these GraphNode kinds (repeatable). "
            "Default omits code. Pass --kind code to search AST nodes only; "
            "combine kinds explicitly when you want more than one. "
            "Exclusive with --mode."
        ),
    ),
    surface: str | None = typer.Option(
        None,
        "--mode",
        help=(
            "Named candidate bag: planning (doc+memlog), memory, or code. "
            "Exclusive with --kind. Distinct from --semantic ranking."
        ),
    ),
    output_format: OutputFormat = _FORMAT_OPTION,
    as_json: bool = _JSON_OPTION,
) -> None:
    """Answer from the compiled graph with a resolvable citation, or report
    no grounded coverage (Story 2.4, AD-8) -- zero network calls (AD-6)."""
    repo_root = Path.cwd()
    mode = "semantic" if semantic else "lexical"
    kinds = frozenset(kind) if kind else None
    try:
        store = open_graph_store(default_store_path(repo_root))
        result = recall_answer(
            query,
            store,
            repo_root=repo_root,
            mode=mode,
            scope=scope,
            kinds=kinds,
            surface=surface,
        )
    except (ValueError, PluginError) as exc:
        typer.echo(str(exc), err=True)
        raise typer.Exit(code=2) from exc
    if _wants_json(output_format, as_json):
        grounded = bool(result.grounded)
        _echo_json(
            {
                "grounded": grounded,
                "answer": result.text if grounded else None,
                "citation": result.citation if grounded else None,
            }
        )
        return
    if result.grounded:
        typer.echo(result.text)
        typer.echo(f"[source: {result.citation}]")
    else:
        typer.echo("no grounded answer found")


def _index_artifact_path(repo_root: Path, name: str) -> Path:
    """Derived, gitignored home for `scribe index`'s own artifacts --
    alongside `graph.json` (AC3), never a foundry-root product dir."""
    return repo_root / ".claude" / "data" / "pyforge-scribe" / name


_TARGET_OPTION = typer.Option(
    None,
    "--target",
    help=(
        "Folder to ingest, repo-relative. Omit to walk the named list "
        "(src/shared/packages, src/platform, scripts) — not recipes/."
    ),
)

_DECLARE_OPTION = typer.Option(
    None,
    "--declare",
    help=(
        "Path to a caller-declared artifact manifest "
        '({"artifacts": [{"name", "sources", "output"}, ...]}) -- fingerprints '
        "each declared artifact's sources instead of scribe's own two "
        "graph/move-list registrations (Story 6.2 design)."
    ),
)


@index_app.command("build")
def index_build(
    target: Path | None = _TARGET_OPTION,
    output_format: OutputFormat = _FORMAT_OPTION,
    as_json: bool = _JSON_OPTION,
) -> None:
    """Ingest `target` with graphifyy and write GraphNodes through the
    persist port (`open_graph_store`) -- never a parallel store (Story 6.1,
    AC2). Omit `--target` to walk the named list (Story 15.1). Explicit
    and deliberate: unlike `scribe graph compile`'s automatic fan-in, this
    command does not consult `SCRIBE_GRAPHIFY_EXTRA`."""
    repo_root = Path.cwd()
    warnings: list[str] = []
    try:
        with _library_stdout_to_stderr(_wants_json(output_format, as_json)):
            count = _write_graph_index(repo_root, target, warnings)
    except (GraphifyUnavailableError, PluginError, TimeoutError) as exc:
        typer.echo(str(exc), err=True)
        raise typer.Exit(code=2) from exc
    for warning in warnings:
        typer.echo(f"warning: {warning}", err=True)
    if _wants_json(output_format, as_json):
        _echo_json({"indexed": count, "store_path": str(default_store_path(repo_root)), "warnings": warnings})
        return
    typer.echo(f"indexed {count} code node(s) -> {default_store_path(repo_root)}")


@index_app.command("report")
def index_report(
    target: Path | None = _TARGET_OPTION,
    output_format: OutputFormat = _FORMAT_OPTION,
    as_json: bool = _JSON_OPTION,
) -> None:
    """Write a GRAPH_REPORT-style summary (incl. God-node findings) to a
    derived, gitignored artifact (Story 6.1, AC3)."""
    repo_root = Path.cwd()
    try:
        with _library_stdout_to_stderr(_wants_json(output_format, as_json)):
            report_text = build_graph_report(repo_root, target=target)
    except (GraphifyUnavailableError, ValueError) as exc:
        typer.echo(str(exc), err=True)
        raise typer.Exit(code=2) from exc
    report_path = _index_artifact_path(repo_root, "graph-report.md")
    atomic_write_text(report_path, report_text)
    if _wants_json(output_format, as_json):
        _echo_json({"wrote": str(report_path)})
        return
    typer.echo(f"wrote {report_path}")


@index_app.command("move-list")
def index_move_list(output_format: OutputFormat = _FORMAT_OPTION, as_json: bool = _JSON_OPTION) -> None:
    """Scan for the foundry-cutover move-list signals (host `import
    pyforge.*` sites, `sys.path` inserts, `five_tier` roots, CFE callers)
    and write the result to a derived, gitignored artifact (Story 6.1, AC3).
    Does not require graphifyy or `SCRIBE_GRAPHIFY_EXTRA`."""
    repo_root = Path.cwd()
    count = _write_move_list(repo_root)
    if _wants_json(output_format, as_json):
        _echo_json({"wrote": str(_index_artifact_path(repo_root, "move-list.json")), "findings": count})
        return
    typer.echo(f"wrote {_index_artifact_path(repo_root, 'move-list.json')} ({count} finding(s))")


def _write_move_list(repo_root: Path) -> int:
    """Run the move-list scan and write it -- shared by `index move-list`
    and `index refresh`'s cocoindex-gated derive step (Story 6.2)."""
    findings = scan_move_list(repo_root)
    document = {
        "findings": [
            {
                "category": f.category,
                "path": f.path,
                "line": f.line,
                "snippet": f.snippet,
            }
            for f in findings
        ]
    }
    move_list_path = _index_artifact_path(repo_root, "move-list.json")
    atomic_write_text(move_list_path, json.dumps(document, indent=2, sort_keys=True) + "\n")
    return len(findings)


def _write_graph_index(repo_root: Path, target: Path | None, warnings: list[str]) -> int:
    """Ingest `target` with graphifyy and upsert through the persist port --
    shared by `index build` and `index refresh`'s cocoindex-gated derive
    step (Story 6.2). Raises `GraphifyUnavailableError` unchanged; callers
    decide how to report it."""
    nodes = ingest_repo(repo_root, target=target, warnings=warnings)
    store = open_graph_store(default_store_path(repo_root))
    for node in nodes:
        store.upsert_node(node)
    store.commit()
    return len(nodes)


@index_app.command("refresh")
def index_refresh(
    target: Path | None = _TARGET_OPTION,
    declare: Path | None = _DECLARE_OPTION,
    output_format: OutputFormat = _FORMAT_OPTION,
    as_json: bool = _JSON_OPTION,
) -> None:
    """Incrementally refresh Story 6.1's two derived artifacts -- the
    graphify-ingested code graph and the foundry-cutover move list -- via
    the cocoindex `compile_surface` extra (Story 6.2): an artifact whose
    declared sources are unchanged since the last `index refresh` is
    skipped entirely (AC2). Off by default (`SCRIBE_COCOINDEX_EXTRA` unset)
    this behaves exactly like running `index build` then `index move-list`
    -- both artifacts recomputed every time, no fingerprint index read or
    written (AC1).

    `--declare <manifest>` (marshal Story 28.28/CAP-5) bypasses both of the
    above entirely -- a caller hands its OWN "sources -> artifact"
    registrations instead of scribe's built-in two. Explicit invocation is
    already the opt-in (`cocoindex_extra_enabled`'s own contract), so this
    path never consults `SCRIBE_COCOINDEX_EXTRA`. Scribe does not know how
    to regenerate a caller's content -- that is the calling agent's own
    job -- so each declared artifact's `derive()` is a no-op: this verb
    only ever answers "did the declared sources change", tracked in a
    caller-namespaced index file (`_index_artifact_path`, alongside
    `graph.json`) that never shares state with the graph/move-list index
    `default_cocoindex_index_path` owns."""
    repo_root = Path.cwd()
    warnings: list[str] = []
    json_out = _wants_json(output_format, as_json)

    if declare is not None:
        _index_refresh_declared(repo_root, declare, warnings, json_out=json_out)
        return

    if not cocoindex_extra_enabled():
        try:
            with _library_stdout_to_stderr(json_out):
                graph_count = _write_graph_index(repo_root, target, warnings)
        except (GraphifyUnavailableError, PluginError, TimeoutError) as exc:
            typer.echo(str(exc), err=True)
            raise typer.Exit(code=2) from exc
        move_count = _write_move_list(repo_root)
        for warning in warnings:
            typer.echo(f"warning: {warning}", err=True)
        if json_out:
            counts_off = {"graphify-ingest": graph_count, "move-list": move_count}
            _echo_json(_refresh_payload("full-rebuild", list(counts_off), [], counts_off, None, warnings))
            return
        typer.echo(
            f"refreshed: graphify-ingest ({graph_count} node(s)), "
            f"move-list ({move_count} finding(s)) -- cocoindex extra off, full rebuild"
        )
        return

    # The fingerprinted sources are the targets `ingest_repo` walks: `--target`
    # alone when given, else every one of the named list that exists (Story 35.1).
    graph_targets: tuple[Path, ...] = (
        (target,)
        if target is not None
        else tuple(rel for rel in DEFAULT_GRAPHIFY_TARGETS if (repo_root / rel).is_dir())
    )
    # Per-artifact counts for the report line below, captured by each
    # derive() closure as it actually runs -- kept CLI-local (never threaded
    # through `DerivedArtifact`/`RefreshResult`, which stay opaque per the
    # Design Notes: the generic engine must not special-case its callers).
    counts: dict[str, int] = {}

    def _derive_move_list() -> None:
        counts["move-list"] = _write_move_list(repo_root)

    def _derive_graph_index() -> None:
        counts["graphify-ingest"] = _write_graph_index(repo_root, target, warnings)

    artifacts = [
        DerivedArtifact(
            name="move-list",
            sources=tuple(move_list_sources(repo_root)),
            derive=_derive_move_list,
        ),
        DerivedArtifact(
            name="graphify-ingest",
            sources=tuple(repo_root / graph_target for graph_target in graph_targets),
            derive=_derive_graph_index,
        ),
    ]
    try:
        with _library_stdout_to_stderr(json_out):
            result = refresh_incremental(repo_root, artifacts, warnings=warnings)
    except (GraphifyUnavailableError, CocoindexUnavailableError, PluginError, TimeoutError) as exc:
        typer.echo(str(exc), err=True)
        raise typer.Exit(code=2) from exc
    for warning in warnings:
        typer.echo(f"warning: {warning}", err=True)
    if json_out:
        _echo_json(
            _refresh_payload(
                "incremental", list(result.refreshed), list(result.skipped), counts, str(result.index_path), warnings
            )
        )
        return
    units = {"move-list": "finding(s)", "graphify-ingest": "node(s)"}
    refreshed_desc = ", ".join(
        f"{name} ({counts[name]} {units[name]})" if name in counts else name for name in result.refreshed
    )
    typer.echo(
        f"refreshed: {refreshed_desc or '(none)'}; "
        f"skipped (unchanged): {', '.join(result.skipped) or '(none)'} "
        f"-> {result.index_path}"
    )


def _declared_artifacts_index_path(repo_root: Path) -> Path:
    """The `--declare` path's own fingerprint index -- namespaced apart
    from `default_cocoindex_index_path` (the graph/move-list index) so the
    two never read or clobber each other's entries."""
    return _index_artifact_path(repo_root, "declared-artifacts-index.json")


def _index_refresh_declared(repo_root: Path, manifest_path: Path, warnings: list[str], *, json_out: bool) -> None:
    """`index refresh --declare <manifest_path>` -- see `index_refresh`'s
    own docstring for the contract. Never raises past this function: a
    malformed manifest or an unavailable cocoindex both exit(2) with a
    message, matching the plain-refresh path's own failure shape."""
    try:
        document = json.loads(manifest_path.read_text(encoding="utf-8"))
    except OSError as exc:
        typer.echo(f"could not read declare manifest {manifest_path}: {exc}", err=True)
        raise typer.Exit(code=2) from exc
    except ValueError as exc:
        typer.echo(f"declare manifest {manifest_path} is not valid JSON: {exc}", err=True)
        raise typer.Exit(code=2) from exc

    raw_artifacts = document.get("artifacts") if isinstance(document, dict) else None
    if not isinstance(raw_artifacts, list) or not raw_artifacts:
        typer.echo(
            f"declare manifest {manifest_path} has no non-empty 'artifacts' list",
            err=True,
        )
        raise typer.Exit(code=2)

    artifacts: list[DerivedArtifact] = []
    for entry in raw_artifacts:
        name = entry.get("name") if isinstance(entry, dict) else None
        sources = entry.get("sources") if isinstance(entry, dict) else None
        if not isinstance(name, str) or not name or not isinstance(sources, list):
            typer.echo(
                f"declare manifest {manifest_path} has a malformed artifact entry "
                f"(needs a non-empty 'name' string and a 'sources' list): {entry!r}",
                err=True,
            )
            raise typer.Exit(code=2)
        artifacts.append(
            DerivedArtifact(
                name=name,
                sources=tuple(Path(source) for source in sources),
                derive=lambda: None,
            )
        )

    try:
        with _library_stdout_to_stderr(json_out):
            result = refresh_incremental(
                repo_root,
                artifacts,
                index_path=_declared_artifacts_index_path(repo_root),
                warnings=warnings,
            )
    except CocoindexUnavailableError as exc:
        typer.echo(str(exc), err=True)
        raise typer.Exit(code=2) from exc
    for warning in warnings:
        typer.echo(f"warning: {warning}", err=True)
    if json_out:
        _echo_json(
            _refresh_payload(
                "declared", list(result.refreshed), list(result.skipped), {}, str(result.index_path), warnings
            )
        )
        return
    typer.echo(
        f"refreshed: {', '.join(result.refreshed) or '(none)'}; "
        f"skipped (unchanged): {', '.join(result.skipped) or '(none)'} "
        f"-> {result.index_path}"
    )


# Story 29.1 (FTFLAG-CAP-7; SCRIBE-CAP-32): the kill switch for the derived
# BMAD-estate catalog, defaulting ON, read through ``pyforge.core.flags`` only. OFF keeps `bmad-estate` listed in
# `--help` marked disabled (Q3) and refuses with exit 2 -- Click's usage code, no new code. No tree reads it ON.
BMAD_ESTATE_CATALOG_FLAG_KEY = "pyforge.scribe.bmad_estate_catalog"
RETROFIT_DEFAULT = True
# No full stop: Click's short help stops at the first sentence, and the Q3 marker must stay inside it.
_BMAD_ESTATE_HELP = "Render (or check) the derived BMAD-estate catalog (Story 24.1, CAP-32)"


def _bmad_estate_switch_on() -> bool | None:
    """The switch's reading, or None when no tree is in reach (read as ON, no read)."""
    tree = resolve_flags_path()
    if tree is None:
        return None
    return kill_switch_on(BMAD_ESTATE_CATALOG_FLAG_KEY, flags_path=tree)


def mark_retrofit_help() -> None:
    """Mark `catalog bmad-estate` disabled in `--help` while its switch reads OFF (called from `main`)."""
    tree = resolve_flags_path()
    text = _BMAD_ESTATE_HELP
    if tree is not None:
        marked = disabled_help(text, BMAD_ESTATE_CATALOG_FLAG_KEY, RETROFIT_DEFAULT, flags_path=tree)
        # typer renders help as rich markup, where `[disabled: ...]` would read as a style tag and vanish.
        # typer renders help as rich markup, where `[disabled: ...]` would read as a style tag: escape the bracket.
        text = text + marked[len(text) :].replace("[", "\\[")
    catalog_bmad_estate.__doc__ = text + "." + _BMAD_ESTATE_DOC_BODY


@catalog_app.command("bmad-estate")
def catalog_bmad_estate(
    write: bool = typer.Option(False, "--write", help="Render into docs/reference/bmad-estate-llms-full.md."),
    check: bool = typer.Option(
        False,
        "--check",
        help="Compare the committed catalog's per-section digests against a fresh derive; exit 1 on drift.",
    ),
    root: Path = typer.Option(Path("."), "--root", help="Repository root (default: the current directory)."),
    output: Path | None = typer.Option(None, "--output", help="Write/check this file instead of the default path."),
    pipeline_truth: Path | None = typer.Option(
        None,
        "--pipeline-truth",
        help="Optional `steward suite pipeline-truth --json` output to add the six-stage columns.",
    ),
    output_format: OutputFormat = _FORMAT_OPTION,
    as_json: bool = _JSON_OPTION,
) -> None:
    """Render (or check) the derived BMAD-estate catalog (Story 24.1, CAP-32).

    Reads `skills-lock.json`, the module records (`bmod.toml`) and each git-listed `SKILL.md` in
    `.agents/skills/`, Skill Forge's install record, `suite-members.yaml` joined with steward's
    adoption register, the `bmad-*` pins, the marshal harness range and the release-cadence steps —
    offline, no station internals. Without `--write` or `--check` the rendered catalog is printed.
    Exit codes: 0 rendered / current, 1 drift (`--check`), 2 a source cannot be read."""
    if _bmad_estate_switch_on() is False:
        typer.echo(f"scribe: flag {BMAD_ESTATE_CATALOG_FLAG_KEY} is off", err=True)
        raise typer.Exit(code=2)
    if write and check:
        typer.echo("choose one of --write or --check", err=True)
        raise typer.Exit(code=2)
    json_out = _wants_json(output_format, as_json)
    try:
        if check:
            findings = estate_catalog.check(root, catalog=output, pipeline_truth=pipeline_truth)
            if json_out:
                _echo_json({"mode": "check", "current": not findings, "findings": [str(f) for f in findings]})
                if findings:
                    raise typer.Exit(code=1)
                return
            for finding in findings:
                typer.echo(f"[bmad-estate] {finding}")
            if findings:
                raise typer.Exit(code=1)
            typer.echo("[bmad-estate] ok -- the catalog matches its sources")
            return
        if write:
            target = estate_catalog.write(root, output=output, pipeline_truth=pipeline_truth)
            if json_out:
                _echo_json({"mode": "write", "wrote": str(target)})
                return
            typer.echo(f"wrote {target}")
            return
        rendered = estate_catalog.render(estate_catalog.derive(root, pipeline_truth=pipeline_truth))
        if json_out:
            _echo_json({"mode": "render", "catalog": rendered})
            return
        typer.echo(rendered)
    except estate_catalog.CatalogSourceError as exc:
        typer.echo(f"[bmad-estate] could-not-run: {exc}", err=True)
        raise typer.Exit(code=2) from exc


# The docstring body `mark_retrofit_help` keeps below the (possibly marked) first line.
_BMAD_ESTATE_DOC_BODY = (catalog_bmad_estate.__doc__ or "").partition("\n")[2]
_BMAD_ESTATE_DOC_BODY = "\n" + _BMAD_ESTATE_DOC_BODY if _BMAD_ESTATE_DOC_BODY else ""


def _lag_payload(source_root: Path, report, limit: int) -> dict[str, object]:
    """`promotion-lag --format json`: the report `render` prints, its notes capped by `--limit` as its lines are."""
    entries = report.entries if report is not None else ()
    shown = entries[:limit] if limit > 0 else entries
    return {
        "source": str(source_root),
        "folder_exists": report is not None,
        "scanned": report.scanned if report is not None else 0,
        "awaiting_count": len(entries),
        "median_age_days": report.median_age_days if report is not None else None,
        "notes": [
            {
                "name": entry.path.name,
                "path": str(entry.path),
                "age_days": entry.age_days,
                "capture_type": entry.capture_type,
                "hub": entry.hub,
            }
            for entry in shown
        ],
        "receipts": report.receipts if report is not None else 0,
        "spent": report.spent if report is not None else 0,
        "unreadable": list(report.unreadable) if report is not None else [],
    }


def _compile_payload(result, *, skipped: str | None = None) -> dict[str, object]:
    """`graph compile --format json`: the counts and store its text line names, or why an overlapping run skipped."""
    return {
        "node_count": result.node_count if result is not None else None,
        "invalidated_count": result.invalidated_count if result is not None else None,
        "stale_count": result.stale_count if result is not None else None,
        "store_path": str(result.store_path) if result is not None else None,
        "warnings": list(result.warnings) if result is not None else [],
        "skipped": skipped,
    }


def _refresh_payload(
    mode: str,
    refreshed: list[str],
    skipped: list[str],
    counts: dict[str, int],
    index_path: str | None,
    warnings: list[str],
) -> dict[str, object]:
    """`index refresh --format json`: what it refreshed and skipped, each count it took, and its index."""
    return {
        "mode": mode,
        "refreshed": refreshed,
        "skipped": skipped,
        "counts": counts,
        "index_path": index_path,
        "warnings": warnings,
    }


def main(argv: list[str] | None = None) -> int | None:
    """Run the CLI on ``argv`` (``sys.argv[1:]`` when None); Click exits through ``SystemExit`` as before.

    The listing is marked only when help is asked for, so an ordinary command reads no flag it does not need.
    """
    tokens = sys.argv[1:] if argv is None else argv
    if any(token in {"-h", "--help"} for token in tokens):
        mark_retrofit_help()
    return app(args=argv)


@app.command("hub")
def hub_cmd(
    name: str = typer.Argument(..., help="Hub name under .agents/memory/hubs/."),
    output_format: OutputFormat = _FORMAT_OPTION,
    as_json: bool = _JSON_OPTION,
) -> None:
    """Print a hub listing derived from the records (SCRIBE-CAP-53).

    WHEN a hub is read, the listing comes from the records. The hub file keeps its
    title and `Read when:` line; a flag-on capture does not rewrite it.
    """
    from pyforge.scribe.capture import read_hub

    try:
        listing = read_hub(_MEMORY_ROOT, name)
    except ValueError as exc:
        typer.echo(str(exc), err=True)
        raise typer.Exit(code=2) from exc
    if _wants_json(output_format, as_json):
        _echo_json({"hub": name, "listing": listing})
        return
    typer.echo(listing, nl=False)


if __name__ == "__main__":
    main()
