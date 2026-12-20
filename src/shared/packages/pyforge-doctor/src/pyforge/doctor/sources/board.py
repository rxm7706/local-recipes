"""The board-truthfulness gather filters -- Doctor's verdict on the fleet-
status console + its data feeds (Story 6.5, FR-15).

**Why this module exists, and why it is HERE rather than in ``pyforge.marshal``.**

Charter §6, ratified 2026-07-28: *"the Doctor holds the verdict on the Marshal's
conformance — the one station that would otherwise grade itself."* The Guildhall
board (``docs/dashboard/``) is Marshal's own console, and three read-only judges of
it grew up OUTSIDE Doctor as repo-root scripts: ``scripts/chain_completeness_check.py``
(does every station's plan match its record?), ``scripts/dashboard_drift_check.py``
(does the committed board still match the feeds that fed it?) and
``docs/dashboard/check_layout.py`` (does the board's console bar actually render
without overlapping or clipping?). Story 6.4 proved the ledger port pattern; this
module is the board's turn, porting all three verbatim in behavior.

**The independence rule, which is the entire point of this module:**

    This module reads the DURABLE ARTIFACTS -- tracked planning docs, the
    committed ``data.js``, and (for ``dashboard_drift``) the gitignored Tier-3
    feeds and their tracked twins -- and never imports ``pyforge.marshal`` (or
    any other station package).

Mirrors ``sources/ledger.py``'s and ``sources/marshal.py``'s own independence
rationale exactly: a board-truthfulness verdict assembled from Marshal's own code
would be Marshal's self-report wearing Doctor's badge.
``tests/unit/test_sources_board_independence.py`` pins it.

**Degrades, never crashes** -- the house rule for every Doctor source. Each of
the three gathers below documents its own specific "cannot evaluate" paths; see
each function's own docstring.

**One ``data.js`` reader remains.** ``_board_lines`` (used by
``gather_chain_completeness``) parses the committed file with a fixed-prefix strip.
It once had a sibling, ``_load_data_js``, which read the same file by regex for
``gather_dashboard_drift``; the two were deliberately NOT unified because that is
what their respective source scripts each did. *(2026-09-14: the sibling and the
whole retired-Guildhall helper island it belonged to were deleted -- provably
unreachable once the console retired. This note is kept because the reasoning still
governs ``_board_lines``: consolidating readers would
be a redesign this story's Boundaries explicitly rule out ("preserve, don't
redesign"); each stays exactly as strict or as lenient as its own original.
"""

from __future__ import annotations

import contextlib
import http.server
import importlib.util
import json
import re
import sys
import tomllib
from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from functools import cache, partial
from pathlib import Path
from types import ModuleType, SimpleNamespace

from pyforge.core.planning_store import PlanningStoreError

from ..models import UNEVALUABLE_EVIDENCE_KEY, DoctorStatus, Finding, Source
from . import degrade_on_exception, locate_checkout_script, store

__all__ = (
    "gather_chain_completeness",
    "gather_chain_layers_audit",
    "gather_chain_layers_audits",
    "gather_check_layout",
    "gather_dashboard_drift",
)


# === gather_chain_completeness ==============================================
#
# Ported from scripts/chain_completeness_check.py (Story 6.5) and moved to the
# BMAD v7 ticket tree by doctor Story 83.2 (DOCTOR-CAP-57, DOCTOR-CAP-93). The
# nine initiatives are read together through the store adapter
# (``sources/store.py``, doctor Story 83.1); nothing of the v6 store is read.
# Each invariant keeps its check codes:
#
# * INV-A (``spec-not-decomposed``): every capability line of the nine
#   initiative tickets (``- <PREFIX>-CAP-<n>: ...``) is covered. A cover names
#   the id verbatim in the ``covers`` of an ``[[epic]]`` or ``[[entry]]`` of
#   any initiative, so a capability of the guild's initiative, which has no
#   epic, is covered from a station's epic; or a cover names a requirement
#   line whose trace (``← <PREFIX>-CAP-<n>``) names the capability. A
#   requirement line is not judged on its own, and nothing is resolved through
#   the capability id map (rulings 2026-12-07 (aj) and (be); the lead's
#   decision (b) of 2026-12-12). The store keeps no per-Spec status, so every
#   capability line is judged: the v6 exemptions by a Spec's ``status`` and
#   ``DEFERRED_SPECS`` retire, and with them the three codes that read a
#   Spec's status (``spec-status-missing``, ``delivered-spec-not-decomposed``,
#   ``spec-status-roster-degraded``).
# * INV-B: every entry against its plan. An entry with no plan reads
#   ``planned`` or ``backlog``; one that reads anything else has lost its plan
#   (``story-without-ledger-key``). A plan core's reader joins to no entry is
#   the orphan (``ledger-key-without-story``), or ``unparseable-ledger-key``
#   when its ``ticket`` names no id at all. The epic arm: an ``[[epic]]`` table
#   with no folder (``epic-heading-without-ledger-key``) and an epic folder no
#   table lists (``ledger-epic-key-without-heading``).
# * INV-C (``board-diverges-from-ledger``): a Guildhall ``data.js`` line, where
#   one exists, against the station's entries (those at ``done`` over all).
# * INV-D (``canonical-epics-declares-no-stories``): an epic whose
#   ``tickets.toml`` lists no entry while its folder holds plans, so INV-B has
#   nothing to compare them with and would pass over an empty set.

#: A capability line's id (``DOCTOR-CAP-104``), as the fold writes it.
_CAPABILITY_ID = re.compile(r"[A-Z][A-Z0-9]*-CAP-[0-9]+")
#: The arrows a requirement line's trace starts with: ``←``, and ``<-`` read the same.
_TRACE_ARROWS = ("\u2190", "<-")
#: The statuses an entry with no plan reads (``pyforge.core.ticket_tree``: a story file and no plan, or neither).
_NO_PLAN_STATUSES = frozenset({"planned", "backlog"})
#: A plan's ``ticket`` that names something: an id (letters and digits) or a leaf ticket's file stem.
_TICKET_NAME = re.compile(r"[A-Za-z0-9]+|(?:story|spike|bug)-[A-Za-z0-9.-]+")

_CHAIN_DATA_JS_PREFIX = "window.DASHBOARD_DATA = "

#: A citation range wider than this is treated as malformed (contributes no
#: ids) -- no legitimate citation in this fleet has ever come close.
#: ``capability_effect``'s prefixed-citation reader imports it.
_CAP_MAX_RANGE_SPAN = 500


