"""Harness-done relaunch gate (Story 29.2, SPEC CAP-11 marshal half).

After the session harness exits ``done``, fleet drain must not start another
build session. The next step is CAP-4 land only. Pure functions: parse
the worktree spec's frontmatter facts and shape the operator message. I/O
and landing stay in ``cli/dispatch.py`` / ``dispatch_land.py``.

Story 51.8 (CAP-256, review pass 1): a leading HTML-comment provenance
banner (``_skip_leading_banner``, mirroring ``core/promotion.py``,
``core/spec_surface.py``, and ``core/spec_low_risk.py``'s identical helper)
is skipped before the fence check, so a promoted, banner-topped tracked
spec's ``status:``/``followup_review_recommended:`` are no longer misread as
absent by the ``lines[0] == "---"`` check -- reached via
``cli/dispatch.py``'s harness-done relaunch gate, a real caller reading the
same tracked spec family this parser's siblings already guard against this
bug.

Marshal Story 142.1 (MARSHL-CAP-314): a BMAD v7.3.0 build writes neither
``## Auto Run Result`` nor ``## Review Triage Log`` into its ``<stem>-result.md``,
or into the plan it updates where the Story has one
(``.agents/skills/bmad-agent-dev/references/finalize.md``). A blocked stop is the
``blocked_reason`` beside ``status: blocked``; a review is the ``review`` key (the
level that ran) and the ``## Review`` section. v7.3.0 defines no verdict words for
that section, so one line form alone is a verdict there and the section must end
with it (``last_review_verdict``), as ``_bmad/custom/bmad-agent-dev.toml`` tells a
build. A markdown parser says where the section, its text and its code stand
(marshal Story 142.5). A file with no ``review`` key is not read for a verdict. The
old headings are still read where a file carries them, and a ``blocked_reason`` is
taken before an ``## Auto Run Result`` (marshal Story 142.6).
"""

from __future__ import annotations

import ast
import re
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from itertools import takewhile, zip_longest
from pathlib import PurePath

import yaml
from markdown_it import MarkdownIt
from markdown_it.tree import SyntaxTreeNode

from . import ticket_status
from .dispatch_landing import DispatchLandingVerdict

_FRONTMATTER_DELIMITER = "---"
_STATUS_KEY = "status:"
_FOLLOWUP_KEY = "followup_review_recommended:"
_LANDING_REVIEW_KEY = "landing_review:"
_BLOCKING_CONDITION_KEY = "blocking_condition:"
#: Marshal Story 139.2: the reason v7's `tickets.py mark --blocked` writes into a plan's frontmatter.
_BLOCKED_REASON_KEY = "blocked_reason:"
#: Marshal Story 139.2: the status v7's build ends at; marshal's verification and landing take it from there. The
#: spelling is the status table's (Story 139.11, ``core/ticket_status.py``); this name stays for its importers.
BUILT_STATUS = ticket_status.BUILT
_BASELINE_REVISION_KEY = "baseline_revision:"
#: Marshal Story 142.1: the review level a v7.3.0 build ran (``none``, ``low``, ``medium``, ``high`` or a team's own).
_REVIEW_LEVEL_KEY = "review:"
_BARE_TOKEN_RE = re.compile(r"^[A-Za-z0-9_-]+$")
_TRUTHY = frozenset({"true", "yes", "1"})

# Story 51.4: the "Blocking condition:" body-line convention is not
# universal -- some specs only carry the frontmatter scalar above, others
# only a body line (optionally bold-wrapping the value, never the label).
_BLOCKING_CONDITION_BODY_RE = re.compile(r"(?im)^blocking condition:\s*(.+)$")

# Story 51.11: mirrors ``supervisor/intent_gap_preserve.py``'s own
# ``_AUTO_RUN_HEADING_RE`` -- a different module, same heading convention.
_AUTO_RUN_HEADING_RE = re.compile(r"^##\s+Auto Run Result\s*$", re.MULTILINE)

_BANNER_PREFIX = "<!--"
_BANNER_SUFFIX = "-->"


def _skip_leading_banner(text: str) -> str:
    """Skip a leading HTML-comment provenance banner (Story 50.5/51.8,
    CAP-248/CAP-256) -- see ``core.promotion``'s identical helper for the
    full rationale: a recovered or minted tracked spec may carry a
    ``<!-- ... -->`` banner ABOVE its frontmatter fence instead of below
    it, and this parser's ``lines[0] == "---"`` check must not read that
    as "no frontmatter at all". Tolerates a leading BOM, blank lines, or
    spaces before the banner's opening marker -- the banner need not sit
    at literal text offset 0. Returns ``text`` unchanged when no banner is
    found there, or when the marker is never closed."""
    stripped = text.lstrip("\ufeff \t\r\n")
    if not stripped.startswith(_BANNER_PREFIX):
        return text
    end = stripped.find(_BANNER_SUFFIX, len(_BANNER_PREFIX))
    if end == -1:
        return text
    return stripped[end + len(_BANNER_SUFFIX) :].lstrip()


