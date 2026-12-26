"""``marshal factory attach`` and ``marshal factory resume``, the ``factory`` verb group's parser, and the run
directory and journal helpers a loop home's readers share (``cli/gate.py``, ``cli/land.py``, ``cli/retire.py``,
``cli/status.py``).

**Both verbs refuse while the loop homes are parked** (``core.status.TICKET_MODE_VERIFIED`` is ``False``):
``parked_verb`` prints one line on standard error naming ``MRS-LOOP-019`` and the reason, and returns marshal's usage
exit code before any launch. ``marshal factory dispatch`` runs a story.

**The run journal.** One Marshal run is one directory, ``<tier-3>/runs/<run_id>``, with one ``journal.jsonl``. An
``intent`` entry is appended (``fsync``) before the act it names and an ``outcome`` entry after it (AD-6), each
carrying the harness's own run id as a plain correlation field, never as a key or a path (AD-25). A ``run-launch``
pair records a launch, a ``run-resume`` pair a resume, and one ``supervisor-spawn`` observation records that
supervision was attempted and how it went (Story 82.4).

**``run_attach``** never mutates run state and never selects among runs: ``bmad-loop attach`` defaults to the latest.
It builds no ``Envelope``: its two precondition gates print a plain finding line and return the exit code of that
finding's verdict (``core.verdict``, never a bare literal, AD-7); otherwise it hands the terminal to the multiplexer
and relays ``bmad-loop attach``'s exit code through ``core.verdict.relay_exit_code``, which passes ``0``, ``1`` and
``EXIT_SIGINT`` and collapses anything else to the ERROR rung, since ``cli/main.py`` admits only
``GUARDED_EXIT_CODES`` from a handler.

**``run_resume``** (AD-3/AD-25/AD-45). It finds the newest Marshal run directory for ``slug`` (``MRS-LOOP-011`` if
there is none), folds its journal for the harness's run id, and reads that run's status **live** through
``HarnessPort.run_status_snapshot``: the journal only says which run to check, never whether its escalation still
stands. An unresolved escalation refuses with ``MRS-LOOP-010`` before any spawn, mint or journal write; a status that
cannot be read warns with ``MRS-LOOP-012`` and proceeds. It then mints a fresh run id, journals a ``run-resume``
intent carrying AD-45's four back-reference fields (``story_key``, ``reason``, ``resolution_reference``,
``resolver``), launches ``HarnessPort.resume`` detached, journals the outcome and spawns a supervisor sidecar last, so
the sidecar's own check finds that outcome on disk. ``bmad-loop resume`` rebuilds its scope from pinned state, so the
verb takes no story selector.

**The retry escalation (AD-26).** After the escalation gate and before the resume, a deferred story that reached its
run's ``max_dev_attempts`` or ``max_review_cycles`` ceiling raises ``[adapter].model`` in the home's
``.bmad-loop/policy.toml`` to ``[adapter.review].model``: a floor-raise only, and idempotent. The ceilings are the ones
the run's own launch intent recorded, or the file's when it recorded none (Story 82.6). The change is decided first,
named in the intent, and written only once that intent is durable, so no model change exists without a record of it;
the outcome's ``escalation_applied`` says whether the write took effect, and a failed write is ``MRS-LOOP-016``
(WARN), never an aborted resume.

**The supervisor sidecar (AD-9/AD-20/AD-32).** ``_spawn_supervisor_sidecar`` starts ``python -m
pyforge.marshal.supervisor`` with the home, the slug, the run id, the watched pid, its own log path, the idle
threshold, the four budget ceilings and the usage-staleness window (never shorter than the longest session the rendered
policy allows, Story 82.5), all read from one policy composition. ``data["supervisor_log"]`` is reported whether or not
the spawn succeeded: it is the detached sidecar's only diagnostic channel.

**The codes** (``core/findings.py``, ``core/verdict.py``). ``MRS-LOOP-001`` (a malformed slug) is UNEVALUABLE.
``MRS-LOOP-002`` (the home is not provisioned), ``003`` (nothing is running, a retry is safe), ``010`` and ``011``
(resume refused) are ERROR. ``MRS-LOOP-006`` (launched, its outcome not journaled), ``007`` (no supervisor), ``008``
(the project policy layer raised findings), ``012``, ``016``, ``017`` (the enabled wire layer did not apply), ``018``
(the spawn observation not journaled) and ``019`` (the homes are parked) are WARN: a live process is never reported as
a failure over a gap in its paper trail.
"""

from __future__ import annotations

import argparse
import getpass
import json
import os
import secrets
import sys
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass
from datetime import datetime, timezone
from functools import partial, wraps
from pathlib import Path

import tomlkit
from pyforge.core.planning_store import PlanningStoreError, execution_dir
from pyforge.core.process import PosixProcess, ProcessError, ProcessPort

from ..adapters.fs_local import FsError, LocalFs
from ..adapters.harness_bmadloop import (
    ADAPTER_REVIEW_MODEL_STOCK_DEFAULT,
    RENDERED_SESSION_TIMEOUT_MIN,
    HarnessError,
    HarnessPolicyWriteError,
    attempt_wire_layer,
    resolve_loop_runner,
    write_policy_document,
)
from ..core import harness_profile, policy
from ..core import status as status_core
from ..core.identity import normalize, render_feed_key
from ..core.journal import (
    JournalEntry,
    JournalEntryId,
    Phase,
    build_entry,
    fold,
    mint_run_id,
    prepare_for_write,
    sidecar_texts_for_lines,
)
from ..core.model import Finding, Severity, build_envelope
from ..core.supervise import EscalationStatus, evaluate_escalation, evaluate_retry_escalation
from ..core.verdict import EXIT_USAGE, compute_verdict, exit_code_for, relay_exit_code
from ..ports.fs import FsPort
from ..ports.harness import DeferredStory, HarnessPort
from .config import (
    PolicyIOError,
    _read_project_policy,
    _suppress_downstream_pipe_close,
    conventional_project_policy_path,
    read_repo_policy_defaults,
)
from .init import _home_path

# The run journal's own filename, under the run directory (architecture.md's
# own "line-delimited JSON files under the run directory is the seed
# decision" -- Persistence backend for journals). ``_LOG_FILENAME`` is
# the harness's own redirected-log target -- a SEPARATE file from the journal,
# never the same one: the journal is structured JSONL Marshal itself writes,
# the log is bmad-loop's own raw stdout/stderr text, left for an operator to
# read directly.
# CAP-4: loop-home FILE read -- marshal's own file: the journal marshal writes in its own run dir, not bmad-loop run state
_JOURNAL_FILENAME = "journal.jsonl"
_LOG_FILENAME = "harness.log"
# The supervisor sidecar's OWN redirected stdout/stderr -- a SEPARATE file
# from the harness's own _LOG_FILENAME, since they are two distinct detached
# processes (Story 3.4, AD-9).
_SUPERVISOR_LOG_FILENAME = "supervisor.log"

# The "kind" of a launch's intent/outcome pair, which every reader of a run
# journal looks for.
_LAUNCH_KIND = "run-launch"
# Story 3.7's own resume kind -- a SEPARATE intent/outcome pair from
# `_LAUNCH_KIND` above (a resume is a distinct action from a launch, and mints
# its own Marshal run id).
_RESUME_KIND = "run-resume"
# Story 82.4 (DW-FU-3-4-7): the ONE observation a resume journals about the
# supervisor sidecar spawn -- its pid, or the error that stopped it. An
# observation, not an intent/outcome pair: the spawn is a fire-and-forget side
# effect whose only durable fact is "supervision was attempted, and how it went".
_SPAWN_KIND = "supervisor-spawn"
# Its counter under `_writer_id()`: after the resume intent (0) and outcome (1).
_SPAWN_COUNTER = 2
# What started the process the sidecar watches, as its journal entry and findings name it.
_RESUME_COMMAND = "bmad-loop resume"


def _warn_policy_compose_findings(findings: list[Finding], policy_findings: list[Finding]) -> None:
    if not policy_findings:
        return
    findings.append(
        Finding(
            code="MRS-LOOP-008",
            severity=Severity.WARN,
            message=(
                "the project policy layer produced "
                f"{len(policy_findings)} finding(s) while composing the "
                "supervisor's idle threshold (the launch itself is "
                "unaffected; every key a finding below names kept its "
                "composed default instead of the project's own value): "
                + "; ".join(f"{finding.code}: {finding.message}" for finding in policy_findings)
            ),
        )
    )


