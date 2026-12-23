"""Fleet-wide drain planning (Story 22.7, FR-193 CAP-7).

Pure functions only (AD-4): campaign-mode parsing, per-station backlog
derivation from an already-read ticket feed (marshal Story 139.26: the drain's
only feed), order overrides, and the per-cycle queue decision. Every impure
step -- reading a feed, judging a dispatch's liveness, launching a session, journaling a
cycle -- lives in ``cli/dispatch.py``.

This module owns NO dispatch, in-flight, verification, or landing logic: the
fleet mode composes ``cli/dispatch.py``'s already-shipped
``dispatch_once``/``station_in_flight_conflict``/
``cross_station_surface_overlap_advisories`` (Stories 22.1/22.2/22.5) and the
CAP-4 landing path a dispatched run's own supervisor already drives. It only
decides WHICH story a station should be handed next.
"""

from __future__ import annotations

import re
from collections.abc import Collection, Iterable, Mapping, Sequence
from dataclasses import dataclass, field
from enum import StrEnum
from pathlib import Path

from pyforge.core import planning_store
from pyforge.core.errors import PyforgeError

from .deferred_work import followup_review_id
from .dispatch import canonical_repo_root, find_declared_surface_overlaps
from .dispatch_harness_done import is_followup_review_spec, parse_spec_status
from .identity import (
    MalformedStoryKeyError,
    StoryKey,
    normalize,
    parse_ticket_key,
    render_feed_key,
    resolve_feed,
    sibling_key,
    station_name,
    unresolved_reference_finding,
)
from .model import Finding
from .promotion import SPEC_STATUS_DONE, SpecStatusReader, corroborated_merged_story_keys
from .spec_deps import (
    DEPS_FIELD_RE,
    STORY_HEADING_RE,
    UNRESOLVED_STATUS,
    ParsedDeps,
    parse_deps_field,
    ready_backlog,
    story_transitively_depends_on,
    ticket_needs,
    unmet_needs,
)

#: Journal kind for one fleet-drain cycle (intent/outcome pair).
KIND_FLEET_CYCLE = "dispatch-fleet-cycle"

#: A station row's payload key naming the follow-up review runs the cycle launched (Story 73.2, CAP-281);
#: written only when non-empty, so a drain with no follow-ups journals byte-identical rows.
FOLLOWUP_REVIEWS_PAYLOAD_KEY = "followup_reviews"

#: A station row's payload key naming each wave member's own outcome (Story 82.10); written only when the
#: station attempted more than one story, so a single-story row journals byte-identical to before.
MEMBERS_PAYLOAD_KEY = "members"

#: The campaign journal lives under the marshal station's own run store --
#: the Spec's "in-repo under ``pyforge-marshal``, never session-local
#: ``.cursor/``" subsumption target. A DEDICATED directory, never the
#: per-story ``dispatch-runs/`` tree: ``latest_dispatch_run_dir`` /
#: ``station_in_flight_conflict`` walk that tree expecting per-story launch
#: journals, and a campaign run mixed in there would shadow the marshal
#: station's own latest dispatch run for ``dispatch-attach``/``-resume``.
FLEET_JOURNAL_SLUG = "pyforge-marshal"
_FLEET_RUNS_DIRNAME = "fleet-drain-runs"

#: Optional, hand-maintained order overrides + skip policies -- the in-repo
#: analog of the interim runner's ``.cursor/pyforge-fleet-drain/queues.yaml``
#: ``order_overrides``/``skip_policies`` blocks. Absent by default: the
#: tracked ledgers ARE the queue, and story-key order is the default order.
QUEUE_CONFIG_FILENAME = "fleet-drain-queue.yaml"

#: Station slugs this mode drains -- derived from the projects tree, never a
#: hardcoded eight-tuple (the interim runner's ``STATIONS`` constant is
#: exactly the shape that omits the newest station).
STATION_SLUG_PREFIX = "pyforge-"

#: The one ledger status that means "not in the backlog any more".
DONE_STATUS = "done"
#: CAP-4 land-only refusal after a harness-done spec (Story 29.2). Not a
#: station-terminal derived block: the ledger often still says ``backlog``
#: until isolated promote, and treating 040 as BLOCKED exits ``drain_to_zero``.
HARNESS_DONE_ADVANCE_CODE = "MRS-DISP-040"


def is_harness_done_advance_reason(reason: str) -> bool:
    """True when a campaign-block reason is harness-done CAP-4 (MRS-DISP-040)."""
    return reason.startswith(HARNESS_DONE_ADVANCE_CODE)


#: Story 50.1 (CAP-244) Part B: a most-recent run that refused ITSELF because
#: the work was already merged. A plain sentinel, never an ``MRS-`` finding
#: code: nothing is refused here and no new code is registered -- the skip
#: still surfaces as ``MRS-DRAIN-004`` exactly the way harness-done does.
ALREADY_LANDED_ADVANCE_PREFIX = "already-landed"

#: Advance, never block: both families mean "this head cannot be worked, and
#: the station's remaining backlog must still dispatch".
ADVANCE_REASON_PREFIXES: tuple[str, ...] = (
    HARNESS_DONE_ADVANCE_CODE,
    ALREADY_LANDED_ADVANCE_PREFIX,
)


def is_advance_reason(reason: str) -> bool:
    """True when a campaign-block reason is an ADVANCE reason (Story 50.1).

    One test for both families so ``plan_station_queue`` keeps exactly one
    skip-under-every-mode branch rather than growing one per family.
    """
    return any(reason.startswith(prefix) for prefix in ADVANCE_REASON_PREFIXES)


def is_finalize_pending(
    *,
    supervisor_alive: bool,
    completion_journaled: bool,
    landing_complete: bool,
    story_on_backlog: bool,
) -> bool:
    """Is this station's most recent run still finalizing? (Story 50.1 Part A).

    The ~45 s window between a dispatch session exiting and
    ``dispatch_land_finalize`` promoting the tracked ledger is neither
    "live" (``resolve_dispatch_session_verdict`` reads ``session_pid``
    only) nor "done" (the ledger still says ``backlog``). Read as either,
    the campaign re-dispatches the story it just landed or blocks the
    station on a ``failed`` verdict. Read as IN FLIGHT, it simply chains the
    next ready story on the following cycle.

    Both clauses require ``story_on_backlog``, and clause (a) requires a
    LIVE supervisor, so this is self-limiting by construction: a supervisor
    that dies without journaling completion is not pending, and ledger
    promotion ends the condition on the very next cycle.
    """
    if not story_on_backlog:
        return False
    if landing_complete:
        # (b) dispatch-land journaled a successful CAP-4 outcome, but the
        # tracked ledger has not moved yet -- finalize is mid-flight.
        return True
    # (a) the supervisor is alive and has not journaled dispatch-completion.
    return supervisor_alive and not completion_journaled