def _strip_trailing_comment(raw: str) -> str:
    in_single = False
    in_double = False
    for index, char in enumerate(raw):
        if char == "'" and not in_double:
            in_single = not in_single
        elif char == '"' and not in_single:
            in_double = not in_double
        elif char == "#" and not in_single and not in_double:
            if index == 0 or raw[index - 1].isspace():
                return raw[:index].rstrip()
    return raw


def _frontmatter_lines(text: str) -> list[str]:
    """The lines of the first ``---`` frontmatter block; none when the text does not open with a closed one."""
    if not isinstance(text, str):
        raise TypeError(f"text must be a str, got {text!r}")
    lines = _skip_leading_banner(text).splitlines()
    if not lines or lines[0].strip() != _FRONTMATTER_DELIMITER:
        return []
    for index, line in enumerate(lines[1:], start=1):
        if line.strip() == _FRONTMATTER_DELIMITER:
            return lines[1:index]
    return []


def _frontmatter_scalar(text: str, key: str) -> str | None:
    """Read one inline YAML scalar from the first ``---`` frontmatter block."""
    for line in _frontmatter_lines(text):
        stripped = line.strip()
        if not stripped.startswith(key):
            continue
        raw = _strip_trailing_comment(stripped[len(key) :].strip()).strip()
        if raw == "":
            return None
        try:
            value = ast.literal_eval(raw)
        except ValueError, SyntaxError, TypeError, MemoryError, RecursionError:
            return raw if _BARE_TOKEN_RE.fullmatch(raw) else None
        if isinstance(value, bool):
            return "true" if value else "false"
        if isinstance(value, str) and value != "":
            return value
        if isinstance(value, int) and not isinstance(value, bool):
            return str(value)
        return None
    return None


def _frontmatter_text(text: str, key: str) -> str | None:
    """The text of a top-level frontmatter ``key`` as YAML reads it (marshal Story 142.1), its lines joined into one:
    quoted, plain, or a block of indented lines. ``None`` when the key is absent, and ``""`` when it is empty or YAML's
    null. A value YAML cannot give, such as a plain sentence with a colon and a blank in it, is read as written."""
    name = key.removesuffix(":")
    opening = re.compile(rf"""(["']?){re.escape(name)}\1\s*:""")
    lines = _frontmatter_lines(text)
    for index, line in enumerate(lines):
        if (opened := opening.match(line)) is None:
            continue
        block = list(takewhile(lambda below: not below.strip() or below[0].isspace(), lines[index + 1 :]))
        written = "\n".join([_strip_trailing_comment(line[opened.end() :].strip()), *block])
        try:
            value = yaml.safe_load("\n".join([line, *block]))[name]
        except yaml.YAMLError, ValueError, TypeError, LookupError, AttributeError, RecursionError:
            value = written
        if value is None:
            return ""
        words = value if isinstance(value, str) else written
        return " ".join(part.strip() for part in words.splitlines() if part.strip())
    return None


def parse_spec_status(text: str) -> str | None:
    """Story-spec ``status:`` token, or ``None`` when absent or unreadable."""
    value = _frontmatter_scalar(text, _STATUS_KEY)
    return value.lower() if value is not None else None


def followup_review_recommended(text: str) -> bool:
    """True only when ``followup_review_recommended`` is an explicit truthy.

    Missing, ``false``, or unreadable is not a follow-up — Story 29.1's
    halt rule. Marshal must not relaunch on the same facts.
    """
    value = _frontmatter_scalar(text, _FOLLOWUP_KEY)
    if value is None:
        return False
    return value.lower() in _TRUTHY


def blocks_harness_relaunch(status: str | None, followup: bool) -> bool:
    """True when a further build session must not start: a finished build -- a v6 story spec's ``done``, or a
    v7 plan's ``built`` (marshal Story 139.2, which v7's build ends at and never writes ``done`` past) -- whose
    follow-up flag does not ask for another review. Which statuses are a finished build is the status table's
    ``build_finished`` (Story 139.11); a status the table lacks is none."""
    found = ticket_status.row(status)
    return found is not None and found.build_finished and not followup


def plan_followup_review_requested(text: str, *, followup_pass_ran: bool) -> bool:
    """Marshal Story 139.2: a ``built`` plan is handed back for one more review only when its
    ``followup_review_recommended`` is literally ``true``; ``yes``, ``1`` or a missing flag is not.

    Marshal Story 139.9 (MARSHL-CAP-169, MARSHL-CAP-310): the one-follow-up rule is this gate's alone. v7's
    step 1 starts a fresh review for any ``built`` or ``done`` plan it is handed, so no session is handed one twice:
    once the follow-up review ran (``followup_pass_ran``, the ticket's latest journal entry), the next dispatch lands
    the plan whatever its flag reads."""
    return not followup_pass_ran and _frontmatter_scalar(text, _FOLLOWUP_KEY) == "true"