def _board_lines(data_js: Path) -> dict[str, tuple[int, int]] | None:
    """``{station: (done, total)}`` from ``data.js``, or ``None`` when it
    cannot be read -- verbatim from the original (a fixed-prefix strip, not
    the regex ``gather_dashboard_drift`` uses; see this module's own
    docstring for why the two stay separate)."""
    try:
        text = data_js.read_text(encoding="utf-8")
        if not text.startswith(_CHAIN_DATA_JS_PREFIX):
            return None
        data = json.loads(text[len(_CHAIN_DATA_JS_PREFIX) :].rstrip().rstrip(";"))
    except Exception:  # noqa: BLE001 -- "cannot read the generated board" is
        # the one thing this function promises to degrade on, mirroring the
        # original script's own broad except.
        return None
    projects = data.get("projects") if isinstance(data, dict) else None
    if not isinstance(projects, dict):
        # A structurally-wrong-but-valid-JSON board (`projects` a list, a
        # string, or absent) is "cannot read the generated board" -- the one
        # thing this function promises to degrade on -- NOT an AttributeError
        # raised from outside the caller's per-project try. INV-C treats None
        # and {} identically (`board is not None and station in board`), so
        # this only changes which failure mode a broken file produces.
        return None
    out: dict[str, tuple[int, int]] = {}
    for key, proj in projects.items():
        # PER-STATION isolation, as a try rather than a growing wall of
        # isinstance guards. `board` is computed OUTSIDE `_check_chain_
        # completeness`'s own per-project try, so ANY shape this function
        # fails to anticipate escapes all the way to the whole-gather
        # `degrade_on_exception` and collapses EVERY project's real FAIL into
        # one vacuous WARN (exit 2 -> exit 0). Two review passes each closed
        # one more nested access by hand (`projects` a list; a non-dict epic)
        # and each time a third shape was still open -- `{"stories": 7}`, a
        # TRUTHY non-iterable, was reproduced live doing exactly that. Guard
        # the whole per-station read once: an unreadable station line is
        # simply absent from the result, which is already how INV-C spells
        # "cannot compare this station" (`station in board`).
        try:
            line = _station_board_line(proj)
        except Exception:  # noqa: BLE001, S112 -- see the block comment above;
            # one station's malformed board line must not take down the rest.
            continue
        if line is not None:
            out[key] = line
    return out


def _station_board_line(proj: object) -> tuple[int, int] | None:
    """One station's ``(done, total)``, ``None`` for a station the original
    deliberately SKIPS, or a raised ``ValueError`` for a line this reader
    cannot interpret.

    THE THREE STATES ARE KEPT APART ON PURPOSE, because collapsing any two of
    them produces a wrong INV-C verdict in one direction or the other:

    * ``None`` -- a well-formed ``"epics": []``. The original guards this with
      its own ``if not epics: continue``; recording ``(0, 0)`` instead fired a
      false ``board-diverges-from-ledger`` on input the original handled
      cleanly.
    * ``ValueError`` -- a shape this reader cannot make sense of (a non-mapping
      station or epic, a non-list ``stories``, a non-list story slot). The
      previous cut FILTERED those entries out of the comprehension instead,
      which quietly produced ``(0, 0)`` and fired the same false FAIL, this
      time with a fabricated count: ``{"epics": [None]}`` against a 2-row
      ledger reported *"board 0/0 vs ledger 1/2"*. Raising routes it to the
      caller's per-station skip, which is already how INV-C spells "cannot
      compare this station".
    * ``(done, total)`` -- a line that was actually read.

    A FALSY ``stories`` (``None``, ``[]``, ``0``) stays an empty list, matching
    the original's own ``e.get("stories") or []``; an EMPTY story slot ``[]``
    still counts toward the total (``len(s) > 1`` already guards the
    done-count), which a previous pass established as a real false negative
    when dropped.
    """
    if not isinstance(proj, dict):
        raise ValueError(f"station entry is {type(proj).__name__}, not a mapping")
    epics = proj.get("epics")
    if not epics:
        return None
    if not isinstance(epics, (list, tuple)):
        raise ValueError(f"'epics' is {type(epics).__name__}, not a list")
    stories: list = []
    for epic in epics:
        if not isinstance(epic, dict):
            raise ValueError(f"epic entry is {type(epic).__name__}, not a mapping")
        raw = epic.get("stories") or ()
        if not isinstance(raw, (list, tuple)):
            raise ValueError(f"'stories' is {type(raw).__name__}, not a list")
        for story in raw:
            if not isinstance(story, (list, tuple)):
                raise ValueError(f"story entry is {type(story).__name__}, not a list")
            stories.append(story)
    done = sum(1 for s in stories if len(s) > 1 and s[1] == "done")
    return done, len(stories)


@dataclass(frozen=True)
class _Initiative:
    """What INV-A to INV-D read of one initiative, through the store adapter."""

    name: str
    project: str
    requirements: tuple[store.Requirement, ...]
    epics: tuple[store.EpicTable, ...]
    entries: tuple[store.EntryTicket, ...]
    orphans: tuple[tuple[Path, Mapping[str, object]], ...]
    unlisted_epics: tuple[Path, ...]
    #: The capability ids the initiative's own ticket parks or drops on a Notes line (DOCTOR-CAP-108).
    parked: frozenset[str] = frozenset()


@cache
def _tickets_script() -> ModuleType:
    """``tickets.py``, loaded in-process from Doctor's checkout copy (DOCTOR-CAP-108). Its ``_parked_ids`` is the reader
    ``tickets.py trace`` uses for a ``Parked:`` or ``Dropped:`` Notes line, so chain-completeness reads those lines the
    way the ticket-trace report does instead of keeping a second parser. ``load_shared`` is the script's own start-up:
    it sets the frontmatter module ``body_of`` reads, from the sibling ``frontmatter.py`` beside the copy. Raises
    ``FileNotFoundError`` outside a checkout; the judged tree's copy is never loaded (Charter §5)."""
    script = store.checkout_tickets_script()
    module = _load_foreign_module(script, "bmad_tickets_checkout")
    module.load_shared(SimpleNamespace(project_root=str(script.parent)))
    return module


def _parked(target: Path, name: str) -> frozenset[str]:
    """The capability ids this initiative's OWN ticket names on a ``Parked:`` or ``Dropped:`` Notes line (DOCTOR-CAP-108).
    A line on another initiative's ticket exempts nothing, as ``tickets.py trace`` reads each container's own lines."""
    path = store.initiative_ticket_path(target, name)
    if path is None:
        return frozenset()
    return frozenset(_tickets_script()._parked_ids(path.read_text(encoding="utf-8")))


def _read_initiative(target: Path, name: str) -> _Initiative:
    rows = store.ticket_rows(target, name)  # one read of the tree for both joins (doctor Story 84.5)
    return _Initiative(
        name=name,
        project=f"pyforge-{name}",
        requirements=store.initiative_ticket(target, name).requirements,
        parked=_parked(target, name),
        epics=store.epics(target, name),
        entries=store.entries(target, name, rows=rows),
        orphans=store.unjoined_plans(target, name, rows=rows),
        unlisted_epics=store.unlisted_epic_folders(target, name),
    )


def _covers(table: Mapping[str, object]) -> set[str]:
    value = table.get("covers")
    return {str(item) for item in value} if isinstance(value, list) else set()