#: Merged-evidence phrases a self-refusing session leaves in its own log.
_MERGED_EVIDENCE_PHRASES: tuple[str, ...] = (
    "already merged",
    "already landed",
    "already_landed",
    # bmad-build-auto's HALT wording when it finds the spec already done.
    "follow-up not recommended",
    # What the build session reports in auto mode for a ticket that is already `done` (marshal Story 141.1).
    "ticket is already done",
    "ticket is already `done`",
)

#: ``/pull/<n>`` or ``#<n>`` -- only counted on a line that also says "merged".
_PR_REFERENCE_RE = re.compile(r"/pull/\d+|#\d+")


def is_already_landed_self_refusal(*, changed_path_count: int, session_log: str | None) -> bool:
    """Did this failed dispatch refuse itself over already-merged work? (50.1).

    Two independent facts must agree: the campaign's OWN git observation
    that the session changed nothing (``changed_path_count == 0``), and
    merged evidence in the session log. The session is never believed about
    whether it *succeeded* -- git remains the sole authority for merged
    facts (Epic 50 HARD boundary). This only decides whether the CAMPAIGN
    halts a station or steps past a head it has independent reason to think
    is already landed.
    """
    if changed_path_count != 0:
        return False
    if not session_log:
        return False
    lowered = session_log.lower()
    if any(phrase in lowered for phrase in _MERGED_EVIDENCE_PHRASES):
        return True
    return any("merged" in line and _PR_REFERENCE_RE.search(line) for line in lowered.splitlines())


class FleetCampaignMode(StrEnum):
    """The three named campaign modes (CAP-7 / fleet-drain-playbook.md)."""

    DRAIN_TO_ZERO = "drain_to_zero"
    LEAVE_ONE = "leave_one"
    SKIP_ON_BLOCKED = "skip_on_blocked"


CAMPAIGN_MODES: tuple[str, ...] = tuple(mode.value for mode in FleetCampaignMode)


class InvalidCampaignModeError(PyforgeError, ValueError):
    """Raised for a missing or unrecognized ``--mode`` -- never defaulted."""


def parse_campaign_mode(raw: str | None) -> FleetCampaignMode:
    """The sole campaign-mode parser.

    A missing mode is refused exactly as loudly as an unknown one: the I/O
    matrix's "never silently default to ``drain_to_zero``" is the whole point
    of this function existing instead of an ``argparse`` default.
    """
    named = ", ".join(CAMPAIGN_MODES)
    if raw is None or not str(raw).strip():
        raise InvalidCampaignModeError(
            f"campaign mode is required: pass --mode with one of {named} -- a fleet drain never defaults to a mode"
        )
    try:
        return FleetCampaignMode(str(raw).strip())
    except ValueError as exc:
        raise InvalidCampaignModeError(f"unknown campaign mode {raw!r}: expected one of {named}") from exc


class FleetBlockClass(StrEnum):
    """Whether a derived fleet block is infrastructure or story work (Story 34.3)."""

    ENVIRONMENT = "environment"
    STORY = "story"


@dataclass(frozen=True)
class StationBlockEvidence:
    """One derived block with its environment/story classification."""

    reason: str
    block_class: FleetBlockClass


class StationQueueOutcome(StrEnum):
    """What this cycle's queue walk decided for one station."""

    #: Zero non-``done`` story keys in the tracked ledger.
    DRAINED = "drained"
    #: A story is eligible; the caller dispatches it.
    DISPATCH = "dispatch"
    #: ``leave_one``: the configured tail is deliberately left untouched.
    LEFT_REMAINING = "left-remaining"
    #: The next story is blocked and the mode does not skip past it.
    BLOCKED = "blocked"
    #: Every remaining story was skipped under ``skip_on_blocked``.
    ALL_SKIPPED = "all-skipped"


class StationCycleStatus(StrEnum):
    """What actually happened to one station in one cycle."""

    DRAINED = "drained"
    LEFT_REMAINING = "left-remaining"
    BLOCKED = "blocked"
    ALL_SKIPPED = "all-skipped"
    LEDGER_UNREADABLE = "ledger-unreadable"
    DISPATCHED = "dispatched"
    #: A live in-flight story (CAP-2 facts) held the station's one slot.
    IN_FLIGHT = "in-flight"
    #: Dispatch was refused for a reason that is not liveness.
    REFUSED = "refused"
    #: A story was eligible, but the parallel wave held every candidate out
    #: (declared Deps not all done, or refused): nothing launched, nothing is
    #: in flight -- the status ``factory drain --plan`` reports as ``held``.
    HELD = "held"


#: Statuses from which this campaign can make no further progress on a
#: station. ``IN_FLIGHT``/``DISPATCHED`` are deliberately absent: those
#: stations are working, and the next cycle chains their next story once
#: merge-through-finalize advances the tracked ledger. ``HELD`` is terminal:
#: it only moves once a Dep lands outside this station's own drain, which a
#: supervisor tick cannot cause (another station still working keeps the
#: campaign going, and every cycle re-plans every station).
TERMINAL_STATION_STATUSES: frozenset[StationCycleStatus] = frozenset(
    {
        StationCycleStatus.DRAINED,
        StationCycleStatus.LEFT_REMAINING,
        StationCycleStatus.BLOCKED,
        StationCycleStatus.ALL_SKIPPED,
        StationCycleStatus.LEDGER_UNREADABLE,
        StationCycleStatus.HELD,
    }
)

#: The cycle status of a station whose queue walk dispatched nothing, one row
#: per outcome. ``DISPATCH`` has no twin -- "a story is eligible" is a decision,
#: not something that happened to the station -- and reaches this table only
#: when the parallel wave then held every candidate out.
_IDLE_STATION_STATUS: dict[StationQueueOutcome, StationCycleStatus] = {
    StationQueueOutcome.DRAINED: StationCycleStatus.DRAINED,
    StationQueueOutcome.LEFT_REMAINING: StationCycleStatus.LEFT_REMAINING,
    StationQueueOutcome.BLOCKED: StationCycleStatus.BLOCKED,
    StationQueueOutcome.ALL_SKIPPED: StationCycleStatus.ALL_SKIPPED,
    StationQueueOutcome.DISPATCH: StationCycleStatus.HELD,
}


def idle_station_status(outcome: StationQueueOutcome) -> StationCycleStatus:
    """What one station's cycle reports when its queue walk dispatched nothing (pure).

    Explicit per outcome, never ``StationCycleStatus(outcome.value)``: the two
    enums are not twins, and that lookup raised ``ValueError`` on ``DISPATCH``."""
    return _IDLE_STATION_STATUS[outcome]


@dataclass(frozen=True)
class StationQueuePlan:
    """One station's decision for one cycle (pure)."""

    slug: str
    backlog: tuple[str, ...]
    outcome: StationQueueOutcome
    next_story: str | None = None
    blocked_story: str | None = None
    blocked_reason: str | None = None
    skipped: tuple[tuple[str, str], ...] = ()


@dataclass(frozen=True)
class MissingSpecEscalation:
    """One station blocked on ``MRS-DISP-005`` with remaining backlog (28.19)."""

    story: str
    expected_spec_glob: str


@dataclass(frozen=True)
class FinalizeEscalation:
    """Supervisor finalize shell failed — operator must act in the worktree (28.24)."""

    story: str
    worktree_path: str


