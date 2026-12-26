"""The idle-strand decision core (Story 3.5, architecture spine AD-9/AD-20):
``Sample``/``LadderRung``/``evaluate_idle`` -- the pure function that turns
an accumulating sequence of tick-sampled observations into a position on the
3-rung idle ladder (``nudge`` -> ``stop-and-retry`` -> ``defer``).

Story 3.6 (budget ceilings, architecture spine AD-20/AD-32) adds a SECOND,
unrelated pure decision to this module: ``CeilingStatus``/``evaluate_ceiling``
-- a single-observation (not a sequence) ceiling check over ``(observed,
limit)``, used by ``supervisor/__main__.py`` for the 4 new externally-
enforced budget ceilings (per-story/per-run x tokens/wall-clock, FR-13). It
shares this module's own "pure, no I/O, no port" discipline (AD-20) but
needs none of ``evaluate_idle``'s sequence-scanning machinery: a ceiling
check is a single comparison against the LATEST observed quantity, never a
history of samples.

Story 3.7 (escalation, deferral, and resume, architecture spine AD-20/AD-45)
adds a THIRD pure decision, ``EscalationStatus``/``evaluate_escalation`` --
a single-observation classification (like ``evaluate_ceiling``, not a
sequence scan like ``evaluate_idle``) over bmad-loop's own run-level pause
fields, used by ``supervisor/__main__.py`` at loop-end to detect an
escalation exactly once, and by ``cli/loop_run.py``'s ``marshal factory resume``
as its live refusal gate.

Story 3.12 (retry escalation, architecture spine AD-20/AD-26) adds a FOURTH
pure decision, ``evaluate_retry_escalation`` -- a bare ``bool`` (not a new
``StrEnum``: the caller's only branch is "did any deferred story cross its
own ceiling", with no third state analogous to ``CeilingStatus.APPROACHING``
or ``EscalationStatus.RESOLVED`` for it to distinguish) over a run's own
currently-``Phase.DEFERRED`` stories (``ports.harness.DeferredStory``,
Story 3.7) against that run's own configured ``max_dev_attempts``/
``max_review_cycles`` ceilings. Used by ``cli/loop_run.py``'s ``marshal factory
resume`` to decide whether to floor-raise the resumed run's dev-stage model
to its own review-stage model before relaunching (see that function's own
docstring for the full mechanism -- reading and rewriting ``policy.toml`` is
I/O this module never performs itself, AD-4).

Story 82.5 (deferred-work DW-FU-3-5-6, DW-FU-3-5-9, DW-FU-3-6-5/6) hardens
the same two decisions against the observer's own failures and against clocks
that jump. ``Sample`` now says whether each channel was OBSERVED
(``pane_observed``/``log_observed``/``observable``): a sample on which
neither channel was observed is unobservable, never idleness --
``evaluate_idle`` holds the rung it is told to hold (``held=``) and the scan
skips it, so ``None`` read against ``None`` can no longer read as "no fresh
output". The pane comparison goes through ``shows_fresh_output``, which
normalises away volatile redraws (``normalise_pane``: digit runs and spinner
glyphs) so an elapsed-seconds counter, a spinner or a token tally cannot
re-arm the window on every tick of a hung session; the log mtime still
re-arms it exactly as before. ``judge_usage_freshness`` is the third pure
decision added here: whether bmad-loop's ``state.json`` mtime is fresh enough
to evaluate the two token ceilings from, judged on a monotonic basis the
CALLER carries (an ``MtimeSighting``) so that a wall-clock step or a
suspend cannot flip a sample's freshness.

**Why this is pure (AD-20).** The decision itself must be a function over a
``Sequence[Sample]`` alone: no port, no clock call, no I/O -- every value it
needs (the moment each sample was taken, what was observed) is a fact the
CALLER already gathered, mirroring this package's own established
convention (``core/journal.py``'s ``build_entry``, ``core/egress.py``'s
``build_gate_record``). This is what lets every ladder transition be tested
in milliseconds against a synthetic sample sequence, with no real clock or
subprocess anywhere near the test.

**Why floor-division over elapsed-since-last-change, not a stateful
counter.** ``evaluate_idle`` recomputes the CURRENT rung from scratch every
call: it scans ``samples`` for the most recent point where ``pane_content``
OR ``log_mtime`` differed from its predecessor (a "the session produced
fresh output" event), takes the elapsed time from THAT point to the last
sample's own moment, and floor-divides by ``threshold_s`` to land on a rung.
No external "what rung came before" state is threaded in -- that would
require the caller to already know the answer this function computes, and
would make two calls with the identical ``samples``/``threshold_s`` capable
of disagreeing depending on unmodeled history. The supervisor's own tick
loop (``supervisor/__main__.py``) is the only place that tracks "the last
rung it acted on" -- an ordinary imperative bookkeeping concern for deciding
whether THIS tick's freshly computed rung is new, not part of this pure
contract.

Fresh output re-arms the window (the spec's own Always bullet): a sample
whose ``pane_content``/``log_mtime`` differs from the one before it resets
the "idle since" reference point to that sample's own ``moment``, so
``evaluate_idle`` naturally returns ``LadderRung.NONE`` again immediately
after -- a session that responds to a nudge earns a full fresh threshold
before the ladder advances any further. The supervisor's own tick loop
mirrors this ``NONE`` back into its "last acted rung" bookkeeping, which is
what makes a later re-escalation possible without any special-cased reset
code on either side.
"""

from __future__ import annotations

import math
import re
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from datetime import datetime
from enum import StrEnum
from typing import TYPE_CHECKING

from ..ports.harness import DeferredStory

if TYPE_CHECKING:
    from .dispatch_completion import DispatchGitFacts, DispatchSessionVerdict


class LadderRung(StrEnum):
    """The 3-rung idle ladder plus its resting position, in ascending
    severity order (the order ``_RUNGS_IN_ORDER`` below encodes numerically
    for comparison -- this ``StrEnum`` itself carries no ordering)."""

    NONE = "none"
    NUDGE = "nudge"
    STOP_AND_RETRY = "stop-and-retry"
    DEFER = "defer"