def _compose_home_policy(
    slug: str, *, flags: dict[str, object] | None = None
) -> tuple[policy.EffectivePolicy, list[Finding]]:
    """Story 22.8 / 33.3: fold repo defaults the same way dispatch does."""
    repo_defaults, _repo_finding = read_repo_policy_defaults()
    project_data: dict[str, object] = {}
    read_findings: list[Finding] = []
    candidate = conventional_project_policy_path(slug)
    if candidate.is_file():
        try:
            project_data = dict(_read_project_policy(candidate))
        except PolicyIOError as exc:
            project_data = {}
            read_findings.append(exc.finding)
        except Exception as exc:  # noqa: BLE001 -- supplementary policy read
            project_data = {}
            read_findings.append(
                Finding(
                    code="MRS-POLICY-004",
                    severity=Severity.ERROR,
                    message=str(exc),
                )
            )
    effective, findings = policy.compose(
        project_slug=slug,
        repo_defaults=repo_defaults,
        project=project_data,
        flags=dict(flags or {}),
    )
    return effective, read_findings + list(findings)


def _writer_id() -> str:
    """A fresh, process-scoped, filesystem-safe writer id (the spec's own
    Always bullet): ``f"resume-{os.getpid()}"`` -- always matches
    ``core.journal``'s ``_WRITER_ID_PATTERN`` (a pid is digits-only). One
    CLI invocation is a bounded, sequential, single-process writer, so its
    own ``counter`` (0 for the intent, 1 for the outcome, and -- since Story
    82.4 -- 2 for the one ``supervisor-spawn`` observation
    ``_spawn_supervisor_sidecar`` appends; never a fourth) can never collide
    with another writer's by construction, without any coordination."""
    return f"resume-{os.getpid()}"


def _now_utc() -> datetime:
    """The one CLI-boundary clock read this module performs -- mirrors
    ``cli/init.py``'s own direct ``Path.cwd()``/``os.environ`` reads
    (AD-20's ``ClockPort`` is the supervisor's seam). ``core/journal.py`` itself reads no
    clock (AD-4) -- every timestamp it shapes is a caller-supplied fact."""
    return datetime.now(timezone.utc)


def _format_utc_compact(moment: datetime) -> str:
    """AD-25's ``mint_run_id`` id-component form: ``YYYYMMDDTHHMMSSmmmZ``."""
    return moment.strftime("%Y%m%dT%H%M%S") + f"{moment.microsecond // 1000:03d}Z"


def _format_entry_ts(moment: datetime) -> str:
    """``core.journal.JournalEntry``'s own ``ts`` form:
    ``YYYY-MM-DDTHH:MM:SS.mmmZ`` (millisecond precision, ``T``/``Z`` only --
    see that module's ``_ENTRY_TIMESTAMP_PATTERN``)."""
    return moment.strftime("%Y-%m-%dT%H:%M:%S.") + f"{moment.microsecond // 1000:03d}Z"


def _random_token() -> str:
    """AD-25's ``mint_run_id`` random component: lowercase hex, always
    matches ``core.journal``'s ``_RANDOM_TOKEN_PATTERN``
    (``secrets.token_hex`` never emits anything outside ``[0-9a-f]``)."""
    return secrets.token_hex(4)


def _tier3_path(home: Path, slug: str) -> Path:
    """The loop home's local Tier-3 path -- the SAME computation
    ``cli/init.py``'s ``tier3_backlink`` step already makes (a backlink to
    the canonical store, AD-11): writing under it reaches the canonical
    Tier-3 store through the home's own backlink, never a second path. A station's path is
    ``pyforge.core.planning_store.execution_dir``; a slug that names no station (a fixture's) gets the same path built
    from the slug itself."""
    try:
        return execution_dir(home, slug)
    except PlanningStoreError:
        return home / "_bmad-output" / "projects" / slug / "implementation-artifacts"


def _run_dir(home: Path, slug: str, run_id: str) -> Path:
    """A run's own directory: ``<tier-3>/runs/<run_id>`` -- matches
    architecture.md's "journals and gate records live under the loop home's
    run directory, backed by the canonical Tier-3 store through the home's
    backlink" (NFR-8: survives worktree teardown)."""
    return _tier3_path(home, slug) / "runs" / run_id


def _append_entry(fs: FsPort, run_dir: Path, entry: JournalEntry, *, fsync: bool) -> None:
    """The one write path every journal append in this module uses:
    ``core.journal.prepare_for_write``'s sidecar decision, then the sidecar
    blob (if any) BEFORE the line that references it -- so a reader can
    never observe a line whose ``sidecar_ref`` does not yet resolve -- then
    the line itself via ``FsPort.append_line``. ``fsync`` is the caller's own
    choice (AD-30: ``True`` for ``phase: intent``, ``False`` for
    ``phase: outcome``)."""
    prepared = prepare_for_write(entry)
    if prepared.sidecar_relative_path is not None:
        fs.write_text_atomic(run_dir / prepared.sidecar_relative_path, prepared.sidecar_content)
    fs.append_line(run_dir / _JOURNAL_FILENAME, prepared.line, fsync=fsync)


#: The help of a verb that refuses while the loop homes are parked starts with this mark.
PARKED_HELP_MARK = "[parked]"


def parked_verb(verb: str, handler: Callable[..., int]) -> Callable[..., int]:
    """The parser handler of ``marshal factory <verb>`` for a verb that works a loop home (Story 139.7,
    MARSHL-CAP-309).

    While ``core.status.TICKET_MODE_VERIFIED`` is ``False`` (read at call time), it refuses before any launch: one
    line on standard error naming ``MRS-LOOP-019`` and the reason, and marshal's usage exit code, as a verb whose
    switch is off does. Once it is ``True`` this delegates to ``handler`` (``run_attach``, ``run_resume``)
    unchanged."""

    @wraps(handler)
    def refuse_while_parked(args: argparse.Namespace, **kwargs: object) -> int:
        if not status_core.TICKET_MODE_VERIFIED:
            try:
                print(status_core.parked_refusal_line(f"factory {verb}"), file=sys.stderr)
            except OSError:
                pass
            return EXIT_USAGE
        return handler(args, **kwargs)

    return refuse_while_parked


def _parked_help(text: str) -> str:
    return text if status_core.TICKET_MODE_VERIFIED else f"{PARKED_HELP_MARK} {text}"


def add_factory_subparser(subparsers: argparse._SubParsersAction) -> None:
    """Register the ``factory`` subcommand on ``main.py``'s subparser tree,
    with its nested actions (mirrors ``cli/gate.py``'s own nested-action
    shape)."""
    parser = subparsers.add_parser(
        "factory",
        help="Dispatch, drain, checkpoint and challenge stories (AD-3/AD-22/AD-25).",
        description=(
            "Runs a story in its own worktree (marshal factory dispatch), "
            "drains a station's or the fleet's ready stories (marshal "
            "factory drain), and checkpoints or challenges the work."
        ),
    )
    factory_subparsers = parser.add_subparsers(dest="factory_command", required=True)

    attach_parser = factory_subparsers.add_parser(
        "attach",
        help=_parked_help("Attach to a live run's session -- separate, non-destructive (AD-22)."),
        description=(
            "Execs 'bmad-loop attach', inheriting this process's own "
            "stdio -- interactive by design, and never mutates run state. "
            "Its exit code is PROJECTED, not relayed verbatim: 0, 1 and 130 "
            "pass through, anything else collapses to Marshal's ERROR code "
            "(4). See core.verdict.relay_exit_code."
        ),
    )
    attach_parser.add_argument("slug", help="The BMAD project slug whose loop home to attach to.")
    attach_parser.set_defaults(handler=parked_verb("attach", run_attach))

    resume_parser = factory_subparsers.add_parser(
        "resume",
        help=_parked_help("Resume a paused bmad-loop run, refusing an unresolved escalation (AD-45)."),
        description=(
            "Finds the most recent Marshal run for the loop home, checks "
            "LIVE whether its blocking escalation (if any) is still "
            "unresolved -- refusing before any spawn if so -- then "
            "detach-launches 'bmad-loop resume' and re-attaches a fresh "
            "supervisor, journaling an AD-45 back-reference to the "
            "resolving decision. No --epic/--story/--max-count (bmad-loop "
            "resume itself rebuilds from state-pinned scope only)."
        ),
    )
    resume_parser.add_argument("slug", help="The BMAD project slug whose loop home to resume.")
    resume_parser.add_argument(
        "--format",
        choices=("text", "json"),
        default="text",
        help="Output format (default: text).",
    )
    resume_parser.set_defaults(handler=parked_verb("resume", run_resume))

    from .dispatch import (
        add_factory_dispatch_attach_subparser,
        add_factory_dispatch_resume_subparser,
        add_factory_dispatch_subparser,
        add_factory_drain_subparser,
    )

    add_factory_dispatch_subparser(factory_subparsers)
    add_factory_dispatch_attach_subparser(factory_subparsers)
    add_factory_dispatch_resume_subparser(factory_subparsers)
    # Story 22.7 (FR-193 CAP-7): the fleet-wide sibling of `dispatch`.
    add_factory_drain_subparser(factory_subparsers)

    from .checkpoint import run_factory_checkpoint

    checkpoint_parser = factory_subparsers.add_parser(
        "checkpoint",
        help="Commit a local-only WIP checkpoint for an in-flight session (Story 34.2).",
        description=(
            "Stages and commits every uncommitted change in the active "
            "dispatch worktree or loop home as "
            "'wip: <story> (auto-checkpoint)' — never pushed, never opens a PR."
        ),
    )
    checkpoint_parser.add_argument(
        "slug",
        help="The BMAD project slug whose in-flight worktree to checkpoint.",
    )
    checkpoint_parser.set_defaults(handler=run_factory_checkpoint)

    from .challenge import add_factory_challenge_subparser

    add_factory_challenge_subparser(factory_subparsers)