@dataclass(frozen=True)
class MemberOutcome:
    """One wave member's own outcome for one cycle (Story 82.10; journal payload shape).

    ``refuse_predicate`` is set only for a REFUSED member at a re-preflightable gate, computed from this member's
    own detail for this member's own story -- never the station's aggregate detail."""

    story: str
    status: StationCycleStatus
    detail: str | None = None
    refuse_predicate: dict[str, str] | None = None
    preserve_tag: str | None = None

    def to_payload(self) -> dict[str, object]:
        payload: dict[str, object] = {"story": self.story, "status": self.status.value, "detail": self.detail}
        if self.refuse_predicate is not None:
            payload["refuse_predicate"] = dict(self.refuse_predicate)
        if self.preserve_tag is not None:
            payload["preserve_tag"] = self.preserve_tag
        return payload


@dataclass(frozen=True)
class StationCycleResult:
    """One station's observed outcome for one cycle (journal payload shape)."""

    slug: str
    status: StationCycleStatus
    remaining: int
    story: str | None = None
    detail: str | None = None
    skipped: tuple[tuple[str, str], ...] = field(default=())
    refuse_predicate: dict[str, str] | None = None
    #: The follow-up review runs (Story 73.2, CAP-281) this cycle LAUNCHED for the station -- what the
    #: campaign journal's fleet-cycle entries carry so the per-campaign cap holds across every cycle.
    followup_reviews: tuple[str, ...] = field(default=())
    #: Every story the station attempted this cycle, each with its own status, detail and refuse predicate
    #: (Story 82.10); empty unless more than one story was attempted -- the aggregate fields above are then the
    #: one outcome. The next cycle's block rebuild reads these, so a refused member is never lost to a sibling.
    members: tuple[MemberOutcome, ...] = field(default=())
    preserve_tag: str | None = None

    def to_payload(self) -> dict[str, object]:
        payload: dict[str, object] = {
            "station": self.slug,
            "status": self.status.value,
            "remaining": self.remaining,
            "story": self.story,
            "detail": self.detail,
            "skipped": [{"story": s, "reason": r} for s, r in self.skipped],
        }
        if self.refuse_predicate is not None:
            payload["refuse_predicate"] = dict(self.refuse_predicate)
        if self.preserve_tag is not None:
            payload["preserve_tag"] = self.preserve_tag
        if self.followup_reviews:
            payload[FOLLOWUP_REVIEWS_PAYLOAD_KEY] = list(self.followup_reviews)
        if self.members:
            payload[MEMBERS_PAYLOAD_KEY] = [member.to_payload() for member in self.members]
        return payload


#: Story 87.5: fleet-cycle rows that hold, block or stop a story name its dispatch preserve tag.
FLEET_CYCLE_PRESERVE_STATUSES: frozenset[StationCycleStatus] = frozenset(
    {
        StationCycleStatus.BLOCKED,
        StationCycleStatus.HELD,
        StationCycleStatus.REFUSED,
    }
)


def fleet_station_slugs(slugs: Iterable[str]) -> tuple[str, ...]:
    """The pyforge stations among ``slugs``, in stable order (Story 22.7).

    Derived from ``core.dispatch.list_station_slugs``' live enumeration of
    ``_bmad-output/projects/``, never declared -- a ninth station joins the
    drain by existing, not by editing a tuple.
    """
    return tuple(sorted(s for s in slugs if s.startswith(STATION_SLUG_PREFIX)))


def fleet_runs_dir(repo_root: Path) -> Path:
    return (
        canonical_repo_root(repo_root)
        / "_bmad-output"
        / "projects"
        / FLEET_JOURNAL_SLUG
        / "implementation-artifacts"
        / _FLEET_RUNS_DIRNAME
    )


def fleet_run_dir(repo_root: Path, run_id: str) -> Path:
    return fleet_runs_dir(repo_root) / run_id


def latest_fleet_campaign_run_id(repo_root: Path) -> str | None:
    """Most recent fleet-drain campaign id, or ``None`` when no campaigns exist."""
    runs = fleet_runs_dir(repo_root)
    if not runs.is_dir():
        return None
    candidates = sorted(entry.name for entry in runs.iterdir() if entry.is_dir() and entry.name != "campaign")
    return candidates[-1] if candidates else None


def fleet_cycle_lock_path(repo_root: Path) -> Path:
    """The FLEET-WIDE cycle-lock path (``FsPort.acquire_advisory_lock``
    locks a ``.lock`` sibling of this, never this path itself).

    Deliberately NOT scoped to a campaign id: the failure this serializes is
    two *different* campaigns racing on the same station, so a per-campaign
    lock would let exactly the case it exists to prevent straight through.
    """
    return fleet_runs_dir(repo_root) / "campaign"


def queue_config_path(repo_root: Path) -> Path:
    """The optional in-repo order-override / skip-policy file.

    Marshal Story 139.4: in marshal's initiative once the ticket tree holds it
    (``pyforge.core.planning_store.initiative_dir``); a checkout from before the
    move keeps the file in marshal's v6 planning folder."""
    root = canonical_repo_root(repo_root)
    initiative = planning_store.initiative_dir(root, FLEET_JOURNAL_SLUG)
    if initiative.is_dir():
        return initiative / QUEUE_CONFIG_FILENAME
    return root / "_bmad-output" / "projects" / FLEET_JOURNAL_SLUG / "planning-artifacts" / QUEUE_CONFIG_FILENAME


def normalize_station_slug(raw: str) -> str:
    """``steward`` and ``pyforge-steward`` both name the steward station."""
    text = str(raw).strip()
    return text if text.startswith(STATION_SLUG_PREFIX) else f"{STATION_SLUG_PREFIX}{text}"


# Story 28.12 (CAP-14): dependency-derived dispatch ordering. The grammar of a ``**Deps:**``
# field lives in ``spec_deps`` and nowhere else (MARSHL-CAP-152: one shared
# dependency helper): the gate and this queue order read a field through the same function, so a
# bare ``159.1`` and a prefixed ``S-159.1`` are one dependency in both.
ParsedStoryDeps = ParsedDeps


def _story_key_from_dep_num(epic: int, num: str) -> StoryKey | None:
    if num == "*":
        return None
    match = re.fullmatch(r"(\d+)([a-z]?)", num, re.I)
    if match is None:
        return None
    suffix = (match.group(2) or "").lower()
    return StoryKey(epic=epic, seq=int(match.group(1)), suffix=suffix)


def parse_epics_dependencies(epics_text: str, *, station: str | None = None) -> dict[StoryKey, ParsedStoryDeps]:
    """``{declaring_story: parsed_deps}`` from one epics-family document.

    ``station`` is the station that owns the document (``steward`` or ``pyforge-steward``): an id a
    ``**Deps:**`` field attributes to another station is that station's, not an edge of this queue.
    """
    headings = list(STORY_HEADING_RE.finditer(epics_text))
    out: dict[StoryKey, ParsedStoryDeps] = {}
    for index, match in enumerate(headings):
        block_end = headings[index + 1].start() if index + 1 < len(headings) else len(epics_text)
        block = epics_text[match.end() : block_end]
        declaring = _story_key_from_dep_num(int(match.group("pe")), match.group("pn"))
        if declaring is None:
            continue
        deps_match = DEPS_FIELD_RE.search(block)
        deps_text = deps_match.group(1).strip() if deps_match else ""
        out[declaring] = parse_deps_field(deps_text, station=station)
    return out


