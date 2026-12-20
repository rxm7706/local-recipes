"""The burn-down-audit source -- a burn-down story reads ``done`` only after its independent audit is written
(``DOCTOR-CAP-103``, doctor Story 78.3).

Same-session review is one of the failure classes of PR #2460's deferral burn-down: the rule that an independent
session audits the run lived only in ``AGENTS.md`` behavioural guideline 8 and the burn-down how-to's step 7, and no
source read a story spec's audit. ``story-status`` cannot hold it, since it reads the gitignored Tier-3 sprint feeds
that no CI checkout has. This source reads the planning store's tracked tree only.

**The subject.** Every plan and story file of the planning store, the list ``frontmatter-duplicate-keys`` reads
(each initiative's through the store adapter, ``store.ticket_files``; doctor Story 83.6, DOCTOR-CAP-104),
its frontmatter parsed with ``chain._frontmatter_parse_text``.

**A burn-down story** is a spec whose frontmatter ``context:`` lists ``docs/how-to/run-a-deferral-burn-down.md``: it
follows that page. A spec that names the page only in ``surface:`` (it edits the page) or only in its body is not one.

**The rule.** When a burn-down story's ``status:`` reads ``done``, its ``## Audit`` section (from that heading to the
next level-two heading) must hold a Markdown table (a header row, a separator row, data rows) with at least one data
row whose every cell is filled; a cell holding only ``-``, ``—``, ``TBD`` or ``TODO`` is empty. Otherwise it is one
FAIL ``burn-down-audit`` naming the spec, its status and what is missing: no section, no table, or no complete row.
A spec whose frontmatter cannot be read but whose text names the page anywhere is a FAIL too, since neither its
``context:`` nor its status can be read. No plan or story file at all is one ``burn-down-audit-unevaluable`` WARN
(``spec-pyforge-doctor:AD-15``), and so is a store, or an initiative of it, that the adapter cannot list
(``store.unevaluable``); a gather that raises is folded into one WARN by the outer ``degrade_on_exception`` net. Both exit 0 in the blocking Detectors step (``DW-doctor-78-3``). Otherwise one OK counts the specs read, the
burn-down stories found and those judged ``done``.

It never judges whether the audit ran in a fresh session: no file records that, and the table is the checkable part.
Plain files, read-only; no station package is imported (``spec-pyforge-doctor:AD-1``).
"""

import re
from pathlib import Path

from ..models import UNEVALUABLE_EVIDENCE_KEY, DoctorStatus, Finding, Source
from . import chain, degrade_on_exception, store
from .frontmatter_duplicate_keys import _ticket_files

#: The how-to a burn-down story follows, named in its frontmatter ``context:``.
_PAGE = "docs/how-to/run-a-deferral-burn-down.md"
_CHECK = "burn-down-audit"
#: ``spec-pyforge-doctor:AD-15``'s ``<source>-unevaluable`` check for a cannot-evaluate WARN.
_CHECK_UNEVALUABLE = "burn-down-audit-unevaluable"
#: The audit section's heading: ``## Audit``, alone or followed by more words.
_AUDIT_HEADING = r"## Audit\b"
#: A cell holding only one of these (compared stripped, upper case) is empty.
_EMPTY_CELLS = ("", "-", "—", "TBD", "TODO")
#: A table row's cells split on each ``|`` that is not escaped as ``\|``.
_CELL_SPLIT = r"(?<!\\)\|"
#: A separator row's cell: dashes, with an optional alignment colon at either end.
_SEPARATOR_CELL = r":?-+:?"


def _story_specs(target: Path) -> tuple[tuple[str, ...], tuple[str, ...]]:
    """Every plan and story file of the planning store under ``target``, sorted, and the reason each part of the
    store the adapter could not list cannot be read (doctor Story 83.6)."""
    return _ticket_files(target)


def _is_burn_down(frontmatter: dict) -> bool:
    """Does a spec's frontmatter ``context:`` (a list, or one string) list the burn-down how-to? An entry is read
    stripped, without a leading ``./`` or a trailing ``#fragment`` (78.3 review, L1)."""
    context = frontmatter.get("context")
    entries = [context] if isinstance(context, str) else context if isinstance(context, list) else []
    return any(str(entry).strip().split("#", 1)[0].removeprefix("./") == _PAGE for entry in entries)


def _status(frontmatter: dict) -> str:
    """A spec's frontmatter ``status:``, stripped and lower case (78.3 review, L1); ``""`` when it has none."""
    return str(frontmatter.get("status") or "").strip().lower()


def _audit_section(text: str) -> str | None:
    """The text of a spec's ``## Audit`` section, from the line after its heading to the next level-two heading;
    ``None`` when it has no such heading."""
    lines = text.split("\n")
    for i, line in enumerate(lines):
        if re.match(_AUDIT_HEADING, line):
            rest = lines[i + 1 :]
            end = next((j for j, after in enumerate(rest) if after.startswith("## ")), len(rest))
            return "\n".join(rest[:end])
    return None


def _cells(row: str) -> list[str]:
    """A Markdown table row's cells, stripped; the outer pipes dropped and an escaped ``\\|`` kept inside its cell."""
    body = row.strip()
    if body.startswith("|"):
        body = body[1:]
    if body.endswith("|") and not body.endswith("\\|"):
        body = body[:-1]
    return [cell.strip() for cell in re.split(_CELL_SPLIT, body)]


def _cell_empty(cell: str) -> bool:
    """Does a cell hold nothing, or only a placeholder (``-``, ``—``, ``TBD``, ``TODO``)?"""
    return cell.strip().upper() in _EMPTY_CELLS