def _traced_capabilities(text: str) -> set[str]:
    """The capability ids a requirement line's trace names: every ``<PREFIX>-CAP-<n>`` after its last arrow."""
    cut = max(text.rfind(arrow) for arrow in _TRACE_ARROWS)
    return set(_CAPABILITY_ID.findall(text[cut:])) if cut >= 0 else set()


def _covered(initiatives: list[_Initiative]) -> set[str]:
    """Every capability id the nine initiatives cover together: named by a cover, or traced to by a requirement line
    a cover names (the lead's decision (b) of 2026-12-12)."""
    named: set[str] = set()
    for initiative in initiatives:
        for epic in initiative.epics:
            named |= _covers(epic.table)
        for entry in initiative.entries:
            named |= _covers(entry.table)
    covered = {name for name in named if _CAPABILITY_ID.fullmatch(name)}
    for initiative in initiatives:
        for requirement in initiative.requirements:
            if requirement.id in named and not _CAPABILITY_ID.fullmatch(requirement.id):
                covered |= _traced_capabilities(requirement.text)
    return covered


def _check_chain_completeness(target: Path, board: dict[str, tuple[int, int]] | None) -> tuple[int, list[dict]]:
    """``(initiatives the store holds, findings)``: INV-A to INV-D over the ticket tree, each finding a structured
    dict (``inv``, ``kind``, ``project``, ``subject``, ``status``, ``detail``, ``remedy``, and ``ids``, the full list
    of what it names). ``store.StoreUnavailable`` from the adapter's list of initiatives propagates.

    One initiative that cannot be read is one ``chain-completeness-unevaluable`` WARN and hides no other
    initiative's findings (the v6 port's per-project isolation, kept). Its covers are then unread, so an INV-A
    finding elsewhere says so: a capability only it covers reads as uncovered.
    """
    names = store.initiatives(target)
    findings: list[dict] = []
    read: list[_Initiative] = []
    unread: list[str] = []
    for name in names:
        try:
            read.append(_read_initiative(target, name))
        except Exception as exc:  # noqa: BLE001 -- one initiative's failure must not discard another's findings
            unread.append(f"pyforge-{name}")
            findings.append(_unevaluable_item(f"pyforge-{name}", exc))
    covered = _covered(read)
    for initiative in read:
        try:
            _check_initiative(target, initiative, covered, unread, board, findings)
        except Exception as exc:  # noqa: BLE001 -- see above
            findings.append(_unevaluable_item(initiative.project, exc))
    return len(names), findings


def _unevaluable_item(project: str, exc: Exception) -> dict:
    return {
        # NOT "INV-A": the catch wraps the whole INV-A/B/C/D evaluation of one initiative.
        "inv": "",
        "kind": "chain-completeness-unevaluable",
        "project": project,
        "subject": project,
        "status": "",
        "detail": f"could not be evaluated here — {exc.__class__.__name__}: {exc}",
        "remedy": "fix the malformed/unreadable input, then re-check",
        "warn": True,
    }


def _listed(values: list[str]) -> str:
    return ", ".join(values[:10]) + (f" and {len(values) - 10} more" if len(values) > 10 else "")


def _check_initiative(
    target: Path,
    initiative: _Initiative,
    covered: set[str],
    unread: list[str],
    board: dict[str, tuple[int, int]] | None,
    findings: list[dict],
) -> None:
    """Append one initiative's INV-A/B/C/D findings to the caller's ``findings``."""
    project = initiative.project

    # ---- INV-A: every capability line is covered ---------------------------------------------------------------
    uncovered: dict[str, list[str]] = {}
    for requirement in initiative.requirements:
        # A line the initiative's own Notes park or drop is not judged (DOCTOR-CAP-108, tickets.py's rule).
        if (
            _CAPABILITY_ID.fullmatch(requirement.id)
            and requirement.id not in covered
            and requirement.id not in initiative.parked
        ):
            uncovered.setdefault(requirement.id.rsplit("-CAP-", 1)[0], []).append(requirement.id)
    caveat = f" (the covers of {', '.join(unread)} could not be read)" if unread else ""
    for prefix, ids in uncovered.items():
        findings.append(
            {
                "inv": "INV-A",
                "kind": "spec-not-decomposed",
                "project": project,
                "subject": prefix,
                "status": "",
                "ids": ids,
                "detail": (
                    f"{len(ids)} capability line(s) of {prefix} that no epic or entry covers: {_listed(ids)}{caveat} "
                    "— the station can render 100% while owing them"
                ),
                "remedy": (
                    "name each id in the `covers` of the epic or entry that delivers it, or in the trace of a "
                    "requirement line a cover names"
                ),
            }
        )

    # ---- INV-B: every entry against its plan ----------------------------------------------------------------------
    missing = [entry for entry in initiative.entries if entry.plan is None and entry.status not in _NO_PLAN_STATUSES]
    if missing:
        findings.append(
            {
                "inv": "INV-B",
                "kind": "story-without-ledger-key",
                "project": project,
                "subject": f"{len(missing)} story(ies)",
                "status": _listed([f"{entry.ref} ({entry.status})" for entry in missing]),
                "ids": [entry.v6_key or entry.ref for entry in missing],
                "detail": (
                    "an entry reads a status no plan records — an entry with no plan reads `planned` or `backlog`, "
                    "so its plan file is missing and the board counts a status nothing holds"
                ),
                "remedy": "restore the entry's plan, or set its story file back to `backlog`",
            }
        )
    entries_by_epic = {entry.epic.folder for entry in initiative.entries}
    empty_epics = {epic.folder: epic.slug for epic in initiative.epics if epic.folder not in entries_by_epic}
    orphans: list[str] = []
    unparseable: list[str] = []
    undeclared: dict[str, list[str]] = {}
    for path, frontmatter in initiative.orphans:
        where = path.relative_to(target).as_posix() if path.is_relative_to(target) else str(path)
        epic_slug = empty_epics.get(path.parent.parent)
        ticket = frontmatter.get("ticket")
        if epic_slug is not None:
            undeclared.setdefault(epic_slug, []).append(where)
        elif isinstance(ticket, bool) or not isinstance(ticket, int | str) or not _TICKET_NAME.fullmatch(str(ticket)):
            unparseable.append(where)
        else:
            orphans.append(where)
    if unparseable:
        findings.append(
            {
                "inv": "INV-B",
                "kind": "unparseable-ledger-key",
                "project": project,
                "subject": f"{len(unparseable)} plan(s)",
                "status": _listed(unparseable),
                "ids": unparseable,
                "detail": (
                    "a plan whose `ticket` names no id — reported rather than dropped, because silently skipping a "
                    "plan is how a detector claims a clean set it never compared"
                ),
                "remedy": "write the entry's id, or its story file's name, as the plan's `ticket`",
            }
        )
    if orphans:
        findings.append(
            {
                "inv": "INV-B",
                "kind": "ledger-key-without-story",
                "project": project,
                "subject": f"{len(orphans)} plan(s)",
                "status": _listed(orphans),
                "ids": orphans,
                "detail": "a plan no entry names — an untraceable status",
                "remedy": "add the entry to its epic's tickets.toml, or retire the plan",
            }
        )
    for epic_slug, plans in undeclared.items():
        findings.append(
            {
                "inv": "INV-D",
                "kind": "canonical-epics-declares-no-stories",
                "project": project,
                "subject": epic_slug,
                "status": f"0 `[[entry]]` tables vs {len(plans)} plan(s)",
                "ids": plans,
                "detail": (
                    "the epic's tickets.toml lists no entry while its folder holds plans, so INV-B has nothing to "
                    "compare them with and would silently pass — an empty set trivially matches nothing"
                ),
                "remedy": "write one `[[entry]]` table for each of the epic's tickets",
            }
        )

    # ---- INV-B (epic arm): `[[epic]]` tables == epic folders ---------------------------------------------------
    no_folder = [epic.slug for epic in initiative.epics if not epic.folder.is_dir()]
    if no_folder:
        findings.append(
            {
                "inv": "INV-B",
                "kind": "epic-heading-without-ledger-key",
                "project": project,
                "subject": f"{len(no_folder)} epic(s)",
                "status": _listed(no_folder),
                "ids": no_folder,
                "detail": f"{_listed(no_folder)} listed as an `[[epic]]` with no epic folder — its tickets are nowhere",
                "remedy": "write the epic's folder, or retire the `[[epic]]` table",
            }
        )
    unlisted = [path.name for path in initiative.unlisted_epics]
    if unlisted:
        findings.append(
            {
                "inv": "INV-B",
                "kind": "ledger-epic-key-without-heading",
                "project": project,
                "subject": f"{len(unlisted)} folder(s)",
                "status": _listed(unlisted),
                "ids": unlisted,
                "detail": (
                    f"{_listed(unlisted)} an epic folder no `[[epic]]` table lists — its tickets render under no "
                    "epic, and the build order skips them"
                ),
                "remedy": "list the epic in the initiative's tickets.toml, or retire the folder",
            }
        )

    # ---- INV-C: board line == entries ------------------------------------------------------------------------------
    if board is not None and initiative.name in board and initiative.entries:
        b_done, b_total = board[initiative.name]
        done = sum(1 for entry in initiative.entries if entry.status == "done")
        total = len(initiative.entries)
        if (b_total, b_done) != (total, done):
            findings.append(
                {
                    "inv": "INV-C",
                    "kind": "board-diverges-from-ledger",
                    "project": project,
                    "subject": initiative.name,
                    "status": f"board {b_done}/{b_total} vs ledger {done}/{total}",
                    "detail": (
                        "the Guildhall renders a different story set than the durable record; scan_projects only "
                        "UPGRADES a curated line, so this cannot self-heal"
                    ),
                    "remedy": "rebuild the station's data.js epics array from its entries",
                }
            )