def _spawn_supervisor_sidecar(
    process: ProcessPort,
    findings: list[Finding],
    data: dict[str, object],
    *,
    fs: FsPort,
    home: Path,
    slug: str,
    run_id: str,
    watched_pid: int,
    run_dir: Path,
) -> None:
    """Resolve the supervisor's supplementary values (the idle threshold, the 4
    budget ceilings, the usage-staleness window) from the project-policy
    composition and spawn the detached sidecar. Mutates ``findings``/``data``
    in place, like every other step of ``run_resume``.

    Deliberately AFTER the caller's own outcome entry has been journaled
    (succeeded or not): everything before it can add findings to the same
    report, and a supervisor that attached before the outcome landed would
    interleave its own observation entries with this module's own append,
    two writers racing one journal file with no ordering guarantee between
    them.

    Story 82.4 adds one entry AFTER the spawn itself -- the
    ``supervisor-spawn`` observation (``_journal_supervisor_spawn``) -- so
    from that point the sidecar may already be appending too. "Last" now
    means last of THIS module's intent/outcome entries: the two writers are
    distinct writer ids, ``append_line`` is line-atomic, and AD-28 orders by
    ``(ts, writer_id, counter)`` rather than file position, so the
    interleaving costs the journal nothing it relied on."""
    supervisor_log = run_dir / _SUPERVISOR_LOG_FILENAME
    # Reported unconditionally, BEFORE the spawn attempt (review finding): this
    # file is the detached supervisor's only diagnostic channel -- its stderr
    # goes nowhere else -- so an operator whose supervisor dies 60s later on an
    # unwritable journal needs the path whether or not the spawn itself
    # succeeded.
    data["supervisor_log"] = str(supervisor_log)

    # --- resolve idle_threshold_minutes for the supervisor's 6th argv -------
    # (Story 3.5, FR-12). Reads the SAME conventional project-policy layer
    # `marshal config` composes against -- a nonexistent file (the common
    # case in this repo's own test fixtures, and for any project with no
    # tuned overrides) composes against an empty project layer, landing on
    # `core.policy.DEFAULT_POLICY`'s own default (25). A read failure (a
    # corrupt or unreadable file) degrades the SAME way: this is a
    # supplementary numeric value for the supervisor's own soft ladder, not
    # a launch precondition, so it must never abort an otherwise-successful
    # harness launch the way a `--project-policy` read failure aborts
    # `marshal config` itself.
    effective_policy, policy_findings = _compose_home_policy(slug)
    # Surfaced into this report -- but RE-TIERED, never extended verbatim
    # (review finding, two passes). The findings themselves must reach the
    # operator: a malformed `idle_threshold_minutes` override in the project's
    # own marshal-policy.toml must never fall back to the code default with
    # zero diagnostic. But MRS-POLICY-001/002/003/004/006 all classify
    # `Verdict.UNEVALUABLE` (exit 1), which is right for `marshal config` --
    # whose whole job IS the policy -- and wrong here, where the policy is a
    # supplementary input read AFTER a real harness process is already live: a
    # caller that retries on non-zero would then double-dispatch the same
    # story. One WARN-tier MRS-LOOP-008 carries every underlying message
    # instead, preserving the diagnostic without inverting the resume's own
    # verdict.
    #
    # The wording says "every key a finding names", never "the threshold"
    # (follow-up review finding): `compose()` is called over the WHOLE 19-key
    # vocabulary, so an unknown key or a malformed `max_dev_attempts`
    # anywhere in the project's policy file lands here too, and a diagnostic
    # that names the wrong key sends the operator hunting a defect that is not
    # there.
    _warn_policy_compose_findings(findings, policy_findings)
    # Story 28.2 / 33.3: the wire disposition, resolved from the same policy
    # composition; the overlay is written into the home when the layer applies.
    context_layers = policy.resolve_context_layers(effective_policy)
    wire_layer = context_layers[harness_profile.WIRE_LAYER_NAME]
    adapter_name = harness_profile.bmadloop_adapter_for_preference(effective_policy.harness_preference.value)
    if adapter_name:
        wire_payload = attempt_wire_layer(
            loop_home=home,
            adapter_name=adapter_name,
            wire_layer=wire_layer,
            repo_root=Path.cwd(),
        ).journal_payload()
    else:
        enabled = harness_profile.resolve_wire_enabled(wire_layer["enabled"], wrapper_declared=False)
        wire_payload = harness_profile.WireWrap(
            applied=False,
            reason=(
                "the declared [context] wire layer is enabled, but no "
                "adapter was resolved to attempt a bmad-loop profile overlay"
            )
            if enabled
            else None,
            aggressiveness=(wire_layer["aggressiveness"] if enabled else None),
        ).journal_payload()
    data["wire"] = wire_payload
    reason = wire_payload.get("reason")
    if wire_payload.get("applied") is False and isinstance(reason, str) and reason:
        if bool(wire_layer["enabled"]):
            findings.append(Finding(code="MRS-LOOP-017", severity=Severity.WARN, message=reason))
    idle_threshold_minutes = effective_policy.seed_view()["idle_threshold_minutes"].value
    # Story 3.6's 4 budget-ceiling values -- resolved from the SAME
    # `effective_policy` composition idle_threshold_minutes above already
    # reads (never a second `compose()` call), and appended as argv
    # positionals 7-10, mirroring idle_threshold_minutes's own 6th-argv
    # wiring exactly.
    max_tokens_per_story = effective_policy.seed_view()["max_tokens_per_story"].value
    max_tokens_per_run = effective_policy.seed_view()["max_tokens_per_run"].value
    max_wall_clock_minutes_per_story = effective_policy.seed_view()["max_wall_clock_minutes_per_story"].value
    max_wall_clock_minutes_per_run = effective_policy.seed_view()["max_wall_clock_minutes_per_run"].value
    # Story 82.5 (DW-FU-3-6-6): the usage-staleness window is its OWN value --
    # never shorter than the longest session the rendered policy allows, since
    # bmad-loop writes `state.json` only at session boundaries. The 11th argv
    # positional; the idle threshold stays the idle ladder's window alone.
    usage_staleness_window_minutes = max(idle_threshold_minutes, RENDERED_SESSION_TIMEOUT_MIN)

    # Story 28.6 (CAP-8): sidecar the supervisor reads once at attach --
    # threshold + wire layer from the same composition site as dispatch.
    # Story 46.4: gate on ``wire_payload["applied"]``, the disposition
    # resolved above against the REAL harness profile, never on the raw policy
    # value: ``"auto"`` applies only under a real wrapper.
    if wire_payload.get("applied"):
        compression_sidecar = {
            "escalation_threshold": policy.resolve_compression_escalation_threshold(effective_policy),
            "wire": {
                "enabled": True,
                "aggressiveness": wire_payload["aggressiveness"],
            },
        }
        try:
            fs.write_text_atomic(
                run_dir / "compression-ladder.json",
                json.dumps(compression_sidecar, sort_keys=True) + "\n",
            )
        except FsError:
            # Supplementary tuning surface -- never abort an otherwise-
            # successful harness launch (same posture as MRS-LOOP-008).
            pass

    try:
        supervisor_pid = process.spawn_detached(
            [
                sys.executable,
                "-m",
                "pyforge.marshal.supervisor",
                str(home),
                slug,
                run_id,
                str(watched_pid),
                str(supervisor_log),
                str(idle_threshold_minutes),
                str(max_tokens_per_story),
                str(max_tokens_per_run),
                str(max_wall_clock_minutes_per_story),
                str(max_wall_clock_minutes_per_run),
                str(usage_staleness_window_minutes),
            ],
            cwd=home,
            log_path=supervisor_log,
        )
    except ProcessError as exc:
        # The harness launch already succeeded (a live process exists) --
        # losing supervision degrades the run to unsupervised, never
        # invalidates the launch: WARN, the same tier as MRS-LOOP-006's own
        # "a different paper-trail gap over an already-successful launch".
        findings.append(
            Finding(
                code="MRS-LOOP-007",
                severity=Severity.WARN,
                message=(
                    # `supervisor_log` quoted at construction (review
                    # finding): `_render_text` deliberately does NOT quote
                    # finding MESSAGES -- its own comment states the split
                    # and requires "every message that interpolates an
                    # untrusted value quotes it at construction instead",
                    # which the `MRS-LOOP-001`/`002` sites above already do
                    # (`{slug!r}`, `{str(home)!r}`). This message shipped
                    # with a RAW path derived from `BMAD_LOOP_HOME_ROOT`,
                    # which `cli/init.py::_loop_home_root` reads unvalidated
                    # and only anchors to absolute -- so a newline in it
                    # forged whole lines of this report (a second
                    # `findings:` block, on a run that genuinely launched at
                    # rc=0), reintroducing on this story's own new finding
                    # exactly the defect a prior pass fixed for `--story`
                    # and raw feed keys.
                    f"{_RESUME_COMMAND} launched (pid {watched_pid}) but its "
                    f"supervisor could not be spawned: {exc} -- the run "
                    f"continues unsupervised (supervisor log: "
                    f"{str(supervisor_log)!r})"
                ),
            )
        )
        # Story 82.4: the failed spawn is recorded in the run journal too, not
        # only on stdout (see `_journal_supervisor_spawn`) -- after the
        # MRS-LOOP-007 finding, so a failure to journal it (MRS-LOOP-018)
        # reads as the second finding about the same spawn.
        _journal_supervisor_spawn(
            fs,
            findings,
            run_dir=run_dir,
            run_id=run_id,
            watched_pid=watched_pid,
            supervisor_pid=None,
            error=str(exc),
        )
    else:
        data["supervisor_pid"] = supervisor_pid
        _journal_supervisor_spawn(
            fs,
            findings,
            run_dir=run_dir,
            run_id=run_id,
            watched_pid=watched_pid,
            supervisor_pid=supervisor_pid,
            error=None,
        )