def _audit_missing(text: str) -> str | None:
    """What a spec's audit lacks -- ``"no section"``, ``"no table"`` or ``"no complete row"`` -- or ``None`` when its
    ``## Audit`` section holds a table with at least one data row whose every cell is filled."""
    section = _audit_section(text)
    if section is None:
        return "no section"
    lines = section.split("\n")
    tables = 0
    i = 0
    while i < len(lines):
        if not lines[i].strip().startswith("|"):
            i += 1
            continue
        block: list[str] = []
        while i < len(lines) and lines[i].strip().startswith("|"):
            block.append(lines[i])
            i += 1
        header = _cells(block[0])
        separator = _cells(block[1]) if len(block) > 1 else []
        if len(separator) != len(header) or not all(re.fullmatch(_SEPARATOR_CELL, cell) for cell in separator):
            continue  # pipes with no separator row of the header's width under it: not a table
        tables += 1
        for cells in map(_cells, block[2:]):
            # A row is complete when it fills every one of the header's cells (a short row's missing cells are empty,
            # as GFM pads them; 78.3 review, M1) and is not one more separator row (L2).
            row = cells[: len(header)]
            if len(row) == len(header) and not any(_cell_empty(cell) for cell in row):
                if not all(re.fullmatch(_SEPARATOR_CELL, cell) for cell in row):
                    return None
    return "no complete row" if tables else "no table"


def _failure(source: Source, rel: str, status: str, missing: str) -> Finding:
    """One FAIL for the spec at ``rel``: its status and what its audit lacks (``missing``)."""
    if missing == "unreadable frontmatter":
        message = (
            f"{rel}: its frontmatter cannot be read and its text names {_PAGE}, so neither its context: nor its "
            f"status can be judged -- fix the frontmatter"
        )
    elif missing == "unreadable text":
        message = (
            f"{rel}: the file cannot be read as UTF-8 text (or at all), so whether it is a burn-down story that reads "
            f"done cannot be judged -- fix its encoding, or restore the file"
        )
    else:
        message = (
            f"{rel}: a burn-down story (its context: lists {_PAGE}) reads {status} with {missing} in its ## Audit "
            f"section -- the independent audit writes one complete table row per failure class before the story "
            f"reads done (how-to step 7)"
        )
    return Finding(
        source=source,
        check=_CHECK,
        status=DoctorStatus.FAIL,
        message=message,
        evidence={"path": rel, "status": status, "missing": missing},
    )


def _gather(target: Path, source: Source) -> tuple[Finding, ...]:
    """The burn-down stories among the planning store's plans and story files under ``target``, each judged by its
    audit when it reads ``done``; ``source`` is the member the findings carry."""
    specs, unlisted = _story_specs(target)
    # Doctor Story 83.6: a store, or an initiative, the adapter cannot list is one cannot-evaluate WARN each, beside
    # the findings on the files it could list; with no file listed, those WARNs alone, never an OK over nothing.
    unevaluable = tuple(store.unevaluable(source, reason) for reason in unlisted)
    if not specs:
        return unevaluable or (
            Finding(
                source=source,
                check=_CHECK_UNEVALUABLE,
                status=DoctorStatus.WARN,
                message="no plan or story file found in the planning store -- burn-down audits cannot be evaluated here",
                evidence={"story_spec_count": 0, UNEVALUABLE_EVIDENCE_KEY: True},
            ),
        )
    failures: list[Finding] = []
    burn_down = judged = unread = 0
    for rel in specs:
        # Fail closed (78.3 review, M2): a file that cannot be read, or that is not UTF-8 but names the how-to, is a
        # FAIL, never a pass; a byte-order mark or blank lines before the fence would hide the frontmatter.
        try:
            raw = (target / rel).read_bytes()
        except OSError:
            unread += 1
            failures.append(_failure(source, rel, "unreadable", "unreadable text"))
            continue
        try:
            text = raw.decode("utf-8").lstrip("\ufeff \t\r\n")
        except UnicodeDecodeError:
            unread += 1
            if _PAGE.encode() in raw:
                failures.append(_failure(source, rel, "unreadable", "unreadable text"))
            continue
        frontmatter, invalid = chain._frontmatter_parse_text(text)
        if invalid:
            if _PAGE in text:  # fail closed: its context: and its status cannot be read
                failures.append(_failure(source, rel, "unreadable", "unreadable frontmatter"))
            continue
        if not _is_burn_down(frontmatter):
            continue
        burn_down += 1
        status = _status(frontmatter)
        if status != "done":
            continue
        judged += 1
        missing = _audit_missing(text)
        if missing is not None:
            failures.append(_failure(source, rel, status, missing))
    if failures:
        return (*failures, *unevaluable)
    return (
        Finding(
            source=source,
            check=_CHECK,
            status=DoctorStatus.OK,
            message=(
                f"{len(specs)} plan(s) and story file(s) read: {burn_down} burn-down story(ies), {judged} judged done, "
                f"each with an audit table holding a complete row"
            ),
            evidence={"specs": len(specs), "burn_down": burn_down, "judged": judged, "unread": unread},
        ),
        *unevaluable,
    )


def gather(target: Path) -> tuple[Finding, ...]:
    """Judge each burn-down story among the planning store's plans and story files by its audit
    (``DOCTOR-CAP-103``; doctor Story 83.6).

    One FAIL per burn-down story that reads ``done`` without an ``## Audit`` table holding a complete row, and per spec
    whose frontmatter cannot be read but whose text names the burn-down how-to; else one OK with the counts; one
    cannot-evaluate WARN when no plan or story file is found, and one per part of the store the adapter cannot list.
    The outer ``degrade_on_exception`` net folds anything else into one WARN.
    """
    return degrade_on_exception(Source.BURN_DOWN_AUDIT, _CHECK, lambda: _gather(target, Source.BURN_DOWN_AUDIT))