def gather_chain_completeness(target: Path) -> tuple[Finding, ...]:
    """Judge whether every capability line of the nine initiatives is covered and every entry agrees with its plan
    (doctor Story 83.2) -- the library form of ``scripts/chain_completeness_check.py``'s own ``main()``, minus the
    print/exit CLI surface. Every INV-A/B/C/D violation becomes one FAIL ``Finding``; a store the adapter cannot
    read, or one holding no initiative, is one cannot-evaluate WARN (``chain-completeness-unevaluable``,
    ``evidence["unevaluable"] is True``), never a vacuous OK (DOCTOR-CAP-93), and an unexpected error
    degrades through ``degrade_on_exception`` rather than raising.
    """
    return degrade_on_exception(
        Source.CHAIN_COMPLETENESS,
        "chain-completeness",
        lambda: _gather_chain_completeness(target),
    )


# === gather_chain_layers_audit ===============================================
#
# Story 17.3 / FR-150 residual + FR-152 — read-only layer-presence report for
# ONE named project. Story 21.1 / FR-192 CAP-3 extends this with coherence,
# staleness, and orphan-freedom checkpoints (pass/fail per checkpoint), seeded
# from scripts/fleet_scan.py's FLEET_STAGES / scan_fleet / _chain_audit_verdict
# and dream_chain_orphan_index — never a second derivation or cached table.
# Distinct from INV-A..D (gather_chain_completeness) and from dreams-hygiene
# (--dreams). Invoked as:
#   python -m pyforge.doctor.sources chain-completeness --layers --project <slug>

_CHAIN_AUDIT_CHECKPOINTS = (
    ("layers", "chain-audit-checkpoint-layers"),
    ("coherence", "chain-audit-checkpoint-coherence"),
    ("staleness", "chain-audit-checkpoint-staleness"),
    ("orphans", "chain-audit-checkpoint-orphans"),
)


def _checkpoint_finding(
    project: str,
    name: str,
    check: str,
    passed: bool,
    detail: dict,
) -> Finding:
    return Finding(
        source=Source.CHAIN_LAYERS_AUDIT,
        check=check,
        status=DoctorStatus.OK if passed else DoctorStatus.FAIL,
        message=(
            f"project {project}: {name} checkpoint pass" if passed else f"project {project}: {name} checkpoint fail"
        ),
        evidence={
            "kind": check,
            "project": project,
            "checkpoint": name,
            "pass": passed,
            **detail,
        },
    )


def gather_chain_layers_audit(target: Path, project: str) -> tuple[Finding, ...]:
    """CAP-3 chain audit for ``project`` (Stories 17.3 + 21.1).

    Read-only; pass/fail per checkpoint (layers, coherence, staleness,
    orphans). Does not reimplement INV-A..D or dreams-hygiene.
    ``project`` is the BMAD project slug (e.g. ``pyforge-marshal``).
    """
    return degrade_on_exception(
        Source.CHAIN_LAYERS_AUDIT,
        "chain-layers-audit",
        lambda: _gather_chain_layers_audit(target, project, _FleetScan(target)),
    )


def gather_chain_layers_audits(target: Path, projects: Iterable[str]) -> dict[str, tuple[Finding, ...]]:
    """CAP-3 chain audit for several projects over ONE fleet scan (doctor Story 69.1).

    Each project's findings are exactly what ``gather_chain_layers_audit``
    returns for it alone: the fleet table is a function of ``target``, never of
    the project, so the projects share one load of ``scripts/fleet_scan.py``,
    one ``scan_fleet`` and one Dream orphan index instead of repeating them per
    project (the chain-currency sweep's eight stations each repeated the whole
    scan, git blames included). A project whose audit raises degrades alone.
    """
    scan = _FleetScan(target)
    return {
        project: degrade_on_exception(
            Source.CHAIN_LAYERS_AUDIT,
            "chain-layers-audit",
            partial(_gather_chain_layers_audit, target, project, scan),
        )
        for project in projects
    }