#: The ladder's fixed rung sequence (the spec's own Never clause: "nudge ->
#: stop-and-retry -> defer is a fixed 3-rung sequence", never policy-shaped).
#: ``evaluate_idle`` indexes into this by floor-divided elapsed-threshold
#: multiples. It is PRIVATE to this module: cross-module callers reach the
#: ordering only through the public ``rung_index`` below (``StrEnum`` members
#: carry no intrinsic ordering, so an ordinal lookup table is the one place
#: this package expresses "how far up the ladder" a rung sits). Review
#: finding: this comment used to claim ``supervisor/__main__.py`` imports
#: this tuple, which it never did -- it imports ``rung_index``.
_RUNGS_IN_ORDER: tuple[LadderRung, ...] = (
    LadderRung.NONE,
    LadderRung.NUDGE,
    LadderRung.STOP_AND_RETRY,
    LadderRung.DEFER,
)


def rung_index(rung: LadderRung) -> int:
    """``rung``'s position in ``_RUNGS_IN_ORDER`` (0 = ``NONE`` .. 3 =
    ``DEFER``) -- the one place this package expresses ladder ordering,
    since ``LadderRung`` is a plain ``StrEnum`` with no intrinsic ``<``/``>``
    relationship. This is the module's PUBLIC ordering accessor and the only
    one ``supervisor/__main__.py`` imports (to compare a freshly computed
    rung against the last one it acted on, and to clamp escalation to one
    rung per tick)."""
    return _RUNGS_IN_ORDER.index(rung)


def rung_at(index: int) -> LadderRung:
    """The rung at ``index``, CLAMPED into ``_RUNGS_IN_ORDER``'s own range
    (below 0 -> ``NONE``, above 3 -> ``DEFER``) -- ``rung_index``'s inverse,
    and the only way a caller outside this module can name "one rung above
    this one" without reaching into the private tuple.

    ``supervisor/__main__.py`` uses it to clamp escalation to a single rung
    per tick (review finding): the ladder is a FIXED 3-rung sequence, but
    ``evaluate_idle`` floor-divides, so ONE tick can land several rungs
    higher than the last one acted on whenever ``threshold_s`` is small
    relative to the caller's own polling interval -- e.g. a 15s threshold
    sampled every 60s reaches ``DEFER`` on the second sample, never firing
    ``nudge`` or ``stop-and-retry`` at all. Clamping keeps the sequence
    intact for every threshold, instead of rejecting the small ones."""
    if index < 0:
        return _RUNGS_IN_ORDER[0]
    return _RUNGS_IN_ORDER[min(index, len(_RUNGS_IN_ORDER) - 1)]


@dataclass(frozen=True)
class Sample:
    """One tick's worth of externally-observed facts (AD-9: idleness is
    measured only from observable session output, never the agent's own
    self-report) -- ``moment`` (when this sample was taken, a caller-supplied
    ``ClockPort.now()`` reading), ``pane_content`` (the session's captured
    terminal text, already redacted at capture per AD-34, or ``None`` if
    unobservable), and ``log_mtime`` (the harness log's Unix mtime, or
    ``None`` if the file does not exist). Frozen and plain -- no validation
    beyond dataclass field typing, matching ``core/journal.py``'s own
    lightweight value-type convention for facts a caller already gathered."""

    moment: datetime
    pane_content: str | None
    log_mtime: float | None
    #: A SUSPEND-IMMUNE elapsed-time basis (``ClockPort.monotonic()``), kept
    #: alongside ``moment`` rather than replacing it (review finding).
    #: ``moment`` is a wall-clock reading, and wall clocks JUMP: a laptop
    #: suspended mid-run, or an NTP step, moves ``moment`` forward by the
    #: whole gap while the session was not running at all, and the ladder
    #: scored that gap as accumulated idleness. At the shipped 25-minute
    #: default a one-hour suspend meant a nudge on the first tick after
    #: wake and a genuine ``stop``+``resume`` of a perfectly healthy engine
    #: 60 seconds later. ``time.monotonic()`` excludes suspended time and
    #: cannot be stepped, so it is the correct basis for "how long has this
    #: been quiet"; ``moment`` remains the basis for everything a HUMAN or
    #: the journal reads, and stays the anchor ``idle_since`` returns.
    #:
    #: Optional, defaulting to ``None``, so a caller that has only wall-clock
    #: readings (every synthetic-sequence test that predates this field, and
    #: any future caller replaying journalled samples) keeps the previous
    #: behaviour exactly: ``evaluate_idle`` falls back to ``moment`` deltas
    #: whenever either endpoint lacks a monotonic reading, and uses the
    #: monotonic pair whenever both carry one.
    monotonic_s: float | None = None
    #: Whether each channel was actually OBSERVED on this tick (Story 82.5,
    #: DW-FU-3-5-6). ``None`` -- the default every caller that predates the
    #: field takes -- derives the answer from the reading itself (``pane_content
    #: is not None`` / ``log_mtime is not None``), so existing synthetic
    #: sequences keep their meaning. A caller that knows better says so
    #: explicitly. The distinction matters because ``None`` read against
    #: ``None`` compares EQUAL: a broken ``tmux``, a permissions error or a
    #: transiently missing log made two consecutive unobservable samples look
    #: like two identical observations, i.e. maximal idleness, and drove the
    #: ladder against a healthy session purely because the observer failed.
    pane_observed: bool | None = None
    log_observed: bool | None = None

    def __post_init__(self) -> None:
        # A frozen dataclass: resolve the derived defaults through
        # ``object.__setattr__`` (the documented escape hatch), once, at
        # construction, so every reader sees a plain ``bool``.
        if self.pane_observed is None:
            object.__setattr__(self, "pane_observed", self.pane_content is not None)
        if self.log_observed is None:
            object.__setattr__(self, "log_observed", self.log_mtime is not None)

    @property
    def observable(self) -> bool:
        """``True`` when at least one channel was observed. A sample that is
        NOT observable carries no evidence in either direction -- it can
        neither show fresh output nor count toward idleness."""
        return bool(self.pane_observed or self.log_observed)