def parse_story_sequence(raw: str) -> tuple[str, ...]:
    """Split ``--stories``' comma-separated value into ordered raw entries
    (Story 22.11, FR-193 CAP-10).

    Blank segments (a trailing comma, doubled commas, surrounding
    whitespace) are dropped rather than becoming an empty-string key that
    fails ``normalize()`` with a confusing message.
    """
    return tuple(part.strip() for part in str(raw).split(",") if part.strip())


def unresolved_story_sequence_keys(stories: Sequence[str], backlog: Sequence[str]) -> tuple[str, ...]:
    """Which caller-supplied ``--stories`` entries are NOT eligible to
    dispatch (Story 22.11, FR-193 CAP-10).

    An entry is eligible when it normalizes to a ``StoryKey`` matching (by
    normalized identity, never raw string equality) some entry in the
    station's own not-yet-closed ``backlog`` -- its open tickets (marshal
    Story 139.26: the ticket tree is the drain's only feed). A malformed
    entry, an unknown key, or a key already closed are all "not eligible":
    closed keys are already absent from ``backlog``, so no separate
    done-check is needed. Empty return means every
    key is eligible -- the caller refuses BEFORE any worktree is
    provisioned when this is non-empty, never partway through the sequence.
    """
    backlog_keys: set[StoryKey] = set()
    for raw in backlog:
        try:
            backlog_keys.add(normalize(raw))
        except MalformedStoryKeyError:
            continue
    unresolved: list[str] = []
    for raw in stories:
        try:
            key = normalize(raw)
        except MalformedStoryKeyError:
            unresolved.append(raw)
            continue
        if key not in backlog_keys:
            unresolved.append(raw)
    return tuple(unresolved)


def explicit_story_backlog(statuses: Iterable[tuple[str, str]], stories: Sequence[str]) -> tuple[str, ...]:
    """The caller's own ``--stories`` sequence, filtered to not-yet-``done``
    (Story 22.11, FR-193 CAP-10) -- the effective backlog for a
    ``dispatch --stories`` campaign.

    Unlike ``ticket_backlog``'s override (which reorders the FULL startable
    backlog and leaves the untouched tail after it), this IS the entire
    effective backlog: only the caller's own keys, in the caller's own
    order, never the rest of the station's backlog. Re-derived every cycle
    from the LIVE ``statuses``, exactly as ``ticket_backlog`` is, so a key
    that lands mid-campaign naturally advances the head to the next one.
    """
    done: set[StoryKey] = set()
    for raw_key, raw_status in statuses:
        if not isinstance(raw_key, str):
            continue
        if str(raw_status).strip().lower() != DONE_STATUS:
            continue
        try:
            done.add(normalize(raw_key))
        except MalformedStoryKeyError:
            continue
    backlog: list[str] = []
    for raw in stories:
        try:
            key = normalize(raw)
        except MalformedStoryKeyError:
            continue
        if key in done:
            continue
        backlog.append(raw)
    return tuple(backlog)


def has_review_verify_cycle_evidence(
    *,
    verification_verdict: str | None,
    verification_failed_gate: str | None,
    completion_stop_reason: str | None,
) -> bool:
    """True when the last dispatch left review/verify-cycle evidence (Story 34.3)."""
    if verification_failed_gate:
        return True
    if verification_verdict in {"verified", "failed", "refused"}:
        return True
    if completion_stop_reason and "escalation" in completion_stop_reason.lower():
        return True
    return False


def classify_fleet_block(
    *,
    changed_path_count: int,
    has_review_verify_evidence: bool,
) -> FleetBlockClass:
    """Pure: environment when the session died before real story work began."""
    if changed_path_count == 0 and not has_review_verify_evidence:
        return FleetBlockClass.ENVIRONMENT
    return FleetBlockClass.STORY


# -- follow-up review scheduling (Story 73.2, MARSHL-CAP-281) ------------------------------
#
# A landed story whose tracked spec still reads ``followup_review_recommended: true`` leaves an open
# ``DW-FRR-<story>`` row in its station's deferred-work ledger (CAP-275). The drain's backlog never lists a
# ``done`` key, so nothing ran the review. The row is the gate (a closed or absent row is never dispatched),
# the spec on ``origin/main`` is the second condition, and a campaign queues at most
# ``dispatch.max_followup_reviews_per_campaign`` of them, newest landing first. Every function below is pure
# (AD-4): the reads that feed them live in ``cli/dispatch.py::plan_followup_reviews``.


@dataclass(frozen=True)
class FollowupCandidate:
    """An open follow-up review row whose story's spec still asks for the review (Story 73.2).

    ``slug`` is the owning station, ``key`` the story and ``row_id`` the ``DW-FRR-<story>`` row that gates it."""

    slug: str
    key: StoryKey
    row_id: str


@dataclass(frozen=True)
class StaleFollowupRow:
    """An open row that is NOT dispatched, and why (Story 73.2): its spec no longer qualifies."""

    slug: str
    row_id: str
    reason: str


@dataclass(frozen=True)
class FollowupSelection:
    """One campaign's follow-up decision (Story 73.2): ``selected`` queue now, ``waiting`` wait for a later
    campaign. Both are newest landing first."""

    selected: tuple[FollowupCandidate, ...] = ()
    waiting: tuple[FollowupCandidate, ...] = ()


def _stale_followup_reason(spec_text: str | None) -> str:
    """Why an open row's story spec is not a follow-up review (``spec_text`` is not one)."""
    if spec_text is None:
        return "its story's tracked spec cannot be read on origin/main"
    status = parse_spec_status(spec_text)
    if status != SPEC_STATUS_DONE:
        return f"its story's spec reads status {status!r} on origin/main, not 'done'"
    return "its story's spec no longer carries followup_review_recommended: true on origin/main"


def station_followup_queue(
    slug: str,
    row_keys: Iterable[StoryKey],
    spec_texts: Mapping[StoryKey, str | None],
) -> tuple[tuple[FollowupCandidate, ...], tuple[StaleFollowupRow, ...]]:
    """One station's follow-up candidates and stale rows (Story 73.2): ``(candidates, stale)``.

    ``row_keys`` is the story key of every OPEN ``DW-FRR`` row of the station's deferred-work ledger, in ledger
    order (``core.deferred_work.open_followup_review_story_keys``) -- the row gate: no row, no candidate, so a
    ``done`` spec with no row is never listed and a closed row never returns. ``spec_texts`` maps each key to its
    story spec as ``origin/main`` holds it (``None`` when unreadable). A row is a candidate only when that spec
    reads ``status: done`` with ``followup_review_recommended`` an explicit truthy (``is_followup_review_spec``,
    the pairing Story 29.2 and Story 73.1 use); every other open row is returned as stale, never dispatched."""
    candidates: list[FollowupCandidate] = []
    stale: list[StaleFollowupRow] = []
    for key in row_keys:
        row_id = followup_review_id(key)
        text = spec_texts.get(key)
        if text is not None and is_followup_review_spec(text):
            candidates.append(FollowupCandidate(slug=slug, key=key, row_id=row_id))
        else:
            stale.append(StaleFollowupRow(slug=slug, row_id=row_id, reason=_stale_followup_reason(text)))
    return tuple(candidates), tuple(stale)


