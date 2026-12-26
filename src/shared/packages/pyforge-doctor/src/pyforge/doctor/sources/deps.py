"""The forward-dependency gather filter -- Doctor's verdict on the one defect
``bmad-loop``'s own picker is structurally blind to (Story 6.7, FR-15).

THE DEFECT THIS CATCHES
------------------------
``bmad-loop``'s picker (``next_actionable`` in ``bmad_loop.sprintstatus``,
called from ``engine.py``'s ``_pick_next``) is a strict file-order scan within
the current epic. It has no ``depends_on`` concept at all. It only ever checks
whether a story's status is actionable.

A story declares its real dependencies in its entry's ``after`` list. When
that dependency names a story from a LATER epic than the one
declaring it, the engine cannot tell -- it will dispatch the dependent story
the moment its own epic's earlier stories clear, and burn a real dev attempt
(plus review cycles) on work that structurally cannot complete yet.

ON THE TICKET TREE (doctor Story 83.2, DOCTOR-CAP-93)
------------------------------------------------------
The dependency is each ``[[entry]]``'s ``after``
list, read through the store adapter (``sources/store.py``) over the nine
initiatives, and a story's status is its plan's. ``tickets.py`` waits on
``after`` itself, but counts a prerequisite as met at ``in-review`` (and lets
a ``built`` one satisfy it); this source does not take that verdict from it
and judges each prerequisite's status itself: met only at ``done`` (Epic 83's
HARD boundaries, as marshal's Epic 139 holds). A wait is FORWARD when it names
an entry later in build order (epics as ``tickets.toml`` lists them, entries
as written), or a whole epic listed later; only a forward wait is judged, and
only while the entry waiting is actionable (no plan, ``backlog`` or
``ready-for-dev``). An ``after``
item is an entry's reference (``<epic id>.<entry id>``), a sibling's id, or an
epic's slug (the whole epic). ``tickets.py``'s tree flags (``unpinned_after``, ``undeclared_after``,
``order_conflict``) are not read here: running the script is a child process
of five to nine seconds per initiative (measured 2026-12-16), against the
five-second budget of a pre-flight, and AD-5 keeps every child process in
``cli_bridge``. An entry's wait on a later epic is judged here from the tree
itself, which is the ticket half of ``order_conflict``. Doctor Story 83.11's
``ticket-trace`` reads them, running the script through ``cli_bridge``.

Found live 2026-08-03 in pyforge-marshal: ``2-3`` (deps ``S-3.2``), ``2-7``
(deps ``S-4.1``), and ``8-5`` (deps ``S-10.2``). All three already documented
their forward dependency in prose; it just never reached the file the engine
reads.

THE FIX (not this source's job -- this only reports a MISSING fix)
------------------------------------------------------------------
Mark the forward-dependent entry ``blocked`` (``tickets.py mark``), or move its
prerequisite before it in build order. The actionable set excludes anything that
is not ``backlog``/``ready-for-dev``.

WHY THIS MODULE RESTATES THE HARNESS ENUM (AD-13)
--------------------------------------------------
``scripts/forward_dependency_check.py`` imported
``bmad_loop.sprintstatus.ACTIONABLE_STATUSES`` -- *derived, never restated*, so
the check could not drift from real engine behaviour. Re-homing the detector
into Doctor made that import a liability rather than a virtue:

* Doctor is a deliberately lean package (7 conda dependencies) whose contract
  is a five-second pre-flight (NFR-4, counter-metric SM-C1). ``bmad_loop`` is
  3.3 MB across 33 modules, git-pinned.
* AD-11's rule is about MACHINERY, not package names: a verdict assembled from
  the judged station's own machinery fails in exactly the case worth checking
  -- when that machinery is what broke. ``bmad_loop`` IS the machinery this
  source judges the blindness of.
* One check's dependency would have become the whole CLI's: a ``bmad-loop``
  resolution failure would take ``check``, ``monitor`` and ``diagnose`` down
  with it.

So the set is restated below, and the *invariant* moved from runtime import to
test-time equality -- see ``ACTIONABLE_STATUSES``' own comment. The practical
gain is measurable, not theoretical: CI runs detectors on plain ``setup-python``
with no pixi and no ``bmad_loop``, so the original script reports UNKNOWN
(``exit 2``) there. Dropping the import is what lets this check run in CI at all.

INDEPENDENCE
------------
This module imports no station package and no harness. Charter §6 is satisfied
structurally: the verdict keeps working when ``pyforge.marshal`` and
``bmad_loop`` are both absent, broken, or wrong. Asserted by
``tests/unit/test_sources_deps_independence.py``.

COVERAGE -- four classes, keyed on MACHINE-READABLE references
---------------------------------------------------------------
A station is ``measured`` only when every dependency declaration it makes is
machine-readable. Reporting is deliberately conservative, because this
detector's own bookkeeping was itself a false green until 2026-08-08: coverage
was gated on any declaration's *text* rather than a parseable *reference*, so
mason reported measured-and-clean with 0 of 30 declarations readable.

* ``measured``     -- every declaration resolved, or explicitly declared none.
* ``partial``      -- an ``after`` item that names no entry and no epic; the
                      ratio is named, so a station can never read as fully
                      verified.
* ``no-dispatch``  -- the ledger positively shows 0 actionable stories, so
                      nothing can be dispatched early. A measured fact about
                      the LEDGER, never a parse-cleanliness claim.
* ``unmeasured``   -- no declaration and work remains, or the ledger is
                      unreadable. No data is not the same as no risk.
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from pathlib import Path

from ..models import UNEVALUABLE_EVIDENCE_KEY, DoctorStatus, Finding, Source
from . import store

# The same set ``bmad_loop.sprintstatus`` declares, RESTATED rather than
# imported -- see this module's docstring and AD-13 for why.
#
# The invariant that the import used to buy is not dropped, it MOVED:
# ``.agents/skills/conda-forge-expert/tests/meta/test_actionable_statuses_conformance.py``
# imports the installed ``bmad_loop`` and asserts SET EQUALITY against the
# literal below, parsed out of this file with ``ast``. That test imports
# ``bmad_loop`` unconditionally and FAILS -- never skips -- when it is absent,
# which is the only reason this restatement is safe.
#
# Keep this a plain literal of ``str``. The conformance test reads it as an AST
# literal, so a computed value would defeat the comparison rather than trip it.
ACTIONABLE_STATUSES = frozenset({"backlog", "ready-for-dev"})


def _finding(status: DoctorStatus, check: str, message: str, **evidence) -> Finding:
    return Finding(
        source=Source.FORWARD_DEPENDENCY,
        check=check,
        status=status,
        message=message,
        evidence=evidence,
    )


#: The statuses of an entry that can still be dispatched: ``ACTIONABLE_STATUSES`` and ``planned``, the status
#: ``pyforge.core.ticket_tree`` gives an entry with no story file and no plan.
_V7_ACTIONABLE = ACTIONABLE_STATUSES | {"planned"}

#: What an ``after`` item waits on: ``("entry", <ref>)`` or ``("epic", <slug>)``.
_Target = tuple[str, str]


def _after_items(entry: store.EntryTicket) -> list[object]:
    """The entry's ``after`` items as written, from the reader's row the adapter holds (marshal Story 139.27)."""
    return list(entry.after)


def _number(text: str) -> str:
    return str(int(text)) if text.isdigit() else text


def _target(
    item: object,
    entry: store.EntryTicket,
    refs: Mapping[str, store.EntryTicket],
    slugs_by_id: Mapping[str, str],
) -> _Target | None:
    """What one ``after`` item of ``entry`` waits on, or ``None`` when it names nothing in the tree: a sibling's id
    (an integer, or digits), ``<epic id>.<entry id>``, an epic's slug, or ``<epic id>.*`` for the whole epic."""
    if isinstance(item, bool) or not isinstance(item, int | str):
        return None
    text = str(item).strip()
    if text.isdigit():
        ref = f"{entry.epic.id}.{_number(text)}"
        return ("entry", ref) if ref in refs else None
    if text in slugs_by_id.values():
        return ("epic", text)
    head, dot, tail = text.partition(".")
    if not dot:
        return None
    if tail == "*":
        slug = slugs_by_id.get(_number(head))
        return ("epic", slug) if slug is not None else None
    ref = f"{_number(head)}.{_number(tail)}"
    return ("entry", ref) if ref in refs else None