def _session_stopped(status: str | None) -> bool:
    """Story 83.7: refused-landing land-only applies only while the spec reads where a session stopped -- the
    status table's in-flight count (``in-progress``, ``in-review``; Story 139.11) -- not after an operator send-back
    to ``ready-for-dev``/``draft``."""
    found = ticket_status.row(status)
    return found is not None and found.count is ticket_status.Count.IN_FLIGHT


# Story 83.18: journaled on the launch INTENT when ``--hold-landing`` is set.
HOLD_LANDING_PAYLOAD_KEY = "hold_landing"


def parse_landing_review(text: str) -> str | None:
    """Story spec ``landing_review:`` token, or ``None`` when absent."""
    value = _frontmatter_scalar(text, _LANDING_REVIEW_KEY)
    return value.lower() if value is not None else None


def landing_review_requires_hold(text: str) -> bool:
    """True when the worktree spec declares ``landing_review: required``."""
    return parse_landing_review(text) == "required"


def landing_review_passed(text: str) -> bool:
    """True when the operator cleared the hold in spec (``landing_review: passed``)."""
    return parse_landing_review(text) == "passed"


def landing_review_permits_merge(*, spec_text: str, pr_ready_for_review: bool | None) -> bool:
    """True when a held story may merge on re-dispatch (Story 83.18).

    Either the spec reads ``passed`` or the forge reports the PR is no longer a draft
    (operator marked it ready on GitHub).
    """
    if landing_review_passed(spec_text):
        return True
    return pr_ready_for_review is True


def resolve_hold_dispatch_landing(
    *,
    spec_text: str,
    hold_landing_cli: bool,
    pr_ready_for_review: bool | None,
) -> bool:
    """True when this verified landing must stop at a draft PR (Story 83.18)."""
    if landing_review_permits_merge(spec_text=spec_text, pr_ready_for_review=pr_ready_for_review):
        return False
    if hold_landing_cli:
        return True
    return landing_review_requires_hold(spec_text)


def should_take_harness_done_land_only(
    status: str | None,
    followup: bool,
    *,
    latest_landing_verdict: str | None,
) -> bool:
    """True when single-story dispatch must take CAP-4 land-only (Story 29.2, 83.7, 83.18).

    Besides a harness-done worktree spec, a latest run that journaled a refused
    or ``held-for-review`` ``dispatch-land`` outcome finished its session —
    re-dispatch verifies and lands (or holds again) without launching
    a build session — but only while the worktree spec still reads
    ``in-progress`` or ``in-review``. A send-back to ``ready-for-dev`` or
    ``draft`` always launches a session."""
    if blocks_harness_relaunch(status, followup):
        return True
    if latest_landing_verdict not in {
        DispatchLandingVerdict.REFUSED.value,
        DispatchLandingVerdict.HELD_FOR_REVIEW.value,
    }:
        return False
    return _session_stopped(status)


def should_take_verification_refusal_land_only(
    status: str | None,
    followup: bool,
    *,
    completion_verdict: str | None,
    verification_verdict: str | None,
    verification_failed_gate: str | None,
    refusal_head_sha: str | None,
    current_head_sha: str | None,
) -> bool:
    """True when an operator-fixed branch should re-verify and land (Story 83.10).

    Applies only after independent verify refused on a finished session and the
    worktree head moved since that refusal. A send-back to ``ready-for-dev`` or
    ``draft`` still launches a session (same rule as Story 83.7)."""
    from .dispatch_retry import (
        is_dispatch_verification_refusal,
        verification_refusal_head_unchanged,
    )

    found = ticket_status.row(status)
    if found is not None and found.count is ticket_status.Count.NOT_STARTED:
        return False
    if not is_dispatch_verification_refusal(
        completion_verdict=completion_verdict,
        verification_verdict=verification_verdict,
        verification_failed_gate=verification_failed_gate,
    ):
        return False
    if verification_refusal_head_unchanged(
        refusal_head_sha=refusal_head_sha,
        current_head_sha=current_head_sha,
    ):
        return False
    if blocks_harness_relaunch(status, followup):
        return True
    return _session_stopped(status)


#: The launch INTENT payload key that marks a follow-up review run (Story 73.1, CAP-281).
FOLLOWUP_REVIEW_PAYLOAD_KEY = "followup_review"
#: The launch INTENT payload key that records ``origin/main``'s resolved tip at launch (Story 73.1, CAP-281).
LAUNCH_ORIGIN_MAIN_SHA_PAYLOAD_KEY = "launch_origin_main_sha"