class _FleetScan:
    """The per-target work every project's chain audit reads, done once (Story 69.1).

    Each piece is computed on first use and kept only when it succeeds, so a
    failure is retried by the next project and reported per project, as the
    one-project gather always did.
    """

    def __init__(self, target: Path) -> None:
        self._target = target
        self._gen = None
        self._fleet: dict | None = None
        self._orphans: dict | None = None

    def module(self):
        if self._gen is None:
            self._gen = _load_dashboard_generate(self._target)
        return self._gen

    def fleet(self) -> dict:
        if self._fleet is None:
            # Named `gen`, as every holder of the loaded script is, so
            # tests/scripts/test_fleet_scan_consumers.py reads this reach.
            gen = self.module()
            with contextlib.redirect_stdout(sys.stderr):
                self._fleet = gen.scan_fleet({}, None)
        return self._fleet

    def orphans(self) -> dict:
        if self._orphans is None:
            from . import chain as chain_sources

            self._orphans = chain_sources.dream_chain_orphan_index(self._target.resolve())
        return self._orphans


def _feeds_edges(
    feeds: Iterable[tuple[str, str]],
    files: dict[str, list[str]],
    merged: dict[str, str],
) -> tuple[list[dict], list[dict]]:
    """The feeds edges one station's audit judges, and those it retires (doctor Story 83.10).

    After the move to the ticket tree one file can hold two stages: the initiative
    ticket can hold the Spec and the PRD, and the ticket tree's breakdowns hold the
    epics and the statuses the sprint ledger held. Marshal's reader reports a stage
    every file of which an earlier stage also holds as merged into that stage
    (``merged``, the fleet row's map, marshal Story 139.14). An edge is judged only
    where both of its ends are files of their own (operator ruling 2026-12-07 (al),
    'Only where both ends are files (Recommended)'): an edge with an end the reader
    merges is retired, naming that end and the stage that holds it, since judging it
    would compare a stage with the date it borrowed. An edge with an end that has no
    file at all is neither: that end is a layer gap, the layers checkpoint's to report.
    """
    judged: list[dict] = []
    retired: list[dict] = []
    for up, down in feeds:
        held = next((end for end in (up, down) if end in merged), None)
        if held is not None:
            retired.append({"stage": up, "than": down, "end": held, "heldBy": merged[held]})
        elif files.get(up) and files.get(down):
            judged.append({"stage": up, "than": down})
    return judged, retired


def _gather_chain_layers_audit(target: Path, project: str, scan: _FleetScan) -> tuple[Finding, ...]:
    try:
        gen = scan.module()
    except Exception as exc:  # noqa: BLE001 -- unevaluable, never crash
        return (
            Finding(
                source=Source.CHAIN_LAYERS_AUDIT,
                check="chain-layers-audit-unevaluable",
                status=DoctorStatus.WARN,
                message=(f"fleet_scan failed to load — chain layer audit cannot be evaluated ({exc})"),
                evidence={
                    "kind": "chain-layers-audit-unevaluable",
                    UNEVALUABLE_EVIDENCE_KEY: True,
                    "project": project,
                    "detail": str(exc),
                    "subject": "scripts/fleet_scan.py",
                },
            ),
        )

    # Point generate.py's REPO_ROOT at *this* target so _resolve/_stage_globs
    # seed the live or fixture tree without forking their glob tables
    # (FR-152: never silently audit another checkout).
    saved_root = getattr(gen, "REPO_ROOT", None)
    saved_dreams = getattr(gen, "DREAMS_DIR", None)
    saved_pixi = getattr(gen, "_PIXI_TASKS", None)
    root = target.resolve()
    try:
        gen.REPO_ROOT = root
        gen.DREAMS_DIR = root / "docs" / "dreams"
        if hasattr(gen, "_PIXI_TASKS"):
            gen._PIXI_TASKS = None
        stages = tuple(gen.FLEET_STAGES)
        na = set(gen.FLEET_NA.get(project, set()))
        if project not in getattr(gen, "FLEET_UX", set()):
            na |= {"ux"}
        # Primary chain: slug == project (station's own chain). Only that
        # project's globs are resolved — sibling project trees are never
        # walked (FR-152).
        globs = gen._stage_globs(project, project, primary=True)
        layers: dict[str, bool] = {}
        files: dict[str, list[str]] = {}
        for st in stages:
            if st == "verify":
                # generate.py: not a file — a declared pixi gate. Prefer the
                # same candidates; when pixi.toml is absent (fixtures), treat
                # as absent rather than inventing a second rule.
                try:
                    tasks = gen._pixi_tasks()
                except Exception:  # noqa: BLE001
                    tasks = set()
                candidates = [
                    f"{project}-test",
                    f"{project.removeprefix('pyforge-')}-test",
                ] + list(getattr(gen, "FLEET_VERIFY_ALIAS", {}).get(project, ()))
                gate = next((t for t in candidates if t in tasks), "")
                layers[st] = bool(gate)
                files[st] = [gate] if gate else []
                continue
            found = gen._resolve(globs.get(st, []))
            files[st] = found
            layers[st] = bool(found)
    finally:
        if saved_root is not None:
            gen.REPO_ROOT = saved_root
        if saved_dreams is not None:
            gen.DREAMS_DIR = saved_dreams
        if hasattr(gen, "_PIXI_TASKS"):
            gen._PIXI_TASKS = saved_pixi

    # A project the planning store holds no initiative for is unevaluable —
    # distinguishes "all layers missing on a real station" from "typo slug".
    # Doctor Story 83.10: the initiative comes from the store adapter (Story 83.1),
    # never from a store path of this module's own.
    try:
        store.initiative_folder(root, project)
    except (store.StoreUnavailable, PlanningStoreError) as exc:
        return (
            Finding(
                source=Source.CHAIN_LAYERS_AUDIT,
                check="chain-layers-audit-unevaluable",
                status=DoctorStatus.WARN,
                message=(
                    f"project {project!r} has no initiative in the planning store — "
                    "chain layer audit cannot be evaluated"
                ),
                evidence={
                    "kind": "chain-layers-audit-unevaluable",
                    UNEVALUABLE_EVIDENCE_KEY: True,
                    "project": project,
                    "detail": str(exc),
                    "subject": project,
                },
            ),
        )

    applicable = [s for s in stages if s not in na]
    present = [s for s in applicable if layers[s]]
    missing = [s for s in applicable if not layers[s]]

    # CAP-3 coherence/staleness: reuse scan_fleet's live row for this project.
    fleet = scan.fleet()
    fleet_row = next(
        (r for r in fleet.get("rows", []) if r.get("project") == project and r.get("slug") == project),
        None,
    )
    if fleet_row is None:
        fleet_row = next(
            (r for r in fleet.get("rows", []) if r.get("project") == project),
            None,
        )
    if fleet_row is None:
        return (
            Finding(
                source=Source.CHAIN_LAYERS_AUDIT,
                check="chain-layers-audit-unevaluable",
                status=DoctorStatus.WARN,
                message=(f"project {project!r} has no fleet chain row — CAP-3 audit cannot be evaluated"),
                evidence={
                    "kind": "chain-layers-audit-unevaluable",
                    UNEVALUABLE_EVIDENCE_KEY: True,
                    "project": project,
                    "detail": "no fleet row",
                },
            ),
        )

    orphan_kinds = scan.orphans().get(project, [])
    # Doctor Story 83.10: a feeds edge is judged only where both of its ends are
    # files of their own; a retired edge's finding is dropped before the verdict.
    judged, retired = _feeds_edges(gen._FEEDS, files, fleet_row.get("merged") or {})
    retired_pairs = {(edge["stage"], edge["than"]) for edge in retired}
    stale_by = [
        item
        for item in fleet_row.get("staleBy") or []
        if not (item.get("kind") == "feeds" and (item.get("stage"), item.get("than")) in retired_pairs)
    ]
    chain_audit = gen._chain_audit_verdict({**fleet_row, "staleBy": stale_by}, orphan_kinds)
    chain_audit["checkpoints"]["staleness"]["judgedEdges"] = judged
    chain_audit["checkpoints"]["staleness"]["retiredEdges"] = retired

    findings: list[Finding] = []
    for cp_name, check in _CHAIN_AUDIT_CHECKPOINTS:
        cp = chain_audit["checkpoints"][cp_name]
        findings.append(
            _checkpoint_finding(
                project,
                cp_name,
                check,
                cp["pass"],
                {k: v for k, v in cp.items() if k != "pass"},
            )
        )

    verdict_pass = chain_audit["verdict"] == "pass"
    findings.append(
        Finding(
            source=Source.CHAIN_LAYERS_AUDIT,
            check="chain-audit-verdict",
            status=DoctorStatus.OK if verdict_pass else DoctorStatus.FAIL,
            message=(
                f"project {project}: CAP-3 chain audit pass"
                if verdict_pass
                else f"project {project}: CAP-3 chain audit fail"
            ),
            evidence={
                "kind": "chain-audit-verdict",
                "project": project,
                "verdict": chain_audit["verdict"],
                "checkpoints": chain_audit["checkpoints"],
                "layers": layers,
                "files": files,
                "na": sorted(na),
                "present": present,
                "missing": missing,
                "stages": list(stages),
            },
        )
    )

    # Layer-presence summary retained for 17.3 continuity (warn-only detail).
    findings.append(
        Finding(
            source=Source.CHAIN_LAYERS_AUDIT,
            check="chain-layers-audit",
            status=DoctorStatus.OK if not missing else DoctorStatus.WARN,
            message=(
                f"project {project}: {len(present)}/{len(applicable)} chain layers "
                f"present" + (f"; missing: {', '.join(missing)}" if missing else "")
            ),
            evidence={
                "kind": "chain-layers-audit",
                "project": project,
                "layers": layers,
                "files": files,
                "na": sorted(na),
                "present": present,
                "missing": missing,
                "stages": list(stages),
                "chainAudit": chain_audit,
            },
        )
    )
    return tuple(findings)