#: Spinner and progress glyphs a TUI redraws in place (Story 82.5,
#: DW-FU-3-5-9): the Braille block (the common ``⠋⠙⠹...`` spinner), the
#: quarter-circle and four-corner glyphs, and the dingbat asterisk/star run.
#: Private: callers reach the normalisation only through ``normalise_pane``.
_SPINNER_GLYPHS = "⠀-⣿◐-◓◴-◷✢-❋"

_VOLATILE_PANE_TEXT = re.compile(rf"\d+|[{_SPINNER_GLYPHS}]")


def normalise_pane(pane: str) -> str:
    """Pure: ``pane`` with its volatile redraws removed -- every run of digits
    and every spinner glyph (``_SPINNER_GLYPHS``). What is left is the text a
    session had to WRITE to change, so an elapsed-seconds counter, a spinner
    frame or a live token tally no longer reads as output.

    Deliberately not a similarity threshold or a trailing-line diff (the
    alternatives DW-FU-3-5-9 weighed): those need a tuned cut-off, while
    "digits and spinner frames are redraw noise" is a fixed, explainable rule.
    The cost is an honest one -- a session whose ONLY change is a number
    (``3 files`` to ``4 files``) is treated as quiet; the harness-log mtime
    still re-arms the window independently."""
    return _VOLATILE_PANE_TEXT.sub("", pane)


def shows_fresh_output(previous: Sample, current: Sample) -> bool:
    """Pure: whether ``current`` shows the session producing output relative
    to ``previous`` -- the one predicate the idle scan (``_anchor_index``) and
    the supervisor's history trim share, so the two cannot disagree.

    The pane counts only when it was observed on BOTH sides and its
    ``normalise_pane`` forms differ; the log counts only when it was observed
    on both sides and its mtime differs. A channel unobserved on either side
    carries no evidence either way: an observation failure is not output, and
    it is not silence either."""
    previous_pane, current_pane = previous.pane_content, current.pane_content
    if (
        previous.pane_observed
        and current.pane_observed
        and previous_pane is not None
        and current_pane is not None
        and normalise_pane(previous_pane) != normalise_pane(current_pane)
    ):
        return True
    return bool(previous.log_observed and current.log_observed and previous.log_mtime != current.log_mtime)


def _carry_baseline(baseline: Sample | None, current: Sample) -> Sample:
    """What was last actually observed on each channel, after ``current``.
    A channel ``current`` could not observe keeps the value an earlier sample
    did, so output that appears on the far side of an observation gap is still
    compared against the last reading actually taken -- the supervisor's own
    doctrine for a flaky capture (real output re-arms by differing from the
    last sample ACTUALLY observed; the gap itself is neither output nor
    silence)."""
    if baseline is None:
        return current
    return Sample(
        moment=current.moment,
        pane_content=current.pane_content if current.pane_observed else baseline.pane_content,
        log_mtime=current.log_mtime if current.log_observed else baseline.log_mtime,
        pane_observed=bool(current.pane_observed or baseline.pane_observed),
        log_observed=bool(current.log_observed or baseline.log_observed),
    )


def _anchor_index(samples: Sequence[Sample]) -> int | None:
    """The index of the most recent observable sample that showed fresh
    output -- the first observable sample when no change was ever observed --
    or ``None`` when no sample in ``samples`` was observable at all. Unobservable
    samples are skipped: they are never the anchor and never compared against.
    Private: the single scan ``idle_since``, ``idle_anchor`` and
    ``evaluate_idle`` share, so the anchor they each derive genuinely cannot
    disagree."""
    anchor: int | None = None
    baseline: Sample | None = None
    for index, current in enumerate(samples):
        if not current.observable:
            continue
        if baseline is None or shows_fresh_output(baseline, current):
            anchor = index
        baseline = _carry_baseline(baseline, current)
    return anchor


def idle_since(samples: Sequence[Sample]) -> datetime | None:
    """The moment ``samples`` last showed fresh output -- the reference point
    the idle window is measured FROM. The first observable sample's moment
    when no change was ever observed across the whole sequence, and ``None``
    for an empty ``samples`` or one in which nothing was observable (there is
    no observation to measure idleness from). Pure; no validation beyond what
    the scan itself needs.

    Factored out of ``evaluate_idle`` (which delegates to it, so the two can
    never disagree) because the CALLER needs the same anchor for a reason
    the ladder decision alone does not cover: after the supervisor's own
    ``nudge`` types text into the observed pane, that pane's next capture
    differs from the previous one, and the change is the supervisor's OWN
    output rather than the session's. Left alone, that re-arms the very
    window the nudge was escalating from -- the ladder returns to ``NONE``
    and can never reach ``stop-and-retry``, no matter how wedged the session
    is (review finding). The caller fixes this by collapsing its sample
    history onto the post-nudge pane text while preserving THIS anchor, and
    it needs a way to ask for the anchor to do so.

    Raises ``TypeError`` for a bare ``str``/``bytes`` (or a non-``Sequence``)
    ``samples``, exactly as ``evaluate_idle`` does -- review finding: this is
    a PUBLIC function ``supervisor/__main__.py`` imports and calls directly,
    not only through its guarded sibling, and without this guard the same
    input that earns a documented ``TypeError`` one call over raised a raw
    ``AttributeError`` from inside the ``zip`` below. In the supervisor's own
    tick that exception class sits outside the ``except (FsError,
    ValueError)`` handler and would kill the sidecar with a traceback after
    ``supervisor-attach``."""
    if isinstance(samples, (str, bytes, bytearray)) or not isinstance(samples, Sequence):
        raise TypeError(f"samples must be a sequence of Sample (not a bare str/bytes), got {samples!r}")
    anchor = idle_anchor(samples)
    return None if anchor is None else anchor.moment