@dataclass(frozen=True)
class FollowupReview:
    """The marker of a follow-up review run (Story 73.1, MARSHL-CAP-281): a launch on a
    story whose tracked spec already reads ``done`` with ``followup_review_recommended`` an explicit
    truthy (``is_followup_review_spec``). ``dw_id`` is the open ``DW-FRR-<story>`` row the review
    serves, ``None`` when the ledger holds none. ``launch_origin_main_sha`` is ``origin/main``'s tip at
    launch: the story's first landing is on ``origin/main`` before this run exists, so the run's own
    merge is whatever reaches ``origin/main`` *after* that tip (``core.dispatch_completion.merge_subject_ref``)
    -- never anything scoped to the run's ``baseline_head_sha``, which a reused pre-merge dispatch worktree
    leaves behind the first landing. ``None`` (an INTENT that recorded no tip) counts no merge at all.

    The marker is derived and journaled, never a CLI flag: ``dispatch_once`` writes it onto the launch
    INTENT (``to_intent_payload``), and every reader -- the supervisor, the landing, the CAP-4 retry, the
    session verdict, the drain's block facts and ``marshal status`` -- reads it back from that same
    INTENT (``from_intent_payload``): one shape for the writer and every reader. A normal run carries
    no marker at all, so every normal-run path stays exactly as it was."""

    dw_id: str | None = None
    launch_origin_main_sha: str | None = None

    def to_intent_payload(self) -> dict[str, object]:
        """The launch INTENT payload fragment: ``{"followup_review": {"dw_id": <id> | None},
        "launch_origin_main_sha": <sha> | None}``."""
        return {
            FOLLOWUP_REVIEW_PAYLOAD_KEY: {"dw_id": self.dw_id},
            LAUNCH_ORIGIN_MAIN_SHA_PAYLOAD_KEY: self.launch_origin_main_sha,
        }

    @classmethod
    def from_intent_payload(cls, payload: Mapping[str, object]) -> FollowupReview | None:
        """The marker a launch INTENT ``payload`` carries, or ``None`` for a normal run. Only a mapping
        under ``followup_review`` is a marker; a ``dw_id`` or ``launch_origin_main_sha`` that is not a
        non-empty string reads ``None``."""
        raw = payload.get(FOLLOWUP_REVIEW_PAYLOAD_KEY)
        if not isinstance(raw, Mapping):
            return None
        dw_id = raw.get("dw_id")
        tip = payload.get(LAUNCH_ORIGIN_MAIN_SHA_PAYLOAD_KEY)
        return cls(
            dw_id=dw_id if isinstance(dw_id, str) and dw_id else None,
            launch_origin_main_sha=tip if isinstance(tip, str) and tip else None,
        )


def is_followup_review_spec(text: str) -> bool:
    """True when ``text`` (a story's tracked spec) reads ``status: done`` with ``followup_review_recommended``
    an explicit truthy -- the one pairing ``blocks_harness_relaunch`` lets through to a fresh review
    (Story 29.2), and the one that makes a launch a follow-up review run (Story 73.1). ``done`` is the status
    table's landed count (Story 139.11)."""
    found = ticket_status.row(parse_spec_status(text))
    return found is not None and found.count is ticket_status.Count.DONE and followup_review_recommended(text)


def is_result_file(path: PurePath | None) -> bool:
    """True when ``path`` is named as a v7.3.0 result file, ``<stem>-result.md`` (marshal Story 142.5). A v6 story
    spec, ``spec-<key>-<title>.md``, is none, though its title may end in that word."""
    return path is not None and path.name.endswith("-result.md") and not path.name.startswith("spec-")


def is_plan_or_result_file(path: PurePath | None) -> bool:
    """True when ``path`` is named as a file a v7 build writes for a ticket: a result file, or a plan,
    ``<stem>-plan.md`` (marshal Story 142.6). A v6 story spec is none, though its title may end in that word."""
    if path is None or path.name.startswith("spec-"):
        return False
    return is_result_file(path) or path.name.endswith("-plan.md")


def parse_blocked_reason(text: str) -> str | None:
    """The ``blocked_reason:`` a v7.3.0 build leaves beside ``status: blocked`` in its result file or plan, or ``None``.

    ``tickets.py mark --blocked`` writes it quoted (marshal Story 139.2). A v7.3.0 build may also write the key
    itself (its ``references/verify-review.md``), in any form YAML has for a text."""
    return _frontmatter_text(text, _BLOCKED_REASON_KEY) or None


def parse_blocking_condition(text: str, *, path: PurePath | None = None) -> str | None:
    """The spec's own stated reason for ``status: blocked`` (Story 51.4).

    Checked in two forms, since the convention is not universal: a
    frontmatter ``blocking_condition:`` scalar first, then a body line
    reading ``Blocking condition: ...`` (the label is never bold-wrapped,
    the value sometimes is). ``None`` when neither is present so callers
    fall back to a generic message rather than inventing one. A
    ``blocked_reason:`` (marshal Story 139.2) is read before both: by
    ``parse_blocked_reason`` when ``path``, the file ``text`` came from, is a
    ticket's plan or result file (marshal Stories 142.5 and 142.6), and as a
    scalar like the other in a v6 story spec.
    """
    of_a_ticket = is_plan_or_result_file(path)
    reason = parse_blocked_reason(text) if of_a_ticket else _frontmatter_scalar(text, _BLOCKED_REASON_KEY)
    value = reason or _frontmatter_scalar(text, _BLOCKING_CONDITION_KEY)
    if value is not None:
        return value
    matches = list(_BLOCKING_CONDITION_BODY_RE.finditer(text))
    if not matches:
        return None
    found = matches[-1].group(1).strip().replace("*", "").strip()
    return found or None