def landing_positions(
    subjects: Sequence[str],
    template: str,
    slug: str,
    *,
    wanted: Collection[StoryKey],
    spec_status_for: SpecStatusReader,
) -> dict[StoryKey, int]:
    """The newest-first position of each ``wanted`` story's corroborated merge subject (Story 73.2).

    ``subjects`` is ``commit_subjects(ORIGIN_MAIN)``, newest first, so a smaller position is a newer landing. Each
    subject goes through ``promotion.corroborated_merged_story_keys`` one at a time (one subject in, at most one
    key out) -- the classifier a landing is judged by everywhere else, never a second one. A story with no
    corroborated subject is absent from the result. Stops once every wanted story has a position."""
    remaining = set(wanted)
    positions: dict[StoryKey, int] = {}
    for index, subject in enumerate(subjects):
        if not remaining:
            break
        for key in corroborated_merged_story_keys((subject,), template, slug, spec_status_for=spec_status_for):
            if key in remaining:
                positions[key] = index
                remaining.discard(key)
    return positions


def select_campaign_followups(
    candidates: Sequence[FollowupCandidate],
    positions: Mapping[tuple[str, StoryKey], int],
    *,
    cap: int,
    launched: Collection[tuple[str, StoryKey]] = (),
) -> FollowupSelection:
    """The campaign's follow-ups across every station's ``candidates`` (Story 73.2, operator ruling 2026-09-28).

    Newest landing first: ``positions`` maps ``(slug, key)`` to ``landing_positions``' value; a candidate with no
    position sorts after every matched one, in the order ``candidates`` arrived (ledger order, stations in order).
    ``launched`` is every ``(slug, key)`` the campaign's journal says it already launched: those stay queued while
    their row is open (a live one then reads in-flight, a failed one blocks, as any story's) and cost nothing, and
    ``cap`` minus how many were launched is the budget for new ones -- so the cap holds across every cycle of one
    campaign. ``cap`` ``0`` selects nothing new. The candidates beyond the budget are ``waiting`` for a later
    campaign."""
    ordered = sorted(
        enumerate(candidates),
        key=lambda pair: (
            (0, positions[(pair[1].slug, pair[1].key)]) if (pair[1].slug, pair[1].key) in positions else (1, pair[0])
        ),
    )
    already = frozenset(launched)
    budget = max(0, cap - len(already))
    selected: list[FollowupCandidate] = []
    waiting: list[FollowupCandidate] = []
    for _index, candidate in ordered:
        if (candidate.slug, candidate.key) in already:
            selected.append(candidate)
        elif budget > 0:
            selected.append(candidate)
            budget -= 1
        else:
            waiting.append(candidate)
    return FollowupSelection(selected=tuple(selected), waiting=tuple(waiting))


def followup_backlog_entries(
    candidates: Sequence[FollowupCandidate],
    statuses: Iterable[tuple[str, str]],
    backlog: Sequence[str],
) -> tuple[str, ...]:
    """The queue entry for each of one station's selected follow-ups, in ``candidates`` order (Story 73.2).

    The station ledger's own key for the story when its tracked ledger names it (what every other queue entry
    is), else the story's canonical feed key. A story the implementable ``backlog`` already carries is not queued
    a second time. Nothing here reads or changes a ledger status: the story stays ``done``."""
    ledger_keys: dict[StoryKey, str] = {}
    for raw_key, _raw_status in statuses:
        if not isinstance(raw_key, str):
            continue
        try:
            ledger_keys.setdefault(normalize(raw_key), raw_key)
        except MalformedStoryKeyError:
            continue
    queued: set[StoryKey] = set()
    for raw in backlog:
        try:
            queued.add(normalize(raw))
        except MalformedStoryKeyError:
            continue
    entries: list[str] = []
    for candidate in candidates:
        if candidate.key in queued:
            continue
        queued.add(candidate.key)
        entries.append(ledger_keys.get(candidate.key, render_feed_key(candidate.key)))
    return tuple(entries)


def followups_launched(station_rows: Iterable[object]) -> frozenset[tuple[str, StoryKey]]:
    """Every ``(slug, story)`` follow-up review the campaign's journalled station rows say it launched (Story 73.2).

    ``station_rows`` is the ``stations`` list of each fleet-cycle OUTCOME entry (``StationCycleResult.to_payload``
    rows); a row without ``followup_reviews``, a malformed row and an entry that does not normalize are skipped,
    never raised -- the journal is read the way ``_campaign_blocked_from_journal`` reads campaign blocks."""
    launched: set[tuple[str, StoryKey]] = set()
    for row in station_rows:
        if not isinstance(row, dict):
            continue
        slug = row.get("station")
        reviews = row.get(FOLLOWUP_REVIEWS_PAYLOAD_KEY)
        if not isinstance(slug, str) or not isinstance(reviews, list):
            continue
        for story in reviews:
            if not isinstance(story, str):
                continue
            try:
                launched.add((slug, normalize(story)))
            except MalformedStoryKeyError:
                continue
    return frozenset(launched)