def idle_anchor(samples: Sequence[Sample]) -> Sample | None:
    """The whole ``Sample`` ``idle_since`` reports the ``moment`` of --
    the first observable sample when no change was ever observed, ``None``
    for an empty ``samples`` or one with nothing observable. Same guards,
    same scan.

    Public alongside ``idle_since`` because the supervisor's post-nudge
    rebase must preserve BOTH of the anchor's time readings, not just its
    wall-clock ``moment``: the rebase collapses the sample history onto the
    echoed pane text while pinning the idle window's origin, and pinning
    only ``moment`` while letting ``monotonic_s`` fall to the CURRENT tick's
    reading would restart the very elapsed count the rebase exists to
    preserve -- silently making ``stop-and-retry`` unreachable again, the
    exact defect the rebase was introduced to fix."""
    if isinstance(samples, (str, bytes, bytearray)) or not isinstance(samples, Sequence):
        raise TypeError(f"samples must be a sequence of Sample (not a bare str/bytes), got {samples!r}")
    if not samples:
        return None
    index = _anchor_index(samples)
    return None if index is None else samples[index]


def evaluate_idle(
    samples: Sequence[Sample],
    *,
    threshold_s: float,
    held: LadderRung = LadderRung.NONE,
) -> LadderRung:
    """Pure: the ladder rung ``samples`` justifies, given ``threshold_s``
    (seconds) as the per-rung idle window. No port, no clock call, no I/O.

    Walks ``samples`` once to find the most recent observable sample that
    showed fresh output (``shows_fresh_output``: a pane whose
    ``normalise_pane`` form changed, OR a log mtime that changed) -- which
    re-arms the idle window (the spec's own Always bullet) -- and takes the
    reference "idle since" moment as that sample's own ``moment`` (or the
    first observable sample's if no change was ever observed across the
    whole sequence). The rung is
    ``min(idle_elapsed // threshold_s, DEFER)``: 0 (``NONE``) below one
    threshold, 1 (``NUDGE``) at one, 2 (``STOP_AND_RETRY``) at two, 3
    (``DEFER``, terminal) at three or more -- floor-divided and capped, never
    stepping past ``DEFER`` regardless of how far elapsed exceeds it.

    ``held`` is the rung to REPORT when the sequence offers no evidence to
    move it (Story 82.5, DW-FU-3-5-6): an empty ``samples``, or one whose
    LATEST sample is unobservable (neither channel was observed -- the
    observer is broken, not the session idle). Unobservable is not idle: the
    ladder neither climbs on it nor falls back to ``NONE`` on it (a fall to
    ``NONE`` is what made a nudge fire AGAIN the moment observation
    resumed). It defaults to ``LadderRung.NONE``, the resting position, so a
    caller with no rung to hold behaves exactly as before.

    Raises ``TypeError`` for a ``samples`` that is a bare ``str``/``bytes``
    (satisfies ``Sequence`` but shreds per character/byte -- the same
    footgun ``core/journal.py::fold``/``core/identity.py::resolve_feed``
    each guard against) or not a ``Sequence`` at all, and ``ValueError`` for
    a non-positive ``threshold_s`` (a zero or negative window has no
    meaningful floor-division result) -- including ``float('nan')``, which
    compares ``False`` against every relational operator and so must be
    rejected via a NEGATED ``>`` check, never a direct ``<= 0`` (review
    finding)."""
    if isinstance(samples, (str, bytes, bytearray)) or not isinstance(samples, Sequence):
        raise TypeError(f"samples must be a sequence of Sample (not a bare str/bytes), got {samples!r}")
    if isinstance(threshold_s, bool) or not isinstance(threshold_s, (int, float)):
        raise TypeError(f"threshold_s must be a number, got {threshold_s!r}")
    # `not (threshold_s > 0)`, never `threshold_s <= 0` (review finding): IEEE
    # 754 makes EVERY comparison against `float('nan')` false, so `<= 0` let a
    # NaN threshold sail through this guard entirely instead of being
    # rejected like every other invalid value. Negating a `>` comparison
    # catches it (`nan > 0` is `False`, so `not False` is `True`) while still
    # accepting every genuinely positive value and rejecting zero/negative
    # ones exactly as before.
    if not (threshold_s > 0):
        raise ValueError(f"threshold_s must be positive, got {threshold_s!r}")
    if not isinstance(held, LadderRung):
        raise TypeError(f"held must be a LadderRung, got {held!r}")
    if not samples:
        return held

    latest = samples[-1]
    # An unobservable latest sample is the observer failing, not the session
    # idling -- nothing to climb on, nothing to reset: hold (Story 82.5).
    if not latest.observable:
        return held
    anchor_index = _anchor_index(samples)
    # `latest` is observable, so the scan found at least that one sample.
    anchor = latest if anchor_index is None else samples[anchor_index]

    # MONOTONIC when both endpoints carry one, wall-clock otherwise (review
    # finding). `moment` is a wall-clock reading and wall clocks JUMP -- a
    # host suspended mid-run, or an NTP step, advances it across an interval
    # in which the session was not running and could not possibly have
    # produced output. Scoring that gap as accumulated idleness fired a
    # nudge on the first tick after wake and a genuine `stop`+`resume` of a
    # healthy engine one tick later, at the shipped 25-minute default.
    # `time.monotonic()` does not advance across suspend and cannot be
    # stepped, so a monotonic pair measures what this function actually
    # means by "elapsed". The wall-clock fallback keeps every synthetic
    # sequence that supplies only `moment` behaving exactly as before.
    if anchor.monotonic_s is not None and latest.monotonic_s is not None:
        idle_elapsed_s = latest.monotonic_s - anchor.monotonic_s
    else:
        idle_elapsed_s = (latest.moment - anchor.moment).total_seconds()
    # Defensive floor at zero: a caller handing a non-chronological sequence
    # (the last sample's own moment earlier than the reference one) is a
    # contract violation this function does not otherwise validate for --
    # `//` on a negative float rounds toward negative infinity in Python, so
    # an un-clamped negative elapsed value would index BACKWARDS into
    # `_RUNGS_IN_ORDER` instead of degrading to `NONE`.
    idle_elapsed_s = max(idle_elapsed_s, 0.0)

    # A tiny epsilon before floor-dividing (verified live: `0.3 // 0.1 ==
    # 2.0`, not `3.0`, because binary floating point cannot represent either
    # operand exactly) -- without it, a sample sequence that has genuinely
    # reached an exact threshold multiple floors to the rung BELOW the one
    # it actually reached. Harmless at production timescales (a 60s tick
    # against a whole-minute threshold has ample floating-point headroom);
    # this only ever nudges a value that is already, to double precision,
    # indistinguishable from the boundary itself.
    ratio = idle_elapsed_s / threshold_s + 1e-9
    # An OVERFLOWING ratio is the terminal rung, never an exception (review
    # finding). `threshold_s` only has to be positive and finite to pass every
    # guard above, and a denormal-small one (`idle_threshold_minutes` in the
    # 1e-320 range -- absurd, but `core/policy.py`'s validator accepts it and
    # this function's own contract does not bound it) overflows this division
    # to `inf`. `int(inf)` raises `OverflowError`, which is neither `FsError`
    # nor `ValueError`, so it escapes `supervisor/__main__.py`'s own tick
    # handler entirely and kills the sidecar with a raw traceback after
    # `supervisor-attach` -- the dangling-attach state AD-9 forbids. An
    # infinite ratio means elapsed idle time dwarfs the window by every
    # measure available here, which IS `DEFER` by this function's own
    # floor-and-cap definition.
    if not math.isfinite(ratio):
        return _RUNGS_IN_ORDER[-1]
    index = int(ratio)
    index = min(index, len(_RUNGS_IN_ORDER) - 1)
    return _RUNGS_IN_ORDER[index]


