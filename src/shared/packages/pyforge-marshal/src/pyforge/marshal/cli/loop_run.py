"""``marshal factory loop``/``marshal factory attach`` (Story 3.3, FR-9/
FR-17, AD-3/AD-6/AD-22/AD-25/AD-38) -- Marshal's first real launch verb.

``core/journal.py``'s mint/append mechanism (Story 3.1) and its fold (Story
3.2) shipped with zero real callers -- this module is the first: it mints a
Marshal run id, ``create_dir_exclusive``s the run's directory, and
``append_line``s an ``intent`` entry BEFORE spawning anything, and an
``outcome`` entry after (AD-6's write-before-act), around the one new
``HarnessPort.launch_loop`` primitive -- the ONLY code in the tree permitted to
launch ``bmad-loop run`` (AD-3; enforced by the ``import-linter`` "forbidden"
contract in ``pyproject.toml``, proven by ``tests/meta/test_ad3_ad4_import_linter.py``).
``bmad-loop run``/``resume`` both block the invoking shell for the run's
entire lifetime (confirmed live against the installed 0.9.0 ``cli.py``) --
AD-22 makes detached the default so ``marshal factory loop`` returns
promptly instead of reproducing that foreground-timeout failure class.

**Order of operations (``run_loop``).** Slug shape (``MRS-LOOP-001``, before
any I/O) -> loop home provisioned (``MRS-LOOP-002``) -> [``--foreground``:
``HarnessPort.run_foreground``, relayed directly, see below] -> the
EXISTING ``HarnessPort.story_feed_error`` (``MRS-LOOP-005``, refuse early if
the feed itself is unreadable) -> ``HarnessPort.story_feed_keys`` ->
``core.identity.resolve_feed`` (AD-38: ``total`` is the WHOLE raw
population, independent of any selector -- see that function's own
docstring and this module's Design Notes below) -> refuse the launch (no
spawn, no journal entries at all) if any key is unresolved, surfacing the
EXISTING ``MRS-IDENT-001`` findings (already classified
``Verdict.UNEVALUABLE`` -- no new code needed) -> filter the RESOLVED
``StoryKey``\\s by ``--epic``/exact ``--story``/``--max-count`` into the
echoed preview list (``_filter_preview`` -- deliberately NOT
``bmad_loop.sprintstatus.select_actionable``'s full matching grammar, per
the spec's own Never clause: Marshal's own preview only needs
epic-number/exact-key/count filtering, since the harness re-derives the
REAL selection itself at spawn time from the SAME flags passed straight
through) -> mint the run id (``core.journal.mint_run_id``, AD-25) ->
``create_dir_exclusive`` the run directory -> ``append_line`` an ``intent``
entry (kind ``"run-launch"``, ``fsync=True`` per AD-30) carrying the
selector and the echoed preview -- THIS is "the resolved story list ...
recorded in the journal" -- -> ``HarnessPort.launch_loop`` -> ``append_line`` an
``outcome`` entry (same kind, ``intent_id`` set, ``fsync=False``) carrying
``pid``/``harness_run_id`` as a plain correlation field, never a key/path/
grouping value (AD-25) -> ``ProcessPort.spawn_detached`` the supervisor
sidecar (Story 3.4, AD-9) as the LAST step, whether or not the outcome
append itself succeeded -> print the same resolved list and run id.

Story 3.4 (the supervisor's own process lifecycle, AD-9/AD-20/AD-25) adds
the sidecar spawn: a new, injectable ``process: ProcessPort | None = None``
(default ``PosixProcess()``, matching ``fs``/``harness``'s own DI
convention) whose ``spawn_detached`` launches ``python -m
pyforge.marshal.supervisor <home> <slug> <run_id> <launch_result.pid>
<supervisor_log>`` detached, redirecting its own stdout/stderr to a SEPARATE
log file from the harness's own (``_SUPERVISOR_LOG_FILENAME``, never
``_LOG_FILENAME``). Placed strictly AFTER the outcome-entry append is
attempted (succeeded or not) -- never right after ``harness.launch_loop()``
returns -- because the supervisor's own inert-check reads that SAME
outcome entry back off disk; spawning it any earlier would race the
supervisor against an entry that is not yet journaled. A ``ProcessError``
here (the supervisor could not be launched at all) registers
``MRS-LOOP-007`` (``Verdict.WARN``): the harness launch itself already
succeeded, so losing supervision degrades the run to unsupervised, never
invalidates the launch (matches architecture.md's own "a supervisor crash
degrades to an unsupervised run ... never to a corrupted one").
``data["supervisor_log"]`` joins the envelope/text report unconditionally
(the detached sidecar's only diagnostic channel, needed whether or not the
spawn succeeded); ``data["supervisor_pid"]`` joins it on success.

Story 82.4 (DW-FU-3-4-7) adds the one journal entry that records the spawn
itself: ``_spawn_supervisor_sidecar`` -- for ``marshal factory loop`` and
``marshal factory resume`` alike -- appends one ``observation`` of kind
``"supervisor-spawn"`` (counter 2 under this invocation's own writer id,
after the launch's intent 0 and outcome 1) carrying the sidecar's pid, or its
spawn error. Until then "this run was launched unsupervised" survived only as
the transient stdout of a fire-and-forget command. A failure to journal that
entry registers ``MRS-LOOP-018`` (``Verdict.WARN``) and never changes the
launch's own outcome or exit code.

Story 3.5 (idle-strand detection, AD-9/AD-20, FR-12) grows the supervisor
spawn's argv from 5 to 6 positionals: the effective ``idle_threshold_minutes``
(``core.policy.EffectivePolicy.seed_view()``'s own 10th SEED key, resolved by
composing against the SAME conventional project-policy layer ``marshal
config`` reads -- a missing or unreadable file degrades to Marshal's own
``DEFAULT_POLICY`` value rather than aborting an otherwise-successful
launch, since this is a supplementary numeric value for the supervisor's
own soft ladder, never a launch precondition) is appended as the LAST argv
element, the same mechanism ``watched_pid``/``log_path`` already use.

Story 3.6 (budget ceilings, AD-20/AD-32, FR-13) grows the argv further, 6 ->
10: the 4 budget-ceiling SEED keys (``max_tokens_per_story``,
``max_tokens_per_run``, ``max_wall_clock_minutes_per_story``,
``max_wall_clock_minutes_per_run``) are resolved from the SAME
``effective_policy`` composition ``idle_threshold_minutes`` already reads
(never a second ``compose()`` call) and appended in that order, mirroring
``idle_threshold_minutes``'s own wiring exactly. The same story adds a
non-blocking FR-14 preflight advisory (``MRS-LOOP-009``) after the echoed
preview is computed and before the harness launches: for each SELECTED
story key (the ``_filter_preview`` output, never the whole resolved feed --
a review finding: advising over the unfiltered set warned about stories
``--epic``/``--story``/``--max-count`` had already excluded from this
launch), a fixed-threshold check of its spec file's byte size plus a
best-effort scan of this loop home's OWN prior ``.bmad-loop/runs/*/
state.json`` files for a matching task with ``attempt >= 2`` or a terminal
``deferred``/``escalated`` phase -- either signal emits one WARN naming the
story and the reason(s); never blocks the launch, and "declared difficulty"
is deliberately NOT an input (see ``deferred-work.md``: no
difficulty-classification mechanism exists anywhere in this codebase yet).
Both signals match by NORMALIZED story key / titled spec filename, never by
a rendered string form (review finding -- matching on the rendered forms
made both halves unreachable on real data; see ``_prior_attempt_keys`` and
``_large_spec_bytes``).

Story 82.5 (DW-FU-3-6-6) grows the argv once more, 10 -> 11, with one OPTIONAL
trailing value: the usage-staleness window in minutes, ``max(idle_threshold_
minutes, RENDERED_SESSION_TIMEOUT_MIN)``. bmad-loop rewrites ``state.json``
only at session boundaries and the rendered policy lets a session run
``session_timeout_min`` (180) minutes, so reusing the 25-minute idle threshold
as the window left both token ceilings dark from minute 25 of any session. The
floor is derived from the rendered policy template itself, never a second
literal.

**``--foreground``.** Calls the synchronous, stdio-inheriting
``HarnessPort.run_foreground`` INSTEAD of the detached ``loop`` path and
relays its result, bypassing the envelope entirely (mirrors
``run_attach``/``cli/main.py``'s ``--version`` precedent for a command that
legitimately steps outside the envelope) -- documented in its own ``--help``
text as unsafe for resumes (forward documentation only; ``marshal factory
resume`` is Story 3.7's own scope, not implemented here). Still passes
through the SAME two shared precondition gates as the detached path (a
malformed slug or an unprovisioned home are real preconditions independent
of foreground-vs-detached), but skips the story-feed/journal machinery
entirely -- there is no minted run id and nothing to journal for a launch
that never called ``loop``, and it needs no Tier-3 backlink because it
writes nothing.

**Relayed exit codes are PROJECTED, never verbatim.** Both no-envelope
paths (``--foreground`` and ``run_attach``) return their child's code
through ``core.verdict.relay_exit_code``: EXACTLY ``0``, ``1`` and
``EXIT_SIGINT`` pass through untouched, anything else -- including a child's
coincidental ``2``/``3``/``4``, which in THIS package's lattice would assert
a usage/scope/gate judgment Marshal never made -- collapses to the ERROR
rung. ``cli/main.py`` admits only ``GUARDED_EXIT_CODES`` from a handler
(AD-7's frozen domain) and clamps the rest to ``EXIT_USAGE``, so returning a
raw child code reported ``5``/``7``/``137``/``143`` as a Marshal USAGE error
-- see ``relay_exit_code``'s own docstring for both review findings.

**``run_attach``.** A SEPARATE, non-destructive command (the AC's own
wording) -- it never mutates run state, never selects among multiple runs
(``bmad-loop attach`` already defaults to the latest; disambiguating by
Marshal's own run id needs a ``core.journal.fold``-based lookup this story
does not add, per its own Never clause -- logged to ``deferred-work.md`` if
review flags it as demanded). Like ``--foreground``, it NEVER builds an
``Envelope``: its own two shared precondition gates print a plain message
and return the SAME verdict tier ``run_loop``'s identical gates would (via
``core.verdict``'s sole-owned ``classify``/``exit_code_for`` projection over
a real, registered ``Finding`` -- never a bare exit-code literal; only
``core/verdict.py`` may embed one, AD-7), and its happy path hands the
terminal to the multiplexer and relays ``bmad-loop attach``'s own exit code
(through the same projection described below) -- which the spec's own I/O
matrix documents as sometimes non-zero ("no runs found").

**Why no ``deploy``-side selection grammar.** ``core.identity`` stays
untouched by this story (not in its Code Map) -- ``_filter_preview`` lives
here, not there, and is deliberately simpler than
``bmad_loop.sprintstatus.select_actionable`` (no slug-fragment matching, no
bare-number-needs-``--epic`` resolution): it is a best-effort PREVIEW, not a
second selection authority, so an unparseable ``--story`` value previews
empty rather than raising or guessing -- the actual launch still passes the
raw flag straight through to ``bmad-loop run``, whose own engine is the
sole authority for which stories a run actually executes. Never
pre-refuses on a zero-count preview (the spec's own Never clause): that
judgment belongs to the harness's own engine at run time.

Story 3.7 (escalation, deferral, and resume, AD-3/AD-25/AD-45,
FR-15/16/17) adds ``marshal factory resume``, this module's second launch
verb: ``run_resume`` finds the most recent Marshal run directory for
``slug`` under the Tier-3 store (``<tier3>/runs/<slug>-*``, sorted --
``MRS-LOOP-011`` if none exists), folds its journal to recover the
harness's own self-minted ``harness_run_id`` (the SAME
``run-launch``-outcome-entry lookup ``supervisor/__main__.py::
_resolve_harness_run_id`` performs, reproduced here rather than imported --
this module already duplicates several of ITS own helpers across that same
AD-9 boundary, and the new one is small, pure, and private; ``MRS-LOOP-011``
again if it cannot be recovered), then calls ``HarnessPort.
run_status_snapshot`` **live** and classifies it via ``core.supervise.
evaluate_escalation`` -- never trusting the historical journal for the
resolved/unresolved question, only for discovering which ``harness_run_id``
to check (the spec's own Always bullet: an arbitrarily long gap can
separate detection from a resume attempt, and only a fresh read answers "is
it STILL unresolved right now"). ``EscalationStatus.UNRESOLVED`` refuses
with ``MRS-LOOP-010`` before any spawn, mint, or journal write. Otherwise it
mints a FRESH Marshal run id (never reusing the prior one -- AD-25), journals
a ``"run-resume"`` intent carrying AD-45's four back-reference fields
(``story_key``, ``reason``, ``resolution_reference`` -- via the new
``HarnessPort.resolution_reference`` seam, since AD-3 confines the
``bmad_loop.resolve`` import this needs to ``adapters/harness_bmadloop.py``
alone, never this module directly -- and ``resolver``, via
``getpass.getuser()``, AD-27's own "attributable, not authenticated" trust
model) before spawning, detach-launches ``HarnessPort.resume`` (the
identical detached-launch recipe ``loop`` uses), journals the outcome, and
spawns a fresh supervisor sidecar via ``_spawn_supervisor_sidecar`` -- the
SAME argv-construction/policy-composition logic ``run_loop``'s own tail
already performs, extracted into a shared helper (Story 3.7) so the two
launch verbs cannot drift out of agreement over what a supervisor sidecar's
10-positional argv looks like. ``resume`` accepts no ``--epic``/``--story``/
``--max-count`` (the spec's own Never clause: ``bmad-loop resume`` itself
ignores them, rebuilding the engine from state-pinned scope only) and no
``--foreground`` (no synchronous ``HarnessPort`` counterpart to
``resume`` exists, unlike ``loop``'s own ``run_foreground`` -- inventing one
with no real caller would be speculative surface this story's own Code Map
does not ask for; a factual inaccuracy in the intent-contract's own literal
wording, recorded in the spec's Spec Change Log).

Story 3.12 (retry escalation, AD-26, the ``spec-adaptive-model-tiering``
Spec's own CAP-2) adds ``run_resume``'s last new step, AFTER the live
escalation-refusal gate passes and BEFORE ``HarnessPort.resume`` is called:
it reads the loop home's own on-disk ``.bmad-loop/policy.toml`` (via the
injected ``FsPort``, mirroring the journal read a few lines above it --
never a raw ``Path.read_text``) and, if any currently-deferred story
(``status_snapshot.deferred``) has reached its own run's configured
``max_dev_attempts``/``max_review_cycles`` ceiling
(``core.supervise.evaluate_retry_escalation``) and the on-disk
``[adapter].model`` does not already equal ``[adapter.review].model``,
floor-raises the former to the latter and persists it via the new
``adapters.harness_bmadloop.write_policy_document`` -- the ONE place a
rewritten ``policy.toml`` can still change what model the NEXT
``bmad-loop resume`` reads (``Engine.__init__`` assigns ``self.policy``
exactly once per process; see that story's own spec Design Notes for the
full "why the resume boundary" argument). Reads (never composes fresh via
``policy.compose()``) so the floor-raise reflects exactly what THIS run was
launched under, never a possibly-diverged current project policy. A floor-
raise only, never a downgrade, and naturally idempotent (an already-equal
pair writes nothing, so a still-struggling story's NEXT resume never
re-fires). Deliberately independent of the AD-45 escalation-resolution
fields above it: a story can be ``Phase.DEFERRED`` via the idle ladder's own
``stop-and-retry`` rung (Story 3.5) with no escalation pause involved at
all, so this reads straight off ``status_snapshot.deferred``, never
``paused_story_key``/``task_phase``. A write failure degrades to
``MRS-LOOP-016`` (``WARN``) -- the resume still proceeds, un-escalated,
mirroring ``MRS-LOOP-015``'s identical "an already-viable resume is never
aborted over a best-effort policy write" precedent.

Story 82.6 (DW-3-12-1, DW-3-12-3) tightens both ``policy.toml`` rewrites
this module makes -- the model-tiering write of ``run_loop`` and the retry-
escalation floor-raise of ``run_resume``. (1) The launch intent records the
``[limits]`` ceilings the run starts under (``max_dev_attempts``,
``max_review_cycles``), and ``_plan_retry_escalation`` judges a deferred
story's accumulated counters against the ceilings the resumed run's OWN
launch recorded (``_launch_limits_for_resume``) -- a ``policy.toml``
re-rendered since cannot cancel an escalation the story earned; only a launch
that recorded none falls back to the on-disk file, as before. (2) Both
commands DECIDE the rewrite first (``_resolve_model_tiering`` returns a
``_TierPolicyWrite`` plan, ``_plan_retry_escalation`` a
``_RetryEscalationPlan``), name it in their intent entry (``policy_change``;
the resume intent's ``escalated``/``from_model``/``to_model``), and write
``policy.toml`` (``_write_tier_policy`` / ``_write_retry_escalation``) only
after that intent is durable -- so a failed run-directory creation or intent
append leaves the file untouched, and no model change exists without a record
of it. The resume outcome's ``escalation_applied`` says whether the write then
took effect.

Registers ``MRS-LOOP-001`` through ``MRS-LOOP-012`` (``core/findings.py``/
``core/verdict.py``) -- see those modules' own docstrings for the full
per-code rationale. ``MRS-LOOP-006`` joined the original five in review,
splitting "launched, but its outcome could not be journaled" (``WARN`` -- a
live process now exists) off ``MRS-LOOP-003``'s "never launched, safe to
retry" (``ERROR``). ``MRS-LOOP-007`` (Story 3.4) is the supervisor-spawn
failure -- the SAME ``WARN`` tier as ``MRS-LOOP-006``, for the same reason:
a live, launched harness process is never re-classified as a failure over a
DIFFERENT paper-trail gap (losing supervision rather than losing the
outcome journal entry). ``MRS-LOOP-008`` (Story 3.5) is the project-policy
composition finding wrapper. ``MRS-LOOP-009`` (Story 3.6) is the FR-14
preflight advisory above -- also ``WARN``: it is a non-blocking heads-up
about the story about to run, never a launch precondition. ``MRS-LOOP-010``/
``MRS-LOOP-011`` (Story 3.7) are ``resume``'s own two refusal codes -- both
``ERROR``, since both block a real spawn from ever happening, unlike every
other ``MRS-LOOP-*`` WARN above, which all describe an ALREADY-launched
process. ``MRS-LOOP-012`` (Story 3.7, added in review) is the third code
``resume`` alone raises, and the only ``WARN`` of the three: the live
escalation gate could not read the run's status at all, so it proceeds
without having confirmed anything -- ambiguity, never a refusal.
``MRS-LOOP-016`` (Story 3.12) is the retry-escalation floor-raise's own
write-failure code, described above. ``MRS-LOOP-017`` (Story 28.2,
SPEC-marshal-token-economy CAP-2) reports an ENABLED ``[context]`` wire
layer that this engine structurally cannot apply -- ``bmad-loop run``, not
marshal, launches the coding CLI, so the harness-seam wrapper has no argv
to prefix here; ``WARN``, the same advisory-over-a-live-run tier as
``MRS-LOOP-004``/``006``/``007``/``008``/``009``, never a refusal.
"""