def _journal_supervisor_spawn(
    fs: FsPort,
    findings: list[Finding],
    *,
    run_dir: Path,
    run_id: str,
    watched_pid: int,
    supervisor_pid: int | None,
    error: str | None,
) -> None:
    """Story 82.4 (DW-FU-3-4-7): journal the supervisor spawn -- exactly one
    ``supervisor-spawn`` observation per attempt, so a later reader of the run
    journal can tell "supervision was never attempted" from "it was attempted
    and went wrong" -- the very condition (a supervisor that dies before its
    own first write) that makes a run unsupervised.

    Payload: ``{supervisor_pid, watched_pid, launched_via}`` on success, the
    same with ``supervisor_pid: None`` plus ``error`` when the spawn raised.
    Written under ``JournalEntryId(_writer_id(), 2)``. The sidecar may already
    be running and appending when this lands, so the order of the two writers'
    entries is undefined; they are distinct writer ids and ``append_line`` is
    line-atomic, which is the property the journal relies on (AD-28's order is
    by ``(ts, writer_id, counter)``, never by file position).

    A failure to journal it (``FsError``) registers ``MRS-LOOP-018`` (WARN)
    and never changes the launch's outcome or exit code -- the harness process
    is already live and the observation is only the paper trail."""
    payload: dict[str, object] = {
        "supervisor_pid": supervisor_pid,
        "watched_pid": watched_pid,
        "launched_via": _RESUME_COMMAND,
    }
    if error is not None:
        payload["error"] = error
    try:
        entry = build_entry(
            id=JournalEntryId(_writer_id(), _SPAWN_COUNTER),
            ts=_format_entry_ts(_now_utc()),
            run_id=run_id,
            kind=_SPAWN_KIND,
            phase=Phase.OBSERVATION,
            payload=payload,
        )
        _append_entry(fs, run_dir, entry, fsync=False)
    except (FsError, ValueError) as exc:
        findings.append(
            Finding(
                code="MRS-LOOP-018",
                severity=Severity.WARN,
                message=(
                    f"the supervisor spawn ({_RESUME_COMMAND}, watched pid {watched_pid}) could not be "
                    f"journaled in {str(run_dir)!r}: {exc} -- the launch itself is unaffected, but "
                    "this run's journal does not record that supervision was attempted"
                ),
            )
        )


def _latest_run_dir(home: Path, slug: str) -> Path | None:
    """The most recent Marshal run directory for ``slug`` under this loop
    home's Tier-3 store (``<tier3>/runs/<slug>-*``, sorted -- AD-25's own
    "sortable chronologically within a slug"), or ``None`` if none exists.
    A plain ``Path.glob``, not routed through ``FsPort`` (no directory-
    listing primitive exists on that port; adding one for this single,
    read-only caller would be disproportionate -- mirrors this module's own
    ``_prior_attempt_keys``/``_large_spec_bytes`` precedent, Story 3.6)."""
    runs_dir = _tier3_path(home, slug) / "runs"
    try:
        candidates = sorted(path for path in runs_dir.glob(f"{slug}-*") if path.is_dir())
    except OSError:
        return None
    return candidates[-1] if candidates else None


def _resolve_harness_run_id_for_resume(fs: FsPort, run_dir: Path, run_id: str) -> str | None:
    """``run_dir``'s own launch OUTCOME entry's ``harness_run_id`` field --
    the SAME lookup ``supervisor/__main__.py::_resolve_harness_run_id``
    performs, reproduced here rather than imported (this module already
    duplicates several of that module's own small, pure, private helpers
    across the identical AD-9 boundary -- e.g. ``_tier3_path``/``_run_dir``
    below). Checks BOTH ``_LAUNCH_KIND`` and ``_RESUME_KIND`` (a run this
    resume is chaining off of may itself have been minted by an earlier
    ``marshal factory resume``, whose own outcome entry carries the SAME
    field under the other kind) -- ``None`` if the journal cannot be read,
    or neither kind has a matching outcome entry with a real
    ``harness_run_id``."""
    try:
        text = fs.read_text(run_dir / _JOURNAL_FILENAME)
    except FsError:
        return None
    lines = text.split("\n") if text is not None else []
    fold_result = fold(lines)
    for kind in (_LAUNCH_KIND, _RESUME_KIND):
        for entry in fold_result.by_kind(kind):
            if entry.run_id != run_id or entry.phase is not Phase.OUTCOME:
                continue
            candidate = entry.payload.get("harness_run_id")
            if isinstance(candidate, str) and candidate:
                return candidate
    return None


def _render_story_key_best_effort(raw: str | None) -> str | None:
    """Marshal's own canonical dot form for a harness-native story key
    (``core.identity``'s own ``normalize``/``render_feed_key``), falling
    back to ``raw`` unchanged when it does not parse -- mirrors
    ``supervisor/__main__.py::_feed_key_form``'s identical convention and
    identical rationale (a key this package cannot normalize is still
    better attribution than none). ``None`` in, ``None`` out."""
    if raw is None:
        return None
    try:
        return render_feed_key(normalize(raw))
    except ValueError:
        return raw


_POLICY_TOML_RELATIVE_PATH = Path(".bmad-loop") / "policy.toml"


def _read_policy_document(fs: FsPort, home: Path) -> tomlkit.TOMLDocument | None:
    """The loop home's ALREADY-ON-DISK ``.bmad-loop/policy.toml`` parsed with
    ``tomlkit`` (comment-preserving, so a caller that patches one key can hand
    the same document back to ``write_policy_document``), read through the
    injected ``FsPort``. ``None`` -- never an exception -- for an unreadable,
    absent or malformed file: every caller treats "no usable file" as "nothing
    to compare against / nothing to patch"."""
    try:
        text = fs.read_text(home / _POLICY_TOML_RELATIVE_PATH)
    except FsError:
        return None
    if text is None:
        return None
    try:
        return tomlkit.parse(text)
    except tomlkit.exceptions.ParseError:
        return None