# =============================================================================
# Story 3.6: budget ceilings (AD-20/AD-32, FR-13) -- CeilingStatus/
# evaluate_ceiling, a second and unrelated pure decision this module hosts
# for the same "no port, no clock call, no I/O" reason evaluate_idle above
# is pure: the supervisor's own tick loop gathers `observed`/`limit` as
# plain values (a monotonic elapsed-minutes reading, or a weighted token
# count read via HarnessPort.usage_snapshot) and this function makes no
# decision from anything but the two numbers it is handed.
# =============================================================================


class CeilingStatus(StrEnum):
    """One ceiling's position relative to its configured limit, in ascending
    severity order (this ``StrEnum`` itself carries no ordering -- exactly
    ``LadderRung``'s own convention above, for the same reason: the
    supervisor's tick loop tracks "the last status it acted on" per
    ceiling and needs to detect a RISING edge, never a `<`/`>` on the enum
    members themselves)."""

    NONE = "none"
    APPROACHING = "approaching"
    BREACHED = "breached"


#: The fixed ratio of ``limit`` at which a ceiling transitions from ``NONE``
#: to ``APPROACHING`` (the spec's own Always bullet: "'Approaching' is a
#: fixed 80% ratio, not a policy knob -- no real caller has asked for that to
#: be tunable", mirroring ``_TICK_SECONDS``'s own "no knob without a caller"
#: precedent above). Private: no caller outside this module needs the raw
#: ratio, only the ``CeilingStatus`` it produces.
_APPROACH_RATIO = 0.8


def evaluate_ceiling(observed: float, limit: float) -> CeilingStatus:
    """Pure: ``observed`` against ``limit`` (both operate on comparable
    units -- e.g. minutes for wall-clock, weighted token count for tokens --
    the CALLER's own concern, never this function's). No port, no clock
    call, no I/O.

    ``BREACHED`` when ``observed >= limit``; ``APPROACHING`` when
    ``observed >= _APPROACH_RATIO * limit`` (and not yet breached); ``NONE``
    otherwise -- a single comparison, never a sequence scan (unlike
    ``evaluate_idle`` above, a ceiling has no "idle window" to re-arm; the
    supervisor's own tick loop is what tracks whether THIS observation is a
    rising edge over the LAST one it acted on).

    Guards ``limit`` exactly as ``evaluate_idle`` guards its own
    ``threshold_s``: raises ``TypeError`` for a non-numeric ``limit``
    (``bool`` included, since ``isinstance(True, int)`` is ``True`` in
    Python and a boolean limit is never a meaningful ceiling), and
    ``ValueError`` for a non-positive or non-finite ``limit`` -- via a
    NEGATED ``>`` comparison (`not (limit > 0)`), never a direct ``<= 0``:
    IEEE 754 makes every relational comparison against ``float('nan')``
    false, so a direct ``<= 0`` would let a NaN limit sail through instead
    of being rejected like every other invalid value (the identical review
    finding ``evaluate_idle``'s own ``threshold_s`` guard already documents
    and fixes). ``observed`` carries no such guard: a caller-derived
    quantity (elapsed monotonic minutes, a weighted token count) is always a
    plain, already-validated number by construction, and a negative
    ``observed`` (which cannot occur for either of this story's two metrics)
    would still produce a coherent, harmless ``NONE`` rather than a
    surprising exception."""
    if isinstance(limit, bool) or not isinstance(limit, (int, float)):
        raise TypeError(f"limit must be a number, got {limit!r}")
    if not (limit > 0):
        raise ValueError(f"limit must be positive, got {limit!r}")
    if not math.isfinite(limit):
        raise ValueError(f"limit must be finite, got {limit!r}")
    if observed >= limit:
        return CeilingStatus.BREACHED
    if observed >= _APPROACH_RATIO * limit:
        return CeilingStatus.APPROACHING
    return CeilingStatus.NONE


class UsageFreshness(StrEnum):
    """Whether bmad-loop's ``state.json`` is fresh enough to evaluate the two
    token ceilings from (Story 82.5, AD-32): ``FRESH`` (usable), ``STALE``
    (older than the window, or missing -- a wedged session's frozen counter
    must never be evidence) or ``UNEVALUABLE`` (an mtime that cannot be
    judged: ahead of the wall clock, or not a finite number). Only ``FRESH``
    lets a token ceiling act; the two wall-clock ceilings never depend on
    this."""

    FRESH = "fresh"
    STALE = "stale"
    UNEVALUABLE = "unevaluable"


