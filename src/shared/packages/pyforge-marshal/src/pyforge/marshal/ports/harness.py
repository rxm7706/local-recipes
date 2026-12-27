"""``HarnessPort`` -- the seam ``cli/init.py``'s ``run_preflight`` depends on
(Story 1.7, architecture spine AD-11/AD-19). Egress classification is
``core.egress.EGRESS_PORTS``. A Protocol definition only
(Structural Seed: ``ports/`` declares shapes, never implementations);
implemented solely by ``adapters/harness_bmadloop.py`` (AD-3: the only
module permitted to invoke the ``bmad-loop`` binary or import its package).

Seven methods, each a thin seam over one piece of the installed ``bmad_loop``
package's own detection/profile/config surface (FR-52: one seam, never a
second independent notion of any of these facts):

- ``binary_present`` -- the ONE generic ``shutil.which``-backed presence
  primitive, shared by the harness binary itself (``"bmad-loop"``), the
  resolved adapter binary, and each verify command's first token (no
  adapter-specific branching, per the spec's own Always bullet). Never
  raises.
- ``harness_version`` -- issues the single sanctioned ``bmad-loop --version``
  subprocess call (never the adapter's own CLI); ``None`` on any failure
  (binary absent, non-zero exit, timeout, unparseable output). Never raises.
- ``multiplexer_backend_available`` -- ``(backend_name, available)`` for the
  multiplexer ``bmad_loop.adapters.multiplexer.detect_multiplexers`` would
  select. Raises ``HarnessError`` only if ``bmad_loop`` itself is not
  importable.
- ``adapter_binary``/``adapter_seed_files``/``adapter_first_run_note`` --
  each one field of the adapter's declarative ``CLIProfile``
  (``bmad_loop.adapters.profile.get_profile``, packaged TOML overlaid by the
  project's own ``.bmad-loop/profiles/*.toml``). Raise ``HarnessError`` for
  an unknown adapter name or an unimportable ``bmad_loop``.
- ``story_feed_error`` -- ``None`` when ``project``'s configured
  ``sprint-status.yaml`` resolves and parses, else the harness's own error
  text (never raises -- the message text IS the return value FR-52 needs).

Beyond the Code Map's plain enumeration (``binary_present``,
``harness_version``, ``multiplexer_backend_available``,
``adapter_seed_files``, ``adapter_first_run_note``, ``story_feed_error``):
``adapter_binary`` is added because the intent-contract's own ``adapter``
data field requires ``binary_present`` for the adapter's REAL binary (e.g.
``agy`` for the ``antigravity`` profile, ``opencode`` for
``opencode-http`` -- name and binary diverge for two of the six packaged
profiles), and the generic ``binary_present`` primitive must stay a dumb
PATH check with no adapter-specific branching -- so resolving the binary
NAME needs its own seam, symmetric with ``adapter_seed_files``/
``adapter_first_run_note``.

Story 3.3 (``marshal factory loop``/``attach``, FR-9/FR-17, AD-3/AD-22/
AD-25/AD-38) adds four more methods -- the first ones that actually LAUNCH
the harness rather than merely probing it:

- ``story_feed_keys`` -- the raw, pre-parse population of story references
  in ``project``'s configured feed (bmad_loop's ``SprintStatus.stories[*].key``
  UNION ``unknown_keys`` -- each group in the feed's own file order, the two
  groups concatenated rather than interleaved back together, since
  re-deriving a true file-order interleaving would need a second
  independent parse of the raw YAML, exactly what FR-52 forbids), independent
  of Marshal's own
  ``core.identity.normalize()`` -- AD-38's ``M`` (the denominator of
  "resolved N of M") must be counted before any parsing this package does,
  or a silently-dropped key would report a false "N of N" (see
  ``core/identity.py``'s own ``resolve_feed`` docstring). Callers are
  expected to check ``story_feed_error`` first; this method still raises
  ``HarnessError`` (never silently degrades to an empty tuple, which would
  misreport a real read failure as "zero non-empty records" -- AD-8) for
  any failure a caller reaches it despite that gate (a TOCTOU window, or a
  caller that skips the gate).
- ``launch_loop`` -- the ONE detached-launch primitive (AD-3, AD-22): builds
  ``["bmad-loop", "run"]`` plus ``--epic``/``--story``/``--max-stories``
  when given, launches it detached (new session, ``stdin`` closed, both
  streams redirected to ``log_path``), and returns immediately without
  waiting -- never blocks the invoking shell. Also makes a bounded,
  best-effort attempt to read the harness's own self-minted run id back out
  of that redirected log (``bmad-loop run``'s own ``"run {id} starting"``
  line) so it can be recorded as the ``harness_run_id`` correlation field
  (AD-25) -- degrading to ``None`` if the window elapses first, never
  hanging the caller. Raises ``HarnessError`` only when the process could
  not be LAUNCHED at all.
- ``attach`` -- execs ``bmad-loop attach``, inheriting this process's own
  stdio (interactive by design -- it hands the terminal to the
  multiplexer), blocks until it exits, and returns its exit code, normalized
  for a signal-killed child (the shell's ``128 + N`` convention -- a raw
  negative ``returncode`` would be OS-truncated by ``sys.exit``). Callers
  that surface it to a shell project it further through
  ``core.verdict.relay_exit_code``; see ``cli/loop_run.py``.
  Raises ``HarnessError`` only when the process could not be LAUNCHED at
  all -- the SAME split ``launch_loop`` uses, deliberately distinct from every
  OTHER method on this Protocol, which never raises for anything but an
  unimportable ``bmad_loop`` or a resolution failure (see
  ``ports/process.py::ProcessPort.run``'s identical convention, which this
  mirrors: a non-zero exit is the ordinary, expected shape here, never an
  exceptional one).
- ``run_foreground`` -- beyond the Code Map's own literal three-method
  enumeration, for the same reason ``adapter_binary`` was added above it:
  the spec's own Always bullet requires ``--foreground`` to call "a
  synchronous, stdio-inheriting HarnessPort path INSTEAD OF the detached
  one" (explicitly two distinct paths) and "relay its exit code" --
  language ``launch_loop``'s own always-detached, always-``LoopLaunchResult``-returning
  contract cannot satisfy no matter how it is called. Mirrors ``attach``'s
  shape exactly (inherits stdio, blocks, returns the real exit code, raises
  ``HarnessError`` only on a launch failure) but drives ``bmad-loop run``
  instead of ``bmad-loop attach``, with the SAME ``--epic``/``--story``/
  ``--max-stories`` selector flags ``launch_loop`` accepts. AD-3 requires every
  invocation of ``bmad-loop run`` -- detached or foreground alike -- to
  funnel through this one module; a second, CLI-side subprocess call would
  violate that as surely as skipping the seam entirely.

Story 3.5 (idle-strand detection, AD-9/AD-20) adds two more methods --
``stop``/``resume``, the supervisor's own ``stop-and-retry`` ladder rung
primitive, confirmed live as the one intended, supported pairing for
recovering an unresponsive engine: ``stop`` synchronously halts it (SIGTERM,
then force-kill, tearing down its tmux session) and ``resume`` detach-
launches a fresh engine attempt against the SAME ``run_id``, which
re-derives its own state and self-clears any stale session left behind.
Both share ``run_id`` naming the HARNESS's own self-minted run id, never
Marshal's own journal ``run_id`` -- see each method's own docstring.

Story 3.6 (budget ceilings, AD-9/AD-32, FR-13) adds ``usage_snapshot`` --
the "adapter-reported usage read from files the session wrote" AD-9's own
docstring already names, and AD-32's own carve-out: session-authored usage
is read for REPORTING and cost attribution only, never as an enforcement
ceiling's stop condition (that half rests solely on wall-clock/process-
liveness, evaluable without this method at all -- see
``core/supervise.py::evaluate_ceiling``). Reads ``bmad_loop``'s own
``state.json`` (``bmad_loop.journal.load_state``, the SAME lazy-import seam
``multiplexer_backend_available``/``adapter_binary`` already use) and never
raises -- any read/parse failure (a missing file, malformed JSON, a
missing/wrong-typed field) degrades to ``None``, mirroring
``harness_version``'s own "never raises" convention: a usage read is a
supplementary, best-effort input, never a precondition an enforcement
decision can block on.

Story 3.7 (escalation, deferral, and resume, AD-9/AD-45, FR-15/16/17) adds
two more methods -- the first reading the SAME ``state.json``
``usage_snapshot`` already reads (never a second file), the second a wholly
different bmad-loop-owned artifact:

- ``run_status_snapshot`` -- the run-level pause fields
  (``RunState.paused_stage``/``.paused_story_key``/``.paused_reason``) plus
  every currently-``Phase.DEFERRED`` task, mirroring ``usage_snapshot``'s
  own shape/docstring conventions closely: never raises (the identical
  ``(OSError, ValueError, KeyError, TypeError, AttributeError,
  ArithmeticError, RecursionError)`` guard, reused verbatim -- see that
  method's own docstring for why it is this wide), and any pane/session-
  derived free text it reads (``paused_reason``, each deferred task's
  ``defer_reason``) is redacted at capture, before it is ever returned
  (AD-34) -- the exact wrap/unwrap round-trip
  ``adapters/observer_mux.py::pane_content`` already established for the
  identical purpose.
- ``resolution_reference`` -- AD-3's own seam closing a gap the story's
  intent-contract literally could not satisfy without it: resolving an
  escalation's resolution marker requires calling
  ``bmad_loop.resolve.resolution_path``, and AD-3 confines every
  ``bmad_loop`` import to this one module, so ``cli/loop_run.py``'s own
  ``marshal factory resume`` cannot make that call directly (a genuine
  intent-contract inaccuracy -- see the spec's own Spec Change Log). Never
  raises: an unimportable ``bmad_loop`` or any failure resolving/probing
  the path degrades to ``None``, the same "no marker recorded" shape a
  genuinely absent one produces.

Story 3.8 (stage-bound durability, AD-46/FR-61) widens ``run_status_
snapshot`` rather than adding a new method: ``RunStatusSnapshot`` gains a
``tasks`` field -- EVERY task's ``TaskPhaseSnapshot`` (phase, ``commit_sha``),
not only the ``Phase.DEFERRED`` ones ``deferred`` already carries -- read
from the SAME ``state.json`` this method already loads, in the same guarded
block. This satisfies the story's own Never clause ("no new ``HarnessPort``
method ... extend ``RunStatusSnapshot``'s return value if the current shape
doesn't expose per-task ``phase``/``commit_sha``, rather than adding a
second, overlapping bmad-loop-state-reading method").

Story 24.1 (engine liveness primitive, FR-195 CAP-1, spec-bmad-loop-liveness-
footgun) adds ``engine_liveness`` -- the ``HarnessPort`` counterpart spec-3-7's
deferred double-drive entry names as missing: answers "is run X's engine
alive?" by shelling out to the installed ``bmad-loop`` CLI's versioned
``--json`` surfaces (``status <run_id> --json`` gates run readability;
``list --json`` carries ``discover_runs``'s liveness-aware per-run
``status`` -- ``running``/``interrupted``/``unknown``/… -- because
``status_document``'s own ``status`` field is run-state-only and cannot
distinguish a live engine from an interrupted one). Never reads
``engine.pid``, never imports ``bmad_loop`` internals. Returns honest
tri-state ``alive``/``dead``/``unknown``; ``unknown`` is never coerced.
On-demand only -- not wired into ``marshal status``'s fleet sweep (NFR-14).

Story 6.4 (adapter probe with a machine-scoped record, FR-43, AD-31/AD-34/
AD-37) adds ``adapter_probe`` -- a bundled observation of what a named
adapter actually supports on THIS machine, mirroring ``UsageSnapshot``/
``RunStatusSnapshot``'s own "facts the caller could not have known in
advance" convention, since the AC asks for three distinct facts (binary
presence/version, the profile's own declared capabilities, and probe
output) captured together as one observation. Raises ``HarnessError`` for
an unknown ``adapter_name`` or an unimportable ``bmad_loop`` -- the SAME
contract ``adapter_binary``/``adapter_seed_files``/``adapter_first_run_
note`` already have (all four resolve the SAME profile via the harness's
own ``_get_profile`` seam). Never raises for anything else: an absent
binary, a failed ``--version`` read, or a failed ``bmad-loop probe-adapter
--json`` call each degrade to a ``None``/``False`` field on the returned
``AdapterProbe``, mirroring ``harness_version``'s own "never raises"
convention for the identical class of subprocess flakiness. Pane-derived
free text this method reads (``probe_output``, the probed CLI's own
``--help``/JSON output as relayed by ``bmad-loop probe-adapter``) is
redacted at capture, before it is ever returned (AD-34) -- the SAME
``_redact_text``/``to_redacted`` round-trip ``run_status_snapshot`` already
established for ``paused_reason``/``defer_reason``.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass, field
from pathlib import Path
from typing import Literal, Protocol

EngineLiveness = Literal["alive", "dead", "unknown"]
HarnessRunTerminalVerdict = Literal["terminal", "non_terminal", "unknown"]


@dataclass(frozen=True)
class LoopLaunchResult:
    """The result of a detached ``HarnessPort.launch_loop`` launch (Story 3.3,
    AD-25): mirrors ``ports/process.py``'s ``ProcessResult`` -- a plain,
    frozen value type carrying only facts the caller could not have known in
    advance. ``pid`` is the spawned process's OS process id (always known --
    a constructed ``LoopLaunchResult`` always represents a launch that actually
    started; a launch that could not start raises ``HarnessError`` instead
    and never produces one). ``harness_run_id`` is the harness's own
    self-minted run identifier, recovered from its redirected log within a
    bounded poll window, or ``None`` when that window elapsed first without
    a match -- never used as a key, a path segment, or a grouping field
    (AD-25); it is a plain correlation fact for the journal's ``outcome``
    entry."""

    pid: int
    harness_run_id: str | None


@dataclass(frozen=True)
class LayerSavings:
    """Per-layer token economy savings (Story 28.4, CAP-7) -- tracks what each
    optimization layer saved during execution. Fields are optional and None
    when the layer is disabled/degraded or has no stats available.

    - ``output_compression_saved``: Layer 0 (caveman) - bytes saved by compressing
      agent output (~65% compression rate)
    - ``wire_compression_saved``: Layer 1 (headroom) - bytes saved by compressing
      tool outputs, logs, file reads (40-95% compression rate)
    - ``graph_hits_vs_file_reads``: Layer 2 (codegraph) - tuple of (graph_hits, file_reads)
      showing structure queries answered from graph vs file re-reads
    - ``derived_context_cache_hits``: Layer 3 (cocoindex) - count of epic-context /
      continuity artifacts served from cache vs recomputed
    - ``planning_graph_tokens_saved``: Layer 4 (graphifyy) - tokens saved by selective
      retrieval vs full document loads from planning corpus"""

    output_compression_saved: int | str | None = None
    wire_compression_saved: int | str | None = None
    graph_hits_vs_file_reads: tuple[int, int] | str | None = None  # (hits, reads)
    derived_context_cache_hits: int | str | None = None
    planning_graph_tokens_saved: int | str | None = None


@dataclass(frozen=True)
class UsageSnapshot:
    """One tick's worth of adapter-reported usage (Story 3.6, AD-9/AD-32) --
    a plain, frozen value type ``HarnessPort.usage_snapshot`` returns,
    mirroring ``LoopLaunchResult``'s own "facts the caller could not have known in
    advance" convention. ``story_key`` is the sole ``StoryTask`` with
    ``not task.terminal`` in bmad-loop's own ``state.json``, or ``None``
    when zero or more than one such task exists (the run is between
    stories, or -- a shape this story's own Never clause does not rule out
    -- concurrently driving more than one; either way there is no single
    story to attribute per-story consumption to this tick).
    ``story_weighted_tokens`` is ``None`` in lockstep with ``story_key``
    (never a number attributed to "no story"); when ``story_key`` is set it
    is that task's own ``TokenUsage.weighted_total(cache_read_weight)``.
    ``run_weighted_tokens`` is the run-wide sum of that SAME weighted total
    across every task in ``RunState.tasks`` (terminal and non-terminal
    alike -- a completed story's consumption still counted against the
    run's own ceiling). ``sample_path`` is the ``state.json`` path this
    snapshot was read from, for a caller that wants to independently check
    its own freshness via ``SessionObserverPort.mtime`` -- never a freshness
    notion this dataclass carries itself.

    Corrected (review finding): the wording here used to claim Story 3.6's
    staleness gate consumes this field. It does not -- ``supervisor/
    __main__.py`` recomputes the same path from ``home``/``harness_run_id``,
    because it must stat the sample even on a tick where ``usage_snapshot``
    returned ``None`` and there is no snapshot to read a path off. The two
    derivations are a genuine duplication, now pinned by
    ``tests/meta/test_supervisor_run_path_agreement.py`` (a divergence would
    otherwise make every sample look permanently stale, silently disabling
    both token ceilings for a run's whole life behind nothing but a WARN).

    Story 28.4 extends this to include per-layer savings telemetry (CAP-7).
    Story 28.10 adds optional advisory dollar estimates (CAP-11) when a
    declared model-cost catalog is present — absent when no catalog is
    declared, never fabricated."""

    story_key: str | None
    story_weighted_tokens: int | None
    run_weighted_tokens: int
    sample_path: Path
    # Story 28.4: Add savings telemetry (CAP-7)
    layer_savings: LayerSavings | None = None
    # Story 28.10: advisory dollar estimates (CAP-11) — only when catalog declared
    cost_estimate_usd: float | None = None
    layer_savings_usd: dict[str, float] | None = None


@dataclass(frozen=True)
class DeferredStory:
    """One ``Phase.DEFERRED`` task, as read off bmad-loop's own
    ``state.json`` (Story 3.7, FR-16) -- a plain, frozen value type mirroring
    ``UsageSnapshot``'s own "facts the caller could not have known in
    advance" convention. ``story_key`` is the task's own
    ``StoryTask.story_key`` (bmad-loop's native slug spelling, never
    Marshal's canonical dot form -- callers that journal it render it via
    ``core.identity``, mirroring every other harness-native key this package
    re-spells at its own journal boundary). ``reason`` is
    ``StoryTask.defer_reason``, already redacted at capture (AD-34) -- free
    text with no upstream taxonomy (bmad-loop itself declares no enum for
    it), so this field carries it verbatim rather than inventing structure
    bmad-loop does not provide. ``attempt``/``branch``/``worktree_path`` are
    the SAME fields ``StoryTask`` itself carries, unredacted (none is
    session-authored free text). ``spec_file`` is the artifact where
    whatever preserved work exists lives, or ``None`` when bmad-loop never
    recorded one for this task.

    Story 3.12 (retry escalation, AD-26) adds ``review_cycle: int = 0`` --
    ``StoryTask``'s own same-named field, unredacted (a plain attempt
    counter, not session-authored free text), added as a TRAILING default so
    every existing positional-or-keyword call site keeps constructing this
    type unchanged (mirrors ``TaskPhaseSnapshot.branch: str = ""``'s own
    identical trailing-default precedent, Story 3.8). Together with
    ``attempt``, this is the ONE pair ``core.supervise.
    evaluate_retry_escalation`` compares against a run's own configured
    ``max_dev_attempts``/``max_review_cycles`` ceilings -- never a new
    hand-maintained flag (AD-26): both counters already exist in bmad-loop's
    own ``state.json``, this dataclass simply exposes the second one this
    package had not yet needed.

    Story 25.5 (0.11 status vocabulary, CAP-5) adds ``preserve_ref: str |
    None = None`` -- ``StoryTask``'s own same-named 0.10/0.11 field, the
    ``attempt-preserve/*`` (or ``refs/attempt-preserve-dirty/*``) recovery
    ref the last auto-rollback parked this task's work on, reported VERBATIM
    from ``state.json`` (a git ref like ``commit_sha``, never
    session-authored free text -- no redaction, and never re-validated
    against git here: retention may since have pruned it, exactly as
    bmad-loop's own ``documents.py::status_document`` documents for the same
    key). Trailing default (``review_cycle``'s own precedent) so every
    existing call site keeps constructing this type unchanged; ``None`` =
    the last auto-rollback parked nothing, or a pre-0.10 ``state.json``."""

    story_key: str
    reason: str | None
    attempt: int
    branch: str
    worktree_path: str
    spec_file: str | None
    review_cycle: int = 0
    preserve_ref: str | None = None


@dataclass(frozen=True)
class TaskPhaseSnapshot:
    """One task's phase/commit identity, as read off bmad-loop's own
    ``state.json`` (Story 3.8, AD-46/FR-61) -- a plain, frozen value type
    mirroring ``DeferredStory``'s own "facts the caller could not have known
    in advance" convention, but for EVERY task in ``RunState.tasks``, not
    only the deferred ones: ``supervisor/durability.py::classify_push_
    triggers`` needs two consecutive full readings to detect a story's phase
    crossing ``Phase.REVIEW_VERIFY``/``Phase.DONE`` or its ``commit_sha``
    turning non-``None``, none of which ``DeferredStory`` alone (scoped to
    ``Phase.DEFERRED`` tasks) can supply. ``story_key`` is the task's own
    ``StoryTask.story_key`` (bmad-loop's native slug spelling, exactly
    ``DeferredStory.story_key``'s own convention -- callers that journal it
    render it via ``core.identity``). ``phase`` is ``StoryTask.phase.value``
    (a plain string, never the ``bmad_loop.model.Phase`` enum itself -- AD-3
    reserves that import for ``adapters/harness_bmadloop.py`` alone).
    ``commit_sha`` is ``StoryTask.commit_sha`` verbatim -- a commit hash,
    never session-derived free text, so no redaction applies (unlike
    ``paused_reason``/``defer_reason``). ``branch`` is ``StoryTask.branch``
    verbatim (``""`` when the task never ran worktree-isolated) -- added
    beyond the story's own Code Map literal 3-field enumeration (see the
    spec's own Spec Change Log): a stage-boundary push must also push "that
    story's own per-story branch too" when the triggering story ran
    worktree-isolated, and no other field on this type names it.

    Story 25.5 (0.11 status vocabulary, CAP-5) adds ``preserve_ref: str |
    None = None`` -- ``StoryTask.preserve_ref`` verbatim (see
    ``DeferredStory.preserve_ref``'s own docstring for the field's full
    semantics; this is the SAME state.json key, exposed here for the full
    task population so ``core.status.build_run_detail`` can name the
    recovery pointer on escalated/any-phase story rows, not only the
    ``Phase.DEFERRED`` subset). Trailing default (``branch``'s own
    precedent).

    Story 20.4 (intent-gap preserve, FR-189) adds ``worktree_path: str = ""``
    and ``baseline_commit: str | None = None`` -- ``StoryTask``'s own same-
    named fields (already present in ``state.json``; needed so the
    supervisor's proactive capture can read them off every tick's task
    population without a second bmad-loop import). Trailing defaults
    (``preserve_ref``'s own precedent)."""

    story_key: str
    phase: str
    commit_sha: str | None
    branch: str = ""
    preserve_ref: str | None = None
    worktree_path: str = ""
    baseline_commit: str | None = None


@dataclass(frozen=True, kw_only=True)
class RunStatusSnapshot:
    """One tick's worth of bmad-loop's own run-level pause state plus every
    currently-deferred story (Story 3.7, FR-15/16/17) --
    ``HarnessPort.run_status_snapshot`` returns this or ``None``, mirroring
    ``UsageSnapshot``'s own shape. ``paused_stage``/``paused_story_key`` are
    ``RunState``'s own same-named fields, verbatim (``paused_stage ==
    "escalation"`` is the one value ``core.supervise.evaluate_escalation``
    cares about; every other value -- ``None``, ``"spec-approval"``,
    ``"epic-boundary"``, ... -- is simply not this kind of pause).
    ``paused_reason`` is ``RunState.paused_reason``, already redacted at
    capture (AD-34). ``escalated_spec_file``/``escalated_task_phase`` are
    ``paused_story_key``'s own task's ``spec_file``/``phase`` (the artifact
    needing a decision, and the fact ``evaluate_escalation`` classifies) --
    both ``None`` when ``paused_story_key`` is ``None`` or names no known
    task. ``deferred`` is every task currently ``Phase.DEFERRED``, in
    ``state.json``'s own ``tasks`` iteration order. ``finished`` is
    ``RunState.finished`` -- bmad-loop's own "this run reached its end"
    flag, and the FIRST thing its own ``resume`` refuses on (follow-up
    review finding: a detached launch never surfaces the child's exit code,
    so without reading this flag up front ``marshal factory resume``
    reported a successful resume for a run ``bmad-loop resume`` had already
    rejected). ``tasks`` is EVERY task's ``TaskPhaseSnapshot`` (Story 3.8,
    AD-46/FR-61), in ``state.json``'s own ``tasks`` iteration order -- the
    full population ``supervisor/durability.py::classify_push_triggers``
    diffs two consecutive readings of, a strict superset of ``deferred``'s
    own ``Phase.DEFERRED``-only scope. ``kw_only=True`` (review finding,
    Story 3.8): adding ``tasks`` as a trailing defaulted field forced
    ``deferred`` -- previously required, with no default, at every call
    site -- to also gain a default (``= ()``) purely to satisfy dataclass
    field-ordering rules, silently weakening its fail-fast construction
    contract for any caller that forgot to pass it. Keyword-only fields have
    no positional ordering constraint, so ``deferred`` is restored to no
    default while ``tasks`` (and ``finished``, already-defaulted before this
    story) keep theirs -- every existing call site already constructs this
    type by keyword, so this is a pure narrowing, not a break.

    Story 25.5 (0.11 status vocabulary, CAP-5) adds two run-level fields,
    both mirroring the installed bmad_loop 0.11.0's own spellings verbatim:

    - ``escalated_preserve_ref`` -- ``paused_story_key``'s own task's
      ``preserve_ref`` (the recovery pointer for the escalated story --
      the SAME task whose ``spec_file``/``phase`` the two ``escalated_*``
      fields above already read), ``None`` when ``paused_story_key`` is
      ``None``, names no known task, or that task carries no ref.
    - ``sweeps_refused`` -- ``RunState.sweeps_refused`` verbatim: auto-sweep
      triggers this run did NOT deliver, trigger -> reason slug (the CLOSED
      ``model.SWEEP_REFUSED_*`` vocabulary: ``"not-started"`` / ``"failed"``
      / ``"dirty"`` -- slugs, never free text, so no redaction applies).
      ``{}`` = nothing refused (bmad-loop's own ``status_document`` reports
      the key always-present for the same absent-vs-clean ambiguity
      reason); a snapshot that could not be read at all is ``None`` at the
      ``run_status_snapshot`` level, never a fabricated ``{}``."""

    paused_stage: str | None
    paused_story_key: str | None
    paused_reason: str | None
    escalated_spec_file: str | None
    escalated_task_phase: str | None
    deferred: tuple[DeferredStory, ...]
    finished: bool = False
    tasks: tuple[TaskPhaseSnapshot, ...] = ()
    escalated_preserve_ref: str | None = None
    sweeps_refused: Mapping[str, str] = field(default_factory=dict)


@dataclass(frozen=True)
class AdapterProbe:
    """One adapter's observed support on this machine (Story 6.4, FR-43) --
    a plain, frozen value type ``HarnessPort.adapter_probe`` returns,
    mirroring ``UsageSnapshot``/``DeferredStory``'s own "facts the caller
    could not have known in advance" convention. ``adapter`` is the profile
    name probed (``get_profile``'s own registry key, e.g. ``"claude"``).
    ``binary`` is the profile's declared binary name (``CLIProfile.binary``,
    e.g. ``"claude"``, ``"agy"`` for ``antigravity`` -- the SAME field
    ``adapter_binary`` resolves). ``binary_present`` is a plain
    ``shutil.which`` presence check; when ``False``, ``binary_version`` and
    ``probe_output`` are always ``None`` (no subprocess is attempted against
    a binary that is not on ``PATH``). ``binary_version`` is the resolved
    binary's own ``--version`` output (parsed the same permissive way
    ``harness_version`` handles ``bmad-loop --version``), or ``None`` if it
    could not be determined. ``capabilities`` is a curated, read-only subset
    of the resolved ``CLIProfile``'s own already-declared fields (never a
    literal upstream ``capabilities`` attribute -- see the spec's Design
    Notes for which fields and why). ``probe_output`` is ``bmad-loop
    probe-adapter <adapter> --json``'s own stdout (its default SCAN
    mode only -- never the interactive ``--probe`` mode), already redacted
    at capture (AD-34), or ``None`` if the probe subprocess could not
    produce it. Stored opaque: a well-formed JSON document is redacted via
    the full field-name-and-shape pass and re-serialized (review finding --
    a document merely WRAPPED as one string value, the original approach,
    would have hidden the field-name half of redaction from every key
    inside it); anything that fails to parse as a JSON object falls back to
    opaque-string redaction rather than being rejected -- this module never
    validates or enforces the probed tool's output shape, only redacts
    whatever it received. ``probe_note`` names WHY ``probe_output`` is
    ``None`` when it is (binary absent, subprocess failure/timeout, or a
    redaction failure) -- ``None`` when ``probe_output`` is set. There is
    NO "malformed/non-JSON output" case distinct from these: malformed
    output that the subprocess itself reported success on (exit 0) is
    still captured and redacted, opaquely if unparseable, never refused."""

    adapter: str
    binary: str
    binary_present: bool
    binary_version: str | None
    capabilities: Mapping[str, object]
    probe_output: str | None
    probe_note: str | None


@dataclass(frozen=True)
class SmokeRunResult:
    """One bounded ``bmad-loop run --story <story> --max-stories 1`` attempt
    against a named adapter, inside an ephemeral loop home (Story 6.5,
    FR-44/AD-37) -- a plain, frozen value type ``HarnessPort.run_smoke``
    returns, mirroring ``AdapterProbe``'s own "facts the caller could not
    have known in advance" convention. ``adapter`` is the profile name
    driven; ``binary`` is the profile's declared binary name (the SAME field
    ``adapter_binary``/``adapter_probe`` resolve). ``binary_present`` is a
    plain ``shutil.which`` presence check; when ``False``, NO subprocess is
    attempted at all and ``launched``/``returncode``/``timed_out`` are
    ``False``/``None``/``False`` (mirrors ``AdapterProbe``'s identical
    short-circuit). ``launched`` is ``True`` iff the subprocess actually
    started (a launch-time ``OSError`` -- a genuinely broken PATH entry, not
    a missing binary, which ``binary_present`` already rules out -- leaves
    this ``False``). ``returncode`` is the child's exit code, normalized for
    a signal-killed child (``BmadLoopHarness._normalize_returncode``'s own
    128+signal convention), or ``None`` when the process never started or
    timed out. ``timed_out`` is ``True`` iff the bounded subprocess call
    exceeded its caller-given ``timeout_s`` -- there is no Marshal
    supervisor watching an unattended ephemeral smoke run, so a hang must
    degrade to a reported fact here rather than blocking the CLI
    invocation forever."""

    adapter: str
    binary: str
    binary_present: bool
    launched: bool
    returncode: int | None
    timed_out: bool


class HarnessPort(Protocol):
    def binary_present(self, binary: str) -> bool:
        """``True`` iff ``binary`` resolves on ``PATH``. Never raises."""
        ...

    def harness_version(self) -> str | None:
        """The installed ``bmad-loop``'s version string (e.g. ``"0.9.0"``),
        or ``None`` if it cannot be determined (binary absent, the
        ``--version`` subprocess call fails or times out, or its output is
        unparseable). Never raises."""
        ...

    def multiplexer_backend_available(self) -> tuple[str, bool]:
        """``(backend_name, available)`` for the multiplexer backend the
        harness would select (env var / policy / platform-default /
        first-match / fallback precedence, entirely the harness's own).
        Raises ``HarnessError`` only when ``bmad_loop`` itself cannot be
        imported."""
        ...

    def adapter_binary(self, adapter_name: str, project: Path) -> str:
        """The configured adapter's CLI binary name (e.g. ``"claude"``,
        ``"agy"`` for the ``antigravity`` profile). Raises ``HarnessError``
        for an unknown ``adapter_name`` or an unimportable ``bmad_loop``."""
        ...

    def adapter_seed_files(self, adapter_name: str, project: Path) -> tuple[str, ...]:
        """The adapter's declared gitignored config paths (project-relative,
        e.g. ``".mcp.json"``) that a fresh worktree lacks. Raises
        ``HarnessError`` for an unknown ``adapter_name`` or an unimportable
        ``bmad_loop``."""
        ...

    def adapter_first_run_note(self, adapter_name: str, project: Path) -> str:
        """The adapter's first-run trust-dialog instructions (``""`` if the
        profile declares none). Raises ``HarnessError`` for an unknown
        ``adapter_name`` or an unimportable ``bmad_loop``."""
        ...

    def adapter_skill_trees(self, project: Path) -> Mapping[str, str]:
        """Story 6.2 (FR-41, AD-12/AD-36): every CONFIGURED adapter's
        declared ``skill_tree`` (project-relative, e.g. ``".agents/skills"``,
        the canonical tree since Story 139.21, or a harness folder of links) -- ``{adapter_name: skill_tree}`` for EVERY
        profile ``bmad_loop.adapters.profile.load_profiles`` resolves for
        ``project`` (packaged profiles plus any project-local
        ``.bmad-loop/profiles/*.toml`` overlay/addition), never only the
        one loop home's own active ``[adapter].name`` -- see
        ``core/skill_projection.py``'s own docstring for why "configured
        adapters" is read plural. Raises ``HarnessError`` for an
        unimportable ``bmad_loop`` or an unreadable/malformed project-local
        profile overlay, mirroring ``adapter_binary``'s identical
        failure-mode contract; never raises for an individual adapter name
        (there is none to look up here -- this returns every name the
        registry itself resolves)."""
        ...

    def story_feed_error(self, project: Path) -> str | None:
        """``None`` if ``project``'s configured ``sprint-status.yaml``
        resolves and parses; otherwise the harness's own error text (a
        missing config, a missing feed file, or invalid YAML/shape). Never
        raises."""
        ...

    def story_feed_keys(self, project: Path) -> tuple[str, ...]:
        """The RAW, pre-parse population of story references in
        ``project``'s configured feed (bmad_loop's own
        ``SprintStatus.stories[*].key`` UNION ``unknown_keys``, in file
        order) -- AD-38's ``M``, independent of ``core.identity.normalize()``.
        Callers should check ``story_feed_error`` first; raises
        ``HarnessError`` for any failure (an unimportable ``bmad_loop``, an
        unresolvable config, or an unparseable feed) reached despite that
        gate."""
        ...

    def ledger_story_statuses(self, path: Path) -> tuple[tuple[str, str], ...]:
        """Every ``(raw_key, raw_status)`` pair in the ``development_status``
        map of the sprint-status-shaped YAML file at ``path`` (Story 5.4,
        FR-39/FR-40), in file order -- bmad_loop's own
        ``SprintStatus.stories[*].(key, status)``, reusing the SAME
        ``bmad_loop.sprintstatus.load`` parser ``story_feed_keys``/
        ``story_feed_error`` already import.

        Unlike those two methods, ``path`` is an EXPLICIT file path, never
        resolved via ``bmad_loop.bmadconfig.load_paths(project)``: the
        caller (``marshal status --reconcile-ledger``) reads the TRACKED
        ``sprint-status-ledger.yaml`` twin at its own fixed, conventional
        location (``_bmad-output/projects/<slug>/planning-artifacts/
        sprint-status-ledger.yaml``), never a loop home's own configured
        Tier-3 feed -- there is no ``project`` directory to resolve a
        config from. Returns each story's RAW key/status verbatim (never
        Marshal's own normalized ``StoryKey`` -- that conversion belongs to
        ``core.identity.normalize``, per AD-3/AD-4's layering: this
        Protocol lives in ``ports/``, which never imports ``core``, and
        must not duplicate that conversion here either).

        Raises ``HarnessError`` for any read/parse failure (a missing file,
        invalid YAML, or a document with no ``development_status`` map) --
        mirrors ``story_feed_keys``'s own "no silent empty" convention;
        never returns ``()`` to mean "could not be read"."""
        ...

    def launch_loop(
        self,
        project: Path,
        *,
        epic: int | None,
        story: str | None,
        max_count: int | None,
        log_path: Path,
    ) -> LoopLaunchResult:
        """Detach-launch ``bmad-loop run`` against ``project`` (``--epic``/
        ``--story``/``--max-stories`` appended when given), redirecting both
        streams to ``log_path`` and closing stdin -- new session, never
        waited on, returns as soon as the process starts. Makes a bounded,
        best-effort attempt to recover the harness's own self-minted run id
        from ``log_path`` before returning; ``LoopLaunchResult.harness_run_id`` is
        ``None`` if that window elapses first. Raises ``HarnessError`` when
        the process could not be LAUNCHED at all (missing binary, a
        launch-time ``OSError``) and when it was spawned but exited before
        its starting line appeared (Story 82.7: nothing is running, the
        message quotes the log's tail) -- distinct from every other method on
        this Protocol except ``attach``/``run_foreground``, which share the
        launch-failure convention."""
        ...

    def attach(self, project: Path) -> int:
        """Exec ``bmad-loop attach`` against ``project``, inheriting this
        process's own stdio, and return its exit code once it exits --
        interactive by design; hands the terminal to the multiplexer. Raises
        ``HarnessError`` only when the process could not be LAUNCHED at all."""
        ...

    def run_foreground(
        self,
        project: Path,
        *,
        epic: int | None,
        story: str | None,
        max_count: int | None,
    ) -> int:
        """Run ``bmad-loop run`` against ``project`` (the SAME selector flags
        ``launch_loop`` accepts) synchronously, inheriting this process's own stdio,
        and return its exit code once it exits -- the ``--foreground``
        counterpart to ``launch_loop``'s always-detached launch. Raises
        ``HarnessError`` only when the process could not be LAUNCHED at
        all."""
        ...

    def stop(self, project: Path, run_id: str) -> bool:
        """The idle ladder's ``stop-and-retry`` first half (Story 3.5,
        AD-9/AD-20): synchronously run ``bmad-loop stop <run_id>`` against
        ``project`` (``run_id`` is the HARNESS's own self-minted run id --
        ``LoopLaunchResult.harness_run_id``/the run-launch outcome entry's field of
        the same name -- never Marshal's own journal ``run_id``). Confirmed
        live as the intended hard-stop primitive against an unresponsive
        engine: it SIGTERMs then force-kills the engine and tears down its
        tmux session, needing no cooperation from the target. ``True`` iff
        the stop itself succeeded (the exit code the installed 0.9.0
        ``cmd_stop`` reports for "stopped"); ``False`` for any other
        determinable outcome (e.g. the run had already finished) -- NOT an
        exceptional shape, the same "a non-zero/negative result is the
        ordinary answer" split every other method on this Protocol not
        documented to raise for it uses. Raises ``HarnessError`` only when
        the process could not be LAUNCHED (or run to completion) at all,
        mirroring ``launch_loop``'s own convention."""
        ...

    def resume(self, project: Path, run_id: str, *, log_path: Path) -> int:
        """The idle ladder's ``stop-and-retry`` second half (Story 3.5,
        AD-9/AD-20): detach-launch ``bmad-loop resume <run_id>`` against
        ``project`` (the SAME ``run_id`` ``stop`` was given), redirecting
        both streams to ``log_path`` and closing stdin -- new session, never
        waited on, mirroring ``launch_loop``'s own detached-launch recipe exactly
        (this is a resumed engine run, which the installed 0.9.0
        ``_resume_paused_run`` drives exactly like a fresh ``bmad-loop run``
        -- synchronous and unbounded in the child, so it must never be
        waited on here either). Confirmed live as the intended recovery
        primitive: it re-derives the run's state from ``run_id`` alone and
        self-clears any stale tmux session left behind by ``stop``, so it
        needs no other input from this call. ``log_path`` is APPENDED to,
        never truncated (review finding): unlike ``launch_loop``'s own brand-new
        log, the file this method is given is the WEDGED run's existing
        ``harness.log``, whose accumulated content is the only evidence of
        why the run stopped producing output -- and a one-line boundary
        marker is written ahead of the resumed child's own output (review
        finding), so the two attempts' streams are separable rather than
        byte-concatenated. Returns the newly spawned process's pid. Raises ``HarnessError`` only when the process could
        not be LAUNCHED at all -- the SAME split ``launch_loop``/``attach``/
        ``run_foreground`` share."""
        ...

    def usage_snapshot(self, project: Path, run_id: str) -> UsageSnapshot | None:
        """The current per-story/per-run token consumption bmad-loop's own
        ``state.json`` reports for the run ``run_id`` names (Story 3.6,
        AD-9/AD-32) -- ``run_id`` is the HARNESS's own self-minted run id,
        the SAME one ``stop``/``resume`` take, never Marshal's own journal
        ``run_id``. Never raises: any failure reading or parsing
        ``<project>/.bmad-loop/runs/<run_id>/state.json`` (a missing file, a
        malformed JSON document, a missing or wrong-typed field) returns
        ``None`` -- this is a supplementary, best-effort reporting input
        (AD-32: "recorded for reporting and cost attribution only"), never a
        precondition an enforcement ceiling can block on."""
        ...

    def run_status_snapshot(self, project: Path, run_id: str) -> RunStatusSnapshot | None:
        """bmad-loop's own run-level pause state plus every currently
        ``Phase.DEFERRED`` task, read from ``<project>/.bmad-loop/runs/
        <run_id>/state.json`` (Story 3.7, FR-15/16/17) -- ``run_id`` is the
        HARNESS's own self-minted run id, the SAME one ``usage_snapshot``/
        ``stop``/``resume`` take, never Marshal's own journal ``run_id``.
        Never raises: any read/parse failure degrades to ``None``, the
        identical shape and guard ``usage_snapshot`` documents. Any pane/
        session-derived free text this method reads (``paused_reason``, each
        deferred task's ``defer_reason``) is redacted at capture, before it
        is ever returned (AD-34) -- everything downstream only ever sees the
        already-scrubbed plain ``str``. Story 3.8 (AD-46/FR-61) also
        populates ``RunStatusSnapshot.tasks`` -- EVERY task's phase/
        ``commit_sha`` (never only the deferred ones), which
        ``supervisor/durability.py::classify_push_triggers`` needs to detect
        a story crossing a stage boundary between two consecutive reads."""
        ...

    def engine_liveness(self, project: Path, run_id: str) -> EngineLiveness:
        """Whether the harness run ``run_id`` names has a live engine process
        (Story 24.1, FR-195 CAP-1) -- ``run_id`` is the HARNESS's own self-
        minted run id, the SAME one ``stop``/``resume``/``usage_snapshot`` take,
        never Marshal's own journal ``run_id``. Shells out to ``bmad-loop
        status <run_id> --json`` (run-dir readability gate) and ``bmad-loop
        list --json`` (liveness-aware ``discover_runs`` status for that
        ``run_id``) -- never reads ``engine.pid``, never imports ``bmad_loop``
        internals. Never raises: any subprocess/parse failure or an absent/
        unreadable run directory degrades to ``"unknown"``; a recognized list
        status maps to ``"alive"``/``"dead"``/``"unknown"`` honestly, with
        ``"unknown"`` never coerced to either verdict."""
        ...

    def run_terminal_verdict(self, project: Path, run_id: str) -> HarnessRunTerminalVerdict:
        """Whether a harness run Marshal did NOT launch (no recoverable launch
        pid in Marshal's own journal) has reached a terminal state (Story 5.11,
        FR-196/AD-5) -- ``run_id`` is bmad-loop's own self-minted run id under
        ``<project>/.bmad-loop/runs/<run_id>/``, the SAME one
        ``run_status_snapshot`` keys on, never Marshal's Tier-3 journal
        ``run_id``. Reads ONLY bmad-loop's own ``state.json`` via the same
        ``load_state`` seam ``run_status_snapshot`` uses -- never Marshal's
        ``run-launch``/``run-resume`` vocabulary. Never raises: any read/parse
        failure degrades to ``"unknown"``; a readable ``state.json`` whose own
        ``finished`` flag is ``True`` reports ``"terminal"``; a readable
        ``state.json`` that is not finished reports ``"non_terminal"``."""
        ...

    def resolution_reference(self, project: Path, run_id: str, story_key: str) -> str | None:
        """The path to an escalation's resolution marker (Story 3.7,
        AD-3/AD-45) -- ``<project>/.bmad-loop/runs/<run_id>/resolve/
        <story_key>/resolution.json``'s own posix path if that file exists
        on disk, else ``None`` (a ``--no-interactive`` resolve is never
        guaranteed to leave one). ``run_id`` is the HARNESS's own self-
        minted run id; ``story_key`` is bmad-loop's own native slug spelling
        (``RunStatusSnapshot.paused_story_key``, never Marshal's canonical
        dot form -- the resolve marker is filed under the harness's own
        spelling). Never raises: an unimportable ``bmad_loop`` or any
        failure resolving the path degrades to ``None``, the same shape a
        genuinely absent marker produces."""
        ...

    def adapter_probe(self, adapter_name: str, project: Path) -> AdapterProbe:
        """Observe what ``adapter_name`` actually supports on THIS machine
        (Story 6.4, FR-43/AD-31/AD-34): binary presence and version, the
        resolved profile's own declared capabilities, and ``bmad-loop
        probe-adapter --json``'s own (redacted-at-capture) scan-mode output.
        Raises ``HarnessError`` for an unknown ``adapter_name`` or an
        unimportable ``bmad_loop`` -- the SAME contract ``adapter_binary``
        already has (both resolve the SAME profile). Never raises for
        anything else -- see ``AdapterProbe``'s own docstring for how each
        of those failures degrades instead."""
        ...

    def run_smoke(
        self,
        project: Path,
        *,
        adapter_name: str,
        story: str,
        timeout_s: float,
        log_path: Path,
    ) -> SmokeRunResult:
        """Drive ONE bounded ``bmad-loop run --story <story> --max-stories
        1`` attempt against ``adapter_name`` inside ``project`` (Story 6.5,
        FR-44/AD-37) -- redirecting both streams to ``log_path`` (mirrors
        ``launch_loop``'s own log-redirection recipe) and bounded by ``timeout_s``
        (there is no supervisor watching this unattended, ephemeral run).
        Raises ``HarnessError`` for an unknown ``adapter_name`` or an
        unimportable ``bmad_loop`` -- the SAME contract ``adapter_probe``/
        ``adapter_binary`` already have (all three resolve the SAME
        profile). Never raises for anything else: an absent binary short-
        circuits to no subprocess call at all
        (``SmokeRunResult.binary_present=False``); a launch-time ``OSError``
        degrades to ``launched=False``; a bounded timeout degrades to
        ``timed_out=True`` -- mirrors ``adapter_probe``'s identical
        "subprocess flakiness is not an error" convention."""
        ...