def _valid_ceilings(max_dev_attempts: object, max_review_cycles: object) -> tuple[int, int] | None:
    """``(max_dev_attempts, max_review_cycles)`` when BOTH are a plain ``int``
    of at least ``1``, else ``None`` -- the one guard both ceiling sources
    share (``_ceilings_of``: the on-disk ``[limits]`` table and the ceilings a
    launch journaled).

    ``bool`` is an ``int`` subclass in Python, and ``render_policy_toml``
    itself refuses to render either key below 1 (its own load-time floor
    mirrors bmad_loop's own loader) -- but that guard lives in the RENDER
    path, never in a READ-BACK of an on-disk file that could have been
    hand-edited since, nor of a journal line. Rejecting both a non-``int`` and
    a non-positive value here is the same "a malformed source degrades to no
    escalation, never a crash or a spurious fire" discipline Story 3.12's
    review settled on (an unguarded ``max_dev_attempts = 0`` would make
    ``story.attempt >= 0`` trivially true for every deferred story,
    escalating on every resume regardless of real struggle; an unguarded
    ``= true`` would silently become ceiling ``1``)."""
    if (
        not isinstance(max_dev_attempts, int)
        or isinstance(max_dev_attempts, bool)
        or max_dev_attempts < 1
        or not isinstance(max_review_cycles, int)
        or isinstance(max_review_cycles, bool)
        or max_review_cycles < 1
    ):
        return None
    return int(max_dev_attempts), int(max_review_cycles)


def _ceilings_of(limits: object) -> tuple[int, int] | None:
    """``_valid_ceilings`` over a ``[limits]``-shaped table -- a rendered or
    on-disk policy's own, or the ``limits`` mapping a launch intent carries
    (the same two key names). ``None`` for anything that is not a mapping."""
    if not isinstance(limits, Mapping):
        return None
    return _valid_ceilings(limits.get("max_dev_attempts"), limits.get("max_review_cycles"))


def _read_text_or_none(fs: FsPort, run_dir: Path, relative: str) -> str | None:
    """``run_dir / relative`` read through ``fs``, ``None`` for an absent or
    unreadable file -- ``_launch_limits_for_resume``'s one read primitive, for
    a run's journal and for the sidecar blobs it references."""
    try:
        return fs.read_text(run_dir / relative)
    except FsError:
        return None


def _launch_limits_for_resume(fs: FsPort, home: Path, slug: str, harness_run_id: str) -> tuple[int, int] | None:
    """The ``[limits]`` ceilings the run being resumed was LAUNCHED under
    (Story 82.6, DW-3-12-1), as its own launch intent journaled them -- the
    counters a deferred story accumulated (``DeferredStory.attempt``/
    ``.review_cycle``) are judged against THESE, never against whatever
    ``policy.toml`` says now (a later render may have replaced it).

    Scans every Marshal run directory for ``slug`` (newest first -- the run
    this resume chains off may itself be a ``run-resume``, whose journal
    records no launch) for the ``run-launch`` OUTCOME whose ``harness_run_id``
    is ``harness_run_id``, and returns that run's launch-INTENT ``limits``.
    ``None`` -- the caller then falls back to the on-disk file -- when no such
    run is found, its journal cannot be read, or the launch recorded no valid
    ceilings.

    A plain ``Path.glob`` for the run directories, journals read through
    ``fs`` with sidecar blobs resolved (an intent past AD-30's 4 KiB
    threshold carries only a ``sidecar_ref``): mirrors ``_latest_run_dir`` and
    ``_resolve_harness_run_id_for_resume`` just above."""
    runs_dir = _tier3_path(home, slug) / "runs"
    try:
        run_dirs = sorted((path for path in runs_dir.glob(f"{slug}-*") if path.is_dir()), reverse=True)
    except OSError:
        return None

    for run_dir in run_dirs:
        text = _read_text_or_none(fs, run_dir, _JOURNAL_FILENAME)
        if text is None:
            continue
        lines = text.split("\n")
        folded = fold(
            lines,
            sidecars=sidecar_texts_for_lines(lines, read_sidecar=partial(_read_text_or_none, fs, run_dir)),
        )
        launches = [entry for entry in folded.by_kind(_LAUNCH_KIND) if entry.run_id == run_dir.name]
        if not any(
            entry.phase is Phase.OUTCOME and entry.payload.get("harness_run_id") == harness_run_id for entry in launches
        ):
            continue
        for entry in launches:
            if entry.phase is Phase.INTENT:
                return _ceilings_of(entry.payload.get("limits"))
        return None
    return None


def _crossing_deferred_story_keys(
    deferred: Sequence[DeferredStory], max_dev_attempts: int, max_review_cycles: int
) -> list[str]:
    """The harness-native ``story_key`` of every ``deferred`` story crossing
    its own ``max_dev_attempts``/``max_review_cycles`` ceiling -- the SAME
    condition ``core.supervise.evaluate_retry_escalation`` folds into a bare
    ``bool``. That classifier deliberately returns no story-level detail
    (see its own docstring for why), but the ``run-resume`` journal's own
    ``escalated_stories`` field (the AC's own "naming the trigger") needs
    exactly that detail -- this is a reporting-only re-scan over the
    IDENTICAL condition the classifier already evaluated, never a second,
    independent decision (the classifier alone still decides WHETHER to
    escalate; this only decides what to NAME once it has)."""
    return [
        story.story_key
        for story in deferred
        if story.attempt >= max_dev_attempts or story.review_cycle >= max_review_cycles
    ]


@dataclass(frozen=True)
class _RetryEscalationPlan:
    """Story 82.6 (DW-3-12-3): the retry-escalation floor-raise
    ``_plan_retry_escalation`` DECIDED but did not write -- ``document`` is the
    on-disk ``policy.toml`` already patched in memory (``[adapter].model``
    set to ``to_model``), what ``_write_retry_escalation`` hands to
    ``write_policy_document`` once ``run_resume``'s intent naming this very
    change is durable. ``stories`` are the crossing deferred stories in
    Marshal's dot form (the AC's own "naming the trigger")."""

    document: tomlkit.TOMLDocument
    policy_path: Path
    from_model: str
    to_model: str
    stories: tuple[str, ...]


def _plan_retry_escalation(
    fs: FsPort,
    home: Path,
    slug: str,
    harness_run_id: str,
    deferred: Sequence[DeferredStory],
) -> _RetryEscalationPlan | None:
    """Story 3.12's own CAP-2 mechanism (AD-26), DECISION half (Story 82.6
    split the write off as ``_write_retry_escalation``): reads the loop
    home's ALREADY-ON-DISK ``.bmad-loop/policy.toml`` (never a fresh
    ``policy.compose()`` -- see ``run_resume``'s own module-docstring
    paragraph for why reading is the faithful source here), and if any
    ``deferred`` story has reached its own run's configured ceiling
    (``core.supervise.evaluate_retry_escalation``) AND the on-disk
    ``[adapter].model`` does not already equal ``[adapter.review].model``,
    returns the floor-raise as a plan -- ``[adapter].model`` set to the
    latter in memory only. Nothing is written here.

    The ceilings are the ones the resumed run was LAUNCHED under
    (``_launch_limits_for_resume``, Story 82.6 / DW-3-12-1); only a run whose
    launch recorded none falls back to the on-disk file's own ``[limits]``
    table, as before.

    Returns ``None`` -- never raises, never registers a finding -- for every
    degrading case: an empty ``deferred`` (nothing to evaluate -- checked
    first, before any I/O, mirroring ``_resolve_model_tiering``'s own "an
    empty preview is a no-op" guard), an unreadable or malformed on-disk
    ``policy.toml``, no valid ceilings from either source, no story actually
    crossing its ceiling, an ``[adapter].model`` that cannot be read as a
    non-empty string, or the floor-raise already being applied
    (``from_model == to_model`` -- the mechanism's own "bounded, never
    re-fires" idempotence). ``[adapter.review].model`` missing entirely
    falls back to ``ADAPTER_REVIEW_MODEL_STOCK_DEFAULT`` (``_POLICY_TEMPLATE``'s
    own baseline) -- never expected on a real rendered file (see that
    constant's own docstring), but this read-back must not crash on one that
    somehow lacks it."""
    if not deferred:
        return None

    doc = _read_policy_document(fs, home)
    if doc is None:
        return None

    ceilings = _launch_limits_for_resume(fs, home, slug, harness_run_id)
    if ceilings is None:
        ceilings = _ceilings_of(doc.get("limits"))
    if ceilings is None:
        return None
    max_dev_attempts, max_review_cycles = ceilings

    if not evaluate_retry_escalation(deferred, max_dev_attempts, max_review_cycles):
        return None

    adapter_table = doc.get("adapter")
    if not isinstance(adapter_table, Mapping):
        return None
    from_model = adapter_table.get("model")
    if not isinstance(from_model, str) or not from_model:
        return None
    review_table = adapter_table.get("review")
    to_model = review_table.get("model") if isinstance(review_table, Mapping) else None
    if not isinstance(to_model, str) or not to_model:
        to_model = ADAPTER_REVIEW_MODEL_STOCK_DEFAULT

    if from_model == to_model:
        # Already escalated (or the two coincidentally already agree) --
        # floor-raise-only, idempotent: no write, no re-fire (the spec's own
        # "bounded" AC).
        return None

    doc["adapter"]["model"] = to_model

    crossing = _crossing_deferred_story_keys(deferred, max_dev_attempts, max_review_cycles)
    return _RetryEscalationPlan(
        document=doc,
        policy_path=home / _POLICY_TOML_RELATIVE_PATH,
        from_model=from_model,
        to_model=to_model,
        stories=tuple(_render_story_key_best_effort(key) or key for key in crossing),
    )