from __future__ import annotations

import argparse
import getpass
import json
import os
import secrets
import sys
import tomllib
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass
from datetime import datetime, timezone
from functools import partial, wraps
from pathlib import Path
from typing import TYPE_CHECKING

import tomlkit
from pyforge.core.planning_store import PlanningStoreError, execution_dir
from pyforge.core.process import PosixProcess, ProcessError, ProcessPort

from ..adapters.fs_local import FsError, LocalFs
from ..adapters.harness_bmadloop import (
    ADAPTER_REVIEW_MODEL_STOCK_DEFAULT,
    RENDERED_SESSION_TIMEOUT_MIN,
    HarnessError,
    HarnessPolicyWriteError,
    attempt_loop_wire_layer,
    render_policy_toml,
    resolve_loop_runner,
    write_policy_document,
    write_policy_toml,
)
from ..adapters.vcs_git import GitVcs
from ..core import harness_profile, policy
from ..core import status as status_core
from ..core.identity import (
    StoryKey,
    normalize,
    render_feed_key,
    render_filename_slug,
    resolve_feed,
)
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
from ..core.spec_difficulty import DifficultyParseError, parse_declared_difficulty
from ..core.supervise import EscalationStatus, evaluate_escalation, evaluate_retry_escalation
from ..core.tier_routing import TierLaunchResolution, resolve_bmadloop_tier_launch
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
from .dispatch import loop_home_in_flight_conflict
from .init import _home_path

if TYPE_CHECKING:
    # Story 5.6 (FR-65/AD-50): `run_loop`'s `context` parameter below is
    # type-only -- this module's own internal logic is NOT retrofitted to
    # CONSUME it in this pass (see cli/main.py's own module docstring and
    # the spec's Design Notes); a real (non-TYPE_CHECKING) import would add
    # a runtime dependency this module doesn't otherwise need.
    from ..core.context import MarshalContext

# The run journal's own filename, under the run directory (architecture.md's
# own "line-delimited JSON files under the run directory is the seed
# decision" -- Persistence backend for journals). ``_LOG_FILENAME`` is
# ``loop``'s own redirected-log target -- a SEPARATE file from the journal,
# never the same one: the journal is structured JSONL Marshal itself writes,
# the log is bmad-loop's own raw stdout/stderr text, polled once for its
# "starting" line and otherwise left for an operator to read directly.
# CAP-4: loop-home FILE read -- marshal's own file: the journal marshal writes in its own run dir, not bmad-loop run state
_JOURNAL_FILENAME = "journal.jsonl"
_LOG_FILENAME = "harness.log"
# The supervisor sidecar's OWN redirected stdout/stderr -- a SEPARATE file
# from the harness's own _LOG_FILENAME, since they are two distinct detached
# processes (Story 3.4, AD-9).
_SUPERVISOR_LOG_FILENAME = "supervisor.log"