@dataclass(frozen=True)
class MtimeSighting:
    """The first time the supervisor SAW one distinct ``state.json`` mtime
    (Story 82.5, DW-FU-3-6-5): ``mtime`` (the value, a wall-clock Unix
    timestamp), ``first_seen_monotonic_s`` (``ClockPort.monotonic()`` at that
    first sighting) and ``age_at_first_sight_s`` (how old the file already was
    by the wall clock at that moment, clamped to zero). The caller holds one
    and passes it in and out of ``judge_usage_freshness`` -- this module keeps
    no state (AD-20)."""

    mtime: float
    first_seen_monotonic_s: float
    age_at_first_sight_s: float


def judge_usage_freshness(
    *,
    mtime: float | None,
    wall_now_s: float,
    monotonic_now_s: float,
    window_s: float,
    sighting: MtimeSighting | None,
) -> tuple[UsageFreshness, MtimeSighting | None]:
    """Pure: ``state.json``'s freshness and the sighting the caller carries
    into the next tick. No port, no clock call, no I/O.

    A filesystem mtime IS a wall-clock quantity, so there is no direct
    monotonic comparison to make; the model is therefore anchored. At the
    FIRST sighting of a distinct mtime the wall delta (``wall_now_s - mtime``,
    clamped to zero) is taken ONCE as the file's age so far, and from then on
    its age is that delta plus the MONOTONIC time since the sighting. A
    forward NTP step or a suspend after the sighting therefore cannot make a
    fresh sample stale, and a backward step cannot make a stale one fresh --
    the wall clock is never consulted again for that mtime. A file already
    old when first seen is stale at once.

    ``STALE`` when the age exceeds ``window_s`` (strictly: exactly the window
    is still fresh) or ``mtime`` is ``None`` (the file is missing -- the
    pre-existing reading). ``UNEVALUABLE`` for a new mtime AHEAD of the wall
    clock, or a non-finite one: such a file has no knowable age, and the old
    shape's ``now - mtime`` came out negative and read as the freshest value
    possible. An unevaluable mtime is not recorded, so the previous sighting
    (if any) is returned unchanged. Raises ``ValueError`` for a non-positive
    or non-finite ``window_s`` (negated ``>``, so NaN is rejected too) and
    ``TypeError`` for a non-numeric or boolean one -- the guard
    ``evaluate_idle`` applies to its own ``threshold_s``."""
    if isinstance(window_s, bool) or not isinstance(window_s, (int, float)):
        raise TypeError(f"window_s must be a number, got {window_s!r}")
    if not (window_s > 0) or not math.isfinite(window_s):
        raise ValueError(f"window_s must be positive and finite, got {window_s!r}")
    if mtime is None:
        return UsageFreshness.STALE, sighting
    if not math.isfinite(mtime):
        return UsageFreshness.UNEVALUABLE, sighting
    if sighting is not None and sighting.mtime == mtime:
        # A defensive floor: a monotonic reading that went backwards would
        # shorten the age, and monotonic clocks do not -- but a caller
        # replaying journalled readings is not obliged to be sorted.
        age_s = sighting.age_at_first_sight_s + max(monotonic_now_s - sighting.first_seen_monotonic_s, 0.0)
    else:
        age_at_first_sight_s = wall_now_s - mtime
        if age_at_first_sight_s < 0:
            return UsageFreshness.UNEVALUABLE, sighting
        sighting = MtimeSighting(
            mtime=mtime,
            first_seen_monotonic_s=monotonic_now_s,
            age_at_first_sight_s=age_at_first_sight_s,
        )
        age_s = age_at_first_sight_s
    return (UsageFreshness.STALE if age_s > window_s else UsageFreshness.FRESH), sighting


# =============================================================================
# Story 3.7: escalation detection (AD-20/AD-45, FR-15/16/17) -- a THIRD and
# unrelated pure decision this module hosts, for the identical "no port, no
# clock call, no I/O" reason `evaluate_idle`/`evaluate_ceiling` above are
# pure: the supervisor's own tick loop gathers the three inputs as plain
# values, already read off a `HarnessPort.run_status_snapshot` result, and
# this function makes no decision from anything but them.
# =============================================================================


class EscalationStatus(StrEnum):
    """Escalation's classification of ``RunState``'s own pause fields (Story
    3.7): ``NONE`` (not this kind of pause at all), ``UNRESOLVED`` (paused
    for escalation, and the story's task is still ``Phase.ESCALATED``), or
    ``RESOLVED`` (paused for escalation, but the story's task has already
    moved off ``ESCALATED`` -- bmad-loop's own ``rearm_escalation`` flips the
    task's phase back to ``pending`` WITHOUT clearing the pause itself; the
    caller resumes the run separately -- so this state is reachable only
    between a human resolving the escalation and the resume that actually
    clears it). This ``StrEnum`` itself carries no ordering, mirroring
    ``LadderRung``/``CeilingStatus``'s own convention -- no caller needs
    one."""

    NONE = "none"
    UNRESOLVED = "unresolved"
    RESOLVED = "resolved"