def parse_baseline_revision(text: str) -> str | None:
    """The spec's own ``baseline_revision:`` frontmatter scalar (Story
    51.11, CAP-258) -- the run a ``blocked`` halt's Auto Run Result was
    written against, so a stale ``blocked`` spec left over from an earlier
    dispatch pass on this same story is never misattributed to the run
    reading it now (Never bullet 3)."""
    return _frontmatter_scalar(text, _BASELINE_REVISION_KEY)


def has_auto_run_result(text: str) -> bool:
    """True when the spec body carries an ``## Auto Run Result`` heading
    (Story 51.11) -- mirrors ``supervisor/intent_gap_preserve.py``'s own
    heading match. A bare ``status: blocked`` with no such section is not
    enough signal that the harness itself (rather than a hand edit)
    produced this halt."""
    return _AUTO_RUN_HEADING_RE.search(text) is not None


def land_fail_operator_message(
    *,
    story_key: str,
    named_target: str,
    land_verdict: str,
) -> str:
    """CHAIN / awaiting-operator text naming the PR or worktree (CAP-4 fail)."""
    return (
        f"harness-done story {story_key!r} is CAP-4 only — not relaunching "
        f"(land verdict {land_verdict!r}). awaiting-operator / CHAIN: "
        f"{named_target}"
    )


# Story 89.1: land-only re-dispatch must not merge work the tracked spec says is unfinished
# or whose latest Review Triage Log entry records a failed review. Which statuses are finished
# work is the status table's ``land_only`` (Story 139.11: ``in-review``, ``built``, ``done``).
_REVIEW_TRIAGE_LOG_HEADING_RE = re.compile(r"^##\s+Review Triage Log\s*$")

# Marshal Story 142.1 (MARSHL-CAP-314): v7.3.0 records a "verdict" under ``## Review`` and gives it no words
# (``references/finalize.md``, "Review Record"). So the gate reads no prose: one exact line is a verdict, it must end
# the last review section, and a line that only looks like one refuses the file. Story 142.5: a markdown parser says
# what is a heading, a list, code or a comment. GitHub's tables are read too: the line below a row is another row.
_MARKDOWN = MarkdownIt("commonmark").enable("table")
#: The word that makes a heading of level 1 or 2 a review section's: ``review``, ``re-review``, ``rereview`` or the
#: plural of one, whole: ``review_model`` is another word.
_REVIEW_WORD_RE = re.compile(r"(?<!\w)_*(?:re)?reviews?_*(?!\w)", re.IGNORECASE)
_VERDICT_LINE_RE = re.compile(r"^(\*\*)?Verdict: (PASS|FAIL)(?(1)\*\*)\s*$")
#: A line whose first word is ``verdict`` and a colon after it. Blanks, list markers, quote marks and emphasis may
#: stand before the word, and blanks and emphasis before the colon.
_VERDICT_LOOK_RE = re.compile(r"^(?:[\s>*+_-]|\d+[.)])*verdict[\s*_]*:", re.IGNORECASE)
_UNCOMMITTED_BLAME_SHA = "0" * 40

#: Story 89.1: the status is not finished work, the file cannot be dated, or its last review failed.
_LAND_ONLY_REFUSED_CODE = "MRS-DISP-063"
#: Marshal Story 142.1: no exact line states the review's verdict. The last review section does not end with one, a
#: line of a review section only looks like one, or a line below the last one is or looks like one, or the text is
#: nested too deep to read (Story 142.5).
_REVIEW_VERDICT_UNSTATED_CODE = "MRS-DISP-074"
#: What a refusal tells the operator to write (Story 142.5).
_VERDICT_LINE_RULE = (
    "a line that is exactly `Verdict: PASS` or `Verdict: FAIL`, not indented, in no code, quote, table or HTML, with a "
    "blank line above and below it"
)
_NESTED_TOO_DEEP = "a list, a quote or emphasis in the file is nested too deep for marshal's markdown parser to read"


@dataclass(frozen=True)
class LineBlameFact:
    """One line's blame metadata (Story 89.1): git commit sha and committer time."""

    commit: str
    committer_time: int


@dataclass(frozen=True)
class LandOnlySpecGateVerdict:
    """Whether CAP-4 land-only may proceed for this worktree spec (Story 89.1)."""

    permitted: bool
    spec_status: str | None
    #: The failing entry: a ``## Review Triage Log`` heading, or (Story 142.1) a review section's heading and verdict.
    failed_heading: str | None
    unevaluable: bool
    #: Story 142.1: what the file has where a verdict line must end its last review section, when that alone keeps it
    #: from landing.
    unstated_review: str | None = None
    #: Story 142.1: the last line of the review sections that only looks like a verdict, which refuses the file.
    malformed_verdict: str | None = None
    #: Story 142.5: the last line below the last review section that is a verdict or looks like one, which refuses too.
    stray_verdict: str | None = None

    @property
    def refusal_code(self) -> str:
        """The finding code a refusal carries (Story 142.1)."""
        if self.failed_heading is None and (self.unstated_review or self.malformed_verdict or self.stray_verdict):
            return _REVIEW_VERDICT_UNSTATED_CODE
        return _LAND_ONLY_REFUSED_CODE