def _gather_chain_completeness(target: Path) -> tuple[Finding, ...]:
    # Derived ONCE here rather than inside `_check_chain_completeness`, so the
    # OK Finding below can say whether INV-C was actually evaluated. It cannot
    # be recomputed there and here independently for the same reason
    # `_gather_dashboard_drift` derives `projects` once: two copies can
    # silently disagree the moment either is edited.
    board = _board_lines(target / "docs" / "dashboard" / "data.js")
    try:
        held, raw = _check_chain_completeness(target, board)
    except store.StoreUnavailable as exc:
        return (store.unevaluable(Source.CHAIN_COMPLETENESS, str(exc)),)
    if held == 0:
        # Story 56.4 (DOCTOR-CAP-93): no initiative, no subject -- one cannot-evaluate WARN, never an OK
        # over nothing.
        return (store.unevaluable(Source.CHAIN_COMPLETENESS, f"the planning store under {target} holds no initiative"),)
    if not raw:
        # NEVER ASSERT AN INVARIANT THAT WAS NOT EVALUATED. An unreadable or
        # structurally-wrong `data.js` makes `_board_lines` return None, which
        # is the spec's own "INV-C silently skipped; INV-A/B/D unaffected" row
        # -- so the message says whether the board was read.
        return (
            Finding(
                source=Source.CHAIN_COMPLETENESS,
                check="chain-completeness",
                status=DoctorStatus.OK,
                message=(
                    "every capability line is covered, and entries, plans and board agree"
                    if board is not None
                    else "every capability line is covered and entries and plans agree; "
                    "INV-C (Guildhall data.js) is retired, so INV-C was NOT "
                    "evaluated"
                ),
                evidence={"projects": held, "board_read": board is not None},
            ),
        )
    return tuple(
        Finding(
            source=Source.CHAIN_COMPLETENESS,
            check=item["kind"],
            status=DoctorStatus.WARN if item.get("warn") else DoctorStatus.FAIL,
            message=f"{item['project']}: {item['detail']}",
            evidence={
                "inv": item["inv"],
                "project": item["project"],
                "subject": item["subject"],
                "status": item["status"],
                "remedy": item["remedy"],
                **({"ids": item["ids"]} if "ids" in item else {}),
            },
        )
        for item in raw
    )


# === gather_dashboard_drift (scope="repo", FR-7 reintroduction gate) ========
#
# Ported from scripts/dashboard_drift_check.py -- see that script's own module
# docstring for the full three-way rationale (stale-done, missing-story,
# twin-stale/twin-missing/twin-ahead) and why this check is LOCAL-ONLY: it
# reads each project's gitignored Tier-3 `sprint-status.yaml`, invisible to CI.

_DRIFT_STORY_HEADING = re.compile(r"^###\s+Story\s+([0-9]+\.[0-9]+[a-z]?)\s*[:—-]")
_DRIFT_DONE = frozenset({"done"})