def evaluate_escalation(
    paused_stage: str | None, paused_story_key: str | None, task_phase: str | None
) -> EscalationStatus:
    """Pure: classifies bmad-loop's own run-level pause fields
    (``RunState.paused_stage``/``.paused_story_key``, plus the paused
    story's own task ``phase``) into ``EscalationStatus``. No port, no clock
    call, no I/O -- every value is a fact the CALLER already gathered (via
    ``HarnessPort.run_status_snapshot``), mirroring ``evaluate_idle``/
    ``evaluate_ceiling``'s own "the decision core receives values, never
    reads them itself" convention (AD-20).

    ``UNRESOLVED`` iff ``paused_stage == "escalation" and paused_story_key is
    not None and task_phase == "escalated"`` -- the story's own intent-
    contract wording, verbatim. Otherwise: ``NONE`` when ``paused_stage`` is
    not ``"escalation"`` at all (not this kind of pause -- includes ``None``,
    every other pause stage bmad-loop names, and a malformed/unexpected
    value); ``RESOLVED`` when ``paused_stage == "escalation"`` but the
    ``UNRESOLVED`` condition does not hold (``paused_story_key`` missing, or
    the task's phase has already moved off ``"escalated"``) -- the only
    reachable shape is the human-resolved-but-not-yet-resumed window this
    class's own docstring describes.

    No type guard beyond ordinary equality: unlike ``evaluate_idle``'s
    ``threshold_s``/``evaluate_ceiling``'s ``limit``, none of these three
    inputs has an invalid-input class analogous to non-finite/non-numeric --
    every ``str | None`` value compares safely, and an unexpected string
    simply fails the equality checks it needs to (correctly classifying as
    ``NONE``/``RESOLVED``, never raising)."""
    if paused_stage != "escalation":
        return EscalationStatus.NONE
    if paused_story_key is not None and task_phase == "escalated":
        return EscalationStatus.UNRESOLVED
    return EscalationStatus.RESOLVED


# =============================================================================
# Story 3.12: retry escalation (AD-20/AD-26) -- a FOURTH and unrelated pure
# decision this module hosts, for the identical "no port, no clock call, no
# I/O" reason evaluate_idle/evaluate_ceiling/evaluate_escalation above are
# pure: the caller (cli/loop_run.py::run_resume) gathers `deferred` from a
# HarnessPort.run_status_snapshot result and the two ceilings from the ones
# the resumed run's own launch journaled (Story 82.6) -- else, for a launch
# that recorded none, from its own on-disk policy.toml read -- and this
# function makes no decision from anything but the values it is handed.
# =============================================================================


def evaluate_retry_escalation(deferred: Sequence[DeferredStory], max_dev_attempts: int, max_review_cycles: int) -> bool:
    """Pure: ``True`` iff ANY story in ``deferred`` has already reached its
    own run's configured ceiling on either counter --
    ``story.attempt >= max_dev_attempts or story.review_cycle >=
    max_review_cycles``. No port, no clock call, no I/O.

    A bare ``bool``, not a new ``StrEnum`` (unlike ``CeilingStatus``/
    ``EscalationStatus`` above): the caller's only decision here is binary
    -- floor-raise the run's dev-stage model, or don't -- with no
    intermediate state analogous to ``CeilingStatus.APPROACHING`` (there is
    no "approaching a retry ceiling" notion this story's own Spec asks for)
    or ``EscalationStatus.RESOLVED`` (deferral has no comparable
    resolved-but-not-yet-acted-on window) for a third member to distinguish.

    Deliberately run-level, matching this Spec's own "one difficulty governs
    a whole launch, never per-story mid-run granularity" constraint
    (restated from the parent Spec's own Constraints): ANY crossing story is
    sufficient to trigger the WHOLE resumed run's floor-raise, mirroring
    ``FR-51``'s own existing tier-batching precedent
    (``cli/loop_run.py::_resolve_governing_difficulty``) of one governing
    decision per launch, never a per-story split. The caller alone is
    responsible for then naming WHICH story/ies crossed (this function's own
    ``bool`` return carries no such detail by design -- see
    ``cli/loop_run.py``'s own retry-escalation helpers for how the journal's
    ``escalated_stories`` field is derived from the identical condition).

    An empty ``deferred`` (nothing currently deferred in this run) returns
    ``False`` -- ``any()`` over an empty sequence is ``False`` by definition,
    with no special-cased early return needed. ``max_dev_attempts``/
    ``max_review_cycles`` carry no type/value guard beyond the plain ``>=``
    comparison (unlike ``evaluate_ceiling``'s ``limit``): both are declared
    plain ``int`` here, read by the caller from the ceilings the resumed run's
    own launch journaled (Story 82.6), or -- for a launch that recorded none
    -- straight off an on-disk ``policy.toml``'s own ``[limits]`` table --
    the SAME two SEED keys
    ``render_policy_toml`` already floors at load time to ``>= 1``
    (``bmad_loop`` 0.9.0 itself refuses to load a lower value), so a
    well-formed on-disk file this function is ever handed real values from
    can never carry a non-positive ceiling; mirrors ``evaluate_escalation``'s
    own "no type guard beyond ordinary equality" reasoning for inputs whose
    invalid-input class the caller's own contract already excludes."""
    return any(story.attempt >= max_dev_attempts or story.review_cycle >= max_review_cycles for story in deferred)


# =============================================================================
# Story 28.6: graduated compression ladder (SPEC-marshal-token-economy CAP-8)
# -- a FIFTH pure decision, unrelated to idle/budget/escalation/retry above.
# Classifies weighted token spend against a story/run ceiling and names the
# wire-layer aggressiveness rung the supervisor should apply BEFORE any
# terminal budget-stop or idle-ladder action on the same tick. Compression-
# only: this function never names or changes a model tier (FR-51 / Story 3.12
# own model movement exclusively).
# =============================================================================


_CONTEXT_AGGRESSIVENESS_ORDER: tuple[str, ...] = ("low", "medium", "high")


@dataclass(frozen=True)
class CompressionEscalationDecision:
    """One compression-ladder evaluation (Story 28.6). ``declared`` is the
    policy-composed baseline; ``target`` is the escalated rung the supervisor
    should apply for this spend reading. ``observed``/``limit``/``threshold``
    are the threshold facts journaled alongside the decision."""

    observed: float
    limit: float
    threshold: float
    declared: str
    target: str

    @property
    def escalated(self) -> bool:
        return _aggressiveness_index(self.target) > _aggressiveness_index(self.declared)


def _aggressiveness_index(aggressiveness: str) -> int:
    try:
        return _CONTEXT_AGGRESSIVENESS_ORDER.index(aggressiveness)
    except ValueError:
        return _CONTEXT_AGGRESSIVENESS_ORDER.index("medium")