def review_triage_heading_records_failure(heading: str) -> bool:
    """True when a Review Triage Log ``###`` heading records a failed review."""
    if "FAIL" in heading:
        return True
    return "sent back" in heading.casefold()


def iter_review_triage_heading_lines(spec_text: str) -> tuple[tuple[int, str], ...]:
    """``###`` headings under ``## Review Triage Log``, as ``(1-based line, heading text)``."""
    lines = _skip_leading_banner(spec_text).splitlines()
    in_triage = False
    found: list[tuple[int, str]] = []
    for index, line in enumerate(lines, start=1):
        stripped = line.strip()
        if stripped.startswith("## "):
            if _REVIEW_TRIAGE_LOG_HEADING_RE.match(stripped):
                in_triage = True
                continue
            if in_triage:
                break
            continue
        if in_triage and stripped.startswith("### "):
            found.append((index, stripped[4:].strip()))
    return tuple(found)


def _source_lines(block: SyntaxTreeNode) -> range:
    return range(*(block.map or (0, 0)))


def _heading_text(heading: SyntaxTreeNode) -> str:
    """The words of a heading as a reader sees them, without the marks around them."""
    return "".join(
        part.content if part.type in ("text", "code_inline") else " " * part.type.endswith(("break", "html_inline"))
        for part in heading.walk()
    )


def _readings(page: SyntaxTreeNode, lines: Sequence[str]) -> dict[int, str]:
    """What the gate reads in a line of ``page``, by its index (Story 142.5): ``PASS`` or ``FAIL`` in a verdict,
    ``malformed`` in a line that only looks like one, and nothing in code or in an HTML block that is one comment.

    A verdict is a line of a paragraph, or of a paragraph of a list's item, after the item's marker where it has one.
    That paragraph or list stands on the page itself, in no quote and in no other item. Its line is not indented."""
    readings: dict[int, str] = {}
    for block in page.walk(include_self=False):
        holder = block.parent
        comment = block.type == "html_block" and not _skip_leading_banner(block.content)
        if comment or block.type in ("fence", "code_block"):
            readings.update(dict.fromkeys(_source_lines(block), ""))
        elif block.type == "heading" and _VERDICT_LOOK_RE.match(_heading_text(block)):
            readings[_source_lines(block).start] = "malformed"
        elif block.type == "paragraph" and block.level <= 2 and holder is not None and holder.type != "blockquote":
            marker = "" if holder.is_root else f"{holder.info}{holder.markup} "
            for index in _source_lines(block):
                if (verdict := _VERDICT_LINE_RE.match(lines[index].removeprefix(marker))) is not None:
                    readings[index] = verdict.group(2)
    for index, line in enumerate(lines):
        if _VERDICT_LOOK_RE.match(line):
            readings.setdefault(index, "malformed")
    return readings


def _review_sections(spec_text: str) -> tuple[list[tuple[str, list[tuple[str, str]]]], list[str]] | None:
    """The file's review sections (Story 142.1) in order, as markdown reads the text below the frontmatter (Story
    142.5): each as its heading's line and its lines that are not blank, a line with what ``_readings`` gives for it.
    Beside them, the lines below the last one that ``_readings`` gives anything for. ``None`` when the text is nested
    too deep: the parser drops what a list or a quote at its limit holds, and its tree of deep emphasis raises.

    A review section runs from a heading of level 1 or 2 that holds the word ``_REVIEW_WORD_RE`` reads to the next
    heading of level 1 or 2, and below one of level 1 no line is a verdict. An earlier build's ``## Review Triage Log``
    opens none. A heading that looks like a verdict, or is one with a ``---`` or ``===`` below it, is a line of the
    section. A line between two review sections is in neither, and what it says is not read."""
    below = len(front) + 2 if (front := _frontmatter_lines(spec_text)) else 0
    body = "".join(_skip_leading_banner(spec_text).splitlines(keepends=True)[below:])
    lines = re.split(r"\r\n?|\n", body)
    try:
        tokens = _MARKDOWN.parse(body)
        page = SyntaxTreeNode(tokens)
        readings = _readings(page, lines)
    except RecursionError:
        return None
    if any(token.nesting == 1 and token.level >= _MARKDOWN.options.maxNesting - 1 for token in tokens):
        return None
    headings = [b for b in page.children if b.tag in ("h1", "h2") and not any(map(readings.get, _source_lines(b)))]
    sections: list[tuple[str, list[tuple[str, str]]]] = []
    end = len(lines)
    for heading, following in zip_longest(headings, headings[1:]):
        written = lines[_source_lines(heading).start].strip()
        if _REVIEW_WORD_RE.search(_heading_text(heading)) and not _REVIEW_TRIAGE_LOG_HEADING_RE.match(written):
            end = len(lines) if following is None else _source_lines(following).start
            held = [
                (lines[i], readings.get(i, "")) for i in range(_source_lines(heading).stop, end) if lines[i].strip()
            ]
            if heading.tag == "h1":
                held = [(line, reading if reading == "malformed" else "") for line, reading in held]
            sections.append((written, held))
    return sections, [lines[i].strip() for i in range(end, len(lines)) if readings.get(i)]