def _load_foreign_module(path: Path, mod_name: str):
    """``exec_module`` the Python file at ``path`` and return it -- the body
    behind ``_load_dashboard_generate``, the same
    ``importlib.util.spec_from_file_location`` dynamic load the original
    ``dashboard_drift_check.py`` already used (Boundaries: preserve, don't
    redesign). WHICH file is the caller's call, and it must never be one from
    the tree being judged (``locate_checkout_script``, Story 40.1).

    Sole caller since Story 6.9: ``gather_check_layout`` used to share this
    helper via its own ``_load_check_layout`` (dynamically loading
    ``check_layout.py`` to reuse its assertions), but that origin file was
    deleted and its logic ported into this module as permanent code -- and
    that ported code was itself deleted on 2026-09-14, once the retired
    console made it unreachable. There is nothing left for it to load. This
    helper's own hardening was originally consolidated from two near-copies
    that had already drifted (only one had the ``sys.path``/``sys.modules``
    guards below); kept as ONE helper rather than trimmed back to inline
    code, since a future gather reusing another station's script the same
    way ``gather_dashboard_drift`` reuses ``generate.py`` would need it again.

    Three things this adds over a bare ``exec_module``, each guarding the
    Doctor PROCESS from a file it does not own:

    * ``sys.path`` is snapshotted and restored. ``generate.py`` does an
      unguarded ``sys.path.insert(0, REPO_ROOT/"scripts")`` at import time --
      harmless in the one-shot script this was ported from, but here it
      permanently prepends an ARBITRARY ``target``'s ``scripts/`` to Doctor's
      import path and grows it on every call, so a later import inside Doctor
      could resolve against a foreign tree.
    * A half-initialised module is not left behind in ``sys.modules`` when
      ``exec_module`` raises.
    * ``SystemExit`` is converted to a plain ``Exception``. A foreign file is
      free to call ``sys.exit()`` at import; ``SystemExit`` is a
      ``BaseException``, so ``degrade_on_exception`` -- which documents that
      it deliberately never catches one -- would let it escape the gather and
      break ``gather_dashboard_drift``'s own "never a raised exception"
      contract. The since-deleted ``_load_data_js`` made the same conversion
      for the same reason; the loader had been left out. ``KeyboardInterrupt``
      is NOT converted.
    """
    if not path.is_file():
        raise FileNotFoundError(f"{path} not found")
    spec = importlib.util.spec_from_file_location(mod_name, path)
    if spec is None or spec.loader is None:
        raise ImportError(f"cannot load a module spec for {path}")
    mod = importlib.util.module_from_spec(spec)
    saved_modules = dict(sys.modules)
    sys.modules[mod_name] = mod
    saved_path = list(sys.path)
    try:
        spec.loader.exec_module(mod)
    except SystemExit as exc:
        sys.modules.clear()
        sys.modules.update(saved_modules)
        raise RuntimeError(f"{path} called sys.exit({exc.code!r}) at import") from exc
    except BaseException:
        sys.modules.clear()
        sys.modules.update(saved_modules)
        raise
    finally:
        sys.path[:] = saved_path
    sys.modules.clear()
    sys.modules.update(saved_modules)
    return mod


# --- the one loader of a script Doctor executes ------------------------------
#
# ``_load_dashboard_generate`` ``exec_module``s ``scripts/fleet_scan.py`` -- the
# parsers extracted from the retired Guildhall generator -- and it is LIVE: its
# caller ``_gather_chain_layers_audit`` runs on every
# ``chain-completeness --layers --project <slug>`` (Story 17.3 / 21.1), and the
# fixture tests in ``test_sources_board_chain_layers_audit.py`` cover it.
#
# The file it executes comes from the CHECKOUT Doctor lives in
# (``locate_checkout_script``), never from ``target``. ``target`` is the tree
# being JUDGED, and a judged tree's ``scripts/*.py`` is data: resolving the code
# from it let any caller that handed ``gather(target)`` another tree run that
# tree's Python with Doctor's privileges (DW-FU-6-5-9, Story 40.1). ``target``
# still supplies every byte of DATA the audit reads -- the loader re-points the
# script's ``REPO_ROOT`` / ``DREAMS_DIR`` / ``ARCHIVE_DREAMS_DIR`` /
# ``_PIXI_TASKS`` at it (the script fixes the first three at import from the
# checkout's own root, so a name missing from that list would silently read the
# checkout's files) -- and with no checkout above Doctor the load raises
# ``FileNotFoundError``, which ``_gather_chain_layers_audit`` reports as
# ``chain-layers-audit-unevaluable``.


def _load_dashboard_generate(target: Path):
    """Import the checkout's ``scripts/fleet_scan.py`` and point it at ``target``.

    The code is Doctor's own checkout's, the data is ``target``'s (see the block
    comment above).
    """
    gen = _load_foreign_module(
        locate_checkout_script("fleet_scan.py"),
        "_doctor_board_fleet_scan",
    )
    root = target.resolve()
    gen.REPO_ROOT = root
    if hasattr(gen, "DREAMS_DIR"):
        gen.DREAMS_DIR = root / "docs" / "dreams"
    if hasattr(gen, "ARCHIVE_DREAMS_DIR"):
        gen.ARCHIVE_DREAMS_DIR = root / "archive" / "docs" / "dreams"
    if hasattr(gen, "_PIXI_TASKS"):
        gen._PIXI_TASKS = None
    return gen


def _no_system_exit(fn):
    """Run ``fn``, converting a ``SystemExit`` it raises into a plain
    ``RuntimeError`` so ``degrade_on_exception`` can see it.

    Both ``gather_dashboard_drift`` and ``gather_check_layout`` CALL functions
    off a dynamically ``exec_module``'d file owned by another station, and such
    a file is free to ``sys.exit()`` from inside a function, not only at import
    time. ``_load_foreign_module`` already makes this conversion for the import
    itself; without the same guard at the call sites a ``SystemExit`` (a
    ``BaseException``, which ``degrade_on_exception`` documents that it
    deliberately never catches) escaped both gathers and broke their own
    "never a raised exception" contract. ``KeyboardInterrupt`` is NOT
    converted.
    """
    try:
        return fn()
    except SystemExit as exc:
        raise RuntimeError(f"a dynamically loaded file called sys.exit({exc.code!r}) at call time") from exc


_RETIRED_CONSOLE_FILES = (
    Path("docs/dashboard/generate.py"),
    Path("docs/dashboard/data.js"),
    Path("docs/dashboard/check_render.js"),
    Path("scripts/dashboard_watch.py"),
)


def _manifest_task_names(text: str) -> set[str]:
    """Every task name a pixi manifest defines: the top-level table, each feature's, and each target's of either, as a
    table header or an inline key (steward Story 159.4 and its review: the factory's tasks left `local-recipes`, so a
    retired task can return in any of them). A manifest that does not parse falls back to table headers."""
    try:
        manifest = tomllib.loads(text)
    except tomllib.TOMLDecodeError:
        return set(re.findall(r"^\[(?:feature\.[\w-]+\.)?(?:target\.[\w-]+\.)?tasks\.([\w-]+)\]", text, re.MULTILINE))
    tables = [manifest, *(f for f in (manifest.get("feature") or {}).values() if isinstance(f, dict))]
    names: set[str] = set()
    for table in tables:
        names.update(table.get("tasks") or {})
        for target in (table.get("target") or {}).values():
            if isinstance(target, dict):
                names.update(target.get("tasks") or {})
    return names


_RETIRED_CONSOLE_TASKS = (
    "dashboard-gen",
    "dashboard-watch",
    "dashboard-check",
    "dashboard-drift-check",
)


def gather_dashboard_drift(target: Path) -> tuple[Finding, ...]:
    """FR-7 reintroduction gate: the Guildhall generator and its four pixi
    tasks must stay gone. Kedro-Viz is out of scope.
    """
    return degrade_on_exception(
        Source.DASHBOARD_DRIFT,
        "dashboard-drift",
        lambda: _gather_dashboard_drift(target),
    )