# The "kind" every entry this module writes carries -- one launch attempt,
# one intent/outcome pair, always this same kind (no other kind exists yet
# in this package's own vocabulary; a future story's supervisor/gate/etc.
# kinds are that story's own concern).
_LAUNCH_KIND = "run-launch"
# Story 3.7's own resume kind -- a SEPARATE intent/outcome pair from
# `_LAUNCH_KIND` above (a resume is a distinct action from a launch, even
# though both mint a fresh Marshal run id and spawn a supervisor sidecar the
# same way).
_RESUME_KIND = "run-resume"
# Story 82.4 (DW-FU-3-4-7): the ONE observation both launch verbs journal about
# the supervisor sidecar spawn -- its pid, or the error that stopped it. An
# observation, not an intent/outcome pair: the spawn is a fire-and-forget side
# effect whose only durable fact is "supervision was attempted, and how it went".
_SPAWN_KIND = "supervisor-spawn"
# Its counter under `_writer_id()`: after the launch intent (0) and outcome (1).
_SPAWN_COUNTER = 2

# Story 3.6's FR-14 preflight advisory (MRS-LOOP-009) -- a fixed "this spec
# is large" threshold, calibrated against this repo's own existing story
# specs under `_bmad-output/implementation-artifacts/spec-*.md` (a live
# sample spans roughly 20-62KB; 40_000 bytes sits at the upper-middle of
# that range -- large enough that a spec below it is unremarkable, without
# waiting for the single largest outlier). Not a policy knob (the spec's own
# Never clause names "declared difficulty" as deliberately out of scope for
# this advisory; a size threshold is simpler still, and no caller has asked
# for it to be tunable).
_LARGE_SPEC_BYTES = 40_000

# bmad-loop's own per-run phase strings a task can be LEFT in (never
# progressed past) -- the raw JSON values `runs.py`'s own state.json writes,
# read here WITHOUT importing bmad_loop (this module is not
# `adapters/harness_bmadloop.py`, the one seam AD-3 reserves for that
# import) -- a best-effort scan reads the raw dict, matching
# `supervisor/__main__.py`'s own precedent of parsing bmad-loop-owned output
# by its known-live shape rather than through the package.
_PRIOR_ATTEMPT_PHASES = frozenset({"deferred", "escalated"})


def _prior_attempt_keys(home: Path) -> set[StoryKey]:
    """FR-14's own prior-attempt signal (Story 3.6, best-effort, never
    raises): every story key for which any of this loop home's OWN past
    bmad-loop runs (``.bmad-loop/runs/*/state.json``) recorded a task with
    ``attempt >= 2`` or a phase in ``_PRIOR_ATTEMPT_PHASES``. Reads the raw
    JSON document directly (never ``bmad_loop.journal.load_state`` -- that
    seam belongs solely to ``adapters/harness_bmadloop.py``, AD-3) and skips
    any file this cannot parse as a JSON object with the expected shape --
    one unreadable or malformed prior run must never abort the scan, still
    less the whole command.

    Task keys are matched by NORMALIZING them through ``core.identity``
    (AD-23's sole parser), never by string equality against a rendered form
    (review finding -- the defect that made this whole signal dead code).
    bmad-loop keys ``state.json``'s ``tasks`` map by its OWN key spelling,
    the full sprint-status slug (verified live: ``"3-6-budget-ceilings-and-
    the-heaviest-story-advisory"``), while the first implementation looked
    up ``render_feed_key(key)`` -- the dot form, ``"3.6"`` -- so the lookup
    could never hit on real data and the advisory never fired in production.
    ``normalize`` accepts BOTH spellings and either one collapses to the
    same ``StoryKey``, so this now works against today's slug keys and
    survives an upstream switch to the dot form.

    Scans each ``state.json`` exactly ONCE and returns a set, rather than
    re-globbing and re-parsing every prior run per resolved story -- the
    caller has N stories to check and this home may retain many runs."""
    flagged: set[StoryKey] = set()
    slug = home.name.removeprefix("pyforge-") if home.name.startswith("pyforge-") else home.name
    try:
        from pyforge.core.published_loop import fetch_story_tasks

        published = fetch_story_tasks(slug)
    except Exception:  # noqa: BLE001 -- filesystem fallback below
        published = None
    if published is not None:
        for raw_key, task in published.items():
            if not isinstance(task, Mapping):
                continue
            attempt = task.get("attempt", 0)
            phase = task.get("phase")
            retried = isinstance(attempt, (int, float)) and not isinstance(attempt, bool) and attempt >= 2
            left_terminal = isinstance(phase, str) and phase in _PRIOR_ATTEMPT_PHASES
            if not (retried or left_terminal):
                continue
            candidate = task.get("story_key")
            if not isinstance(candidate, str):
                candidate = raw_key
            try:
                flagged.add(normalize(candidate))
            except ValueError:
                continue
        return flagged
    # CAP-4: loop-home FILE read -- prior-attempt fallback when published plane is unreachable
    for state_path in home.glob(".bmad-loop/runs/*/state.json"):
        try:
            document = json.loads(state_path.read_text(encoding="utf-8"))
        # `RecursionError` alongside the rest (review finding): `json.loads`
        # raises it -- NOT a `ValueError` -- on a deeply nested document, and
        # this helper's own contract is "never raises". `MemoryError` for an
        # oversized file is deliberately NOT caught: that is a process-wide
        # condition, not a malformed-input one.
        except OSError, ValueError, UnicodeDecodeError, RecursionError:
            continue
        if not isinstance(document, Mapping):
            continue
        tasks = document.get("tasks")
        if not isinstance(tasks, Mapping):
            continue
        for raw_key, task in tasks.items():
            if not isinstance(task, Mapping):
                continue
            attempt = task.get("attempt", 0)
            phase = task.get("phase")
            # `(int, float)`, not `int` alone (review finding, defensive):
            # this reads RAW JSON, never through `bmad_loop`'s own
            # `int(d["attempt"])` coercion (that seam belongs solely to
            # `adapters/harness_bmadloop.py`, AD-3) -- a `state.json` written
            # by a future or non-conforming writer could serialize
            # `"attempt": 2.0`, which JSON parses as a Python `float`,
            # silently failing an `isinstance(attempt, int)` check and
            # suppressing a genuine prior-attempt signal.
            retried = isinstance(attempt, (int, float)) and not isinstance(attempt, bool) and attempt >= 2
            left_terminal = isinstance(phase, str) and phase in _PRIOR_ATTEMPT_PHASES
            if not (retried or left_terminal):
                continue
            # The task's own `story_key` field first (bmad-loop writes it
            # alongside the map key), falling back to the map key itself.
            candidate = task.get("story_key")
            if not isinstance(candidate, str):
                candidate = raw_key
            try:
                flagged.add(normalize(candidate))
            except ValueError:
                # `MalformedStoryKeyError` is a `ValueError`. A task key this
                # package cannot parse is simply not a story it can advise
                # about -- never a reason to abort the scan.
                continue
    return flagged


def _story_spec_candidates(home: Path, slug: str, key: StoryKey) -> list[Path]:
    """Every candidate Tier-3 spec-file path for ``key`` -- the bare
    ``spec-<key>.md`` plus any titled ``spec-<key>-<title>.md`` variant(s),
    sorted -- shared by ``_large_spec_bytes`` (FR-14's own size advisory,
    Story 3.6) and ``_story_declared_difficulty`` (FR-51's own difficulty
    resolution, Story 6.1) so the two never drift into two different
    notions of "this story's own spec file". A plain ``Path.glob``, not
    routed through ``FsPort`` (see ``_large_spec_bytes``'s own docstring for
    why: no directory-listing primitive exists on that port, and adding one
    for these two read-only callers would be disproportionate)."""
    tier3 = _tier3_path(home, slug)
    stem = f"spec-{render_filename_slug(key)}"
    try:
        titled = sorted(tier3.glob(f"{stem}-*.md"))
    except OSError:
        titled = []
    return [tier3 / f"{stem}.md", *titled]


def _story_declared_difficulty(home: Path, slug: str, key: StoryKey, findings: list[Finding]) -> str | None:
    """FR-51's own per-story difficulty resolution (Story 6.1): ``key``'s
    own declared ``difficulty:`` frontmatter, read from the SAME Tier-3
    spec file ``_story_spec_candidates`` locates -- never a second notion of
    "this story's own spec file". ALL candidates are consulted (mirrors
    ``_large_spec_bytes``'s own "scan every candidate" discipline, not a
    first-readable-wins short circuit): the first candidate that yields an
    actual declared value wins, but a candidate that is unreadable, carries
    no ``difficulty:`` key, or fails to parse never masks a REAL declaration
    sitting in a sibling candidate (e.g. a stale ``spec-<key>.md`` with a
    malformed multi-line block alongside a well-formed ``-2`` re-run
    variant from step-01's own collision handling) -- a candidate producing
    no value simply means "keep looking," not "this story is undeclared."

    A story with no spec file yet, or whose spec carries no ``difficulty:``
    key at all, is the mechanical-default case -- returns ``None``, no
    finding: this is a story that has not declared a tier, not a malformed
    one (``core.spec_difficulty.parse_declared_difficulty``'s own identical
    "absent" contract). A malformed ``difficulty:`` declaration
    (``DifficultyParseError``) is ALSO treated as undeclared (``None``) for
    this launch's own governance computation -- a malformed value must never
    silently pass through as though it named a real difficulty -- but ONLY
    registers ``MRS-LOOP-013`` if NO candidate ultimately yields a real
    declared value: a malformed sibling that a later candidate's genuine
    declaration supersedes is not worth reporting as a launch-relevant gap."""
    parse_error: DifficultyParseError | None = None
    for path in _story_spec_candidates(home, slug, key):
        try:
            text = path.read_text(encoding="utf-8")
        except OSError, UnicodeDecodeError:
            continue
        try:
            declared = parse_declared_difficulty(text)
        except DifficultyParseError as exc:
            if parse_error is None:
                parse_error = exc
            continue
        if declared is not None:
            return declared
    if parse_error is not None:
        findings.append(
            Finding(
                code="MRS-LOOP-013",
                severity=Severity.WARN,
                message=(
                    f"story {render_feed_key(key)!r}'s own declared "
                    f"difficulty could not be parsed: {parse_error} -- "
                    "treated as undeclared for this launch's own model "
                    "resolution"
                ),
            )
        )
    return None


def _resolve_governing_difficulty(
    preview: Sequence[StoryKey], home: Path, slug: str, findings: list[Finding]
) -> tuple[str | None, dict[str, object] | None]:
    """FR-51's own multi-story batching (Story 6.1): resolves every story in
    ``preview``'s own declared difficulty (``_story_declared_difficulty``,
    which registers ``MRS-LOOP-013`` for a malformed declaration and treats
    it as undeclared), then picks the ONE difficulty that governs the
    actual render -- the harness supports only run-level model selection
    (FR-51's own explicit v1 constraint), so a heterogeneous batch is never
    split into per-story sub-runs.

    Deterministic tie-break (the spec's own Always bullet: "pick ONE
    deterministic tie-break rule and document it"): the MOST COMMON
    declared difficulty among ``preview``'s stories; ties broken by
    EARLIEST declaration -- the first story, in ``preview``'s own
    file/selection order, to declare the winning difficulty. A batch where
    no story declares a difficulty at all governs ``None`` -- "no
    override", the same behavior a single undeclared story already gets.

    Returns ``(governing, batching_report)``. ``batching_report`` stays
    ``None`` unless two or more DISTINCT declared difficulties appear among
    ``preview``'s stories -- a homogeneous batch (including one where every
    declaring story agrees) has nothing to reconcile and gets no report,
    per the I/O matrix's own "no batching report" row."""
    declared: dict[StoryKey, str | None] = {
        key: _story_declared_difficulty(home, slug, key, findings) for key in preview
    }
    distinct = {value for value in declared.values() if value is not None}
    if not distinct:
        return None, None
    if len(distinct) == 1:
        return next(iter(distinct)), None

    counts: dict[str, int] = {}
    first_seen_index: dict[str, int] = {}
    for index, key in enumerate(preview):
        value = declared[key]
        if value is None:
            continue
        counts[value] = counts.get(value, 0) + 1
        first_seen_index.setdefault(value, index)
    governing = max(counts, key=lambda value: (counts[value], -first_seen_index[value]))

    mismatched = [
        {"story": render_feed_key(key), "declared": declared[key]}
        for key in preview
        if declared[key] is not None and declared[key] != governing
    ]
    batching_report: dict[str, object] = {
        "governing": governing,
        "reason": ("most common declared difficulty among in-scope stories, ties broken by earliest declaration order"),
        "mismatched": mismatched,
    }
    return governing, batching_report