def _forward_waits(
    entry: store.EntryTicket,
    targets: Sequence[_Target],
    order: Mapping[str, int],
    refs: Mapping[str, store.EntryTicket],
    epic_order: Mapping[str, int],
    members: Mapping[str, list[store.EntryTicket]],
) -> list[tuple[str, str]]:
    """``[(what, its status)]`` for each wait of ``entry`` on something later in build order that is not met: an
    entry whose plan does not read ``done``, or an epic with an entry that does not (or with no entry at all)."""
    out: list[tuple[str, str]] = []
    for kind, key in targets:
        if kind == "entry":
            if order[key] > order[entry.ref] and refs[key].status != "done":
                out.append((key, refs[key].status))
        elif epic_order[key] > epic_order[entry.epic.slug]:
            open_ = [m.status for m in members.get(key, []) if m.status != "done"]
            if open_ or not members.get(key):
                out.append((key, ", ".join(sorted(set(open_))) or "no entry"))
    return out


def gather_forward_dependency(target: Path) -> tuple[Finding, ...]:
    """Doctor's verdict on forward waits across every initiative of the ticket tree (doctor Story 83.2).

    Reads each initiative's entries through the store adapter (``sources/store.py``): each ``[[entry]]``'s ``after``
    in build order and the status of each entry's plan. Imports no station package and no harness (AD-11/AD-13) and
    starts no process. Degrades rather than raising: a store the adapter cannot read is one cannot-evaluate
    ``coverage`` WARN, and an initiative it cannot read is that initiative's ``unmeasured`` WARN, never a silent
    pass.
    """
    findings: list[Finding] = []
    unmeasured: list[tuple[str, str | None]] = []
    no_dispatch: list[tuple[str, int]] = []
    partial: list[tuple[str, int, int, list[str]]] = []
    measured = 0

    try:
        names = store.initiatives(target)
        if not names:
            raise store.StoreUnavailable(f"the planning store under {target} holds no initiative")
    except store.StoreUnavailable as exc:
        return (
            _finding(
                DoctorStatus.WARN,
                "coverage",
                f"cannot evaluate: {exc} — no ticket tree to read, so forward-dependency coverage is unknown, not "
                "clean.",
                reason=str(exc),
                **{UNEVALUABLE_EVIDENCE_KEY: True},
            ),
        )

    for name in names:
        slug = f"pyforge-{name}"
        try:
            entries = store.entries(target, name)
        except store.StoreUnavailable as exc:
            unmeasured.append(
                (slug, f"{slug}: the ticket tree cannot be read ({exc}) — coverage unknown, not asserted clean.")
            )
            continue
        if not entries:
            continue

        # NO-DISPATCH is checked FIRST because it dominates every other class: an initiative with nothing
        # actionable cannot suffer this defect at all, whatever its `after` lists name. A measured claim about the
        # statuses, never a claim that every `after` resolved.
        if not any(entry.status in _V7_ACTIONABLE for entry in entries):
            no_dispatch.append((slug, len(entries)))
            continue

        declared = [(entry, items) for entry in entries if (items := _after_items(entry))]
        if not declared:
            unmeasured.append((slug, None))
            continue

        refs = {entry.ref: entry for entry in entries}
        order = {entry.ref: index for index, entry in enumerate(entries)}
        epic_order: dict[str, int] = {}
        slugs_by_id: dict[str, str] = {}
        members: dict[str, list[store.EntryTicket]] = {}
        for entry in entries:
            epic_order.setdefault(entry.epic.slug, len(epic_order))
            slugs_by_id.setdefault(entry.epic.id, entry.epic.slug)
            members.setdefault(entry.epic.slug, []).append(entry)
        for epic in store.epics(target, name):
            epic_order.setdefault(epic.slug, len(epic_order))
            slugs_by_id.setdefault(epic.id, epic.slug)

        # Coverage is keyed on an `after` item that RESOLVES, not on its presence: an item naming nothing in the
        # tree is a declared dependency this check cannot judge.
        resolved: list[tuple[store.EntryTicket, list[object], list[_Target]]] = []
        unreadable: list[str] = []
        total = 0
        for entry, items in declared:
            targets: list[_Target] = []
            for item in items:
                total += 1
                found = _target(item, entry, refs, slugs_by_id)
                if found is None:
                    unreadable.append(f"{entry.ref}: {item}")
                else:
                    targets.append(found)
            resolved.append((entry, items, targets))
        if unreadable:
            partial.append((slug, total - len(unreadable), total, unreadable[:2]))
        else:
            measured += 1

        for entry, items, targets in resolved:
            if entry.status not in _V7_ACTIONABLE:
                continue
            forward = _forward_waits(entry, targets, order, refs, epic_order, members)
            if not forward:
                continue
            waits = ", ".join(f"{what} ({status})" for what, status in forward)
            findings.append(
                _finding(
                    DoctorStatus.FAIL,
                    "forward-dep",
                    f"{slug}/{entry.ref} ({str(entry.table.get('title', ''))[:50]!r}): after={[str(i) for i in items]!r} "
                    f"waits on {waits}, later in build order and not done, but the entry reads {entry.status!r} "
                    "(actionable). tickets.py counts an in-review or built prerequisite as met, so the entry can be "
                    "picked before its prerequisite lands. Mark it `blocked` (`tickets.py mark`), or move the "
                    "prerequisite before it in build order.",
                    station=slug,
                    story=entry.ref,
                    ledger_key=entry.ledger_key,
                    deps=[str(item) for item in items],
                    forward=[what for what, _ in forward],
                    forward_epics=sorted(
                        {what.split(".")[0] if "." in what else what for what, _ in forward},
                        key=lambda e: (not e.isdigit(), int(e) if e.isdigit() else 0, e),
                    ),
                    ledger_status=entry.status,
                )
            )

    for slug, readable, total, examples in partial:
        findings.append(
            _finding(
                DoctorStatus.WARN,
                "partial",
                f"{slug}: only {readable} of {total} dependency declaration(s) resolve to an entry or an epic — the "
                "rest name nothing in the ticket tree, so they are NOT checked for forward waits. Write each `after` "
                "item as `<epic id>.<entry id>`, a sibling's id, an epic's slug or `<epic id>.*`.",
                station=slug,
                readable=readable,
                total=total,
                examples=[ex[:88] for ex in examples],
            )
        )

    # NO-DISPATCH is a measured fact about the statuses, not a problem -- but it must still be REPORTED, or an
    # initiative that cannot suffer this defect becomes indistinguishable from one that was never looked at.
    for slug, total in no_dispatch:
        findings.append(
            _finding(
                DoctorStatus.OK,
                "no-dispatch",
                f"{slug}: 0 of {total} entries are actionable — nothing can be dispatched early. NOT a "
                "parse-cleanliness claim.",
                station=slug,
                ledger_stories=total,
            )
        )

    for slug, message in unmeasured:
        findings.append(
            _finding(
                DoctorStatus.WARN,
                "unmeasured",
                message
                or (f"{slug}: no entry declares `after` and work remains — coverage unknown, not asserted clean."),
                station=slug,
            )
        )

    # The coverage line is ALWAYS emitted, never only on a clean run. It is the
    # summary a caller reads to know how much of the fleet was actually
    # verified, and it is precisely when there ARE findings that "how much did
    # you measure?" matters most -- a red result over 2 measured stations means
    # something different from a red result over 8.
    findings.append(
        _finding(
            DoctorStatus.OK,
            "coverage",
            f"forward-dependency coverage: {measured} measured, {len(partial)} "
            f"partial, {len(no_dispatch)} no-dispatch, {len(unmeasured)} "
            "unmeasured — 'no-dispatch' and 'unmeasured' assert nothing about "
            "Deps parse-cleanliness.",
            measured=measured,
            partial=len(partial),
            no_dispatch=len(no_dispatch),
            unmeasured=len(unmeasured),
        )
    )
    return tuple(findings)