def _gather_dashboard_drift(target: Path) -> tuple[Finding, ...]:
    findings: list[Finding] = []
    for rel in _RETIRED_CONSOLE_FILES:
        path = target / rel
        if path.is_file():
            findings.append(
                Finding(
                    source=Source.DASHBOARD_DRIFT,
                    check="dashboard-drift",
                    status=DoctorStatus.FAIL,
                    message=f"retired Guildhall path reintroduced: {rel.as_posix()}",
                    evidence={"kind": "retired-console-reintroduced", "path": rel.as_posix()},
                )
            )
    pixi = target / "pixi.toml"
    if pixi.is_file():
        defined = _manifest_task_names(pixi.read_text(encoding="utf-8"))
        for task in _RETIRED_CONSOLE_TASKS:
            if task in defined:
                findings.append(
                    Finding(
                        source=Source.DASHBOARD_DRIFT,
                        check="dashboard-drift",
                        status=DoctorStatus.FAIL,
                        message=f"retired pixi task reintroduced: {task}",
                        evidence={"kind": "retired-console-task", "task": task},
                    )
                )
    if findings:
        return tuple(findings)
    return (
        Finding(
            source=Source.DASHBOARD_DRIFT,
            check="dashboard-drift",
            status=DoctorStatus.OK,
            message=("Guildhall generator, data.js, and the four dashboard pixi tasks stay gone"),
            evidence={"retired": True},
        ),
    )


# === gather_check_layout =====================================================
#
# This section once held a full browser-driven layout gate, ported from
# docs/dashboard/check_layout.py: it launched chromium over a served
# docs/dashboard/, measured the Guildhall console bar at five widths x five
# font-pressures, and kept "could not measure" and "measured, and it is broken"
# on deliberately separate verdicts. See that origin script's own module
# docstring, and this file's git history, for the rationale and the two live
# incidents behind it (a broken status chip surviving three green gates; the
# fix for it trading one visual bug for another).
#
# DELETED 2026-09-14 (DW-DASHBOARD-DEAD-CODE-1). The Guildhall console retired;
# docs/dashboard/{generate.py,data.js,index.html} are gone and
# `retired-console-check` FAILS CI if any returns. `gather_check_layout` below
# had already been reduced to a pure retirement assertion -- FAIL if a retired
# path reappears, OK otherwise -- and an AST call-graph pass proved the whole
# orchestration island beneath it (`_run_check_layout`, `_serve_layout_dir`,
# `_check_layout_geometry`, `_layout_chip_rows`, `_suppress_close` and the ten
# `_LAYOUT_*` probe constants) had NO live caller at all: `_run_check_layout`
# was called by nothing, and everything else only by it. The same pass found a
# second orphan island on the dashboard-drift side (`_check_dashboard_drift` ->
# `_check_project_dashboard_drift` -> `_drift_epics_md_ids`, plus `_load_data_js`
# and `_board_projects`), deleted with it -- 494 lines, zero behaviour change,
# verified by byte-comparing this module's `--json` findings before and after.
#
# Nothing registered was touched: both gathers, their DISPATCH entries, their
# `Source` members and `report-schema.json` are unchanged. Only `_LAYOUT_CHECK`
# survives here, because the live gather still emits it as the check name.
#
# If the console is ever revived, this is a rewrite against whatever replaces
# it, not a revert -- the deleted code measured a bar that no longer exists.

_LAYOUT_CHECK = "console-bar-layout"

# --- ported verbatim from docs/dashboard/check_layout.py's own module-level
# constants (see that script's history, recoverable via
# `git show HEAD~1:docs/dashboard/check_layout.py` after this story's
# deletion commit) -- values and comments carried unchanged.

# Widths above the 720px collapse breakpoint, where the three-column grid is
# live and all four assertions apply; plus one below it, where stacking is the
# designed behaviour and only no-overlap/in-bounds are meaningful.
# demand -- carried verbatim; unused in the origin too (dead there already,
# not a porting artifact).

# Chips inside the status row. `#chip-gen` deliberately excluded -- it lives in
# `.cbrow` now, and treating it as a row member made the gate report a phantom
# "bar wrapped to 2 rows" (the two elements are in different containers, at the
# same one-line bar height of 34px).

# Font sizes in px applied to `.cchip`. 11 is the design size; the rest simulate
# a wider font face or a zoomed browser, which is how the operator hits at 11px
# what a runner does not. Above 11 the bar is EXPECTED to grow taller as the
# outer chips wrap -- that is the correct degradation -- so the one-row assertion
# is scoped to the design size only. Centring and non-overlap must hold at ALL
# sizes; they are the invariants.


class _LayoutQuietHandler(http.server.SimpleHTTPRequestHandler):
    """SimpleHTTPRequestHandler logs every GET to stderr, which buries the one
    line a detector is supposed to emit. A gate's output is its whole product.

    Ported verbatim from the origin's own ``_QuietHandler``; renamed only to
    keep this module's ``_Layout*``/``_layout_*`` prefix consistent now that
    it lives beside ``board.py``'s other sources."""

    def log_message(self, *_args):  # noqa: D102
        pass


def _layout_warn(message: str, target: Path) -> tuple[Finding, ...]:
    return (
        Finding(
            source=Source.CHECK_LAYOUT,
            check=_LAYOUT_CHECK,
            status=DoctorStatus.WARN,
            message=message,
            evidence={"target": str(target)},
        ),
    )


def gather_check_layout(target: Path) -> tuple[Finding, ...]:
    """Judge whether the Guildhall console bar's status chips actually
    render without overlapping, clipping, or escaping the bar -- the library
    form of ``docs/dashboard/check_layout.py``'s own ``main()``, minus the
    print/exit CLI surface.

    NEVER CLAIMS GREEN IT DID NOT MEASURE, mirroring the original's own
    contract (its docstring: "a detector that cannot run reports unknown,
    never green"). A missing ``data.js``, an unimportable ``playwright``, no
    launchable chromium, or a bar that never rendered at any width all
    degrade to exactly ONE WARN ``Finding`` -- never a FAIL, never a raised
    exception. An INDIVIDUAL width that could not be measured while others
    were adds one WARN ``Finding`` of its own and leaves the measured
    widths' real verdict intact (see ``_run_check_layout`` for why
    cannot-measure must not be reported as a layout FAIL). ``playwright``
    stays an optional, try/except-guarded import here: this package's pixi
    env does not install it (Boundaries).

    Story 6.9: no longer gates on loading ``check_layout.py`` -- the
    assertions are permanent code in this module now (see the section header
    above), so there is nothing left to fail to load.
    """
    retired = target / "docs" / "dashboard" / "data.js"
    generator = target / "docs" / "dashboard" / "generate.py"
    if retired.is_file() or generator.is_file():
        return (
            Finding(
                source=Source.CHECK_LAYOUT,
                check=_LAYOUT_CHECK,
                status=DoctorStatus.FAIL,
                message="retired Guildhall console blob reintroduced",
                evidence={
                    "data_js": retired.is_file(),
                    "generate_py": generator.is_file(),
                },
            ),
        )
    return (
        Finding(
            source=Source.CHECK_LAYOUT,
            check=_LAYOUT_CHECK,
            status=DoctorStatus.OK,
            message="Guildhall layout gate retired with the generator; Kedro-Viz is not measured",
            evidence={"retired": True},
        ),
    )