def _launch_version_journal_fields(harness: HarnessPort) -> dict[str, object]:
    """FR-57 / Story 86.3: marshal and bmad-loop versions on launch intents."""
    from .main import __version__ as marshal_version

    return {
        "marshal_version": marshal_version,
        "harness_version": harness.harness_version(),
    }


def _warn_loop_policy_compose_findings(findings: list[Finding], policy_findings: list[Finding]) -> None:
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


def _compose_loop_policy(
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


@dataclass(frozen=True)
class _TierPolicyWrite:
    """Story 82.6 (DW-3-12-3): the model-tiering ``policy.toml`` write
    ``_resolve_model_tiering`` DECIDED but did not perform -- everything
    ``_write_tier_policy`` needs to apply it later (``write_policy_toml``'s
    own inputs: the effective policy, the governing difficulty, the adapter
    name and the tier resolution), plus what ``run_loop``'s launch intent
    records ahead of it: ``limits`` (the rendered ``[limits]`` ceilings, the
    ones this launch will run under) and ``change`` (the ``policy_change``
    record -- ``from_model``/``to_model`` are the DEV stage's effective model
    before and after the render, ``governing_difficulty``, and the selected
    ``stories`` the render was resolved for). Frozen: it is evidence of a
    decision, never state to patch."""

    effective_policy: policy.EffectivePolicy
    difficulty: str | None
    adapter: str | None
    tier_resolution: TierLaunchResolution
    limits: Mapping[str, int] | None
    change: Mapping[str, object]


def _write_tier_policy(plan: _TierPolicyWrite, home: Path, findings: list[Finding]) -> None:
    """Apply ``plan`` to the loop home's own ``.bmad-loop/policy.toml`` via
    ``write_policy_toml`` -- the file ``bmad-loop run`` (spawned by this
    function's caller, right after this call returns) actually reads.
    Without this write the resolution would be journaled/reported only,
    never applied to the launched process. A write failure degrades the SAME
    way every other non-critical I/O step in a launch does (MRS-LOOP-007's
    supervisor-spawn precedent): the harness launch is already viable, so
    losing the persisted tier override registers ``MRS-LOOP-015`` (WARN) and
    the launch proceeds on whatever baseline policy is already on disk, never
    aborts an otherwise-viable launch.

    Called by ``run_loop`` only AFTER the launch intent -- which names this
    very change (``policy_change``) -- is durable, never from
    ``_resolve_model_tiering`` (Story 82.6)."""
    try:
        write_policy_toml(
            plan.effective_policy,
            home,
            difficulty=plan.difficulty,
            adapter=plan.adapter,
            tier_resolution=plan.tier_resolution,
        )
    except HarnessPolicyWriteError as exc:
        findings.append(
            Finding(
                code="MRS-LOOP-015",
                severity=Severity.WARN,
                message=(
                    f"could not persist the resolved model-tier policy to "
                    f"{home}: {exc} -- this run's model resolution is "
                    "reported but was not applied; the harness will use "
                    "whatever policy.toml was already on disk"
                ),
            )
        )


def _resolve_model_tiering(
    fs: FsPort,
    harness: HarnessPort,
    home: Path,
    slug: str,
    preview: Sequence[StoryKey],
    findings: list[Finding],
    data: dict[str, object],
) -> tuple[bool, _TierPolicyWrite | None]:
    """Story 6.1's own FR-48/FR-51/AD-19 model-tier resolution: the
    governing difficulty among ``preview``'s in-scope stories
    (``_resolve_governing_difficulty``), the resolved per-stage models for
    that difficulty (``core.policy.EffectivePolicy.model_tier_map``'s own
    already-shipped shape -- ``.get(governing, {})``, never a new lookup
    mechanism: a difficulty absent from the map, including ``None`` itself,
    resolves to "no override"), and the loop home's own configured adapter
    name (mirrors ``cli/init.py::run_preflight``'s IDENTICAL
    ``render_policy_toml`` -> ``tomllib.loads`` -> ``[adapter].name``
    resolution -- never a second mechanism). Echoes ``adapter_name``/
    ``resolved_models``/``model_tier_batching`` (when applicable) into
    ``data`` -- this function's caller copies the same fields into the
    outcome journal entry. Once the adapter itself resolves, ALSO decides to
    persist the same rendered, difficulty-tiered policy to the loop home's
    own ``.bmad-loop/policy.toml`` -- but never writes it (Story 82.6,
    DW-3-12-3): it returns the decision as a ``_TierPolicyWrite`` plan, which
    ``run_loop`` journals in its launch intent and only THEN applies via
    ``_write_tier_policy`` (a write failure degrades to ``MRS-LOOP-015``
    (WARN) rather than aborting an already-viable launch). This function
    reads the on-disk file (through ``fs``) only to name the model the
    change starts from.

    Returns ``(refuse, plan)``: ``refuse`` is the ``MRS-LOOP-014`` verdict
    below; ``plan`` is ``None`` for every case that would not write.

    An empty ``preview`` (nothing selected for this launch) is a no-op --
    there is nothing to resolve tiering for.

    The project-policy composition this needs is a SEPARATE, independent
    ``policy.compose()`` call from ``_spawn_supervisor_sidecar``'s own
    (never a shared cache): both are pure over the same inputs, so calling
    it twice produces identical results; this function does not re-report
    ``policy_findings`` under ``MRS-LOOP-008`` -- ``_spawn_supervisor_sidecar``
    already does, later in the SAME launch, and reporting the identical
    finding twice from two call sites would be a confusing duplicate, not a
    second real fact.

    An unresolvable adapter name -- ``HarnessPort.adapter_binary`` raising
    ``HarnessError`` for an unknown/unrecognized adapter -- registers
    ``MRS-LOOP-014`` and returns ``True``, telling this function's caller to
    REFUSE the launch (before minting a run id, before any spawn, before
    any journal write -- the SAME "no journal entries at all" precedent
    every other pre-spawn precondition gate in this function already
    follows). This is deliberate, not merely "never crash": every OTHER
    ``Verdict.UNEVALUABLE`` code this codebase has ever registered means
    "Marshal could not determine what to do, so it refuses to act" -- never
    "a live process now exists, unaccounted for" (that shape is exclusively
    ``Verdict.WARN`` here, per ``MRS-LOOP-004``/``006``/``007``/``008``/
    ``009``/``012``'s own extensively-documented reasoning) -- so
    classifying this UNEVALUABLE while still spawning the harness would
    report a non-zero exit over an already-launched, unaccounted-for
    process, inviting exactly the double-dispatch hazard this codebase's
    own architecture exists to prevent. Every OTHER degraded-but-proceeding
    case below (an empty ``preview``, a ``render_policy_toml`` failure
    unrelated to adapter resolution, a rendered policy naming no adapter at
    all) returns ``False`` -- resolution simply could not complete, and the
    launch proceeds without it."""
    if not preview:
        return False, None
    governing, batching_report = _resolve_governing_difficulty(preview, home, slug, findings)
    if batching_report is not None:
        data["model_tier_batching"] = batching_report

    effective_policy, tier_policy_findings = _compose_loop_policy(slug)
    _warn_loop_policy_compose_findings(findings, tier_policy_findings)
    tier_resolution = resolve_bmadloop_tier_launch(effective_policy, governing)
    data["resolved_models"] = dict(tier_resolution.resolved_models)
    if tier_resolution.serving_pools:
        data["serving_pool"] = dict(tier_resolution.serving_pools)
    if tier_resolution.adapter_name is not None:
        data["adapter_name"] = tier_resolution.adapter_name

    try:
        rendered = render_policy_toml(
            effective_policy,
            difficulty=governing,
            adapter=tier_resolution.adapter_name,
            tier_resolution=tier_resolution,
        )
    except ValueError:
        # bmad-loop's own load-time floor on max_dev_attempts/max_review_cycles
        # (see render_policy_toml's own docstring) -- a project-policy defect
        # unrelated to difficulty/adapter resolution, already surfaced (or
        # about to be) elsewhere; this function simply cannot resolve the
        # configured adapter from a render that failed.
        return False, None
    parsed_policy = tomllib.loads(rendered)
    adapter_name = tier_resolution.adapter_name
    if not isinstance(adapter_name, str) or not adapter_name:
        adapter_name = parsed_policy.get("adapter", {}).get("name")
    if not isinstance(adapter_name, str) or not adapter_name:
        return False, None
    data["adapter_name"] = adapter_name

    try:
        harness.adapter_binary(adapter_name, home)
    except HarnessError as exc:
        findings.append(
            Finding(
                code="MRS-LOOP-014",
                severity=Severity.ERROR,
                message=f"cannot resolve configured adapter {adapter_name!r}: {exc}",
            )
        )
        return True, None

    # The resolved, difficulty-tiered policy must reach the loop home's own
    # `.bmad-loop/policy.toml` -- the ONE file `bmad-loop run` (spawned
    # below by `harness.spin`) actually reads. Everything above this point
    # only rendered the policy in-memory to recover `adapter_name`; without
    # a write the outcome journal's own `resolved_models` field would
    # describe a tiering the launched process never applies (the harness
    # would keep reading whatever `difficulty=None` baseline `marshal config
    # --write-harness-policy` last persisted, silently diverging from what
    # this run reports). The write itself is NOT made here (Story 82.6,
    # DW-3-12-3): the plan below rides back to `run_loop`, whose launch
    # intent names the change before `_write_tier_policy` applies it, so a
    # failed run-directory creation or intent append leaves the file as it
    # was.
    plan = _TierPolicyWrite(
        effective_policy=effective_policy,
        difficulty=governing,
        adapter=tier_resolution.adapter_name,
        tier_resolution=tier_resolution,
        limits=_ceilings_record(_ceilings_of(parsed_policy.get("limits"))),
        change={
            "from_model": _stage_model(_read_policy_document(fs, home), "dev"),
            "to_model": _stage_model(parsed_policy, "dev"),
            "governing_difficulty": governing,
            "stories": [render_feed_key(key) for key in preview],
        },
    )

    adapter_for_wire = tier_resolution.adapter_name
    if not isinstance(adapter_for_wire, str) or not adapter_for_wire:
        adapter_for_wire = data.get("adapter_name")
    if isinstance(adapter_for_wire, str) and adapter_for_wire:
        context_layers = policy.resolve_context_layers(effective_policy)
        wire = attempt_loop_wire_layer(
            loop_home=home,
            adapter_name=adapter_for_wire,
            wire_layer=context_layers[harness_profile.WIRE_LAYER_NAME],
            repo_root=Path.cwd(),
        )
        data["wire"] = wire.journal_payload()

    return False, plan


def _tiering_journal_fields(data: Mapping[str, object]) -> dict[str, object]:
    """The Story 6.1 additive outcome-journal fields ``_resolve_model_
    tiering`` may have already echoed into ``data`` -- ``adapter_name``,
    ``resolved_models``, ``model_tier_batching``, ``serving_pool`` (Story
    28.11) -- copied verbatim into
    BOTH of ``run_loop``'s own outcome-entry payloads (the successful
    launch and the launch-failure branch), never a second resolution: the
    fields are additive-only (AD-25's own correlation-field discipline
    unchanged) and simply absent when ``preview`` was empty or resolution
    could not determine an adapter name."""
    return {
        key: data[key]
        for key in (
            "adapter_name",
            "resolved_models",
            "model_tier_batching",
            "serving_pool",
        )
        if key in data
    }


def _large_spec_bytes(home: Path, slug: str, key: StoryKey) -> int:
    """FR-14's own spec-size signal (Story 3.6, best-effort, never raises):
    the size in bytes of ``key``'s story spec in this loop home's Tier-3
    store, or ``0`` when no spec file exists yet.

    Matches ``spec-<key>-<title>.md`` as well as a bare ``spec-<key>.md``
    (review finding -- the defect that made this signal dead code). The
    first implementation probed the single exact path
    ``spec-{render_filename_slug(key)}.md`` (``spec-3-6.md``), the literal
    formula this story's own intent contract names; but every spec
    ``bmad-build-auto`` actually writes carries a descriptive title after the
    key (``spec-3-6-budget-ceilings-and-the-heaviest-story-advisory.md`` --
    its step-01 derives ``spec-{slug}.md`` from a slug that LEADS with the
    story number and continues with the intent text), so the ``stat()``
    always raised and ``spec_size`` was pinned at ``0`` for every story.
    Verified against this project's own Tier-3 store: 21 of 21 specs carry
    the title, and 7 of them would have crossed the threshold.

    The ``-*`` glob is deliberately anchored on a trailing hyphen so story
    ``3.6`` cannot match story ``3.60``'s own spec. The largest match wins
    (there is normally exactly one; a ``-2`` re-run suffix from step-01's
    own collision handling can produce a second)."""
    largest = 0
    for candidate in _story_spec_candidates(home, slug, key):
        try:
            largest = max(largest, candidate.stat().st_size)
        except OSError:
            continue
    return largest


def _non_negative_int(text: str) -> int:
    """The ``argparse`` ``type=`` for ``--epic``/``--max-count`` (review
    finding, Blind Hunter + Edge Case Hunter independently): neither flag
    validated its value before this fix, so a negative ``--epic`` passed
    through unchanged to ``bmad-loop run --epic <n>`` (a harmless no-match
    there, but confusing), while a negative ``--max-count`` reinterpreted
    ``_filter_preview``'s ``keys[:max_count]`` via ordinary Python slice
    semantics -- silently dropping items from the END of the preview instead
    of erroring -- and forwarded the same negative value to ``bmad-loop run
    --max-stories``. Raises ``argparse.ArgumentTypeError`` (argparse's own
    convention for a rejected value, rendered as a clean usage error) for
    anything that doesn't parse as a base-10 int or parses negative."""
    try:
        value = int(text)
    except ValueError:
        raise argparse.ArgumentTypeError(f"invalid int value: {text!r}") from None
    if value < 0:
        raise argparse.ArgumentTypeError(f"must be >= 0, got {value}")
    return value


def _writer_id() -> str:
    """A fresh, process-scoped, filesystem-safe writer id (the spec's own
    Always bullet): ``f"loop-{os.getpid()}"`` -- always matches
    ``core.journal``'s ``_WRITER_ID_PATTERN`` (a pid is digits-only). One
    CLI invocation is a bounded, sequential, single-process writer, so its
    own ``counter`` (0 for the intent, 1 for the outcome, and -- since Story
    82.4 -- 2 for the one ``supervisor-spawn`` observation
    ``_spawn_supervisor_sidecar`` appends; never a fourth) can never collide
    with another writer's by construction, without any coordination."""
    return f"loop-{os.getpid()}"


def _now_utc() -> datetime:
    """The one CLI-boundary clock read this module performs -- mirrors
    ``cli/init.py``'s own direct ``Path.cwd()``/``os.environ`` reads (no
    ``ClockPort`` seam exists yet; AD-20's ``ClockPort`` is Story 3.4's
    supervisor scope, not this story's). ``core/journal.py`` itself reads no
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
    Tier-3 store through the home's own backlink, never a second path. Story 139.7: a station's path is
    ``pyforge.core.planning_store.execution_dir``."""
    try:
        return execution_dir(home, slug)
    except PlanningStoreError:
        # Story 139.7: a slug that names no station (a fixture's) keeps the pre-move place.
        return home / "_bmad-output" / "projects" / slug / "implementation-artifacts"


def _run_dir(home: Path, slug: str, run_id: str) -> Path:
    """A run's own directory: ``<tier-3>/runs/<run_id>`` -- matches
    architecture.md's "journals and gate records live under the loop home's
    run directory, backed by the canonical Tier-3 store through the home's
    backlink" (NFR-8: survives worktree teardown)."""
    return _tier3_path(home, slug) / "runs" / run_id


def _filter_preview(
    resolved: Sequence[StoryKey],
    *,
    epic: int | None,
    story: str | None,
    max_count: int | None,
) -> tuple[StoryKey, ...]:
    """Marshal's own best-effort echoed preview (see this module's own
    docstring for why this is deliberately narrower than
    ``bmad_loop.sprintstatus.select_actionable``): filters ``resolved`` by
    ``epic`` (exact match), then by ``story`` (normalized via
    ``core.identity.normalize`` and matched for EXACT equality -- an
    unparseable ``story`` previews empty rather than raising or falling back
    to a fuzzy match, since the real selection never runs through this
    function), then truncates to ``max_count``. Any argument left ``None``
    is a no-op filter for that axis."""
    keys: Sequence[StoryKey] = resolved
    if epic is not None:
        keys = [key for key in keys if key.epic == epic]
    if story is not None:
        try:
            target = normalize(story)
        # `ValueError`, not just `MalformedStoryKeyError` (which is a
        # ValueError SUBCLASS, so this stays a strict superset of the
        # documented case). `normalize` ends in `int(match.group("epic"))`,
        # and `_KEY_RE` happily matches an arbitrarily long digit run -- so
        # `--story <4301-digit epic>.1` raises CPython >= 3.11's PLAIN
        # ValueError ("Exceeds the limit (4300 digits) for integer string
        # conversion") past this catch and out of `main()` as a raw
        # traceback (reproduced live by both reviewers, reachable from any
        # shell with one long argument). `core/journal.py` already
        # documents this exact CPython behaviour and widened its own
        # catches for it; this call site is the same class.
        except ValueError:
            keys = ()
        else:
            keys = [key for key in keys if key == target]
    if max_count is not None:
        keys = keys[:max_count]
    return tuple(keys)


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


#: Story 139.7: the help of a verb that refuses while the loop homes are parked starts with this mark.
PARKED_HELP_MARK = "[parked]"


def parked_verb(verb: str, handler: Callable[..., int]) -> Callable[..., int]:
    """The parser handler of ``marshal factory <verb>`` (Story 139.7, MARSHL-CAP-309).

    While ``core.status.LOOP_HOMES_PARKED`` holds (read at call time), it refuses before any launch: one line on
    standard error naming ``MRS-LOOP-019``, the reason and the two conditions that end it, and marshal's usage exit
    code, as a verb whose switch is off does. ``handler`` (``run_loop``, ``run_attach``, ``run_resume``) stays,
    unreached, for the Story that un-parks; once un-parked this delegates to it unchanged."""

    @wraps(handler)
    def refuse_while_parked(args: argparse.Namespace, **kwargs: object) -> int:
        if status_core.LOOP_HOMES_PARKED:
            try:
                print(status_core.parked_refusal_line(f"factory {verb}"), file=sys.stderr)
            except OSError:
                pass
            return EXIT_USAGE
        return handler(args, **kwargs)

    return refuse_while_parked


def _parked_help(text: str) -> str:
    return f"{PARKED_HELP_MARK} {text}" if status_core.LOOP_HOMES_PARKED else text


def add_factory_subparser(subparsers: argparse._SubParsersAction) -> None:
    """Register the ``factory`` subcommand on ``main.py``'s subparser tree,
    with nested ``loop``/``attach`` actions (mirrors ``cli/gate.py``'s own
    nested-action shape)."""
    parser = subparsers.add_parser(
        "factory",
        help="Launch and attach to bmad-loop runs (AD-3/AD-22/AD-25).",
        description=(
            "Detached-by-default bmad-loop launch with scoped story "
            "selection (marshal factory loop), and a separate, "
            "non-destructive session-attach command (marshal factory "
            "attach)."
        ),
    )
    factory_subparsers = parser.add_subparsers(dest="factory_command", required=True)

    loop_parser = factory_subparsers.add_parser(
        "loop",
        help=_parked_help("Detach-launch a bmad-loop run for a provisioned loop home (AD-22/AD-25/AD-38)."),
        description=(
            "Resolves the provisioned loop home, verifies the raw story "
            "feed resolves completely (AD-38), mints a Marshal run id, "
            "journals intent/outcome around the detached launch, and "
            "returns promptly with the run id -- the launched harness "
            "process survives this invocation exiting (AD-22)."
        ),
    )
    loop_parser.add_argument("slug", help="The BMAD project slug whose loop home to launch.")
    loop_parser.add_argument(
        "--epic",
        type=_non_negative_int,
        default=None,
        metavar="N",
        help="Only stories from this epic (passed through to 'bmad-loop run').",
    )
    loop_parser.add_argument(
        "--story",
        default=None,
        metavar="KEY",
        help="A single story reference (passed through to 'bmad-loop run').",
    )
    loop_parser.add_argument(
        "--max-count",
        dest="max_count",
        type=_non_negative_int,
        default=None,
        metavar="N",
        help="Stop after N stories (passed through to 'bmad-loop run' as --max-stories).",
    )
    loop_parser.add_argument(
        "--foreground",
        action="store_true",
        help=(
            "Run 'bmad-loop run' inline instead of detached, blocking this "
            "invocation until it exits and relaying its exit code (projected "
            "into marshal's own exit-code domain: 0/1/130 pass through, any "
            "other non-zero reports as an error). UNSAFE for resumes "
            "(marshal factory resume is a separate, later story's scope) -- "
            "forward documentation only."
        ),
    )
    loop_parser.add_argument(
        "--format",
        choices=("text", "json"),
        default="text",
        help="Output format (default: text). Not used under --foreground.",
    )
    loop_parser.set_defaults(handler=parked_verb("loop", run_loop))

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
            "dispatch worktree or loop loop home as "
            "'wip: <story> (auto-checkpoint)' — never pushed, never opens a PR."
        ),
    )
    checkpoint_parser.add_argument(
        "slug",
        help="The BMAD project slug whose in-flight worktree to checkpoint.",
    )
    checkpoint_parser.add_argument("--format", choices=("text", "json"), default="text")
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
    launched_via: str = "bmad-loop run",
) -> None:
    """Resolve the supervisor's 5 supplementary values (idle threshold plus
    Story 3.6's 4 budget ceilings) from the project-policy composition and
    spawn the detached sidecar with the standard 10-positional argv --
    extracted (Story 3.7) from ``run_loop``'s own original inline tail so
    ``run_resume`` shares this EXACT logic rather than a second, drifting
    copy; a pure extraction, ``run_loop``'s own behavior is unchanged.
    Mutates ``findings``/``data`` in place, mirroring every other step in
    this module's two launch verbs.

    ``launched_via`` (review finding) names the command that actually
    started ``watched_pid`` in ``MRS-LOOP-007``'s own message -- defaults to
    ``run_loop``'s own ``"bmad-loop run"``; ``run_resume`` passes
    ``"bmad-loop resume"`` so a supervisor-spawn failure after a RESUME
    never misreports itself as a fresh launch.

    Deliberately AFTER the caller's own launch outcome entry has been
    journaled (succeeded or not) -- see ``run_loop``'s own docstring for why
    the spawn stays last: everything before it can add findings to the same
    report, and a supervisor that attached before the outcome landed would
    interleave its own observation entries with this module's own append,
    two writers racing one journal file with no ordering guarantee between
    them.

    Story 82.4 adds one entry AFTER the spawn itself -- the
    ``supervisor-spawn`` observation (``_journal_supervisor_spawn``) -- so
    from that point the sidecar may already be appending too. "Last" now
    means last of THIS module's launch-pair entries: the two writers are
    distinct writer ids, ``append_line`` is line-atomic, and AD-28 orders by
    ``(ts, writer_id, counter)`` rather than file position, so the
    interleaving costs the journal nothing it relied on."""
    supervisor_log = run_dir / _SUPERVISOR_LOG_FILENAME
    # Reported unconditionally, BEFORE the spawn attempt (review finding,
    # preserved from run_loop's own original tail): this file is the
    # detached supervisor's only diagnostic channel -- its stderr goes
    # nowhere else -- so an operator whose supervisor dies 60s later on an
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
    effective_policy, policy_findings = _compose_loop_policy(slug)
    # Surfaced into this report -- but RE-TIERED, never extended verbatim
    # (review finding, two passes). The findings themselves must reach the
    # operator: this variable was once captured and never looked at again,
    # so a malformed `idle_threshold_minutes` override in the project's own
    # marshal-policy.toml silently fell back to the code default with zero
    # diagnostic. But splicing them in as-is was the opposite error:
    # MRS-POLICY-001/002/003/004/006 all classify `Verdict.UNEVALUABLE`
    # (exit 1), which is right for `marshal config` -- whose whole job IS
    # the policy -- and wrong here, where the policy is a supplementary
    # input read AFTER a real harness process is already live. Any unknown
    # key or malformed value ANYWHERE in the project's policy file would
    # have made `marshal factory loop` exit 1 over a successfully launched,
    # supervised run, and a caller that retries on non-zero would then
    # double-dispatch the same story -- the exact hazard this story's own
    # Design Notes give as the reason `stop`+`resume` is the retry
    # primitive. One WARN-tier MRS-LOOP-008 carries every underlying
    # message instead, preserving the diagnostic without inverting the
    # launch's own verdict.
    #
    # The wording says "every key a finding names", never "the threshold"
    # (follow-up review finding): `compose()` is called over the WHOLE 19-key
    # vocabulary, so an unknown key or a malformed `max_dev_attempts`
    # anywhere in the project's policy file lands here too -- and the earlier
    # text asserted, on every such launch, that the idle threshold had fallen
    # back to its default when it had not. A diagnostic that names the wrong
    # key sends the operator hunting a defect that is not there.
    _warn_loop_policy_compose_findings(findings, policy_findings)
    # Story 28.2 / 33.3: wire disposition is resolved before ``harness.spin``
    # (``_resolve_model_tiering`` writes the bmad-loop profile overlay when
    # the layer applies). Reuse that payload here when present; otherwise
    # compute from the same composition site for resume-only paths.
    wire_payload = data.get("wire")
    if not isinstance(wire_payload, Mapping):
        context_layers = policy.resolve_context_layers(effective_policy)
        adapter_name = data.get("adapter_name")
        if not isinstance(adapter_name, str) or not adapter_name:
            preference = effective_policy.harness_preference.value
            adapter_name = harness_profile.bmadloop_adapter_for_preference(preference)
        if isinstance(adapter_name, str) and adapter_name:
            wire = attempt_loop_wire_layer(
                loop_home=home,
                adapter_name=adapter_name,
                wire_layer=context_layers[harness_profile.WIRE_LAYER_NAME],
                repo_root=Path.cwd(),
            )
            wire_payload = wire.journal_payload()
        else:
            wire_layer = context_layers[harness_profile.WIRE_LAYER_NAME]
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
        context_layers = policy.resolve_context_layers(effective_policy)
        if bool(context_layers[harness_profile.WIRE_LAYER_NAME]["enabled"]):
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
    # already resolved above against the REAL harness profile, instead of
    # re-deriving from the raw policy value with no profile in scope. A
    # prior version of this gate hardcoded ``wrapper_declared=False`` here,
    # which silently stopped writing this sidecar for every launch where
    # wire resolves ``"auto"`` -> applied under a real wrapper -- the new
    # repo-default's common case, since this story also removes
    # pyforge-marshal's own explicit override. ``wire_payload`` (not the
    # no-longer-locally-bound ``wire_layer``) is also the source for
    # ``aggressiveness`` below -- it is defined on every path above,
    # whereas ``wire_layer`` was only ever bound inside one of them.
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
                    f"{launched_via} launched (pid {watched_pid}) but its "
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
            launched_via=launched_via,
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
            launched_via=launched_via,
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
    launched_via: str,
    supervisor_pid: int | None,
    error: str | None,
) -> None:
    """Story 82.4 (DW-FU-3-4-7): journal the supervisor spawn -- exactly one
    ``supervisor-spawn`` observation per attempt, for launch and resume alike.
    Before this, a spawn that succeeded reached only ``data["supervisor_pid"]``
    on stdout and one that failed only ``MRS-LOOP-007`` there, so a later
    reader of the run journal could not tell "supervision was never attempted"
    from "it was attempted and went wrong" -- the very condition (a supervisor
    that dies before its own first write) that makes a run unsupervised.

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
        "launched_via": launched_via,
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
                    f"the supervisor spawn ({launched_via}, watched pid {watched_pid}) could not be "
                    f"journaled in {str(run_dir)!r}: {exc} -- the launch itself is unaffected, but "
                    "this run's journal does not record that supervision was attempted"
                ),
            )
        )


def run_loop(
    args: argparse.Namespace,
    *,
    fs: FsPort | None = None,
    harness: HarnessPort | None = None,
    process: ProcessPort | None = None,
    context: MarshalContext | None = None,
) -> int:
    # Story 5.6 (FR-65/AD-50): `context`, if `cli/main.py`'s dispatch
    # resolved one, is accepted but deliberately UNUSED here -- proving the
    # "resolved once at the front door" plumbing reaches this handler
    # without retrofitting its own internal policy/home-path derivation
    # (see this story's own Design Notes; `cli/main.py`'s module docstring
    # names the exact three already-shipped commands this applies to).
    del context
    fs = fs if fs is not None else LocalFs()
    harness = harness if harness is not None else resolve_loop_runner()
    process = process if process is not None else PosixProcess()

    slug = args.slug
    findings: list[Finding] = []
    data: dict[str, object] = {"slug": slug}

    # --- slug shape -- blocking, before ANY filesystem/harness touch --------
    # mirrors run_init/run_preflight/run_teardown's own identical pre-I/O
    # shape gate (the SAME core.policy.is_valid_project_slug check -- no
    # second slug regex).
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

    # --- loop home must exist -- blocking, before either launch path --------
    try:
        home = _home_path(slug)
    except (RuntimeError, OSError) as exc:
        # Path.home()/expanduser can raise RuntimeError when HOME is
        # unresolvable (mirrors run_init/run_preflight's identical catch).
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

    # --- --foreground: a wholly separate, synchronous path -------------------
    # Skips the story-feed/journal machinery entirely -- there is no minted
    # run id and nothing to journal for a launch that never calls spin() (see
    # this module's own docstring).
    if args.foreground:
        try:
            code = harness.run_foreground(home, epic=args.epic, story=args.story, max_count=args.max_count)
        except HarnessError as exc:
            findings.append(
                Finding(
                    code="MRS-LOOP-003",
                    severity=Severity.ERROR,
                    message=f"cannot launch bmad-loop run: {exc}",
                )
            )
            return _emit(args, data, findings)
        # Relays bmad-loop run's own result, bypassing the envelope entirely
        # (mirrors run_attach/cli/main.py --version's existing precedent) --
        # through core.verdict's own `relay_exit_code` projection, never the
        # raw child code: main() admits only GUARDED_EXIT_CODES from a
        # handler (AD-7's frozen domain), so returning the raw value here
        # silently reported every out-of-domain child code as EXIT_USAGE.
        # See that function's own docstring for the full review finding.
        return relay_exit_code(code)

    # --- story feed must resolve -- refuse early, before any write ----------
    # `story_feed_error`'s own port docstring promises "never raises" (the
    # message text IS the return value), but its adapter's catch tuples are
    # not exhaustive over what bmad_loop's own parsing can throw -- review
    # finding, reproduced independently by both reviewers against a real
    # feed: deeply-nested YAML raises `RecursionError` (a RuntimeError, so
    # `yaml.YAMLError` never sees it), and an over-long digit run in a key
    # raises a plain `ValueError` out of bmad_loop's own `int()`. Either
    # escaped this call site as a raw traceback out of `main()`, whose only
    # catches are SystemExit/KeyboardInterrupt.
    #
    # Guarded here rather than in the adapter because the promise this
    # protects is `main()`'s, and because the SIBLING call 17 lines below
    # was already wrapped for exactly this shape by an earlier pass -- the
    # asymmetry between two adjacent calls was the defect. `core/journal.py`
    # catches this same (ValueError, TypeError, RecursionError) trio for the
    # same reason; the adapter's own tuples are a pre-existing gap
    # `cli/init.py` shares and are left for a focused pass.
    try:
        feed_error = harness.story_feed_error(home)
    except (ValueError, TypeError, RecursionError, OSError) as exc:
        feed_error = f"cannot read story feed: {exc}"
    if feed_error is not None:
        findings.append(Finding(code="MRS-LOOP-005", severity=Severity.ERROR, message=feed_error))
        return _emit(args, data, findings)

    # --- AD-38 feed completeness -- refuse the launch if anything failed ----
    # to parse; nothing has been minted or written yet, so refusing here
    # produces NO journal entries at all (the spec's own Always bullet).
    # `story_feed_keys` documents it can still raise `HarnessError` despite
    # the `story_feed_error` gate above (a TOCTOU window, or a caller that
    # reaches it via a path that skipped that gate) -- review finding
    # (Edge Case Hunter, verified live): this call was unguarded, so that
    # documented raise crashed run_loop with a raw traceback instead of the
    # clean MRS-LOOP-005 exit every OTHER harness call in this function
    # already produces.
    try:
        raw_keys = harness.story_feed_keys(home)
    except HarnessError as exc:
        findings.append(Finding(code="MRS-LOOP-005", severity=Severity.ERROR, message=str(exc)))
        return _emit(args, data, findings)
    # `resolve_feed` catches only `MalformedStoryKeyError` around its own
    # `normalize` calls, so a raw feed key whose epic position exceeds
    # CPython's 4300-digit int-conversion limit raises a PLAIN ValueError
    # through it (review finding, reproduced live against a real
    # sprint-status.yaml using YAML explicit-key syntax). This module is
    # `resolve_feed`'s only caller in the tree, so the crash is newly
    # reachable with this story; guarded HERE rather than by widening
    # `core/identity.py`, which is deliberately outside this story's Code
    # Map. A feed key Marshal cannot even attempt to parse is exactly
    # MRS-LOOP-005's own "missing or unparseable" scenario.
    try:
        resolution = resolve_feed(raw_keys)
    except ValueError as exc:
        findings.append(
            Finding(
                code="MRS-LOOP-005",
                severity=Severity.ERROR,
                message=f"cannot parse the story feed's keys: {exc}",
            )
        )
        return _emit(args, data, findings)
    data["feed"] = {
        "resolved": len(resolution.resolved),
        "total": resolution.total,
        "unresolved": list(resolution.unresolved),
    }
    if resolution.unresolved:
        findings.extend(resolution.findings)
        return _emit(args, data, findings)

    # --- echoed preview -------------------------------------------------------
    preview = _filter_preview(resolution.resolved, epic=args.epic, story=args.story, max_count=args.max_count)
    data["selector"] = {"epic": args.epic, "story": args.story, "max_count": args.max_count}
    data["preview"] = [render_feed_key(key) for key in preview]

    # --- Story 3.6 FR-14: preflight advisory (MRS-LOOP-009) -----------------
    # Non-blocking: for each SELECTED story key, warn when its spec size or
    # prior-attempt history in THIS SAME loop home suggests it is likely to
    # exceed budget. Never changes `_emit`'s own exit-code handling beyond
    # the ordinary WARN-tier this command's other WARN findings already get
    # (MRS-LOOP-004/006/007/008); "declared difficulty" is deliberately not
    # an input (see the module docstring's own Never clause / the
    # deferred-work.md entry this story adds).
    #
    # Iterates `preview`, NOT `resolution.resolved` (review finding): the
    # advisory ran BEFORE `_filter_preview` and so warned about every story
    # in the feed, including the ones `--epic`/`--story`/`--max-count` had
    # already excluded from this launch -- up to N-1 WARN findings, and a
    # WARN verdict on the exit envelope, about work that will not run. The
    # acceptance criterion is "preflight warns when a SELECTED story is
    # likely to exceed the session budget"; only the filtered set is
    # selected.
    prior_attempts = _prior_attempt_keys(home) if preview else set()
    for key in preview:
        reasons: list[str] = []
        spec_size = _large_spec_bytes(home, slug, key)
        if spec_size >= _LARGE_SPEC_BYTES:
            reasons.append(f"spec size {spec_size} bytes >= {_LARGE_SPEC_BYTES}")
        if key in prior_attempts:
            reasons.append(
                "a prior run in this loop home recorded attempt >= 2 or a deferred/escalated outcome for this story"
            )
        if reasons:
            findings.append(
                Finding(
                    code="MRS-LOOP-009",
                    severity=Severity.WARN,
                    message=(f"story {render_feed_key(key)!r} may exceed budget: " + "; ".join(reasons)),
                )
            )

    # --- Tier-3 backlink must exist -- the LAST precondition before the ----
    # first write, and the only one the write path alone needs (which is why
    # --foreground, which writes nothing, returns above without it).
    #
    # Review finding (Blind Hunter + Edge Case Hunter, both verified live):
    # `fs.is_dir(home)` was the ONLY home precondition, so a home whose
    # Tier-3 backlink is absent still reached `fs.ensure_dir(run_dir.parent)`
    # below -- whose `parents=True` then FABRICATED
    # `_bmad-output/projects/<slug>/implementation-artifacts/runs/` as real
    # local directories inside the home, and wrote this run's journal and
    # harness.log into them, at exit 0 with no finding at all. Two harms:
    # NFR-8 (those journals must survive worktree teardown -- through the
    # backlink they live in the canonical store; fabricated locally they die
    # with the home), and a later repair `marshal init <slug>` is then
    # PERMANENTLY refused by its own MRS-INIT-005 ("a real, non-empty
    # directory -- refusing to replace it with a backlink").
    #
    # A missing backlink IS a provisioning gap, so this is MRS-LOOP-002's own
    # scenario ("loop home not provisioned"), not a new code -- and presence
    # is the whole check: `marshal homes`' own MRS-HOMES-002 realpath-vs-
    # canonical comparison needs a VcsPort-derived repo root this command
    # does not take. A backlink that EXISTS but points elsewhere still writes
    # through to a single, real Tier-3 store; only its ABSENCE causes the
    # fabrication above.
    #
    # `read_symlink_target` RAISES `FsError` on any `OSError` -- its own
    # implementation comment names the concrete trigger, a `PermissionError`
    # from an unsearchable ancestor on this package's 3.12 floor. This call
    # was the ONLY unguarded `FsPort` call in `run_loop` (review finding,
    # Blind Hunter + Edge Case Hunter, both verified live): every sibling
    # call site guards it (`cli/init.py`'s own two blocking probes do), every
    # OTHER fs call in this function guards it, and `main()` catches only
    # `SystemExit`/`KeyboardInterrupt` -- so an escape here surfaced as a raw
    # traceback, breaking that function's own documented "never raises"
    # contract. Exactly the class of defect this same story already fixed
    # twice (`story_feed_keys`, `_relay_attach_finding`).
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
    if tier3_target is None:
        findings.append(
            Finding(
                code="MRS-LOOP-002",
                severity=Severity.ERROR,
                message=(
                    f"loop home Tier-3 backlink not provisioned: {str(tier3_path)!r} "
                    f"is not a symlink to the canonical store -- run "
                    f"'marshal init {slug}' first"
                ),
                path=str(tier3_path),
            )
        )
        return _emit(args, data, findings)
    # A backlink that EXISTS but DANGLES (its target removed -- a repo
    # re-clone, a moved checkout) passes the presence check above, then made
    # `ensure_dir(run_dir.parent)` raise `FileExistsError` from
    # `Path.mkdir(parents=True, exist_ok=True)`, since a dangling symlink is
    # not a directory. Review finding, reproduced: that surfaced as
    # `MRS-LOOP-003 [error] cannot create run directory <run-dir>: [Errno 17]
    # File exists: <implementation-artifacts>` -- a LAUNCH-failure code, and a
    # message naming a path that is not the one it says it is, for what is
    # unambiguously the same provisioning gap the presence check above exists
    # to catch. `is_dir` follows the link, so it is False for exactly the
    # dangling case and True for a healthy one.
    if not fs.is_dir(tier3_path):
        findings.append(
            Finding(
                code="MRS-LOOP-002",
                severity=Severity.ERROR,
                message=(
                    f"loop home Tier-3 backlink is dangling: {str(tier3_path)!r} "
                    f"points at {str(tier3_target)!r}, which is not a directory "
                    f"-- run 'marshal init {slug}' first"
                ),
                path=str(tier3_path),
            )
        )
        return _emit(args, data, findings)

    # --- Story 6.1 FR-48/FR-51/AD-19: profile-driven model-tier resolution --
    # The governing difficulty among the SELECTED (`preview`, never the
    # whole unfiltered feed -- the same "advise/resolve only for what this
    # launch will actually run" rule FR-14's own preflight advisory already
    # established) stories, the resolved per-stage models, and the loop
    # home's own configured adapter name -- echoed into `data` here, copied
    # into the outcome journal entry below (both the success and the
    # launch-failure branches, since the resolution itself does not depend
    # on the spawn attempt succeeding). Placed BEFORE minting the run id --
    # an unresolvable configured adapter (MRS-LOOP-014) refuses the launch
    # here, with NO journal entries at all, the same precondition-gate
    # precedent every check above it already follows.
    #
    # Story 82.6 (DW-3-12-3): this call DECIDES the `policy.toml` write and
    # returns it as `tier_plan`; it is applied below, after the launch intent
    # -- which names the change -- is durable and before `harness.spin`.
    refuse_launch, tier_plan = _resolve_model_tiering(fs, harness, home, slug, preview, findings, data)
    if refuse_launch:
        return _emit(args, data, findings)

    # --- Story 34.1: refuse a second loop against a live loop home ----------
    guard_story_key = render_feed_key(preview[0]) if preview else "34.1"
    effective_policy, guard_policy_findings = _compose_loop_policy(slug)
    _warn_loop_policy_compose_findings(findings, guard_policy_findings)
    loop_conflict = loop_home_in_flight_conflict(
        fs=fs,
        vcs=GitVcs(),
        process=process,
        harness=harness,
        home=home,
        slug=slug,
        story_key=guard_story_key,
        effective_policy=effective_policy,
        preflight_advisories=findings,
    )
    if loop_conflict is not None:
        findings.append(
            Finding(
                code=loop_conflict.code,
                severity=Severity.ERROR,
                message=loop_conflict.message,
            )
        )
        data["in_flight_run"] = loop_conflict.in_flight_story_key
        return _emit(args, data, findings)

    # --- mint the run id, THEN create its directory (AD-25/AD-6) ------------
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

    # --- write-before-act: intent BEFORE the spawn (AD-6) --------------------
    # Story 82.6: the intent also records the `[limits]` ceilings this run
    # starts under (DW-3-12-1 -- `marshal factory resume` judges a deferred
    # story's counters against THESE, not against a `policy.toml` re-rendered
    # since) and, when the tiering decision above would rewrite `policy.toml`,
    # that pending change (DW-3-12-3). The ceilings are the plan's rendered
    # ones, else the file already on disk's, else absent.
    launch_limits = tier_plan.limits if tier_plan is not None else None
    if launch_limits is None:
        on_disk_policy = _read_policy_document(fs, home)
        if on_disk_policy is not None:
            launch_limits = _ceilings_record(_ceilings_of(on_disk_policy.get("limits")))
    intent_id = JournalEntryId(writer_id, 0)
    intent_payload: dict[str, object] = {
        "epic": args.epic,
        "story": args.story,
        "max_count": args.max_count,
        "preview": list(data["preview"]),
        **_launch_version_journal_fields(harness),
    }
    if launch_limits is not None:
        intent_payload["limits"] = dict(launch_limits)
    if tier_plan is not None:
        intent_payload["policy_change"] = dict(tier_plan.change)
    intent_entry = build_entry(
        id=intent_id,
        ts=_format_entry_ts(mint_moment),
        run_id=run_id,
        kind=_LAUNCH_KIND,
        phase=Phase.INTENT,
        payload=intent_payload,
    )
    try:
        _append_entry(fs, run_dir, intent_entry, fsync=True)
    except FsError as exc:
        try:
            fs.remove_empty_dir(run_dir)
        except FsError:
            pass
        findings.append(
            Finding(
                code="MRS-LOOP-003",
                severity=Severity.ERROR,
                message=f"cannot journal the launch intent: {exc}",
            )
        )
        return _emit(args, data, findings)

    # --- apply the tiering decision, now that its intent is durable ---------
    # Story 82.6 (DW-3-12-3): the one `policy.toml` write of a launch lands
    # only after the intent above -- naming it as `policy_change` -- reached
    # disk, so no model change exists without a record of why. A failed
    # write is MRS-LOOP-015 (WARN), never a refusal: the launch is viable.
    if tier_plan is not None:
        _write_tier_policy(tier_plan, home, findings)

    # --- the detached spawn itself --------------------------------------------
    # The log path is reported (review finding, Blind Hunter): it was
    # computed, handed to `loop`, and then dropped -- absent from `data`,
    # from both journal entries, and from MRS-LOOP-004's own message. For a
    # DETACHED child the operator no longer has its stdout, so this file is
    # the only diagnostic they have; a warning that the run id "could not be
    # confirmed" without saying where the output went is unactionable.
    log_path = run_dir / _LOG_FILENAME
    data["log"] = str(log_path)
    try:
        launch_result = harness.launch_loop(
            home,
            epic=args.epic,
            story=args.story,
            max_count=args.max_count,
            log_path=log_path,
        )
    except HarnessError as exc:
        findings.append(
            Finding(
                code="MRS-LOOP-003",
                severity=Severity.ERROR,
                message=f"cannot launch bmad-loop run: {exc}",
            )
        )
        # AD-6: the attempt is journaled as a FAILED outcome, never as a
        # successful launch -- run id and directory already exist by this
        # point, so the failure must still be recorded against them.
        outcome_entry = build_entry(
            id=JournalEntryId(writer_id, 1),
            ts=_format_entry_ts(_now_utc()),
            run_id=run_id,
            kind=_LAUNCH_KIND,
            phase=Phase.OUTCOME,
            intent_id=intent_id,
            payload={
                "pid": None,
                "harness_run_id": None,
                "error": str(exc),
                **_tiering_journal_fields(data),
            },
        )
        try:
            _append_entry(fs, run_dir, outcome_entry, fsync=False)
        except FsError:
            # A second I/O failure recording the first does not change the
            # outcome (the launch already failed, already the finding
            # above) -- only the audit trail; nothing further to do.
            pass
        return _emit(args, data, findings)

    data["pid"] = launch_result.pid
    data["harness_run_id"] = launch_result.harness_run_id
    if launch_result.harness_run_id is None:
        findings.append(
            Finding(
                code="MRS-LOOP-004",
                severity=Severity.WARN,
                message=(
                    f"bmad-loop run launched (pid {launch_result.pid}) but its "
                    "own self-minted run id could not be confirmed within "
                    f"the poll window -- see {log_path}"
                ),
            )
        )

    outcome_entry = build_entry(
        id=JournalEntryId(writer_id, 1),
        ts=_format_entry_ts(_now_utc()),
        run_id=run_id,
        kind=_LAUNCH_KIND,
        phase=Phase.OUTCOME,
        intent_id=intent_id,
        payload={
            "pid": launch_result.pid,
            "harness_run_id": launch_result.harness_run_id,
            **_tiering_journal_fields(data),
        },
    )
    try:
        _append_entry(fs, run_dir, outcome_entry, fsync=False)
    except FsError as exc:
        # The process is already live and detached -- there is nothing left
        # to roll back; the gap is that its outcome could not be journaled.
        # A DISTINCT code from MRS-LOOP-003 (review finding, Blind Hunter,
        # verified live): reusing 003 here conflated "never launched, safe
        # to retry" with "a live process now exists, unaccounted for in the
        # journal" -- a caller treating either alike as safe-to-retry could
        # double-spawn a second concurrent run against the same project.
        findings.append(
            Finding(
                code="MRS-LOOP-006",
                severity=Severity.WARN,
                message=(
                    f"bmad-loop run launched (pid {launch_result.pid}) but its outcome could not be journaled: {exc}"
                ),
            )
        )

    # --- spawn the supervisor sidecar -- the LAST step (Story 3.4, AD-9) ----
    # Deliberately AFTER the outcome-entry append above is attempted --
    # succeeded or not. The supervisor's own inert-check reads this run's
    # journal back off disk to prove Marshal ownership, and it accepts
    # EITHER the intent or the outcome run-launch entry, so ordering this
    # spawn after the outcome append is no longer a correctness requirement
    # (the intent entry is written fsync=True BEFORE harness.launch_loop(), so
    # ownership is already provable at any point after that). It stays last
    # for a different, still-live reason: everything above can add findings
    # to this same report, and a supervisor that attached BEFORE the outcome
    # entry landed would interleave its own observation entries with
    # cli/loop_run.py's own outcome append -- two writers appending to one
    # journal with no ordering guarantee between them. Keeping the spawn
    # last means the launch's own intent/outcome pair is closed before a
    # second writer ever opens the file. (Story 82.4: the one entry written
    # AFTER the spawn is the `supervisor-spawn` observation, journaled inside
    # `_spawn_supervisor_sidecar` -- by then the sidecar may be appending too,
    # which is fine: distinct writer ids, line-atomic appends.)
    _spawn_supervisor_sidecar(
        process,
        findings,
        data,
        fs=fs,
        home=home,
        slug=slug,
        run_id=run_id,
        watched_pid=launch_result.pid,
        run_dir=run_dir,
    )

    return _emit(args, data, findings)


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


def _ceilings_record(ceilings: tuple[int, int] | None) -> dict[str, int] | None:
    """The journal spelling of a ceiling pair -- the launch intent's
    ``limits`` field (Story 82.6) -- or ``None`` when there is nothing to
    record."""
    if ceilings is None:
        return None
    return {"max_dev_attempts": ceilings[0], "max_review_cycles": ceilings[1]}


def _stage_model(document: Mapping[str, object] | None, stage: str) -> str | None:
    """The model ``stage`` runs under per a rendered or on-disk policy: its
    own ``[adapter.<stage>].model`` override when set, else the
    ``[adapter].model`` default every stage without one inherits. ``None``
    for a missing document or a model that is not a non-empty string."""
    if document is None:
        return None
    adapter_table = document.get("adapter")
    if not isinstance(adapter_table, Mapping):
        return None
    stage_table = adapter_table.get(stage)
    if isinstance(stage_table, Mapping):
        override = stage_table.get("model")
        if isinstance(override, str) and override:
            return override
    default = adapter_table.get("model")
    return default if isinstance(default, str) and default else None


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
    ``policy.toml`` says now (a later ``marshal config --write-harness-
    policy`` or ``factory loop`` in the same home may have re-rendered it).

    Scans every Marshal run directory for ``slug`` (newest first -- the run
    this resume chains off may itself be a ``run-resume``, whose journal
    records no launch) for the ``run-launch`` OUTCOME whose ``harness_run_id``
    is ``harness_run_id``, and returns that run's launch-INTENT ``limits``.
    ``None`` -- the caller then falls back to the on-disk file -- when no such
    run is found, its journal cannot be read, or the launch recorded no valid
    ceilings (a launch from before this story, or a malformed record).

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
    # A simplified restatement of run_loop's own identical checks (its own
    # extensively-commented block explains each individual failure mode this
    # mirrors -- MRS-LOOP-002 covers all of them, matching that function's
    # own single-code convention for "loop home not provisioned").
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
        launched_via="bmad-loop resume",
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


def _render_text(data: Mapping[str, object], findings: tuple[Finding, ...], command: str = "factory loop") -> str:
    """A pure projection of the SAME envelope ``data``/``findings`` the
    ``--format json`` path prints (AD-14), matching every sibling command's
    own ``_render_text`` convention. ``command`` (Story 3.7) is the same
    envelope-command string ``_emit`` derives -- ``run_resume`` shares this
    function with ``run_loop`` rather than a second copy, so it must not
    hardcode "factory loop" as its own header line."""
    # Every field here whose content is attacker- or typo-controlled is
    # rendered through `_scalar` (i.e. `repr`), exactly as `cli/gate.py`'s
    # own `_render_text` already does across two of its review passes --
    # this module shipped without that hardening and both reviewers
    # reproduced the consequence live. A newline inside any of them forges
    # whole lines of this report: `--story $'9.9\nfindings:\n  MRS-LOOP-001
    # [error] FORGED: launch refused'` printed a `findings:` block that no
    # Finding produced, on a run that had genuinely LAUNCHED (rc=0), and a
    # raw feed key carrying `\nrun_id: ...\npid: 1` printed a run id and pid
    # for a launch that was REFUSED. `--format json` was never affected
    # (`ensure_ascii=True`, and JSON escapes newlines) -- but text is the
    # DEFAULT, so the default invocation is the exposed one.
    #
    # Quoting also makes this path encoding-safe, which is why `_emit`'s own
    # guard below could stay narrow for so long: Python decodes argv with
    # `surrogateescape`, so a non-UTF-8 byte in `--story` reached a strict
    # UTF-8 stdout and raised `UnicodeEncodeError` -- AFTER the detached
    # child was live and both journal entries fsynced, i.e. a traceback
    # instead of the run id the operator needs to attach. `repr` output is
    # pure ASCII, so the surrogate can no longer reach the encoder.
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
    if "feed" in data:
        feed = data["feed"]
        lines.append(f"feed: resolved {feed['resolved']} of {feed['total']}")
        if feed["unresolved"]:
            lines.append(f"  unresolved: {', '.join(repr(key) for key in feed['unresolved'])}")
    if "selector" in data:
        selector = data["selector"]
        lines.append(
            f"selector: epic={_scalar(selector['epic'])} "
            f"story={_scalar(selector['story'])} "
            f"max_count={_scalar(selector['max_count'])}"
        )
    if "preview" in data:
        lines.append(f"preview ({len(data['preview'])}): {', '.join(data['preview'])}")
    if "adapter_name" in data:
        lines.append(f"adapter_name: {_scalar(data['adapter_name'])}")
    if "resolved_models" in data:
        lines.append(f"resolved_models: {data['resolved_models']}")
    if "model_tier_batching" in data:
        lines.append(f"model_tier_batching: {data['model_tier_batching']}")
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
        # Story 3.12 (retry escalation, AD-26) -- review finding: every
        # other `run_resume`-only field here (`story_key`,
        # `resolution_reference`) has a dedicated line, but this one was
        # missed, leaving the floor-raise decision invisible in the
        # DEFAULT (non-JSON) output -- the exact surface an unattended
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
        # an unattended operator actually reads -- the same defect the
        # `escalated` block above records as a review finding. The reason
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
    # `args.factory_command` is the subparsers `dest` (Story 3.7:
    # "loop"/"resume") -- defaulted to "loop" for every test in this module
    # that hand-builds an `argparse.Namespace` and calls `run_loop` directly,
    # bypassing `add_factory_subparser` entirely (this module's own existing
    # convention, predating this story).
    command = f"factory {getattr(args, 'factory_command', 'loop')}"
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
    """``marshal factory attach <slug>`` -- unlike ``run_loop``, this NEVER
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
        # Same `relay_exit_code` projection --foreground uses, for the same
        # reason (AD-7's frozen domain vs main()'s handler clamp) -- see
        # core/verdict.py's own docstring for the review finding.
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
    ``run_loop`` refusal were uncorrelatable by an operator or a log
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