def plan_station_queue(
    *,
    slug: str,
    backlog: Sequence[str],
    mode: FleetCampaignMode,
    leave_remaining: int = 1,
    blocked: Mapping[str, str] | None = None,
    block_classes: Mapping[str, FleetBlockClass] | None = None,
    retry_environment_blocks: bool = False,
    declared_skips: Mapping[str, str] | None = None,
) -> StationQueuePlan:
    """Decide this cycle's story for one station (pure).

    Two kinds of "not this story", deliberately NOT the same thing:

    * ``declared_skips`` -- the operator's own hand-authored instruction
      ("steward 12-7 needs a live OCP cluster"), the in-repo analog of the
      interim runner's ``skip_policies`` entries, every one of which carried
      ``action: skip_on_blocked``. A declared skip is honored under EVERY
      mode: the 2026-08-22/23 campaign ran ``mode: drain_to_zero`` WITH those
      seven steward skip policies, and skipping to 12-8 is exactly the
      outcome the hand ritual produced. Treating an explicit "don't try this
      one" as "halt the whole station" would make replaying that campaign
      impossible in its own mode.
    * ``blocked`` -- DERIVED evidence that a story may not be dispatched:
      CAP-2 git/process facts showing its last dispatch ended ``failed``, or
      a non-liveness refusal this campaign already recorded. Story 34.3
      classifies each derived block as ``environment`` (zero git progress and
      zero review/verify-cycle evidence) or ``story`` (everything else).
      ``skip_on_blocked`` steps past **environment** blocks only; genuine
      story failures still halt the station. ``retry_environment_blocks``
      applies the same environment-only skip under ``drain_to_zero`` /
      ``leave_one``.
    * ``MRS-DISP-040`` (harness-done, CAP-4 land-only) is recorded as a
      campaign block so the same story is never relaunched, but it is
      skipped under every mode the way a declared skip is: remaining
      implementable backlog must still dispatch. A real derived block
      (missing spec, CAP-2 failed) still stops ``drain_to_zero``.
    * ``ALREADY_LANDED_ADVANCE_PREFIX`` (Story 50.1 Part B) is the same
      shape one layer down: the head's most recent dispatch refused ITSELF
      over already-merged work (zero changed paths + merged evidence in its
      session log). Neither transient (re-dispatching it is the loop this
      story closes) nor terminal (the work is done) -- so it advances,
      through the same ``is_advance_reason`` test as ``MRS-DISP-040``.

    Neither kind is ever removed from the backlog or auto-retried -- both
    stay queued, reported by name, for a human.
    """
    ordered = tuple(backlog)
    blocked = dict(blocked or {})
    classes = dict(block_classes or {})
    declared = dict(declared_skips or {})
    if not ordered:
        return StationQueuePlan(slug=slug, backlog=ordered, outcome=StationQueueOutcome.DRAINED)
    if mode is FleetCampaignMode.LEAVE_ONE and len(ordered) <= max(0, leave_remaining):
        return StationQueuePlan(slug=slug, backlog=ordered, outcome=StationQueueOutcome.LEFT_REMAINING)
    skipped: list[tuple[str, str]] = []
    for story in ordered:
        declared_reason = declared.get(story)
        if declared_reason is not None:
            skipped.append((story, declared_reason))
            continue
        reason = blocked.get(story)
        if reason is None:
            return StationQueuePlan(
                slug=slug,
                backlog=ordered,
                outcome=StationQueueOutcome.DISPATCH,
                next_story=story,
                skipped=tuple(skipped),
            )
        if is_advance_reason(reason):
            skipped.append((story, reason))
            continue
        block_class = classes.get(story, FleetBlockClass.STORY)
        environment_retry = block_class is FleetBlockClass.ENVIRONMENT and (
            mode is FleetCampaignMode.SKIP_ON_BLOCKED or retry_environment_blocks
        )
        if environment_retry:
            skipped.append((story, reason))
            continue
        return StationQueuePlan(
            slug=slug,
            backlog=ordered,
            outcome=StationQueueOutcome.BLOCKED,
            blocked_story=story,
            blocked_reason=reason,
            skipped=tuple(skipped),
        )
    return StationQueuePlan(
        slug=slug,
        backlog=ordered,
        outcome=StationQueueOutcome.ALL_SKIPPED,
        skipped=tuple(skipped),
    )


def campaign_complete(results: Iterable[StationCycleResult]) -> bool:
    """True when no station can make further progress in this campaign.

    This is the SUPERVISOR'S STOP SIGNAL -- "nothing more this campaign can
    do", not "everything drained". A station whose ledger will not read, or
    whose head story is blocked or held out of the wave, is terminal *for this
    campaign* precisely because marshal cannot fix it by ticking again; ``unresolved_stations``
    below is what keeps that honest in the operator's report.

    An empty fleet counts as complete (nothing to drain). A station that was
    dispatched or is in flight is progress, so the campaign continues.
    """
    return all(result.status in TERMINAL_STATION_STATUSES for result in results)


def unresolved_stations(
    results: Iterable[StationCycleResult],
) -> tuple[StationCycleResult, ...]:
    """Terminal-but-NOT-drained stations -- what "complete" does not cover.

    ``campaign_complete`` answers "can this campaign still act?", which is
    the right signal for the supervisor and the wrong one to hand an
    operator on its own: a fleet whose last unread ledger went terminal
    reports complete while real backlog goes unattended. Every station here
    still has work, and every one of them is already named by its own
    ``MRS-DRAIN-003``/``-004``/``-005``/``-016`` finding.
    """
    return tuple(
        result
        for result in results
        if result.status in TERMINAL_STATION_STATUSES and result.status is not StationCycleStatus.DRAINED
    )


@dataclass(frozen=True)
class WaveRefused:
    """One story refused from a parallel wave batch (Story 28.16, CAP-3)."""

    story: str
    reason: str
    overlap_with: str | None = None
    paths: tuple[str, ...] = ()


@dataclass(frozen=True)
class WaveBatch:
    """Up to ``cap`` ready stories with pairwise disjoint surfaces (CAP-1)."""

    wave_id: str
    members: tuple[str, ...]
    refused: tuple[WaveRefused, ...] = ()
    max_parallel: int = 1


def _surface_known(surface: tuple[str, ...] | None) -> bool:
    """``None`` means unknown/undeclared -- never fan out (CAP-5)."""
    return surface is not None


def _pairwise_disjoint(left: tuple[str, ...] | None, right: tuple[str, ...] | None) -> bool:
    if left is None or right is None:
        return False
    return not find_declared_surface_overlaps(left, right)


def build_wave_batch(
    *,
    wave_id: str,
    ready: Sequence[str],
    cap: int,
    surfaces: Mapping[str, tuple[str, ...] | None],
    deps_graph: Mapping[str, tuple[StoryKey, ...]] | None = None,
) -> WaveBatch:
    """Select up to ``cap`` pairwise-disjoint ready stories (Story 28.16).

    ``surfaces`` maps feed story key -> effective frozen surface tuple, or
    ``None`` when unknown. Stories with unknown surfaces are skipped for
    batching (conservative default, CAP-5). ``batch_deps`` holds story keys
    already chosen in this batch -- a candidate that transitively depends on
    any batch member is refused with reason ``dep-unmet``.
    """
    if cap <= 1:
        if not ready:
            return WaveBatch(wave_id=wave_id, members=(), max_parallel=cap)
        return WaveBatch(wave_id=wave_id, members=(ready[0],), max_parallel=cap)
    members: list[str] = []
    refused: list[WaveRefused] = []
    for story in ready:
        if len(members) >= cap:
            refused.append(WaveRefused(story=story, reason="cap"))
            continue
        surface = surfaces.get(story)
        if not _surface_known(surface):
            refused.append(WaveRefused(story=story, reason="unknown-surface"))
            continue
        blocked = False
        for member in members:
            member_surface = surfaces.get(member)
            if deps_graph is not None and story_transitively_depends_on(story, member, deps_graph):
                refused.append(WaveRefused(story=story, reason="dep-unmet"))
                blocked = True
                break
            if not _pairwise_disjoint(surface, member_surface):
                overlap = find_declared_surface_overlaps(surface, member_surface)
                paths = tuple(f"{left} ∩ {right}" for left, right in overlap)
                refused.append(
                    WaveRefused(
                        story=story,
                        reason="surface-overlap",
                        overlap_with=member,
                        paths=paths,
                    )
                )
                blocked = True
                break
        if blocked:
            continue
        members.append(story)
    return WaveBatch(
        wave_id=wave_id,
        members=tuple(members),
        refused=tuple(refused),
        max_parallel=cap,
    )