def last_review_verdict(spec_text: str) -> tuple[str, bool] | None:
    """The verdict of the file's last review section (Story 142.1), as ``(entry, failed)``, or ``None`` when the last
    line of that section is no verdict.

    A verdict is a line of a paragraph, or of a paragraph of a list's item, that stands in the section itself and is
    exactly ``Verdict: PASS`` or ``Verdict: FAIL``, after an optional list marker and within optional ``**``."""
    sections, _below = _review_sections(spec_text) or ([], [])
    if not sections or not sections[-1][1]:
        return None
    heading, lines = sections[-1]
    verdict = lines[-1][1]
    return (f"{heading}: Verdict: {verdict}", verdict == "FAIL") if verdict in ("PASS", "FAIL") else None


def malformed_verdict_line(spec_text: str) -> str | None:
    """The last line of the file's review sections that only looks like a verdict (Story 142.1), or ``None``: it stands
    outside code and comments, its first word is ``verdict``, in any letter case, a colon follows, and it is no verdict
    ``last_review_verdict`` reads."""
    sections, _below = _review_sections(spec_text) or ([], [])
    found = [line.strip() for _heading, lines in sections for line, reading in lines if reading == "malformed"]
    return found[-1] if found else None


def stray_verdict_line(spec_text: str) -> str | None:
    """The last line below the file's last review section that is a verdict or looks like one (marshal Story 142.5), or
    ``None``: a later round of review whose heading lacks the word may have written it."""
    _sections, below = _review_sections(spec_text) or ([], [])
    return below[-1] if below else None


def _unstated_review(spec_text: str, level: str) -> str | None:
    """What a file whose last review section ends with no verdict line has in its place (Story 142.1), or ``None`` when
    the file owes no verdict: its ``review`` key names no ``level``, and no line of a review section states one. A file
    that ``_review_sections`` cannot read is refused with any ``level``."""
    if (read := _review_sections(spec_text)) is None:
        return _NESTED_TOO_DEEP
    sections, _below = read
    stated = any(reading in ("PASS", "FAIL") for _heading, lines in sections for _line, reading in lines)
    if level.lower() in ("", "none") and not stated:
        return None
    if not sections:
        return f"its `review` key names a {level!r} review and it has no review section"
    heading, lines = sections[-1]
    last = lines[-1][0] if lines else ""
    end = f"ends with the {'indented ' * last[:1].isspace()}line {last.strip()!r}, which is not read as a verdict"
    return f"its last review section, {heading!r}, {end if lines else 'holds no line'}"


@dataclass(frozen=True)
class _OwnReview:
    """What keeps a v7.3.0 build's own review from letting its file land, each field as ``LandOnlySpecGateVerdict`` has
    it; empty for a review that passed, and for a file with no ``review`` key, which no such build wrote."""

    failed_heading: str | None = None
    malformed_verdict: str | None = None
    stray_verdict: str | None = None
    unstated_review: str | None = None


def _own_review(spec_text: str) -> _OwnReview:
    level = _frontmatter_text(spec_text, _REVIEW_LEVEL_KEY)
    if level is None:
        return _OwnReview()
    malformed, stray = malformed_verdict_line(spec_text), stray_verdict_line(spec_text)
    if malformed is not None or stray is not None:
        return _OwnReview(malformed_verdict=malformed, stray_verdict=stray)
    review = last_review_verdict(spec_text)
    if review is None:
        return _OwnReview(unstated_review=_unstated_review(spec_text, level))
    entry, failed = review
    return _OwnReview(failed_heading=entry if failed else None)


def _blame_recency_key(fact: LineBlameFact) -> tuple[int, int]:
    if fact.commit == _UNCOMMITTED_BLAME_SHA:
        return (2, fact.committer_time)
    return (1, fact.committer_time)


def latest_review_triage_headings(
    headings: Sequence[tuple[int, str]],
    blame: Mapping[int, LineBlameFact],
) -> tuple[str, ...] | None:
    """Headings tied for newest by git blame order, or ``None`` when blame is incomplete."""
    if not headings:
        return ()
    scored: list[tuple[tuple[int, int], str]] = []
    for line_no, heading in headings:
        fact = blame.get(line_no)
        if fact is None:
            return None
        scored.append((_blame_recency_key(fact), heading))
    max_key = max(item[0] for item in scored)
    return tuple(item[1] for item in scored if item[0] == max_key)