def evaluate_compression_ladder(
    observed: float,
    limit: float,
    *,
    threshold: float,
    declared_aggressiveness: str = "medium",
) -> CompressionEscalationDecision | None:
    """Pure: when ``observed/limit`` crosses ``threshold``, return the
    compression aggressiveness the supervisor should apply. ``None`` when
    spend is below the threshold (no escalation). Never touches model
    selection -- wire-layer aggressiveness only.

    Escalation is graduated across ``[threshold, 1)``: the first crossing
    bumps one rung above ``declared_aggressiveness`` (capped at ``high``);
    deeper pressure within the approaching zone continues stepping up until
    ``high`` is reached BEFORE ``evaluate_ceiling`` can return ``BREACHED``
    and the budget-stop ladder fires."""
    if isinstance(threshold, bool) or not isinstance(threshold, (int, float)):
        raise TypeError(f"threshold must be a number, got {threshold!r}")
    if not (threshold > 0) or threshold > 1.0 or not math.isfinite(threshold):
        raise ValueError(f"threshold must be in (0, 1], got {threshold!r}")
    if isinstance(limit, bool) or not isinstance(limit, (int, float)):
        raise TypeError(f"limit must be a number, got {limit!r}")
    if not (limit > 0) or not math.isfinite(limit):
        raise ValueError(f"limit must be positive and finite, got {limit!r}")

    ratio = observed / limit
    if ratio < threshold:
        return None

    declared = declared_aggressiveness if declared_aggressiveness in _CONTEXT_AGGRESSIVENESS_ORDER else "medium"
    declared_idx = _aggressiveness_index(declared)
    max_bump = len(_CONTEXT_AGGRESSIVENESS_ORDER) - 1 - declared_idx
    if max_bump <= 0:
        return None

    if ratio >= 1.0:
        target_idx = len(_CONTEXT_AGGRESSIVENESS_ORDER) - 1
    else:
        span = 1.0 - threshold
        progress = (ratio - threshold) / span if span > 0 else 1.0
        bump = min(int(progress * max_bump) + 1, max_bump)
        target_idx = declared_idx + bump

    target = _CONTEXT_AGGRESSIVENESS_ORDER[target_idx]
    if _aggressiveness_index(target) <= declared_idx:
        return None
    return CompressionEscalationDecision(
        observed=observed,
        limit=limit,
        threshold=threshold,
        declared=declared,
        target=target,
    )


# Story 28.6 (CAP-8 AC): compression escalation strictly precedes terminal
# budget-stop and idle-ladder actions. Lower rank = earlier on a tick.
# Tests assert this ordering; the supervisor's tick loop evaluates compression
# before ``_act_on_budget_transition`` and before the idle-ladder block.
ACTION_PRECEDENCE: Mapping[str, int] = {
    "compression-escalation": 10,
    "budget-warn": 20,
    "idle-nudge": 30,
    "idle-stop-and-retry": 40,
    "budget-stop": 50,
    "idle-defer": 60,
}


# =============================================================================
# Story 28.13 (CAP-15): external operator stop vs genuine failure / marshal
# ladder stop. Pure classification only — no I/O (same AD-20 discipline).
# =============================================================================

_MARSHAL_INITIATED_DETACH_REASONS: frozenset[str] = frozenset(
    {
        "idle-deferred",
        "idle-retry-failed",
        "escalation-paused",
    }
)

_MARSHAL_STOP_LOG_MARKERS: tuple[str, ...] = (
    "idle-defer",
    "idle-deferred",
    "idle-stop-and-retry",
    "budget-stop",
    "budget ceiling",
    "escalation-paused",
)


def is_marshal_initiated_stop(
    *,
    detach_reason: str | None = None,
    session_log: str | None = None,
) -> bool:
    """True when marshal's own idle/budget/escalation ladder ended the session."""
    if detach_reason is not None:
        if detach_reason in _MARSHAL_INITIATED_DETACH_REASONS:
            return True
        if detach_reason.startswith("budget-"):
            return True
    if session_log:
        lowered = session_log.lower()
        if any(marker in lowered for marker in _MARSHAL_STOP_LOG_MARKERS):
            return True
    return False


def resolve_terminal_session_verdict(
    *,
    session_alive: bool,
    git: DispatchGitFacts,
    verification_verdict: str | None,
    detach_reason: str | None = None,
    session_log: str | None = None,
    spec_relative_path: str | None = None,
) -> DispatchSessionVerdict:
    """Classify session outcome including operator-initiated external stops.

    ``spec_relative_path`` (Story 51.4, MARSHL-CAP-252) is the
    worktree-relative path of the story's own tracked spec file -- passed
    through to ``has_git_progress`` so a diff that collapses to just that
    file (a status flip, a revert-to-baseline plus ``blocked:``) is judged
    as no progress rather than live/stopped-externally work. Omitted by
    every caller not yet updated, which keeps their behavior unchanged.
    """
    from .dispatch_completion import (
        DispatchCompletionInput,
        DispatchSessionVerdict,
        has_git_progress,
        judge_dispatch_completion,
    )
    from .dispatch_verification import DispatchVerificationVerdict

    if session_alive:
        return judge_dispatch_completion(DispatchCompletionInput(session_alive=True, git=git))
    if git.branch_merged or git.story_merged_on_main:
        return DispatchSessionVerdict.COMPLETED
    if verification_verdict == DispatchVerificationVerdict.REFUSED.value and has_git_progress(
        git, spec_relative_path=spec_relative_path
    ):
        return DispatchSessionVerdict.FAILED
    if has_git_progress(git, spec_relative_path=spec_relative_path):
        if is_marshal_initiated_stop(detach_reason=detach_reason, session_log=session_log):
            return DispatchSessionVerdict.LIVE
        return DispatchSessionVerdict.STOPPED_EXTERNALLY
    return DispatchSessionVerdict.FAILED


def count_unified_diff_lines(patch: str) -> int:
    """Count added+removed lines in a unified diff (excludes file headers)."""
    total = 0
    for line in patch.splitlines():
        if line.startswith("+++") or line.startswith("---"):
            continue
        if line.startswith("+") or line.startswith("-"):
            total += 1
    return total