def ordered_ready_backlog(
    backlog: Sequence[str],
    statuses: Iterable[tuple[str, str]],
    graph: Mapping[str, tuple[StoryKey, ...]],
) -> tuple[str, ...]:
    """Ready-set among ``backlog``, preserving backlog order (28.12 tie-break)."""
    return ready_backlog(backlog, statuses, graph)


def render_cycle_summary(results: Sequence[StationCycleResult]) -> str:
    """One line per station -- the marshal-native replacement for the interim
    runner's hand-maintained ``STATUS.md`` snapshot."""
    lines: list[str] = []
    for result in results:
        story = result.story or "—"
        lines.append(f"  {result.slug:<18} {result.status.value:<18} remaining={result.remaining:<4} story={story}")
    return "\n".join(lines)


# --- the ticket feed (marshal Story 139.4, MARSHL-CAP-307) --------------------------------------------
#
# After the move a station's stories are the tickets of its initiative. ``cli/dispatch.py`` reads them through
# ``pyforge.core.ticket_tree`` (``status`` and ``next_tickets`` run the tree's own script; ``read_statuses`` and
# ``v6_keys`` read without a process) and hands the payloads here; this section only decides. What the script
# judges stays the script's (which ticket is ready, in which build order); marshal narrows it in one way: a
# prerequisite is met only when it is ``done``, since a ``built`` or ``in-review`` ticket has not landed on
# ``origin/main``, where a dispatch worktree is cut (operator ruling 2026-12-07 (aw); Epic 139's HARD boundary).

#: Statuses of a ticket an explicit ``--stories`` sequence may not start (the ticket tree's, beside the ledger's).
TICKET_CLOSED_STATUSES = frozenset({DONE_STATUS, "built", "in-review", "review", "dropped", "blocked"})


@dataclass(frozen=True)
class TicketDeclaration:
    """What a ticket's story file declares in its frontmatter (operator ruling 2026-12-07 (ag)): its ``surface``
    (``None`` when it declares none, or has no story file yet) and its ``difficulty``."""

    surface: tuple[str, ...] | None
    difficulty: str | None


@dataclass(frozen=True)
class TicketFeed:
    """One station's story feed, read from its initiative. Facts only.

    ``statuses`` is ``(reference, status)`` for every ticket whose reference is a story key, in the script's order
    (the plan's status, else the board state). ``startable`` is the script's ``ready_to_start`` in its build order,
    narrowed to tickets whose every prerequisite is ``done`` and whose story file declares a ``surface``; ``held``
    names each ready ticket a prerequisite that is not ``done`` holds back, with those prerequisites;
    ``no_surface`` each ready ticket that declares no surface (named, never started); ``ready_to_refine`` the
    script's own group. ``deps_graph`` maps each ticket's feed key to its ticket prerequisites (an epic gate is not a
    story). ``total`` is AD-38's ``M``: the reader's rows, counted before any key is parsed; ``findings`` holds one
    ``MRS-IDENT-001`` for every record the two reads do not share and every reference that is no story key.

    Marshal Story 139.5 (MARSHL-CAP-308): ``needs_held`` names each ready ticket a ``needs:`` line holds
    back, with each ``(target, status)`` not ``done`` (``UNRESOLVED_STATUS`` for a line that names no ticket, which is
    also an ``MRS-IDENT-001`` in ``findings``); each such ticket is in ``held`` too, its target written
    ``<target> (<status>)``."""

    station: str
    total: int
    statuses: tuple[tuple[str, str], ...]
    startable: tuple[str, ...]
    held: tuple[tuple[str, tuple[str, ...]], ...]
    ready_to_refine: tuple[str, ...]
    no_surface: tuple[str, ...]
    declarations: Mapping[str, TicketDeclaration]
    deps_graph: Mapping[str, tuple[StoryKey, ...]]
    v6_keys: Mapping[str, str]
    findings: tuple[Finding, ...]
    needs_held: tuple[tuple[str, tuple[tuple[str, str], ...]], ...] = ()


def _ticket_needs_unmet(
    station: str,
    ref: str,
    notes: Sequence[str],
    station_statuses: Mapping[str, Mapping[str, str]],
    findings: list[Finding],
) -> tuple[tuple[str, str], ...]:
    """``(target, status)`` for each ``needs:`` line of the ticket ``station:ref`` whose target is not ``done``
    (marshal Story 139.5). A line that names no ticket -- no ``<station>:<epic>.<entry>``, a station no initiative
    answers, or a reference its initiative lacks -- is unresolved: never met, and one ``MRS-IDENT-001`` naming it."""
    own = f"{station_name(station)}:{ref}"
    needs, unreadable = ticket_needs(notes)
    unmet: list[tuple[str, str]] = []
    for line in unreadable:
        findings.append(
            unresolved_reference_finding(line, f"a `needs:` line of {own} that names no <station>:<epic>.<entry>")
        )
        unmet.append((line, UNRESOLVED_STATUS))
    for need, status in unmet_needs(needs, station_statuses):
        if status == UNRESOLVED_STATUS:
            why = (
                f"{need.station}'s initiative holds no ticket {need.reference}"
                if station_statuses.get(need.station)
                else f"no initiative of the program is station {need.station!r} (or it holds no ticket)"
            )
            findings.append(unresolved_reference_finding(need.target, f"the `needs:` line of {own}: {why}"))
        unmet.append((need.target, status))
    return tuple(unmet)


def _ticket_status(row: Mapping[str, object]) -> str:
    """A script row's status: the plan's (or story file's) ``status``, else its board ``state``."""
    status = row.get("status") or row.get("state") or ""
    return str(status).strip().lower()


def _ticket_rows(payload: Mapping[str, object], group: str) -> list[Mapping[str, object]]:
    rows = payload.get(group)
    return [row for row in rows if isinstance(row, Mapping)] if isinstance(rows, list) else []


def _ticket_prerequisites(
    key: StoryKey, after: object
) -> tuple[tuple[StoryKey, ...], tuple[str, ...], tuple[str, ...]]:
    """``(ticket prerequisites, epic gates, unreadable values)`` of one row's ``after``: a sibling's id, an
    ``<epic>.<entry>`` reference of the same initiative, or an epic's slug."""
    tickets: list[StoryKey] = []
    epics: list[str] = []
    unreadable: list[str] = []
    for value in after if isinstance(after, list) else []:
        try:
            if isinstance(value, str) and "." in value:
                tickets.append(normalize(value))
            elif isinstance(value, int) or (isinstance(value, str) and value[:1].isdigit()):
                tickets.append(sibling_key(key, value))
            elif isinstance(value, str) and value:
                epics.append(value)
            else:
                unreadable.append(repr(value))
        except MalformedStoryKeyError:
            unreadable.append(repr(value))
    return tuple(tickets), tuple(epics), tuple(unreadable)