def evaluate_land_only_spec_gate(
    *,
    spec_text: str,
    spec_status: str | None,
    blame: Mapping[int, LineBlameFact] | None,
) -> LandOnlySpecGateVerdict:
    """Pure gate: refuse land-only unless the status table's row for the status is ``land_only`` (``in-review``,
    ``built``, ``done``; Story 139.11) and no failed latest review.

    Marshal Story 142.1 (MARSHL-CAP-314): a file may hold a review in two places, and both must permit. The latest
    heading of a ``## Review Triage Log``, by git blame, is an earlier build's record. The verdict line that ends the
    last review section (``last_review_verdict``) is a v7.3.0 build's, and it is read in a file with the ``review`` key,
    which that build writes. There a line that only looks like a verdict (``malformed_verdict_line``) refuses the file,
    beside a passing line too, and so do a verdict below the last review section (``stray_verdict_line``) and the lack
    of a verdict the file owes (``_unstated_review``)."""
    if blame is None:
        return LandOnlySpecGateVerdict(
            permitted=False,
            spec_status=spec_status,
            failed_heading=None,
            unevaluable=True,
        )
    headings = iter_review_triage_heading_lines(spec_text)
    latest = latest_review_triage_headings(headings, blame)
    if latest is None:
        return LandOnlySpecGateVerdict(
            permitted=False,
            spec_status=spec_status,
            failed_heading=None,
            unevaluable=True,
        )
    found = ticket_status.row(spec_status)
    status_ok = found is not None and found.land_only
    failed_heading: str | None = None
    for heading in latest:
        if review_triage_heading_records_failure(heading):
            failed_heading = heading
            break
    own = _own_review(spec_text)
    if failed_heading is None:
        failed_heading = own.failed_heading
    unread = own.malformed_verdict is not None or own.stray_verdict is not None
    if not status_ok or failed_heading is not None or unread:
        return LandOnlySpecGateVerdict(
            permitted=False,
            spec_status=spec_status,
            failed_heading=failed_heading,
            unevaluable=False,
            malformed_verdict=own.malformed_verdict,
            stray_verdict=own.stray_verdict,
        )
    return LandOnlySpecGateVerdict(
        permitted=own.unstated_review is None,
        spec_status=spec_status,
        failed_heading=None,
        unevaluable=False,
        unstated_review=own.unstated_review,
    )


def evaluate_landing_review_gate(*, spec_text: str, spec_status: str | None) -> LandOnlySpecGateVerdict:
    """Pure gate of every landing, the one that ends a run too: refuse a file whose own review, by a v7.3.0 build, did
    not pass, as ``evaluate_land_only_spec_gate`` reads it (marshal Story 142.7, MARSHL-REQ-267). An earlier build's
    ``## Review Triage Log`` is not judged here: that takes git blame, and only a relaunch asks for it."""
    own = _own_review(spec_text)
    return LandOnlySpecGateVerdict(
        permitted=own == _OwnReview(),
        spec_status=spec_status,
        failed_heading=own.failed_heading,
        unevaluable=False,
        unstated_review=own.unstated_review,
        malformed_verdict=own.malformed_verdict,
        stray_verdict=own.stray_verdict,
    )


def land_only_spec_refusal_message(
    *, story_key: str, verdict: LandOnlySpecGateVerdict, refused: str = "land-only re-dispatch refused"
) -> str:
    """Operator-facing text of the gate's refusal, ``verdict.refusal_code`` (Stories 89.1 and 142.1); ``refused`` names
    what was refused."""
    status = verdict.spec_status or "unreadable"
    land = "or set in-review (or done) once review passes to land finished work"
    if verdict.unevaluable:
        detail = "the file's lines could not be read from git, which dates its Review Triage Log"
    elif verdict.unstated_review is not None:
        detail = verdict.unstated_review
        step = f"give the file a last review section headed `## Review` that ends with {_VERDICT_LINE_RULE},"
        land = f"or {'nest that text less deep' if detail == _NESTED_TOO_DEEP else step} to land finished work"
    else:
        detail = f"worktree spec status is {status!r}"
        steps: list[str] = []
        if verdict.failed_heading is not None:
            detail += f", latest review entry {verdict.failed_heading!r}"
            steps.append("record a review that passed in the same section")
        if verdict.malformed_verdict is not None:
            detail += (
                f", and the line {verdict.malformed_verdict!r} of a review section looks like a verdict and is not "
                "read as one"
            )
            steps.append(f"write its verdict as {_VERDICT_LINE_RULE}, or take the line away")
        if verdict.stray_verdict is not None:
            detail += (
                f", and the line {verdict.stray_verdict!r} stands below the last review section, in no review section"
            )
            steps.append("take the line below the last review section away")
        if steps:
            land = f"or {' and '.join(steps)}, with the status in-review, built or done, to land finished work"
    return (
        f"story {story_key!r} {refused} ({detail}) — "
        f"set status to ready-for-dev and re-dispatch to resume implementation, {land}"
    )