def _write_retry_escalation(plan: _RetryEscalationPlan, home: Path, findings: list[Finding]) -> bool:
    """Story 3.12's own CAP-2 mechanism, WRITE half: persists ``plan``'s
    patched document via ``adapters.harness_bmadloop.write_policy_document``
    -- called by ``run_resume`` only AFTER its ``run-resume`` intent, which
    names this very floor-raise, is durable (Story 82.6, DW-3-12-3).

    ``True`` when the write took effect. A genuine write failure
    (``HarnessPolicyWriteError``) is the ONE case that registers a finding
    here -- ``MRS-LOOP-016`` (``WARN``), naming the attempted
    ``from_model -> to_model`` transition, mirroring ``MRS-LOOP-015``'s
    identical "an already-viable resume/launch is never aborted over a
    best-effort policy write" precedent -- and returns ``False``: the write
    did not actually take effect, so the resume proceeds on whatever model
    was already on disk, exactly as the spec's own I/O matrix names."""
    try:
        write_policy_document(plan.document, home)
    except HarnessPolicyWriteError as exc:
        findings.append(
            Finding(
                code="MRS-LOOP-016",
                severity=Severity.WARN,
                message=(
                    f"could not persist the retry-escalation floor-raise "
                    f"({plan.from_model!r} -> {plan.to_model!r}) to {plan.policy_path}: "
                    f"{exc} -- resuming un-escalated"
                ),
            )
        )
        return False
    return True