def build_ticket_feed(
    *,
    station: str,
    status_payload: Mapping[str, object],
    next_payload: Mapping[str, object],
    reader_refs: Sequence[str],
    v6_keys: Mapping[str, str],
    declarations: Mapping[str, TicketDeclaration],
    needs: Mapping[str, Sequence[str]] | None = None,
    station_statuses: Mapping[str, Mapping[str, str]] | None = None,
) -> TicketFeed:
    """The station's ``TicketFeed`` from the script's ``status`` and ``next`` payloads, the reader's references
    (``read_statuses``), its ``v6_keys`` and the declarations of the ready tickets' story files. Pure.

    Marshal Story 139.5: ``needs`` maps a ready ticket's reference to its entry's ``notes`` and ``station_statuses``
    each station's short name to its references and statuses (``read_statuses`` of each initiative a ``needs:`` line
    names); a ready ticket whose ``needs:`` target is not ``done`` is held, never started."""
    rows = _ticket_rows(status_payload, "tickets")
    raw_refs = [str(row.get("ref")) for row in rows]
    findings: list[Finding] = list(resolve_feed(raw_refs).findings)
    script_refs = set(raw_refs)
    reader = list(reader_refs)
    for ref in reader:
        if ref not in script_refs:
            findings.append(unresolved_reference_finding(ref, f"in {station}'s tickets.toml, not in the script's rows"))
    reader_set = set(reader)
    for ref in raw_refs:
        if ref not in reader_set:
            findings.append(unresolved_reference_finding(ref, f"in the script's rows, not in {station}'s reader rows"))

    keys: dict[str, StoryKey] = {}
    statuses: list[tuple[str, str]] = []
    for row, ref in zip(rows, raw_refs, strict=True):
        try:
            keys[ref] = normalize(ref)
        except MalformedStoryKeyError:
            continue
        statuses.append((ref, _ticket_status(row)))
    done = {keys[ref] for ref, status in statuses if status == DONE_STATUS}
    epic_status = {
        str(epic.get("slug")): str(epic.get("status") or "")
        for epic in _ticket_rows(status_payload, "epics")
        if epic.get("slug")
    }
    deps_graph: dict[str, tuple[StoryKey, ...]] = {}
    gates: dict[str, tuple[str, ...]] = {}
    for row, ref in zip(rows, raw_refs, strict=True):
        if ref not in keys:
            continue
        prerequisites, epic_gates, unreadable = _ticket_prerequisites(keys[ref], row.get("after"))
        deps_graph[render_feed_key(keys[ref])] = prerequisites
        gates[ref] = epic_gates
        for value in unreadable:
            findings.append(
                unresolved_reference_finding(value, f"a prerequisite of {station}:{ref} that is no reference")
            )

    startable: list[str] = []
    held: list[tuple[str, tuple[str, ...]]] = []
    needs_held: list[tuple[str, tuple[tuple[str, str], ...]]] = []
    no_surface: list[str] = []
    for row in _ticket_rows(next_payload, "ready_to_start"):
        ref = str(row.get("ref"))
        key = keys.get(ref)
        if key is None:
            continue
        unmet = tuple(render_feed_key(dep) for dep in deps_graph[render_feed_key(key)] if dep not in done)
        unmet += tuple(gate for gate in gates.get(ref, ()) if epic_status.get(gate) != DONE_STATUS)
        waiting = _ticket_needs_unmet(station, ref, (needs or {}).get(ref, ()), station_statuses or {}, findings)
        if waiting:
            needs_held.append((ref, waiting))
            unmet += tuple(f"{target} ({status})" for target, status in waiting)
        if unmet:
            held.append((ref, unmet))
            continue
        declaration = declarations.get(ref)
        if declaration is None or declaration.surface is None:
            no_surface.append(ref)
            continue
        startable.append(ref)
    refine = tuple(str(row.get("ref")) for row in _ticket_rows(next_payload, "ready_to_refine"))
    return TicketFeed(
        station=station,
        total=len(reader),
        statuses=tuple(statuses),
        startable=tuple(startable),
        held=tuple(held),
        ready_to_refine=refine,
        no_surface=tuple(no_surface),
        declarations=dict(declarations),
        deps_graph=deps_graph,
        v6_keys=dict(v6_keys),
        findings=tuple(findings),
        needs_held=tuple(needs_held),
    )


def ticket_backlog(startable: Sequence[str], override: Sequence[str] | None) -> tuple[str, ...]:
    """The drain's order on the ticket feed: the ``order_overrides`` references present in ``startable`` first, in
    the list's order and once each, then the rest in the script's build order (never re-sorted by key)."""
    lead = [ref for ref in dict.fromkeys(override or ()) if ref in startable]
    return tuple(lead + [ref for ref in startable if ref not in lead])


def resolve_queue_key(station: str, raw: str, v6_keys: Mapping[str, str]) -> str:
    """The reference a queue-file key names in ``station``'s initiative: a ``v6_key`` the initiative holds, or the
    new form ``<station>:<epic>.<entry>`` naming this station. Anything else raises ``MalformedStoryKeyError``,
    never a guess from a key's numeric prefix."""
    if raw in v6_keys:
        return v6_keys[raw]
    own = station_name(station)
    try:
        named = parse_ticket_key(raw)
    except MalformedStoryKeyError as exc:
        raise MalformedStoryKeyError(
            f"{raw!r} is neither a v6_key of {own}'s initiative nor <station>:<epic>.<entry>"
        ) from exc
    if named.station != own:
        raise MalformedStoryKeyError(f"{raw!r} names station {named.station!r}, not {own!r}")
    return render_feed_key(named.key)


def resolve_queue_keys(
    station: str, keys: Sequence[str] | None, v6_keys: Mapping[str, str]
) -> tuple[tuple[str, ...], tuple[Finding, ...]]:
    """``resolve_queue_key`` over an ``order_overrides`` list: the references in order, and one ``MRS-IDENT-001``
    for each key that resolves to nothing."""
    refs: list[str] = []
    findings: list[Finding] = []
    for raw in keys or ():
        try:
            refs.append(resolve_queue_key(station, raw, v6_keys))
        except MalformedStoryKeyError as exc:
            findings.append(unresolved_reference_finding(raw, f"fleet-drain-queue.yaml: {exc}"))
    return tuple(refs), tuple(findings)


def resolve_station_skips(
    station: str, skips: Mapping[str, str], v6_keys: Mapping[str, str]
) -> tuple[dict[str, str], tuple[Finding, ...]]:
    """A station's ``skip_policies`` keyed by reference, and one ``MRS-IDENT-001`` for each key that resolves to
    nothing (that skip then skips nothing, and says so)."""
    resolved: dict[str, str] = {}
    findings: list[Finding] = []
    for raw, reason in skips.items():
        try:
            resolved[resolve_queue_key(station, raw, v6_keys)] = reason
        except MalformedStoryKeyError as exc:
            findings.append(unresolved_reference_finding(raw, f"fleet-drain-queue.yaml skip_policies: {exc}"))
    return resolved, tuple(findings)