def run_resume(
    args: argparse.Namespace,
    *,
    fs: FsPort | None = None,
    harness: HarnessPort | None = None,
    process: ProcessPort | None = None,
) -> int:
    fs = fs if fs is not None else LocalFs()
    harness = harness if harness is not None else resolve_loop_runner()
    process = process if process is not None else PosixProcess()

    slug = args.slug
    findings: list[Finding] = []
    data: dict[str, object] = {"slug": slug}

    # --- slug shape -- blocking, before ANY filesystem/harness touch --------
    if not policy.is_valid_project_slug(slug):
        findings.append(
            Finding(
                code="MRS-LOOP-001",
                severity=Severity.ERROR,
                message=(
                    f"malformed project slug {slug!r} -- must be one safe "
                    "path segment (letters, digits, '.', '_', '-'; not '.' "
                    "or '..'; at most 255 characters)"
                ),
            )
        )
        return _emit(args, data, findings)

    # --- loop home + Tier-3 backlink must be provisioned ---------------------
    # MRS-LOOP-002 covers every way a home can fail to be provisioned.
    try:
        home = _home_path(slug)
    except (RuntimeError, OSError) as exc:
        findings.append(
            Finding(
                code="MRS-LOOP-002",
                severity=Severity.ERROR,
                message=f"resolving the loop-home root: {exc}",
            )
        )
        return _emit(args, data, findings)
    data["home"] = str(home)

    if not fs.is_dir(home):
        findings.append(
            Finding(
                code="MRS-LOOP-002",
                severity=Severity.ERROR,
                message=(
                    f"loop home not provisioned: {str(home)!r} is not a directory -- run 'marshal init {slug}' first"
                ),
                path=str(home),
            )
        )
        return _emit(args, data, findings)

    tier3_path = _tier3_path(home, slug)
    try:
        tier3_target = fs.read_symlink_target(tier3_path)
    except FsError as exc:
        findings.append(
            Finding(
                code="MRS-LOOP-002",
                severity=Severity.ERROR,
                message=(f"cannot read the loop home Tier-3 backlink {str(tier3_path)!r}: {exc}"),
                path=str(tier3_path),
            )
        )
        return _emit(args, data, findings)
    if tier3_target is None or not fs.is_dir(tier3_path):
        findings.append(
            Finding(
                code="MRS-LOOP-002",
                severity=Severity.ERROR,
                message=(
                    f"loop home Tier-3 backlink not provisioned or dangling: "
                    f"{str(tier3_path)!r} -- run 'marshal init {slug}' first"
                ),
                path=str(tier3_path),
            )
        )
        return _emit(args, data, findings)

    # --- find the most recent Marshal run for this slug ----------------------
    prior_run_dir = _latest_run_dir(home, slug)
    if prior_run_dir is None:
        findings.append(
            Finding(
                code="MRS-LOOP-011",
                severity=Severity.ERROR,
                message=(f"no resumable run found for {slug!r} under {str(tier3_path / 'runs')!r}"),
            )
        )
        return _emit(args, data, findings)
    prior_run_id = prior_run_dir.name
    data["resumed_from_run"] = prior_run_id

    harness_run_id = _resolve_harness_run_id_for_resume(fs, prior_run_dir, prior_run_id)
    if harness_run_id is None:
        findings.append(
            Finding(
                code="MRS-LOOP-011",
                severity=Severity.ERROR,
                message=(
                    f"run {prior_run_id!r}'s harness_run_id could not be "
                    "recovered from its own journal -- nothing to resume"
                ),
            )
        )
        return _emit(args, data, findings)
    data["harness_run_id"] = harness_run_id

    # --- live escalation-refusal gate (AD-45) --------------------------------
    # NEVER trusts the historical journal for the resolved/unresolved
    # question -- only for discovering which harness_run_id to check (the
    # spec's own Always bullet).
    status_snapshot = harness.run_status_snapshot(home, harness_run_id)
    if status_snapshot is None:
        # Review finding: a read/parse failure at exactly this live gate must
        # never be SILENT -- the gate's whole purpose is to positively
        # confirm the escalation is resolved before letting resume proceed,
        # and an unreadable state.json means it cannot. Mirrors AD-32's own
        # "a stale/unreadable sample degrades to a registered WARN, never a
        # silent pass" precedent for the budget ceilings' identical
        # ambiguity -- proceeding anyway (rather than refusing outright) so
        # a transient hiccup never makes the ordinary, never-escalated
        # resume newly unreliable.
        findings.append(
            Finding(
                code="MRS-LOOP-012",
                severity=Severity.WARN,
                message=(
                    f"could not read run {harness_run_id!r}'s live status -- "
                    "proceeding without confirming any escalation is resolved"
                ),
            )
        )
    elif status_snapshot.finished:
        # Follow-up review finding: `harness.resume` DETACHES (AD-22), so the
        # child's exit code is never visible here -- and `bmad-loop resume`'s
        # own first act is to refuse an already-finished run (`run <id>
        # already finished`, exit 1) AFTER starting normally. Without this
        # gate the command reported a pid, journaled a "run-resume" OUTCOME,
        # and spawned a supervisor for a resume that never happened -- a
        # clean-looking resume in an append-only EVIDENCE journal that is
        # simply false. Refused with MRS-LOOP-011, whose registered meaning
        # ("no resumable run") is exactly this: a finished run is not one.
        findings.append(
            Finding(
                code="MRS-LOOP-011",
                severity=Severity.ERROR,
                message=(f"run {harness_run_id!r} already finished -- nothing to resume"),
            )
        )
        return _emit(args, data, findings)

    paused_stage = status_snapshot.paused_stage if status_snapshot is not None else None
    paused_story_key = status_snapshot.paused_story_key if status_snapshot is not None else None
    task_phase = status_snapshot.escalated_task_phase if status_snapshot is not None else None
    escalation_status = evaluate_escalation(paused_stage, paused_story_key, task_phase)
    if escalation_status is EscalationStatus.UNRESOLVED:
        findings.append(
            Finding(
                code="MRS-LOOP-010",
                severity=Severity.ERROR,
                message=(
                    f"resume refused: story {paused_story_key!r} is still "
                    "escalated and unresolved -- resolve it (e.g. "
                    "'bmad-loop resolve') before resuming"
                ),
            )
        )
        return _emit(args, data, findings)

    # Review finding: `paused_story_key` is a GENERIC field shared by every
    # bmad-loop pause reason (spec-approval, epic-boundary, a stories-mode
    # checkpoint, ...), not just escalation. Populating AD-45's back-
    # reference fields for any of those would produce a "run-resume" journal
    # entry that LOOKS like an escalation was resolved when nothing of the
    # sort happened. `EscalationStatus.RESOLVED` is exactly (and only) "this
    # pause WAS an escalation, and it no longer is" -- the one case AD-45's
    # fields describe.
    was_resolved_escalation = escalation_status is EscalationStatus.RESOLVED
    story_key = paused_story_key if was_resolved_escalation else None
    reason = status_snapshot.paused_reason if status_snapshot is not None and was_resolved_escalation else None
    spec_file = status_snapshot.escalated_spec_file if status_snapshot is not None and was_resolved_escalation else None
    resolution_reference = (
        harness.resolution_reference(home, harness_run_id, story_key) if story_key is not None else None
    )
    try:
        resolver = getpass.getuser()
    except OSError, KeyError:
        # Realistic in a detached/headless automation context -- exactly
        # where `marshal factory resume` is meant to run (AD-22) -- when no
        # pwd entry exists and none of LOGNAME/USER/LNAME/USERNAME is set.
        # AD-45's own attribution is already "attributable, not
        # authenticated" (AD-27/F-4); an unresolvable identity is simply
        # another unattested value, never a reason to crash the command.
        resolver = None
    rendered_story_key = _render_story_key_best_effort(story_key)
    if rendered_story_key is not None:
        data["story_key"] = rendered_story_key
    if resolution_reference is not None:
        # Conditional, exactly like `story_key` above (follow-up review
        # finding): the overwhelmingly common resume is an ordinary,
        # never-escalated one, where a bare `resolution_reference: null`
        # line reports on a field that has no meaning outside a resolved
        # escalation -- and made `_render_text`'s own `"resolution_reference"
        # in data` guard dead as a discriminator. The JOURNAL payload below
        # still carries the field unconditionally (AD-45 names it as one of
        # its four, and an explicit `null` there is the evidence record's own
        # "asked, and there was none").
        data["resolution_reference"] = resolution_reference

    # --- Story 3.12: retry-escalation floor-raise (AD-26) -------------------
    # Independent of the AD-45 escalation-resolution fields just above: a
    # story can be Phase.DEFERRED via the idle ladder's own stop-and-retry
    # rung (Story 3.5) with no escalation pause involved at all, so this
    # reads straight off status_snapshot.deferred, never paused_story_key/
    # task_phase. status_snapshot is None exactly when MRS-LOOP-012 already
    # fired above -- escalation is skipped too, the same "proceed without
    # having confirmed anything" degrade that finding already describes.
    #
    # Story 82.6 (DW-3-12-1/3): this DECIDES the floor-raise against the
    # ceilings the run was launched under and writes nothing; the write
    # follows the resume intent below (which names it), and `escalated` in
    # the report turns true only once that write took effect.
    escalation_plan = (
        _plan_retry_escalation(fs, home, slug, harness_run_id, status_snapshot.deferred)
        if status_snapshot is not None
        else None
    )
    data["escalated"] = False

    # --- mint a NEW Marshal run id, journal "run-resume" intent (AD-25/AD-45) ---
    writer_id = _writer_id()
    mint_moment = _now_utc()
    run_id = mint_run_id(slug, _format_utc_compact(mint_moment), _random_token())
    data["run_id"] = run_id

    run_dir = _run_dir(home, slug, run_id)
    try:
        fs.ensure_dir(run_dir.parent)
        fs.create_dir_exclusive(run_dir)
    except FsError as exc:
        findings.append(
            Finding(
                code="MRS-LOOP-003",
                severity=Severity.ERROR,
                message=f"cannot create run directory {str(run_dir)!r}: {exc}",
            )
        )
        return _emit(args, data, findings)

    intent_id = JournalEntryId(writer_id, 0)
    intent_entry = build_entry(
        id=intent_id,
        ts=_format_entry_ts(mint_moment),
        run_id=run_id,
        kind=_RESUME_KIND,
        phase=Phase.INTENT,
        payload={
            "resumed_from_run": prior_run_id,
            "harness_run_id": harness_run_id,
            "story_key": rendered_story_key,
            "reason": reason,
            "spec_file": spec_file,
            "resolution_reference": resolution_reference,
            "resolver": resolver,
            # The intent is the write-ahead record (AD-6): it names the
            # floor-raise ABOUT to be written; the outcome's
            # `escalation_applied` says whether the write took effect.
            "escalated": escalation_plan is not None,
            "escalated_stories": list(escalation_plan.stories) if escalation_plan is not None else None,
            "from_model": escalation_plan.from_model if escalation_plan is not None else None,
            "to_model": escalation_plan.to_model if escalation_plan is not None else None,
        },
    )
    try:
        _append_entry(fs, run_dir, intent_entry, fsync=True)
    except FsError as exc:
        findings.append(
            Finding(
                code="MRS-LOOP-003",
                severity=Severity.ERROR,
                message=f"cannot journal the resume intent: {exc}",
            )
        )
        return _emit(args, data, findings)

    # --- apply the floor-raise, now that its intent is durable --------------
    # Story 82.6 (DW-3-12-3): the `policy.toml` rewrite lands only after the
    # intent above named it. A failed write is MRS-LOOP-016 (WARN) and the
    # resume proceeds un-escalated: `escalation_applied` is false in both
    # outcome payloads and the report says `escalated: False`.
    escalation_outcome: dict[str, object] = {}
    if escalation_plan is not None:
        escalation_applied = _write_retry_escalation(escalation_plan, home, findings)
        escalation_outcome["escalation_applied"] = escalation_applied
        if escalation_applied:
            data["escalated"] = True
            data["escalated_stories"] = list(escalation_plan.stories)
            data["from_model"] = escalation_plan.from_model
            data["to_model"] = escalation_plan.to_model

    # --- the detached resume itself -------------------------------------------
    log_path = run_dir / _LOG_FILENAME
    data["log"] = str(log_path)
    liveness = harness.engine_liveness(home, harness_run_id)
    if liveness == "alive":
        findings.append(
            Finding(
                code="MRS-LOOP-011",
                severity=Severity.ERROR,
                message=(f"run {harness_run_id!r} still has a live engine -- refusing to resume over it"),
            )
        )
        return _emit(args, data, findings)
    try:
        pid = harness.resume(home, harness_run_id, log_path=log_path)
    except HarnessError as exc:
        findings.append(
            Finding(
                code="MRS-LOOP-003",
                severity=Severity.ERROR,
                message=f"cannot launch bmad-loop resume: {exc}",
            )
        )
        # AD-6: the attempt is journaled as a FAILED outcome, never as a
        # successful launch -- run id and directory already exist by this
        # point, so the failure must still be recorded against them.
        outcome_entry = build_entry(
            id=JournalEntryId(writer_id, 1),
            ts=_format_entry_ts(_now_utc()),
            run_id=run_id,
            kind=_RESUME_KIND,
            phase=Phase.OUTCOME,
            intent_id=intent_id,
            payload={"pid": None, "harness_run_id": None, "error": str(exc), **escalation_outcome},
        )
        try:
            _append_entry(fs, run_dir, outcome_entry, fsync=False)
        except FsError:
            pass
        return _emit(args, data, findings)

    data["pid"] = pid

    outcome_entry = build_entry(
        id=JournalEntryId(writer_id, 1),
        ts=_format_entry_ts(_now_utc()),
        run_id=run_id,
        kind=_RESUME_KIND,
        phase=Phase.OUTCOME,
        intent_id=intent_id,
        payload={"pid": pid, "harness_run_id": harness_run_id, **escalation_outcome},
    )
    try:
        _append_entry(fs, run_dir, outcome_entry, fsync=False)
    except FsError as exc:
        findings.append(
            Finding(
                code="MRS-LOOP-006",
                severity=Severity.WARN,
                message=(f"bmad-loop resume launched (pid {pid}) but its outcome could not be journaled: {exc}"),
            )
        )

    # --- spawn a fresh supervisor sidecar -- the LAST step (Story 3.4, AD-9) ---
    _spawn_supervisor_sidecar(
        process,
        findings,
        data,
        fs=fs,
        home=home,
        slug=slug,
        run_id=run_id,
        watched_pid=pid,
        run_dir=run_dir,
    )

    return _emit(args, data, findings)


def _scalar(value: object) -> str:
    """Render one ``data`` scalar for the text projection: ``None`` as the
    JSON spelling ``null`` (so the two ``--format`` paths agree instead of
    the text one leaking a Python ``repr``), every string quoted, every
    other value as-is. See ``_render_text``'s own comment for why the
    quoting is load-bearing rather than cosmetic."""
    if value is None:
        return "null"
    if isinstance(value, str):
        return repr(value)
    return str(value)


def _render_text(data: Mapping[str, object], findings: tuple[Finding, ...], command: str = "factory resume") -> str:
    """A pure projection of the SAME envelope ``data``/``findings`` the
    ``--format json`` path prints (AD-14), matching every sibling command's
    own ``_render_text`` convention. ``command`` (Story 3.7) is the same
    envelope-command string ``_emit`` derives."""
    # Every field here whose content is attacker- or typo-controlled is
    # rendered through `_scalar` (i.e. `repr`), exactly as `cli/gate.py`'s
    # own `_render_text` does. A newline inside any of them would forge whole
    # lines of this report (a `findings:` block no Finding produced, on a run
    # that had genuinely launched). `--format json` is never affected
    # (`ensure_ascii=True`, and JSON escapes newlines) -- but text is the
    # DEFAULT, so the default invocation is the exposed one.
    #
    # Quoting also makes this path encoding-safe: Python decodes argv with
    # `surrogateescape`, and `repr` output is pure ASCII, so a surrogate can
    # never reach a strict UTF-8 stdout and turn a live, journaled run into a
    # traceback.
    #
    # Finding MESSAGES are deliberately NOT quoted -- they are Marshal's own
    # prose and must stay readable, the same split `cli/gate.py` documents;
    # every message that interpolates an untrusted value quotes it at
    # construction instead (see the `MRS-LOOP-001`/`002` sites above).
    lines = [f"{command}: {_scalar(data['slug'])}"]
    if "home" in data:
        lines.append(f"home: {_scalar(str(data['home']))}")
    if "resumed_from_run" in data:
        lines.append(f"resumed_from_run: {_scalar(data['resumed_from_run'])}")
    if "story_key" in data:
        lines.append(f"story_key: {_scalar(data['story_key'])}")
    if "run_id" in data:
        lines.append(f"run_id: {data['run_id']}")
    if "log" in data:
        lines.append(f"log: {_scalar(str(data['log']))}")
    if "pid" in data:
        lines.append(f"pid: {data['pid']}")
    if "harness_run_id" in data:
        lines.append(f"harness_run_id: {_scalar(data['harness_run_id'])}")
    if "resolution_reference" in data:
        lines.append(f"resolution_reference: {_scalar(data['resolution_reference'])}")
    if "escalated" in data:
        # Story 3.12 (retry escalation, AD-26): the floor-raise decision is
        # shown in the DEFAULT (non-JSON) output -- the surface an unattended
        # operator actually reads.
        lines.append(f"escalated: {_scalar(data['escalated'])}")
        if data["escalated"]:
            lines.append(f"escalated_stories: {', '.join(str(k) for k in data['escalated_stories'])}")
            lines.append(f"from_model: {_scalar(data['from_model'])}")
            lines.append(f"to_model: {_scalar(data['to_model'])}")
    if "wire" in data:
        # Story 28.2 (SPEC-marshal-token-economy CAP-2). Stated on every
        # run that got as far as the sidecar, exactly like `supervisor_log`
        # below: text is the DEFAULT format, so a layer whose disposition
        # existed only in `--format json` would be invisible on the surface
        # an unattended operator actually reads. The reason
        # is deliberately NOT repeated here: whenever there is one it is
        # already a `MRS-LOOP-017` line in the findings block below.
        wire = data["wire"]
        lines.append(f"wire: applied={_scalar(wire['applied'])} aggressiveness={_scalar(wire['aggressiveness'])}")
    if "supervisor_log" in data:
        lines.append(f"supervisor_log: {_scalar(str(data['supervisor_log']))}")
    if "supervisor_pid" in data:
        # Through `_scalar` like every sibling scalar here (review finding):
        # a raw f-string opts this one field out of the single helper that
        # exists to keep the text and JSON projections agreeing.
        lines.append(f"supervisor_pid: {_scalar(data['supervisor_pid'])}")
    if findings:
        lines.append("findings:")
        for finding in findings:
            lines.append(f"  {finding.code} [{finding.severity.value}] {finding.message}")
    return "\n".join(lines)


def _emit(args: argparse.Namespace, data: dict[str, object], findings: list[Finding]) -> int:
    # `args.factory_command` is the subparsers `dest`; a namespace built by
    # hand carries none.
    command = f"factory {getattr(args, 'factory_command', 'resume')}"
    verdict_value = compute_verdict(tuple(findings))
    envelope = build_envelope(command=command, verdict=verdict_value, data=data, findings=tuple(findings))
    # Same flush + broken-pipe-suppression convention as every sibling
    # command's own _emit (cli/init.py, cli/gate.py, cli/config.py).
    #
    # `UnicodeEncodeError` is caught alongside `OSError` for the same
    # reason and with the same remedy: `_render_text`'s quoting now keeps
    # surrogates out of the encoder, but this is the LAST line between a
    # print failure and a raw traceback out of `main()` -- and by the time
    # it runs on the success path the detached child is already live and
    # both journal entries are fsynced, so the work is done and a dead or
    # undecodable stdout must not turn it into a crash. A `ValueError`
    # subclass, so the pre-existing `OSError` catch never saw it.
    try:
        if args.format == "json":
            print(json.dumps(envelope.to_json_dict(), indent=2, sort_keys=True), flush=True)
        else:
            print(_render_text(envelope.data, envelope.findings, command), flush=True)
    except OSError, UnicodeEncodeError:
        _suppress_downstream_pipe_close()
    return exit_code_for(envelope.verdict)


def run_attach(
    args: argparse.Namespace,
    *,
    fs: FsPort | None = None,
    harness: HarnessPort | None = None,
) -> int:
    """``marshal factory attach <slug>`` -- unlike ``run_resume``, this NEVER
    builds an ``Envelope`` (the spec's own Always bullet: "attach does NOT
    [build one] -- it hands the terminal to the multiplexer and relays
    bmad-loop's own exit code directly", mirroring ``cli/main.py``'s
    ``--version`` precedent for a command that legitimately bypasses it).
    Its own two shared precondition gates still classify through
    ``core.verdict``'s sole-owned ``classify``/``exit_code_for`` projection
    over a real, registered ``Finding`` -- never a bare exit-code literal
    (AD-7) -- printed as a plain message rather than serialized into a JSON
    envelope; there being no envelope changes only the RENDERING, not which
    lattice rung each precondition failure occupies."""
    fs = fs if fs is not None else LocalFs()
    harness = harness if harness is not None else resolve_loop_runner()

    slug = args.slug

    if not policy.is_valid_project_slug(slug):
        finding = Finding(
            code="MRS-LOOP-001",
            severity=Severity.ERROR,
            message=(
                f"malformed project slug {slug!r} -- must be one safe path "
                "segment (letters, digits, '.', '_', '-'; not '.' or '..'; "
                "at most 255 characters)"
            ),
        )
        return _relay_attach_finding(finding)

    try:
        home = _home_path(slug)
    except (RuntimeError, OSError) as exc:
        finding = Finding(
            code="MRS-LOOP-002",
            severity=Severity.ERROR,
            message=f"resolving the loop-home root: {exc}",
        )
        return _relay_attach_finding(finding)

    if not fs.is_dir(home):
        finding = Finding(
            code="MRS-LOOP-002",
            severity=Severity.ERROR,
            message=(f"loop home not provisioned: {str(home)!r} is not a directory -- run 'marshal init {slug}' first"),
            path=str(home),
        )
        return _relay_attach_finding(finding)

    try:
        # Projected, never verbatim (AD-7's frozen domain vs main()'s handler
        # clamp) -- see core.verdict.relay_exit_code.
        return relay_exit_code(harness.attach(home))
    except HarnessError as exc:
        finding = Finding(
            code="MRS-LOOP-003",
            severity=Severity.ERROR,
            message=f"cannot launch bmad-loop attach: {exc}",
        )
        return _relay_attach_finding(finding)


def _relay_attach_finding(finding: Finding) -> int:
    """``run_attach``'s own no-envelope error path: print the finding to
    stderr and project its classification straight to an exit code -- the
    same ``compute_verdict``/``exit_code_for`` machinery every enveloped
    command uses, minus the envelope itself.

    Two review findings, both verified live. (1) The line printed only
    ``finding.message``, dropping the CODE every other command in this
    package emits (``_render_text``'s own ``{code} [{severity}] {message}``
    shape) -- so ``marshal factory attach ../escaped`` and the IDENTICAL
    ``run_resume`` refusal were uncorrelatable by an operator or a log
    scraper. It now uses that same shape. (2) The ``print`` was unguarded,
    unlike its sibling ``_emit``: an unwritable stderr (a closed pipe, a
    full disk) raised ``OSError`` straight out of ``run_attach``, breaking
    ``main()``'s own documented "never raises" contract with a raw
    traceback. Guarded here exactly as ``_emit`` guards its own -- including
    that guard's own ``UnicodeEncodeError`` arm, since the slug this path
    reports reaches it straight from ``argv`` (decoded with
    ``surrogateescape``) and every finding here quotes it."""
    try:
        print(
            f"error: {finding.code} [{finding.severity.value}] {finding.message}",
            file=sys.stderr,
            flush=True,
        )
    except OSError, UnicodeEncodeError:
        _suppress_downstream_pipe_close()
    return exit_code_for(compute_verdict((finding,)))
