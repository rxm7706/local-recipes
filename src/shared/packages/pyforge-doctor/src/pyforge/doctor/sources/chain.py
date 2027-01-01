"""The chain-verdicts gather filters -- Doctor's verdict on the Dream-to-Code
chain every station shares (Story 6.6, FR-15).

**Why this module exists, and why it is HERE rather than in ``pyforge.marshal``.**

Charter §6, ratified 2026-07-28: *"the Doctor holds the verdict on the Marshal's
own conformance -- the one station that would otherwise grade itself."* Three
read-only judges of the chain every station's planning artifacts travel through
grew up OUTSIDE Doctor as repo-root scripts: ``scripts/dream_chain_check.py``
(does every Dream have a Spec, in its owner's project, using the sharded build
tree?), ``scripts/spec_surface_check.py`` (is every tracked file governed by a
spec surface or an allowlist entry, and has a governed file drifted out from
under its spec's contract?) and ``scripts/deferred_work_check.py`` (does every
Tier-3 deferred-work id have a durable, tracked twin?). Stories 6.4 and 6.5
proved the ledger and board port patterns; this module is the chain's turn,
porting all three verbatim in behavior.

``spec-regenerable-factory`` and ``spec-surface-drift-reconciliation`` are
Marshal Specs, and the deferred-work refile mechanism this module's third
gather guards belongs to bmad-loop, Marshal's own orchestrator -- so, like
Stories 6.4/6.5's own Marshal-produced artifacts, ``subject_station="marshal"``
for all three (``sources/__init__.py``'s ``REGISTRY``).

**The independence rule, which is the entire point of this module:**

    This module reads the DURABLE ARTIFACTS -- tracked Dreams, Specs, planning
    trees, ``git ls-files``, and the tracked deferred-work ledgers -- and never
    imports ``pyforge.marshal`` (or any other station package).

Mirrors ``sources/ledger.py``'s and ``sources/board.py``'s own independence
rationale exactly: a chain verdict assembled from Marshal's own code would be
Marshal's self-report wearing Doctor's badge, and would fail in exactly the
case that matters -- when Marshal's own machinery is what broke.
``tests/unit/test_sources_chain_independence.py`` pins it.

**Degrades, never crashes** -- the house rule for every Doctor source. Each of
the three gathers below is wrapped in ``sources.degrade_on_exception`` as an
outer safety net, ON TOP OF per-unit isolation inside each gather's own loop:
a per-Dream/per-Spec/per-project failure degrades to one WARN item WITHOUT
discarding every other unit's already-computed FAIL/OK finding -- the lesson
Stories 6.4 and 6.5 each needed three-plus review passes to converge on
(``sources/board.py``'s own module docstring), structured in here from the
first draft rather than rediscovered a fourth time (Design Notes).
"""

from __future__ import annotations

import hashlib
import itertools
import json
import os
import re
import stat
from collections.abc import Iterable, Iterator, Mapping, Sequence, Set
from dataclasses import dataclass, field, replace
from datetime import date
from enum import StrEnum
from pathlib import Path, PurePosixPath

import yaml
from pyforge.core.planning_store import PlanningStoreError
from pyforge.core.roster import STATIONS as _ROSTER_STATIONS

from ..checks.env_hygiene import _PRUNED_DIR_NAMES
from ..cli_bridge import CliBridgeError, run_git
from ..models import UNEVALUABLE_EVIDENCE_KEY, DoctorStatus, Finding, Source
from ..narrowed_docs_checks import narrowed_docs_checks_enabled
from . import degrade_on_exception, store

__all__ = (
    "gather_dream_chain",
    "dream_chain_orphan_index",
    "gather_dreams_hygiene",
    "gather_deferred_work",
    "gather_spec_surface",
    "gather_due_for_verification",
    "Tier3Shape",
    "LegacyEntry",
    "SpecDeferredFinding",
    "classify_tier3_entries",
    "mint_id_for_entry",
    "mint_sweep_id",
    "StoryIdentity",
    "slugify_title",
    "mint_story_identity",
    "parse_spec_frontmatter_deferrals",
    "parse_bullet_deferrals",
    "discover_plan_deferrals",
    "legacy_entry_for_frontmatter_deferral",
    "DeferredWorkHome",
    "deferred_work_homes",
    "frontmatter_deferral_in_tracked",
    "format_frontmatter_intake_entry",
    "finding_has_resolvable_location",
    "format_intake_location_refusal",
    "intake_refusal",
    "NO_LOCATION_MARKER",
    "HARVEST_ORIGIN",
    "SourceSpecResolution",
    "SourceSpecResolutionStatus",
    "resolve_source_spec",
    "source_spec_mechanical_still_open_eligible",
    "source_spec_verdict_phrase",
)


# === gather_dream_chain =======================================================
#
# Ported from scripts/dream_chain_check.py -- see that script's own module
# docstring for the full four-invariant rationale (INV-0 every Spec declares
# owner-dream, INV-1 every Dream has a Spec, INV-2 the chain follows the owner,
# INV-3 the 6.10 sharded planning tree).

#: Fallback when ``guild-roster.json`` is unreadable -- the roster's
#: ``guild_dreams``, not a parallel source of truth (Story 21.4); held to it by
#: ``tests/meta/test_no_unheld_copy_of_a_roster_list.py`` (Story 89.1).
_CONSTITUTIVE_FALLBACK: frozenset[str] = frozenset(
    {"pyforge-charter", "coverage-gate-independence", "one-chain-per-station", "feature-flag-governance"}
)

#: The `project` of a Spec the guild's initiative holds, where guild-owned Dreams belong (doctor Story 83.3; the
#: four governance Specs fold into the ninth initiative, operator rulings 2026-12-07 (ah) and (ai)).
GOVERNANCE_PROJECT = "guild"

_SATELLITE_RE = re.compile(r"^#{2,3}\s+Satellite:\s*(.+?)\s*$", re.MULTILINE)
_NORMALIZE_RE = re.compile(r"[^a-z0-9 ]")


def _normalize_title(title: str) -> str:
    """Lowercased, punctuation-stripped -- verbatim from the original, so a
    Dream's own ``title:`` can be matched against a consolidating Spec's
    ``## Satellite: <Title>`` heading regardless of exact wording drift."""
    return _NORMALIZE_RE.sub("", title.lower()).strip()


#: Story 28.1 / CAP-81: a leading HTML-comment provenance banner a promoted
#: tracked spec may carry ABOVE its frontmatter fence -- mirrors
#: ``pyforge.marshal.core.promotion``/``core.spec_surface``'s own
#: ``_BANNER_PREFIX``/``_BANNER_SUFFIX`` (Story 50.5, CAP-248; the leading
#: BOM/whitespace tolerance is Story 51.8, CAP-256, closing DW-FU-50-6),
#: duplicated here per that convention rather than shared across packages.
_BANNER_PREFIX = "<!--"
_BANNER_SUFFIX = "-->"

#: The frontmatter fence: a whole line that is exactly ``---`` (Story 28.1).
_FENCE = "---"


def _skip_leading_banner(text: str) -> str:
    """Skip a leading ``<!-- ... -->`` banner, possibly spanning multiple
    lines -- verbatim port of ``pyforge.marshal.core.promotion``'s own
    helper (Story 50.5, CAP-248). Tolerates a leading BOM, blank lines, or
    spaces before the banner's opening marker (marshal Story 51.8, CAP-256,
    closing DW-FU-50-6) -- the banner need not sit at literal text offset 0.
    Returns ``text`` unchanged when no banner is found there, or when the
    marker is never closed -- an unclosed banner is not a banner this
    parser recognizes, so the frontmatter-fence check below still requires
    the (absent) fence and correctly reports no parseable frontmatter.

    One consequence of the port, kept deliberately for marshal parity: the
    trailing ``.lstrip()`` strips indentation from whatever follows the
    banner, so the column-0 fence rule (``_is_fence``) applies to the
    POST-BANNER text -- a banner-topped file tolerates leading whitespace
    on its opening fence (``<!-- b -->\\n   ---\\n...`` parses) while a bare
    ``   ---`` opener with no banner is refused as attempted-but-unbounded.
    """
    stripped = text.lstrip("\ufeff \t\r\n")
    if not stripped.startswith(_BANNER_PREFIX):
        return text
    end = stripped.find(_BANNER_SUFFIX, len(_BANNER_PREFIX))
    if end == -1:
        return text
    return stripped[end + len(_BANNER_SUFFIX) :].lstrip()


def _is_fence(line: str) -> bool:
    """A fence is a line that is exactly ``---`` at column 0 (trailing
    whitespace tolerated). Deliberately ``rstrip``, never ``strip``: an
    INDENTED ``  ---`` is content inside a YAML block scalar (``evidence: |``
    quoting a fence, say), and treating it as the closing fence would
    silently truncate the block -- Story 28.1's own defect class one shape
    over from the fixture that motivated it."""
    return line.rstrip() == _FENCE


def _fenced_lines(text: str) -> list[str]:
    """The document's lines as the fence scan sees them: the leading
    provenance banner skipped, then ``splitlines()``."""
    return _skip_leading_banner(text).splitlines()


def _split_fenced_block(lines: list[str]) -> tuple[list[str], list[str], bool] | None:
    """Split a document (``_fenced_lines``) at its LINE-ANCHORED frontmatter
    fences -- the one scan ``_frontmatter_parse`` and
    ``_dream_body_after_frontmatter`` both derive from, so the block one
    accepts is exactly the block the other excludes from the body
    (Story 28.1 / CAP-81).

    Returns ``None`` when the first line is not a fence (no frontmatter
    block opens the document -- the caller decides whether that is absent
    metadata or an attempted-but-unbounded opener; see
    ``_frontmatter_parse``). Otherwise returns ``(block, body, closed)``:
    ``block`` is every line strictly between the opening fence and the first
    later fence line, ``body`` every line after that closing fence, and
    ``closed`` is ``False`` when no closing fence exists (``block`` is then
    the rest of the file and ``body`` is empty).
    """
    if not lines or not _is_fence(lines[0]):
        return None
    for index in range(1, len(lines)):
        if _is_fence(lines[index]):
            return lines[1:index], lines[index + 1 :], True
    return lines[1:], [], False


def _frontmatter_parse_text(text: str) -> tuple[dict, bool]:
    """Parse frontmatter from already-read document text (CAP-81 / Story 41.3).

    Same verdict contract as ``_frontmatter_parse``; see that function's
    docstring for the full rule set.
    """
    lines = _fenced_lines(text)
    split = _split_fenced_block(lines)
    if split is None:
        if lines and lines[0].strip().startswith(_FENCE):
            return {}, True
        return {}, False

    block, _body, closed = split
    if not closed:
        return {}, True

    try:
        data = yaml.safe_load("\n".join(block) + "\n")
    except Exception:
        return {}, True

    if data is None:
        return {}, False
    if not isinstance(data, dict):
        return {}, True
    return data, False


def _frontmatter_refusal_cause(text: str) -> str | None:
    """When ``_frontmatter_parse_text`` would return ``unparseable=True``, name why."""
    lines = _fenced_lines(text)
    split = _split_fenced_block(lines)
    if split is None:
        if lines and lines[0].strip().startswith(_FENCE):
            if lines[0].strip() != _FENCE:
                return "glued-opener"
            return "unbounded-opener"
        return None
    _block, _body, closed = split
    if not closed:
        return "unbounded-opener"
    try:
        data = yaml.safe_load("\n".join(_block) + "\n")
    except Exception:
        return "non-mapping"
    if data is not None and not isinstance(data, dict):
        return "non-mapping"
    return None


def _frontmatter_parse(path: Path) -> tuple[dict, bool]:
    """Parse a ``---``-fenced YAML frontmatter block.

    Returns ``(fields, unparseable)``. ``unparseable`` is ``True`` when the
    document signals frontmatter intent but it cannot be read as a mapping --
    not for a plain prose file with no leading fence (that is simply absent
    metadata, ``({}, False)``). Story 17-1 / FR-144 residual: the old
    ``except: return {}`` path silently converted unparseable Spec frontmatter
    into "no owner-dream", inflating INV-0.

    Story 28.1 / CAP-81: the frontmatter block is bounded by LINE-ANCHORED
    fences -- the opening fence is the first line (after an optional
    ``<!-- ... -->`` provenance banner, ``_skip_leading_banner``, the shape
    ``pyforge.marshal`` already reads through per Story 50.5 / CAP-248), the
    closing fence the first later line that is exactly ``---``
    (``_is_fence``; see ``_split_fenced_block``). The old
    ``text.split("---", 2)`` cut at the FIRST literal ``---`` substring
    anywhere in the document -- including one quoted mid-scalar inside the
    block itself (marshal's Story 50.5 spec: a deferred-work ``evidence:``
    block quoting ``lines[0] == "---"``) -- silently corrupting a
    well-formed block into a truncated fragment: one deferral with no
    ``location:`` where the file declares two. And its ``"---" in text``
    pre-check made any prose file with a markdown thematic break read as
    unparseable frontmatter.

    Verdicts (Design Notes, Story 28.1):

    - first line is a fence, a later line is a fence: the block between is
      ``yaml.safe_load``-ed -- ``None`` (empty block) is ``({}, False)``, a
      non-mapping or a YAML error is ``({}, True)``;
    - first line is a fence, no later fence: ``({}, True)`` -- an unbounded
      block is refused, never degraded (Story 17-1 / FR-144);
    - first line is not a fence but starts with ``---`` after stripping
      (``---title:`` glued on line 1, ``----``, `` ---``, ``--- # c``): the
      document ATTEMPTED a block that cannot be bounded -- ``({}, True)``.
      Reading these as absent instead silently dropped owner/status/title
      on 34 archived Dreams (review pass 1); reading them leniently would
      widen what counts as parseable (the Never clause);
    - anything else on the first line (prose, a blank line, a BOM, an
      unclosed ``<!--``, a ``---``/YAML/``---`` block displaced below prose,
      a thematic break lower down): ``({}, False)`` -- absent metadata.
    """
    try:
        text = path.read_text(encoding="utf-8")
    except Exception:
        return {}, True
    return _frontmatter_parse_text(text)


def _frontmatter(path: Path) -> dict:
    """Fields-only view of ``_frontmatter_parse`` for callers that already
    surfaced unparseable as its own finding."""
    data, _ = _frontmatter_parse(path)
    return data


def _unparseable_frontmatter_item(
    *,
    inv: str,
    subject: str,
    path: Path,
    project: str = "",
    text: str | None = None,
) -> dict:
    """One WARN finding naming frontmatter that cannot be parsed as a mapping."""
    where = f"{project}: " if project else ""
    cause = None
    if text is not None:
        cause = _frontmatter_refusal_cause(text)
    elif path.is_file():
        try:
            cause = _frontmatter_refusal_cause(path.read_text(encoding="utf-8"))
        except Exception:
            cause = None
    remedies = {
        "glued-opener": ("split the opener: put `---` alone on line 1, then `title:` (or the first key) on line 2"),
        "unbounded-opener": ("close the frontmatter block with a column-0 `---` line before the body"),
        "non-mapping": ("make the fenced YAML block a mapping (key: value pairs), then re-check"),
    }
    remedy = remedies.get(cause or "", "fix the --- fenced YAML frontmatter block, then re-check")
    cause_note = f" ({cause})" if cause else ""
    return {
        "inv": inv,
        "kind": "unparseable-frontmatter",
        "subject": subject,
        "owner": "",
        "status": where + path.name,
        "remedy": remedy,
        "detail": (
            f"{where}{subject}: frontmatter in {path.name} could not be parsed "
            f"as a mapping{cause_note} — treating it as absent would hide a real chain link"
        ),
        "warn": True,
    }


def _satellite_titles(path: Path) -> set[str]:
    """Titles named by a ``## Satellite: <Title>`` heading in a consolidating
    Spec's body -- verbatim from the original, widened from ``except OSError``
    to ``except Exception``: a non-UTF-8 byte raises ``UnicodeDecodeError`` (a
    ``ValueError``), which ``OSError`` alone would not catch, and this
    function must degrade rather than raise (Boundaries; the same class of
    narrow-catch defect ``sources/board.py``'s own docstring records having
    to close across three review passes)."""
    try:
        text = path.read_text(encoding="utf-8")
    except Exception:  # noqa: BLE001 -- see the docstring above.
        return set()
    return {norm for m in _SATELLITE_RE.finditer(text) if (norm := _normalize_title(m.group(1)))}


def _expected_project(owner: str) -> str:
    """Project for a Dream/Spec owner: ``guild`` -> the guild's initiative's project, ``guild``; every other owner ->
    ``pyforge-<owner>``, its station's initiative (doctor Story 83.3)."""
    return GOVERNANCE_PROJECT if owner == "guild" else f"pyforge-{owner}"


def _expected_spec_dir(owner: str, slug: str) -> str:
    """Where a Dream's Spec belongs (doctor Story 83.3): its owner's initiative ticket, which names the Spec ``slug``
    in its ``owner-dream`` frontmatter. An owner that is no initiative is named as it is."""
    try:
        home = store.initiative_rel(owner)
    except PlanningStoreError:
        home = f"the initiative of {owner!r}"
    return f"{home}/ (`owner-dream: {{{slug}: docs/dreams/{slug}.md}}`)"


def _listdir(d: Path) -> list[Path]:
    """A directory's entries, sorted, RAISING on an unreadable directory.

    ``Path.glob`` swallows ``OSError`` mid-traversal and simply yields
    nothing, so an unreadable input directory is indistinguishable from an
    empty one -- and "empty" reads as a clean chain, i.e. a confident OK for
    a question that could not actually be asked (reproduced live during
    review: ``chmod 000 docs/dreams/`` turned a real ``dream-without-spec``
    FAIL into ``dream-chain ok``). ``iterdir`` raises instead, so every
    collection site below lists through here and lets the module's own
    per-unit isolation turn the failure into an honest WARN."""
    return sorted(d.iterdir())


def _probe(p: Path) -> os.stat_result | None:
    """``p.stat()``, or ``None`` when ``p`` genuinely does not exist --
    RAISING when the answer cannot be determined.

    ``Path.is_dir()``/``Path.is_file()`` swallow EVERY ``OSError`` and answer
    ``False``, so an unreadable input is indistinguishable from an absent one
    -- and absent reads as clean. That is the same false-clean class
    ``_listdir`` above closes for LISTING a directory, left open for the
    EXISTENCE PROBES that decide whether to list it at all. Reproduced live
    during review, three ways: ``chmod 000 docs/`` (the PARENT of
    ``docs/dreams/``) silently zeroed every Dream and a real
    ``dream-without-spec`` FAIL vanished with no WARN; ``chmod 000`` on a
    project's ``implementation-artifacts/`` turned two real deferred-work
    FAILs into a confident ``deferred-work ok``; and an unreadable
    ``planning-artifacts/specs/spec-<slug>/`` silently un-governed that
    spec's whole surface -- the exact silent-governance-loss defect
    ``_collect_surfaces``'s own docstring exists to prevent, one directory
    level up.

    ``stat`` needs no read permission on the target itself, only on its
    parent, so a ``chmod 000`` FILE still probes as a regular file (matching
    ``is_file()``); only an unreadable ANCESTOR raises, which is precisely
    the case that must not be answered ``False``."""
    try:
        return p.stat()
    except FileNotFoundError, NotADirectoryError:
        return None


def _is_dir(p: Path) -> bool:
    """``p.is_dir()`` that raises rather than lying -- see ``_probe``."""
    st = _probe(p)
    return st is not None and stat.S_ISDIR(st.st_mode)


def _is_file(p: Path) -> bool:
    """``p.is_file()`` that raises rather than lying -- see ``_probe``."""
    st = _probe(p)
    return st is not None and stat.S_ISREG(st.st_mode)


def _collect_dreams(target: Path, findings: list[dict]) -> dict[str, dict]:
    """``{slug: {owner, status, title}}`` for every tracked Dream -- verbatim
    from the original's own ``collect()``, except every value is COERCED to
    ``str`` at this collection boundary.

    ``_frontmatter`` degrades a block that fails to PARSE, and its own
    ``isinstance(data, dict)`` guard degrades a block of the wrong TOP-LEVEL
    shape -- but neither catches a key that parses cleanly to the wrong VALUE
    shape. ``title:`` with no value is YAML ``null`` and ``title: 2026`` is an
    ``int``; both reach ``_normalize_title``'s ``.lower()`` in
    ``_check_dream_chain``'s satellite loop, which runs over ALREADY-COLLECTED
    in-memory data and therefore sits outside every per-unit try/except in
    this module. The ``AttributeError`` escapes to the outer
    ``degrade_on_exception`` and replaces every already-computed Dream/Spec
    FAIL with one vacuous WARN -- the identical failure class review found for
    Specs (``_collect_specs``) and the one this story's Design Notes said to
    structure out rather than rediscover. Coercing here fixes it for every
    downstream consumer at once, instead of guarding each use site.

    Note the coercion is a deliberate, documented DIVERGENCE from the
    original rather than a byte-verbatim port: PyYAML resolves an unquoted
    ``owner: no`` to ``False``, which the original preserved and this
    collection boundary renders ``""``. The values it changes are exactly the
    ones the original could not have used safely anyway.

    Unreadable ``docs/dreams/`` (or an unreadable ancestor of it) degrades to
    a WARN appended to the CALLER's ``findings`` list and an EMPTY dream set,
    never to a raise: ``_listdir``'s ``PermissionError`` used to escape this
    function entirely, past ``_check_dream_chain``, to the outer
    ``degrade_on_exception`` -- replacing every INV-3 finding (which does not
    read ``docs/dreams/`` at all) with one vacuous WARN. Reproduced live
    during review: four real FAILs collapsed to one."""
    dreams: dict[str, dict] = {}
    dreams_dir = target / "docs" / "dreams"
    try:
        if not _is_dir(dreams_dir):
            return dreams
        entries = _listdir(dreams_dir)
    except OSError as exc:
        findings.append(
            _unreadable_input(
                "INV-1",
                "docs/dreams",
                f"docs/dreams/ could not be read here — {exc.__class__.__name__}: {exc}; no Dream is evaluable",
                "make docs/dreams/ readable, then re-check",
            )
        )
        return dreams
    for p in entries:
        if p.suffix != ".md" or p.name == "README.md":
            continue
        try:
            dream_text = p.read_text(encoding="utf-8")
        except Exception:
            findings.append(
                _unparseable_frontmatter_item(
                    inv="INV-1",
                    subject=p.stem,
                    path=p,
                )
            )
            continue
        fm, unparseable = _frontmatter_parse_text(dream_text)
        if unparseable:
            findings.append(
                _unparseable_frontmatter_item(
                    inv="INV-1",
                    subject=p.stem,
                    path=p,
                    text=dream_text,
                )
            )
            continue
        dreams[p.stem] = {
            "owner": str(fm.get("owner") or ""),
            "status": str(fm.get("status") or ""),
            "title": str(fm.get("title") or ""),
        }
    return dreams


def _covers_dreams_values(raw: object) -> list[str]:
    """``covers-dreams:``'s declared values as a list (DW-FU-6-6-6).

    A bare SCALAR reads as the one-item list it plainly means. The original
    iterated the raw value directly, so a scalar was walked CHARACTER BY
    CHARACTER: the Dream it consolidates was still reported FAIL
    ``dream-without-spec`` -- a false gating failure -- while any
    one-character Dream slug would have been silently marked covered.

    Any OTHER non-list shape (a mapping, a number) RAISES, which
    ``_append_spec_entry``'s own per-spec isolation turns into one named
    ``dream-chain-unevaluable`` WARN for that Spec. Guessing at a shape
    nobody writes deliberately is how the character-by-character read
    happened in the first place."""
    if raw is None:
        return []
    if isinstance(raw, str):
        return [raw]
    if isinstance(raw, list):
        return [c or "" for c in raw]
    raise ValueError(f"covers-dreams: must be a list of Dream paths (or one bare path), got {type(raw).__name__}")


def _spec_entry(ticket: store.InitiativeTicket, slug: str, project: str, target: Path) -> dict:
    """One Spec's collected fields, from its initiative ticket's frontmatter by Spec slug (doctor Story 83.3): the
    shape the v6 reader built from a ``SPEC.md``. A value of the wrong shape raises, for the caller to isolate."""
    owner_dream = ticket.by_spec("owner-dream").get(slug)
    return {
        "project": project,
        "spec": slug,
        "dream": (owner_dream or "").split("/")[-1].removesuffix(".md"),
        # `covers-dreams:` -- a consolidating Spec's explicit declaration that
        # it also satisfies INV-1 for OTHER Dreams whose whole chain was
        # folded in here (2026-08-02 satellite-consolidation convention).
        "covers": [
            c.split("/")[-1].removesuffix(".md")
            for c in _covers_dreams_values(ticket.by_spec("covers-dreams").get(slug))
        ],
        "satellite_titles": _satellite_titles(ticket.path),
        "status": str(ticket.frontmatter.get("status") or "").strip(),
        "path": ticket.path.relative_to(target).as_posix(),
    }


def _collect_specs(target: Path, findings: list[dict]) -> list[dict]:
    """Every Spec the initiative tickets name (doctor Story 83.3): each Spec slug of an initiative ticket's
    ``owner-dream`` and ``surface`` frontmatter, through the store adapter; the guild's initiative holds the
    governance Specs. A tree with no planning store has no Spec.

    One initiative whose ticket cannot be read degrades to a WARN naming its project, and one Spec whose value has the
    wrong shape (``owner-dream:`` written as a list) to a WARN naming that Spec, appended to the CALLER's
    ``findings``: neither discards another unit's finding, and neither reads as "no Spec", which INV-1 would turn
    into a confidently wrong ``dream-without-spec``."""
    specs: list[dict] = []
    try:
        names = store.initiatives(target)
    except store.StoreUnavailable:
        return specs
    for initiative in names:
        project = store.project_slug(initiative)
        try:
            ticket = store.initiative_ticket(target, initiative)
            slugs = ticket.specs
        except store.StoreUnavailable as exc:
            path = store.initiative_ticket_path(target, initiative)  # None: no ticket there, nothing to read
            try:
                text: str | None = None if path is None else path.read_text(encoding="utf-8")
            except OSError, UnicodeDecodeError:
                text = None
            if path is not None and text is not None and _frontmatter_parse_text(text)[1]:
                # A ticket whose frontmatter does not parse is the v6 reader's unparseable Spec, one level up.
                findings.append(
                    _unparseable_frontmatter_item(inv="INV-0", subject=project, path=path, project=project, text=text)
                )
            else:
                findings.append(_unreadable_specs_dir(project, exc))
            continue
        for slug in slugs:
            _append_spec_entry(ticket, slug, project, target, specs, findings)
    return specs


def _unreadable_input(inv: str, subject: str, detail: str, remedy: str) -> dict:
    """The WARN item for one whole input TREE that could not be read -- the
    root-level counterpart to ``_unreadable_specs_dir``/``_append_spec_entry``'s
    own per-unit WARNs. Isolated rather than left to raise so an unreadable
    ``docs/dreams/`` cannot discard the INV-3 findings that never touch it."""
    return {
        "inv": inv,
        "kind": "dream-chain-unevaluable",
        "subject": subject,
        "owner": "",
        "status": "",
        "remedy": remedy,
        "detail": detail,
        "warn": True,
    }


def _unreadable_specs_dir(project: str, exc: Exception) -> dict:
    """The WARN item for one initiative whose ticket could not be read (doctor Story 83.3): ``subject`` is its
    PROJECT, so ``_projects_for_dream_chain_finding`` scopes it."""
    return {
        "inv": "INV-0",
        "kind": "dream-chain-unevaluable",
        "subject": project,
        "owner": "",
        "status": "",
        "remedy": "make the initiative ticket readable, then re-check",
        "detail": f"{project}: the initiative ticket could not be read here — {exc.__class__.__name__}: {exc}",
        "warn": True,
    }


def _append_spec_entry(
    ticket: store.InitiativeTicket,
    slug: str,
    project: str,
    target: Path,
    specs: list[dict],
    findings: list[dict],
) -> None:
    """Append one Spec's entry, or one WARN when its frontmatter values have the wrong shape: one Spec's malformed
    value must not discard every already-collected Dream/Spec finding."""
    try:
        specs.append(_spec_entry(ticket, slug, project, target))
    except Exception as exc:  # noqa: BLE001 -- one spec's malformed
        findings.append(
            {
                "inv": "INV-0",
                "kind": "dream-chain-unevaluable",
                "subject": slug,
                "owner": "",
                "status": f"in {project}",
                "remedy": ("fix the malformed owner-dream/covers-dreams frontmatter value, then re-check"),
                "detail": (f"{slug} in {project}: could not be evaluated here — {exc.__class__.__name__}: {exc}"),
                "warn": True,
            }
        )


def _check_initiative_sharded(target: Path, initiative: str, findings: list[dict]) -> None:
    """Append one station initiative's INV-3 findings to the CALLER's ``findings`` (doctor Story 83.3): the v7 shards
    are a ``prd-*`` and an ``architecture-*`` companion folder beside the initiative ticket and its ``tickets.toml``,
    all through the store adapter. The check kinds and remedies are the v6 reader's."""
    project = store.project_slug(initiative)
    names = {p.name.lower() for p in store.initiative_folder(target, initiative).iterdir()}
    if not store.companion_folders(target, initiative, "prd"):
        flat = "prd.md" in names
        status = "flat prd.md" if flat else "absent"
        remedy = "write the PRD with bmad-agent-pm into prd-<slug>/ beside the initiative ticket"
        findings.append(
            {
                "inv": "INV-3",
                "kind": "prd-not-sharded",
                "subject": project,
                "owner": "",
                "status": status,
                "remedy": remedy,
                "detail": f"{project}: PRD is {status}, not sharded — {remedy}",
            }
        )
    if not store.companion_folders(target, initiative, "architecture"):
        flat = any(n.startswith("architecture") for n in names)
        status = "flat architecture.md" if flat else "absent"
        remedy = (
            "write the architecture with bmad-agent-architect into architecture-<slug>/ beside the initiative ticket"
        )
        findings.append(
            {
                "inv": "INV-3",
                "kind": "architecture-not-sharded",
                "subject": project,
                "owner": "",
                "status": status,
                "remedy": remedy,
                "detail": f"{project}: architecture is {status}, not sharded — {remedy}",
            }
        )
    if store.breakdown(target, initiative) is None:
        remedy = "slice the initiative into epics with bmad-agent-po into its tickets/tickets.toml"
        findings.append(
            {
                "inv": "INV-3",
                "kind": "epics-missing",
                "subject": project,
                "owner": "",
                "status": "absent",
                "remedy": remedy,
                "detail": f"{project}: the initiative's tickets.toml is absent — {remedy}",
            }
        )


def _sharded_findings(target: Path, findings: list[dict]) -> None:
    """Append every station initiative's INV-3 findings to the CALLER's ``findings`` list (doctor Story 83.3; the
    guild's initiative holds the governance Specs and no PRD, as ``docs/governance/`` never did). Each initiative is
    evaluated inside its own try/except: one initiative's unreadable folder must not discard another,
    ALREADY-COMPUTED initiative's real findings. A tree with no planning store has nothing to judge."""
    try:
        names = store.initiatives(target)
    except store.StoreUnavailable:
        return
    for initiative in names:
        if initiative == GOVERNANCE_PROJECT:
            continue
        try:
            _check_initiative_sharded(target, initiative, findings)
        except Exception as exc:  # noqa: BLE001 -- one initiative's unreadable
            project = store.project_slug(initiative)
            findings.append(
                {
                    "inv": "INV-3",
                    "kind": "dream-chain-unevaluable",
                    "subject": project,
                    "owner": "",
                    "status": "",
                    "remedy": "fix the malformed/unreadable initiative folder, then re-check",
                    "detail": (f"{project}: could not be evaluated here — {exc.__class__.__name__}: {exc}"),
                    "warn": True,
                }
            )


def _check_dream_chain(target: Path, dreams: dict, specs: list[dict], findings: list[dict]) -> list[dict]:
    """Port of the original script's own ``check()`` -- see this module's own
    header and the original's for the full INV-0/1/2/3 rationale. Findings
    are structured dicts here rather than printed lines; ``kind``/``remedy``
    text is unchanged from the original. Every branch below operates on
    already-collected in-memory data (``dreams``/``specs``), which cannot
    raise -- only ``_sharded_findings`` touches the filesystem again, and it
    isolates per-project on its own.

    ``findings`` is the CALLER's list (already seeded with any
    ``dream-chain-unevaluable`` entries ``_collect_specs`` appended) --
    appended to in place rather than replaced, so a spec that could not be
    collected stays visible alongside every invariant this function itself
    evaluates."""

    # INV-0 -- every Spec declares owner-dream. Without it the chain is not
    # traversable and INV-1/INV-2 cannot be measured.
    for s in specs:
        if not s["dream"]:
            slug = s["spec"].removeprefix("spec-")
            implied = slug if slug in dreams else ""
            remedy = f"add `owner-dream: docs/dreams/{implied}.md`" if implied else "add an owner-dream: key"
            findings.append(
                {
                    "inv": "INV-0",
                    "kind": "spec-without-dream-link",
                    "subject": s["spec"],
                    "owner": dreams.get(implied, {}).get("owner", "") if implied else "",
                    "status": f"in {s['project']}",
                    "remedy": remedy,
                    "detail": f"{s['spec']} in {s['project']} has no owner-dream link — {remedy}",
                }
            )

    # A Spec covers a Dream if it DECLARES the link, or (fallback) its slug
    # matches -- keeps INV-1 honest while INV-0 is being closed.
    covered = {s["dream"] for s in specs if s["dream"]}
    covered |= {
        s["spec"].removeprefix("spec-") for s in specs if not s["dream"] and s["spec"].removeprefix("spec-") in dreams
    }
    # Satellite consolidation (2026-08-02): a Dream's whole chain folded into
    # ANOTHER Dream's Spec, verbatim -- either `covers-dreams:` (authoritative)
    # or a `## Satellite: <Title>` heading matching the Dream's own `title:`.
    for s in specs:
        covered |= set(s.get("covers", ()))
        if s.get("satellite_titles"):
            for slug, d in dreams.items():
                if _normalize_title(d.get("title", "")) in s["satellite_titles"]:
                    covered.add(slug)

    # INV-1 -- every Dream has a Spec
    for slug, d in sorted(dreams.items()):
        if slug not in covered:
            owner = d["owner"] or "(none)"
            status = d["status"] or "(none)"
            remedy = f"author a Spec under {_expected_spec_dir(d['owner'] or 'guild', slug)}"
            findings.append(
                {
                    "inv": "INV-1",
                    "kind": "dream-without-spec",
                    "subject": slug,
                    "owner": owner,
                    "status": status,
                    "remedy": remedy,
                    "detail": f"{slug} (owner={owner}) has no Spec — {remedy}",
                }
            )

    guild_owned = any(d.get("owner") == "guild" for d in dreams.values())
    constitutive = _load_constitutive(target, findings) if guild_owned else frozenset()

    # INV-2a -- a buildable Dream owned by `guild` has no station yet.
    for slug, d in sorted(dreams.items()):
        if d.get("owner") == "guild" and slug not in constitutive:
            remedy = "assign a station (guild is intake, not a terminal owner)"
            findings.append(
                {
                    "inv": "INV-2",
                    "kind": "owner-unassigned",
                    "subject": slug,
                    "owner": "guild",
                    "status": d.get("status", ""),
                    "remedy": remedy,
                    "detail": f"{slug} is owned by 'guild' — {remedy}",
                }
            )

    # INV-2 -- the chain lives where its owner lives
    for s in specs:
        owner = dreams.get(s["dream"], {}).get("owner", "")
        if not owner:
            continue
        want = _expected_project(owner)
        if s["project"] != want:
            slug = s["spec"].removeprefix("spec-")
            remedy = f"move to {_expected_spec_dir(owner, slug)}"
            findings.append(
                {
                    "inv": "INV-2",
                    "kind": "spec-location-mismatch",
                    "subject": s["spec"],
                    "owner": owner,
                    "status": f"in {s['project']}",
                    "remedy": remedy,
                    "detail": (f"{s['spec']} lives in {s['project']} but owner {owner} expects {want} — {remedy}"),
                }
            )

    # INV-3 -- sharded build tree (the one part of this check that still
    # touches the filesystem; isolated per-project on its own).
    _sharded_findings(target, findings)

    return findings


def _store_present(target: Path) -> bool:
    """Whether ``target`` holds a planning store the adapter can list (doctor Story 83.3)."""
    try:
        store.initiatives(target)
    except store.StoreUnavailable:
        return False
    return True


def _projects_for_dream_chain_finding(finding: Finding) -> frozenset[str]:
    """BMAD project slugs a ``dream-chain`` FAIL applies to (CAP-3 orphan scope)."""
    ev = finding.evidence or {}
    inv = ev.get("inv", "")
    subj = ev.get("subject", "")
    status = ev.get("status", "")
    owner = ev.get("owner", "")
    projs: set[str] = set()
    if inv == "INV-3" and subj.startswith("pyforge-"):
        projs.add(subj)
    if status.startswith("in "):
        projs.add(status.removeprefix("in ").strip())
    if owner and owner not in ("guild", "(none)"):
        projs.add(f"pyforge-{owner}")
    if subj.startswith("pyforge-"):
        projs.add(subj)
    return frozenset(projs)


def dream_chain_orphan_index(target: Path) -> dict[str, list[str]]:
    """Map BMAD project slug -> failing ``dream-chain`` check kinds (CAP-3 orphans).

    Computed live each call — never a cached per-station table (Story 21.1).
    """
    index: dict[str, list[str]] = {}
    for finding in gather_dream_chain(target):
        if finding.status is not DoctorStatus.FAIL:
            continue
        for proj in _projects_for_dream_chain_finding(finding):
            index.setdefault(proj, []).append(finding.check)
    return index


def gather_dream_chain(target: Path) -> tuple[Finding, ...]:
    """Judge whether every Dream has a Spec in its owner's project and every
    project uses the 6.10 sharded planning tree -- the library form of
    ``scripts/dream_chain_check.py``'s own ``main()``, minus the print/exit
    CLI surface. Every INV-0/1/2/3 violation becomes one FAIL ``Finding``; a
    clean chain degrades to a vacuous OK rather than raising.
    """
    return degrade_on_exception(Source.DREAM_CHAIN, "dream-chain", lambda: _gather_dream_chain(target))


def _gather_dream_chain(target: Path) -> tuple[Finding, ...]:
    findings: list[dict] = []
    dreams = _collect_dreams(target, findings)
    specs = _collect_specs(target, findings)
    raw = _check_dream_chain(target, dreams, specs, findings)
    if not raw:
        # Nothing found AND neither input tree exists: `target` is not a
        # monorepo root (the original was anchored to its own REPO_ROOT; a
        # library gather takes whatever it is handed, and `doctor check`
        # defaults to "."). Claiming the confident OK below here would report
        # "every Dream has a Spec" for a target holding no Dreams at all --
        # a clean bill of health for a question never asked. Mirrors
        # `sources/ledger.py`'s own honest "cannot be evaluated" WARN.
        #
        # Tested on what was actually COLLECTED, not merely on whether the
        # two directories exist: `docs/dreams/` present-but-empty (or holding
        # only its README) alongside no projects tree passed the old
        # both-must-be-missing test and still produced the confident OK --
        # asserting "every project uses the sharded planning tree" about zero
        # projects.
        if not dreams and not specs and not _store_present(target):
            return (
                Finding(
                    source=Source.DREAM_CHAIN,
                    check="dream-chain-unevaluable",
                    status=DoctorStatus.WARN,
                    message=(
                        f"no Dreams, no Specs and no planning store "
                        f"under {target} — the Dream-to-Code chain cannot be "
                        f"evaluated here"
                    ),
                    evidence={"target": str(target), UNEVALUABLE_EVIDENCE_KEY: True},
                ),
            )
        return (
            Finding(
                source=Source.DREAM_CHAIN,
                check="dream-chain",
                status=DoctorStatus.OK,
                message=(
                    "every Spec links a Dream, every Dream has a Spec in its "
                    "owner's project, and every project uses the sharded "
                    "planning tree"
                ),
                evidence={"dreams": len(dreams), "specs": len(specs)},
            ),
        )
    return tuple(
        Finding(
            source=Source.DREAM_CHAIN,
            check=item["kind"],
            status=DoctorStatus.WARN if item.get("warn") else DoctorStatus.FAIL,
            message=item["detail"],
            evidence={
                "inv": item["inv"],
                "subject": item["subject"],
                "owner": item.get("owner", ""),
                "status": item.get("status", ""),
                "remedy": item.get("remedy", ""),
            },
        )
        for item in raw
    )


# === gather_dreams_hygiene ====================================================
#
# Story 17.2 / FR-147 — the `--dreams` hygiene mode promised by the 2026-07-23
# restructure. Distinct from INV-0..3 above: this judges per-Dream-file
# frontmatter validity + Phase-2b hygiene (vocab, README table sync,
# realization-log presence), never chain completeness.

_GUILD_ROSTER_REL = Path("docs") / "governance" / "guild-roster.json"
_README_DREAM_ROW_RE = re.compile(
    r"\|\s*\[`([^`]+?\.md)`\]\([^)]+\)\s*\|\s*([^|]+)\|",
)
_REALIZATION_LOG_RE = re.compile(
    r"^##\s+(?:The\s+)?Realization(?:\s+[Ll]og)?\s*$",
    re.MULTILINE,
)
#: Statuses that have completed an act beyond capture — Phase-2b expected a
#: Realization log recording the evidence (dream inventory 2026-08-10).
_STATUSES_REQUIRING_REALIZATION_LOG = frozenset({"pitched", "specified", "realized", "archived"})
#: Story 43.1 — ``specified``/``realized`` Dreams must not carry long
#: "historical" sections (red-team R-4 / B-10).
_STATUSES_HISTORICAL_SECTION_CHECK = frozenset({"specified", "realized"})
_HISTORICAL_SECTION_MAX_LINES = 20
_HEADING_LINE_RE = re.compile(r"^#{1,6}\s")
#: Story 21.6 — ``docs/dreams/README.md:71``: a Dream at ``specified`` needs a
#: covering Spec at ``ready`` or beyond (not ``draft`` / ``extension-point``).
#: FALLBACK (Story 59.2) when ``guild-roster.json``'s ``spec_statuses_ready_or_
#: beyond`` is unavailable -- today's value, not a parallel source of truth
#: (mirrors ``_CONSTITUTIVE_FALLBACK`` just above). Live calls derive the
#: CAP-1 subset (``ready``/``in-progress``/``shipped``/``absorbed``) from that
#: declared key and union it with ``_SPEC_READY_NON_CAP1_LITERAL`` below.
_SPEC_READY_FOR_SPECIFIED = frozenset(
    {
        "ready",
        "ready-for-dev",
        "in-progress",
        "in-review",
        "shipped",
        "done",
        "realized",
        "absorbed",
        "blocked",
    }
)

#: The CAP-1 ("ready or beyond") subset of ``_SPEC_READY_FOR_SPECIFIED`` --
#: sourced live from ``guild-roster.json``'s ``spec_statuses_ready_or_beyond``
#: (Story 59.2); this is its fallback value only.
_SPEC_READY_OR_BEYOND_FALLBACK = _SPEC_READY_FOR_SPECIFIED & frozenset({"ready", "in-progress", "shipped", "absorbed"})

#: Five words ``_SPEC_READY_FOR_SPECIFIED`` accepts that are NOT CAP-1 Spec
#: vocabulary -- ``ready-for-dev``/``in-review``/``done``/``blocked`` are
#: Story/ledger vocabulary and ``realized`` is Dream vocabulary. Deliberately
#: outside ``guild-roster.json``'s ``spec_statuses`` enum, kept literal here,
#: and never sourced from the roster --
#: ``test_specified_spec_ready_suppresses_finding`` pins ``ready-for-dev``
#: specifically as suppressing the ``specified-spec-not-ready`` finding.
_SPEC_READY_NON_CAP1_LITERAL = _SPEC_READY_FOR_SPECIFIED - _SPEC_READY_OR_BEYOND_FALLBACK
_KINSHIP_WIKILINK_RE = re.compile(r"\[\[([^\]|]+)(?:\|[^\]]+)?\]\]")


def _long_historical_sections(body: str, *, max_lines: int = _HISTORICAL_SECTION_MAX_LINES) -> list[tuple[str, int]]:
    """Return ``(heading, line_count)`` for sections titled *historical* over budget."""
    lines = body.splitlines()
    out: list[tuple[str, int]] = []
    i = 0
    while i < len(lines):
        line = lines[i]
        if _HEADING_LINE_RE.match(line) and "historical" in line.casefold():
            title = line.strip()
            i += 1
            start = i
            while i < len(lines) and not _HEADING_LINE_RE.match(lines[i]):
                i += 1
            count = i - start
            if count > max_lines:
                out.append((title, count))
        else:
            i += 1
    return out


def gather_dreams_hygiene(target: Path) -> tuple[Finding, ...]:
    """Judge Dream-tier hygiene (Story 17.2 / FR-147).

    Invoked as ``python -m pyforge.doctor.sources dream-chain --dreams`` —
    CLI spelling chosen over folding into ``--inv``. Warn-only; never
    mutates the Dream tree. Does not reimplement INV-0..3.
    """
    return degrade_on_exception(
        Source.DREAMS_HYGIENE,
        "dreams-hygiene",
        lambda: _gather_dreams_hygiene(target),
    )


def _load_dream_roster(
    target: Path,
) -> tuple[frozenset[str], frozenset[str], frozenset[str], frozenset[str], dict | None]:
    """Return ``(statuses, types, stations, guild_dreams, error_finding_dict_or_None)``.

    Vocabulary lives in ``docs/governance/guild-roster.json`` (same source
    factory's ``check_dream_vocab`` / ``check_dream_owners`` read). A missing
    or malformed roster degrades to one unevaluable WARN rather than
    inventing a second hardcoded vocabulary.
    """
    path = target / _GUILD_ROSTER_REL
    rel = _GUILD_ROSTER_REL.as_posix()
    try:
        found = _is_file(path)
    except Exception:  # noqa: BLE001 -- unreadable ancestor
        found = None
    if not found:
        return (
            frozenset(),
            frozenset(),
            frozenset(),
            frozenset(),
            {
                "kind": "dreams-hygiene-unevaluable",
                "detail": f"{rel} missing — Dream hygiene vocabulary cannot be evaluated",
                "subject": rel,
            },
        )
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return (
            frozenset(),
            frozenset(),
            frozenset(),
            frozenset(),
            {
                "kind": "dreams-hygiene-unevaluable",
                "detail": f"{rel} is unreadable — Dream hygiene vocabulary cannot be evaluated",
                "subject": rel,
            },
        )
    if not isinstance(data, dict):
        return (
            frozenset(),
            frozenset(),
            frozenset(),
            frozenset(),
            {
                "kind": "dreams-hygiene-unevaluable",
                "detail": f"{rel} is not a mapping — Dream hygiene vocabulary cannot be evaluated",
                "subject": rel,
            },
        )
    try:
        statuses = frozenset(str(s) for s in data["dream_statuses"])
        types = frozenset(str(t) for t in data["dream_types"])
        stations = frozenset(str(s) for s in data["stations"])
        guild_dreams = frozenset(str(g) for g in data["guild_dreams"])
    except KeyError, TypeError:
        return (
            frozenset(),
            frozenset(),
            frozenset(),
            frozenset(),
            {
                "kind": "dreams-hygiene-unevaluable",
                "detail": (
                    f"{rel} missing dream_statuses/dream_types/stations/guild_dreams — "
                    "Dream hygiene vocabulary cannot be evaluated"
                ),
                "subject": rel,
            },
        )
    return statuses, types, stations, guild_dreams, None


def _load_spec_ready_or_beyond(target: Path, findings: list[Finding]) -> frozenset[str]:
    """The CAP-1 "ready or beyond" Spec-status subset, read fresh from
    ``guild-roster.json``'s ``spec_statuses_ready_or_beyond`` (Story 59.2).

    On roster read/parse/shape failure, appends one named WARN ``Finding`` to
    the caller's own ``findings`` and falls back to
    ``_SPEC_READY_OR_BEYOND_FALLBACK`` rather than an empty set --  mirrors
    ``_load_constitutive``'s own degrade-and-warn shape, adapted to
    ``gather_dreams_hygiene``'s ``Finding``-based (not dict-based) findings
    list.
    """
    path = target / _GUILD_ROSTER_REL
    rel = _GUILD_ROSTER_REL.as_posix()
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        raw_value = data["spec_statuses_ready_or_beyond"]
        if not isinstance(raw_value, list):
            raise TypeError("spec_statuses_ready_or_beyond must be a list")
        value = frozenset(str(s) for s in raw_value)
    except Exception as exc:  # noqa: BLE001 -- degrade, never crash (house rule)
        findings.append(
            Finding(
                source=Source.DREAMS_HYGIENE,
                check="spec-status-roster-degraded",
                status=DoctorStatus.WARN,
                message=(
                    f"{rel} could not be read for the 'ready or beyond' "
                    f"Spec-status vocabulary ({exc.__class__.__name__}: {exc}) "
                    f"— falling back to {sorted(_SPEC_READY_OR_BEYOND_FALLBACK)}"
                ),
                evidence={"subject": rel},
            )
        )
        return _SPEC_READY_OR_BEYOND_FALLBACK
    return value


def _load_constitutive(target: Path, findings: list[dict]) -> frozenset[str]:
    """Derive the constitutive Dream slugs from ``guild-roster.json`` ``guild_dreams``.

    On roster read failure, append one named WARN and fall back to
    ``_CONSTITUTIVE_FALLBACK`` rather than an empty set (Story 21.4).
    """
    _statuses, _types, _stations, guild_dreams, roster_err = _load_dream_roster(target)
    rel = _GUILD_ROSTER_REL.as_posix()
    if roster_err is not None:
        findings.append(
            {
                "inv": "INV-2",
                "kind": "constitutive-roster-degraded",
                "subject": rel,
                "owner": "",
                "status": "",
                "remedy": f"restore {rel} so guild_dreams is authoritative",
                "detail": (
                    f"{roster_err['detail']} — constitutive gate falls back to {sorted(_CONSTITUTIVE_FALLBACK)}"
                ),
                "warn": True,
            }
        )
        return _CONSTITUTIVE_FALLBACK
    if not guild_dreams:
        findings.append(
            {
                "inv": "INV-2",
                "kind": "constitutive-roster-degraded",
                "subject": rel,
                "owner": "",
                "status": "",
                "remedy": f"add guild_dreams to {rel}",
                "detail": (
                    f"{rel} guild_dreams is empty — constitutive gate falls back to {sorted(_CONSTITUTIVE_FALLBACK)}"
                ),
                "warn": True,
            }
        )
        return _CONSTITUTIVE_FALLBACK
    return guild_dreams


def _dream_body_after_frontmatter(text: str) -> str:
    """Dream markdown body with the leading frontmatter block stripped.

    Story 28.1 / CAP-81: derives the body from the SAME line-anchored scan
    ``_frontmatter_parse`` bounds the block with (``_split_fenced_block``),
    so the block the parser accepts is exactly what the Kinship scan does
    not read. The old ``text.split("---", 2)`` cut at the first ``---``
    substring, so a Dream the parser now accepts -- a ``---`` quoted inside
    a frontmatter scalar, or a banner-topped file -- had its frontmatter
    tail scanned as body and emitted a false ``kinship-wikilink-dead``.

    No leading fence: ``text`` unchanged (the caller only reaches here after
    ``_frontmatter_parse`` accepted the file, so this is the no-frontmatter
    case). No closing fence: ``""``. Otherwise the lines after the closing
    fence, re-joined with ``\\n`` plus the original's trailing newline if it
    had one -- the caller only regexes ``[[...]]`` out of the result, so the
    exact leading/trailing whitespace is not load-bearing and line endings
    are normalised (``splitlines()`` + ``"\\n".join``: CRLF input comes back
    as ``\\n``).
    """
    split = _split_fenced_block(_fenced_lines(text))
    if split is None:
        return text
    _block, body, closed = split
    if not closed:
        return ""
    joined = "\n".join(body)
    return joined + "\n" if text.endswith("\n") else joined


def _status_frontmatter_trailing_comment(text: str) -> str | None:
    """The Dream frontmatter's ``status:`` line, stripped, when it carries a
    trailing ``# ...`` comment on the same line -- ``None`` otherwise.

    Story 59.6 / CAP-137, Ruling 19: 19 of 165 Dreams made a five-value
    status ladder parse as 40+ this way. ``yaml.safe_load`` (inside
    ``_frontmatter_parse``) strips the inline comment silently, so it
    survives only in the raw line scanned here -- never in the parsed
    ``status:`` value the rest of this function checks against the
    vocabulary. Uses the same line-anchored frontmatter block
    (``_split_fenced_block`` / ``_fenced_lines``) ``_frontmatter_parse``
    bounds its YAML with, so this only looks inside the frontmatter, never
    the body.
    """
    split = _split_fenced_block(_fenced_lines(text))
    if split is None:
        return None
    block, _body, closed = split
    if not closed:
        return None
    for line in block:
        stripped = line.strip()
        if stripped.startswith("status:") and "#" in stripped:
            return stripped
    return None


def _specs_covering_dream(
    slug: str,
    dream: Mapping[str, str],
    specs: Sequence[dict],
) -> list[dict]:
    """Specs that cover one Dream — same rules as ``_check_dream_chain`` INV-1."""
    matched: list[dict] = []
    title_norm = _normalize_title(dream.get("title", ""))
    for s in specs:
        if s.get("dream") == slug:
            matched.append(s)
        elif not s.get("dream") and s["spec"].removeprefix("spec-") == slug:
            matched.append(s)
        elif slug in s.get("covers", ()):
            matched.append(s)
        elif title_norm and title_norm in s.get("satellite_titles", ()):
            matched.append(s)
    return matched


def _parse_readme_dream_statuses(readme: Path) -> dict[str, str]:
    """Slug → Status-column token from ``docs/dreams/README.md`` tables.

    The Status cell may carry modifiers (``realized · perpetual``); only the
    first whitespace/·-delimited token is compared to frontmatter ``status:``.
    Dreams omitted from the curated map (archived satellites) are absent
    here and are not treated as drift.
    """
    try:
        text = readme.read_text(encoding="utf-8")
    except OSError:
        return {}
    out: dict[str, str] = {}
    for match in _README_DREAM_ROW_RE.finditer(text):
        filename, status_cell = match.group(1), match.group(2)
        slug = filename.removesuffix(".md")
        token = status_cell.strip().split("·", 1)[0].strip().split()[0] if status_cell.strip() else ""
        if slug and token:
            out[slug] = token
    return out


_ARCHIVED_DREAMS_REL = ("archive", "docs", "dreams")


def _archived_dream_slugs(target: Path) -> set[str]:
    """Stems of the Dreams under ``archive/docs/dreams/`` (CAP-11's one archive
    home), so a Kinship wikilink naming a moved Dream still resolves. An absent
    or unreadable archive contributes nothing -- never a finding of its own."""
    adir = target.joinpath(*_ARCHIVED_DREAMS_REL)
    try:
        return {p.stem for p in adir.iterdir() if p.suffix == ".md" and p.is_file()}
    except OSError:
        return set()


def _gather_dreams_hygiene(target: Path) -> tuple[Finding, ...]:
    findings: list[Finding] = []
    dreams_dir = target / "docs" / "dreams"
    try:
        present = _is_dir(dreams_dir)
    except Exception:  # noqa: BLE001
        present = False
    if not present:
        return (
            Finding(
                source=Source.DREAMS_HYGIENE,
                check="dreams-hygiene-unevaluable",
                status=DoctorStatus.WARN,
                message=(f"no docs/dreams/ under {target} — Dream-tier hygiene cannot be evaluated here"),
                evidence={"target": str(target), UNEVALUABLE_EVIDENCE_KEY: True},
            ),
        )

    statuses, types, stations, _guild_dreams, roster_err = _load_dream_roster(target)
    if roster_err is not None:
        return (
            Finding(
                source=Source.DREAMS_HYGIENE,
                check=roster_err["kind"],
                status=DoctorStatus.WARN,
                message=roster_err["detail"],
                evidence={"subject": roster_err["subject"]},
            ),
        )

    try:
        entries = _listdir(dreams_dir)
    except OSError as exc:
        return (
            Finding(
                source=Source.DREAMS_HYGIENE,
                check="dreams-hygiene-unevaluable",
                status=DoctorStatus.WARN,
                message=(f"docs/dreams/ could not be read here — {type(exc).__name__}: {exc}"),
                evidence={"target": str(dreams_dir), UNEVALUABLE_EVIDENCE_KEY: True},
            ),
        )

    readme_statuses = _parse_readme_dream_statuses(dreams_dir / "README.md")
    dream_paths = [p for p in entries if p.suffix == ".md" and p.name != "README.md"]
    dream_slugs = {p.stem for p in dream_paths}
    # CHNSTN-CAP-11 (CHAIN-STANDARD section 11): an archived
    # Dream lives under archive/docs/dreams/, and a Kinship wikilink that names
    # it still resolves -- readers follow the move (sibling-drift does the same).
    # Only the wikilink check reads the union: the README and roster checks walk
    # docs/dreams/ alone, because an archived Dream has no row and no status to judge.
    link_targets = dream_slugs | _archived_dream_slugs(target)
    dream_count = len(dream_paths)
    dream_meta: dict[str, dict[str, str]] = {}

    for path in dream_paths:
        slug = path.stem
        fm, unparseable = _frontmatter_parse(path)
        if unparseable:
            findings.append(
                Finding(
                    source=Source.DREAMS_HYGIENE,
                    check="unparseable-frontmatter",
                    status=DoctorStatus.WARN,
                    message=f"Dream {slug!r} frontmatter is unparseable",
                    evidence={"subject": slug},
                )
            )
            continue

        title = fm.get("title")
        title_s = title.strip() if isinstance(title, str) else ""
        status = fm.get("status")
        status_s = status.strip() if isinstance(status, str) else ""
        if not status_s:
            findings.append(
                Finding(
                    source=Source.DREAMS_HYGIENE,
                    check="dream-vocab",
                    status=DoctorStatus.WARN,
                    message=f"Dream {slug!r} has no status: in frontmatter",
                    evidence={"subject": slug, "field": "status"},
                )
            )
        elif status_s not in statuses:
            findings.append(
                Finding(
                    source=Source.DREAMS_HYGIENE,
                    check="dream-vocab",
                    status=DoctorStatus.WARN,
                    message=(f"Dream {slug!r} status {status_s!r} is not one of {'/'.join(sorted(statuses))}"),
                    evidence={"subject": slug, "status": status_s, "field": "status"},
                )
            )

        dtype = fm.get("type")
        if isinstance(dtype, str) and dtype.strip() and dtype.strip() not in types:
            findings.append(
                Finding(
                    source=Source.DREAMS_HYGIENE,
                    check="dream-vocab",
                    status=DoctorStatus.WARN,
                    message=(f"Dream {slug!r} type {dtype.strip()!r} is not one of {'/'.join(sorted(types))}"),
                    evidence={"subject": slug, "type": dtype.strip(), "field": "type"},
                )
            )

        owner = fm.get("owner")
        owner_s = owner.strip() if isinstance(owner, str) else ""
        if not owner_s:
            findings.append(
                Finding(
                    source=Source.DREAMS_HYGIENE,
                    check="dream-unowned",
                    status=DoctorStatus.WARN,
                    message=(
                        f"Dream {slug!r} has no owner: in frontmatter — "
                        f"name one of {', '.join(sorted(stations))} or guild"
                    ),
                    evidence={"subject": slug},
                )
            )
        elif owner_s != "guild" and owner_s not in stations:
            findings.append(
                Finding(
                    source=Source.DREAMS_HYGIENE,
                    check="dream-unowned",
                    status=DoctorStatus.WARN,
                    message=(f"Dream {slug!r} owner {owner_s!r} is not a known station or guild"),
                    evidence={"subject": slug, "owner": owner_s},
                )
            )

        if not title_s:
            findings.append(
                Finding(
                    source=Source.DREAMS_HYGIENE,
                    check="missing-title",
                    status=DoctorStatus.WARN,
                    message=f"Dream {slug!r} has no title: in frontmatter",
                    evidence={"subject": slug},
                )
            )

        dream_meta[slug] = {
            "owner": owner_s,
            "status": status_s,
            "title": title_s,
        }

        try:
            raw_text = path.read_text(encoding="utf-8")
        except OSError:
            raw_text = ""
        kinship_body = _dream_body_after_frontmatter(raw_text)

        trailing_comment = _status_frontmatter_trailing_comment(raw_text)
        if trailing_comment is not None:
            findings.append(
                Finding(
                    source=Source.DREAMS_HYGIENE,
                    check="dream-status-trailing-comment",
                    status=DoctorStatus.WARN,
                    message=(
                        f"Dream {slug!r} status: line carries a trailing # comment — put the comment on the next line"
                    ),
                    evidence={"subject": slug, "line": trailing_comment},
                )
            )

        if status_s in _STATUSES_REQUIRING_REALIZATION_LOG:
            body = raw_text
            if not _REALIZATION_LOG_RE.search(body):
                findings.append(
                    Finding(
                        source=Source.DREAMS_HYGIENE,
                        check="realization-log-missing",
                        status=DoctorStatus.WARN,
                        message=(f"Dream {slug!r} status {status_s!r} has no ## Realization log section"),
                        evidence={"subject": slug, "status": status_s},
                    )
                )
            if status_s in _STATUSES_HISTORICAL_SECTION_CHECK:
                for title, nlines in _long_historical_sections(body):
                    findings.append(
                        Finding(
                            source=Source.DREAMS_HYGIENE,
                            check="historical-section-too-long",
                            status=DoctorStatus.WARN,
                            message=(
                                f"Dream {slug!r} section {title!r} is {nlines} lines (>{_HISTORICAL_SECTION_MAX_LINES})"
                            ),
                            evidence={
                                "subject": slug,
                                "section": title,
                                "lines": nlines,
                                "max_lines": _HISTORICAL_SECTION_MAX_LINES,
                            },
                        )
                    )

        for match in _KINSHIP_WIKILINK_RE.finditer(kinship_body):
            link_slug = match.group(1).strip().removesuffix(".md")
            if link_slug and link_slug not in link_targets:
                findings.append(
                    Finding(
                        source=Source.DREAMS_HYGIENE,
                        check="kinship-wikilink-dead",
                        status=DoctorStatus.WARN,
                        message=(
                            f"Dream {slug!r} Kinship wikilink [[{link_slug}]] does not resolve under docs/dreams/ "
                            "or archive/docs/dreams/"
                        ),
                        evidence={
                            "subject": slug,
                            "link_target": link_slug,
                        },
                    )
                )

        if slug in readme_statuses and status_s and readme_statuses[slug] != status_s:
            findings.append(
                Finding(
                    source=Source.DREAMS_HYGIENE,
                    check="readme-table-drift",
                    status=DoctorStatus.WARN,
                    message=(
                        f"Dream {slug!r} README table status {readme_statuses[slug]!r} != frontmatter {status_s!r}"
                    ),
                    evidence={
                        "subject": slug,
                        "readme_status": readme_statuses[slug],
                        "frontmatter_status": status_s,
                    },
                )
            )

    # Story 21.6 — Dream files absent from the curated README map.
    for slug in sorted(dream_slugs):
        if slug not in readme_statuses:
            findings.append(
                Finding(
                    source=Source.DREAMS_HYGIENE,
                    check="dream-readme-missing",
                    status=DoctorStatus.WARN,
                    message=(f"Dream {slug!r} has no row in docs/dreams/README.md"),
                    evidence={"subject": slug},
                )
            )

    # Story 21.6 — README:71: ``specified`` requires a Spec at ready or beyond.
    spec_collect_findings: list[dict] = []
    specs = _collect_specs(target, spec_collect_findings)
    # Story 59.2: the live CAP-1 "ready or beyond" vocabulary, read only when
    # there is at least one `specified` Dream to check it against -- mirrors
    # `_load_constitutive`'s own call-site gating (`if guild_owned else
    # frozenset()`), so a fixture with no `specified` Dream never pays for --
    # or risks degrading on -- a roster read it has no use for.
    if any(meta["status"] == "specified" for meta in dream_meta.values()):
        spec_ready_for_specified = _load_spec_ready_or_beyond(target, findings) | _SPEC_READY_NON_CAP1_LITERAL
    else:
        spec_ready_for_specified = frozenset()
    for slug, meta in sorted(dream_meta.items()):
        if meta["status"] != "specified":
            continue
        covering = _specs_covering_dream(slug, meta, specs)
        if not covering:
            expected_spec = f"spec-{slug}"
            if any(f.get("subject") == expected_spec for f in spec_collect_findings):
                findings.append(
                    Finding(
                        source=Source.DREAMS_HYGIENE,
                        check="specified-spec-not-ready",
                        status=DoctorStatus.WARN,
                        message=(
                            f"Dream {slug!r} status 'specified' but covering "
                            f"Spec {expected_spec!r} could not be evaluated "
                            f"for readiness"
                        ),
                        evidence={
                            "subject": slug,
                            "specs": [expected_spec],
                            "spec_statuses": ["(unevaluable)"],
                        },
                    )
                )
            continue
        if any((s.get("status") or "").strip() in spec_ready_for_specified for s in covering):
            continue
        spec_statuses = sorted({(s.get("status") or "").strip() or "(missing)" for s in covering})
        spec_names = sorted(s["spec"] for s in covering)
        findings.append(
            Finding(
                source=Source.DREAMS_HYGIENE,
                check="specified-spec-not-ready",
                status=DoctorStatus.WARN,
                message=(
                    f"Dream {slug!r} status 'specified' but covering Spec(s) "
                    f"{spec_names} not ready or beyond "
                    f"(statuses: {spec_statuses})"
                ),
                evidence={
                    "subject": slug,
                    "specs": spec_names,
                    "spec_statuses": spec_statuses,
                },
            )
        )

    # README rows that name a Dream file which does not exist — table orphan
    # (Phase-2b table sync). Omitted satellites are fine; dangling links are not.
    for slug, table_status in sorted(readme_statuses.items()):
        if slug not in dream_slugs:
            findings.append(
                Finding(
                    source=Source.DREAMS_HYGIENE,
                    check="readme-table-orphan",
                    status=DoctorStatus.WARN,
                    message=(f"README table lists Dream {slug!r} but docs/dreams/{slug}.md is missing"),
                    evidence={
                        "subject": slug,
                        "readme_status": table_status,
                    },
                )
            )

    if not findings:
        return (
            Finding(
                source=Source.DREAMS_HYGIENE,
                check="dreams-hygiene",
                status=DoctorStatus.OK,
                message=(
                    "every Dream passes frontmatter hygiene, README "
                    "reconciliation, README:71 Spec readiness, Kinship "
                    "wikilinks, table sync, and realization-log presence"
                ),
                evidence={"dreams": dream_count},
            ),
        )
    return tuple(findings)


# === gather_spec_surface =======================================================
#
# Ported from scripts/spec_surface_check.py -- see that script's own module
# docstring for the full coverage/drift/blindness rationale. The
# ``--write-baseline`` mutation path is deliberately NOT ported (Boundaries):
# this gather is read-only judgement only.

ALLOWLIST_REL = Path("scripts") / "spec_surface_allowlist.txt"
BASELINE_REL = Path("scripts") / ".spec-surface-baseline.json"


#: The glob metacharacters ``_glob_to_re`` below translates. A ``surface:``
#: entry containing none of them is a literal path -- and a literal path
#: ending in ``/`` is a DIRECTORY, which is what ``_SURFACE_DIR_SUFFIX``
#: below reads it as.
_GLOB_METACHARS = frozenset("*?")

#: What a glob-less trailing-slash entry is expanded to (DW-FU-12-4). Written
#: once here so ``scripts/spec_surface_check.py``'s own twin states the same
#: rule in the same words.
_SURFACE_DIR_SUFFIX = "**"


def _glob_to_re(pattern: str) -> re.Pattern:
    """Verbatim from the original: ``**`` spans path separators, ``*``/``?``
    do not; a pattern with no glob chars matches exactly.

    ONE addition (DW-FU-12-4): a glob-less entry ending in ``/`` governs that
    directory's whole subtree -- it reads as ``dir/**``. ``git ls-files``
    never emits a directory, so such an entry could previously match NOTHING
    at all, and seven Specs' surfaces named a directory that way (measured
    2026-10-01, the dead-glob WARN of Story 38.2): the Spec claimed a tree
    and governed none of it. Expanding the entry instead of reporting it dead
    is what the Spec's author plainly meant, and it is the reading
    ``scripts/spec_surface_check.py::glob_to_re`` applies too -- the stamp and
    the verdict must agree on what a surface covers, or a stamp writes a
    baseline the verdict then reads as drift. An entry that already carries a
    glob (``dir/*``, ``dir/**``) is untouched: its author already said what
    depth they meant."""
    if pattern.endswith("/") and not (_GLOB_METACHARS & set(pattern)):
        pattern += _SURFACE_DIR_SUFFIX
    out: list[str] = []
    i = 0
    while i < len(pattern):
        c = pattern[i]
        if pattern[i : i + 2] == "**":
            out.append(".*")
            i += 2
        elif c == "*":
            out.append("[^/]*")
            i += 1
        elif c == "?":
            out.append("[^/]")
            i += 1
        else:
            out.append(re.escape(c))
            i += 1
    return re.compile("^" + "".join(out) + "$")


class SurfaceUnevaluable(Exception):
    """A Spec's slug sits in its initiative ticket's ``surface`` mapping but no glob can be read from its value
    (DW-FU-6-6-9; doctor Story 83.4 moved the read from ``SPEC.md`` to the ticket): no value at all, or a value that is
    neither a list of globs nor one glob. ``_collect_surfaces`` reports ONE named ``spec-surface-unevaluable`` WARN for
    that Spec, exactly as it does for a ticket that cannot be read.

    Not raised for an EXPLICIT empty sequence (``[]``): the fold writes it for a Spec with no live surface, and an
    author who wrote ``[]`` has said "governs nothing" out loud. The defect this exception names is the SILENT kind --
    a surface whose items the reader could not see at all."""


#: The phrase that opens a reconcile line of an initiative's memlog (operator ruling 2026-12-07 (ak), "Line on the
#: initiative memlog (Recommended)").
SURFACE_RECONCILE = "Surface reconcile"

#: What may stand before and after a name a reconcile line gives (a Spec slug, a path) for it to be a name of its
#: own, not part of a longer word or path: a space, a quote, a bracket or punctuation; a full stop only where a
#: sentence ends.
_NAME_BEFORE = frozenset(" \t`'\"([{<,;:")
_NAME_AFTER = frozenset(" \t`'\")]}>,;:")


def spec_surface_key(initiative: str, slug: str) -> str:
    """The key a Spec's surface is judged and stamped under (doctor Story 83.4): ``<initiative>/<spec slug>``, the
    initiative by its short name (``doctor/pyforge-doctor``, ``marshal/pyforge-core``, ``guild/pyforge-charter``)."""
    return f"{initiative}/{slug}"


def _names(line: str, name: str) -> bool:
    """Whether ``line`` holds ``name`` as a name of its own (see ``_NAME_BEFORE``): ``pkg/mod.py`` is named by
    ``Paths: pkg/mod.py.`` but not by ``vendor/pkg/mod.py`` or ``pkg/mod.py.orig``, and ``pyforge-core`` is not named
    by ``src/pyforge-core/x.py``."""
    start = 0
    while (i := line.find(name, start)) >= 0:
        j = i + len(name)
        after = line[j : j + 1]
        if (i == 0 or line[i - 1] in _NAME_BEFORE) and (
            not after or after in _NAME_AFTER or (after == "." and line[j + 1 : j + 2] in ("", " ", "\t"))
        ):
            return True
        start = i + 1
    return False


def reconcile_lines(text: str, initiative: str, slug: str) -> tuple[str, ...]:
    """The ``Surface reconcile`` lines of an initiative memlog's ``text`` that name Spec ``slug``, stripped, in file
    order (doctor Story 83.4). A line names the Spec when it holds its slug as a name of its own, bare, as
    ``spec-<slug>`` or as ``<initiative>/<slug>``. Several Specs of one initiative share its memlog, so a Spec's
    contract is these lines, not the whole file: a line for one Spec does not move another's."""
    names = (slug, f"spec-{slug}", spec_surface_key(initiative, slug))
    return tuple(
        line.strip()
        for line in text.splitlines()
        if SURFACE_RECONCILE in line and any(_names(line, name) for name in names)
    )


def line_names_path(line: str, path: str) -> bool:
    """Whether a reconcile ``line`` names ``path``, its full path as a name of its own (doctor Story 83.4)."""
    return _names(line, path)


def reconcile_line(initiative: str, slug: str, paths: Sequence[str], *, today: date, reason: str) -> str:
    """The ``Surface reconcile`` line a scoped stamp appends to the initiative's memlog for Spec ``slug``, naming it
    as ``<initiative>/<slug>`` and each path in ``paths`` (doctor Story 83.4, ruling (ak))."""
    named = f" Paths: {' '.join(paths)}" if paths else ""
    key = spec_surface_key(initiative, slug)
    return (
        f"- (event) {SURFACE_RECONCILE} {today.isoformat()} (spec-surface stamp, {key}): {reason.rstrip('.')}.{named}"
    )


def _surface_globs(value: object, *, required: bool) -> list[str]:
    """The globs of one Spec's value in its ticket's ``surface`` (``required``) or ``surface-drift-exclude`` mapping:
    a list of globs, one scalar read as the one glob it names, ``[]`` an explicit empty list. Raises
    ``SurfaceUnevaluable`` for a value of another shape, and for no value at all where ``required``."""
    if value is None and not required:
        return []
    if isinstance(value, str):
        value = [value]
    if not isinstance(value, list) or not all(isinstance(glob, str) for glob in value):
        shape = "no value" if value is None else f"a {type(value).__name__}"
        raise SurfaceUnevaluable(f"its value is {shape}, not a list of globs — write `[<glob>, ...]`, or `[]`")
    return [glob.strip() for glob in value if glob.strip()]


def _dark_initiative(initiative: str, exc: Exception) -> dict:
    """The WARN item for an initiative whose ticket could not be read: its Specs, and so their surfaces, are unknown."""
    return {
        "kind": "spec-surface-unevaluable",
        "path": initiative,
        "detail": (
            f"{initiative}: its initiative ticket could not be read here — {exc.__class__.__name__}: {exc}; its "
            f"Specs' surfaces are unknown, so coverage is not evaluable"
        ),
        "warn": True,
    }


def _rel_posix(path: Path, target: Path) -> str:
    """``path`` relative to ``target`` in POSIX form, or as it is when it is not under ``target``."""
    try:
        return path.relative_to(target).as_posix()
    except ValueError:
        return path.as_posix()


def spec_surface_keys(target: Path) -> tuple[frozenset[str], frozenset[str]]:
    """Every key an initiative ticket of ``target``'s store names in its ``surface`` mapping, whether or not its value
    reads, and the initiatives whose ticket cannot be read, whose keys are therefore unknown (doctor Story 83.4: what
    ``scripts/spec_surface_check.py --prune`` keeps). Raises ``store.StoreUnavailable`` when there is no store."""
    keys: set[str] = set()
    dark: set[str] = set()
    names = store.initiatives(target)
    for name in store.initiative_names():
        if name not in names:
            try:
                _probe(target / store.initiative_rel(name))
            except OSError:
                dark.add(name)
    for initiative in names:
        try:
            surfaces = store.initiative_ticket(target, initiative).by_spec("surface")
        except store.StoreUnavailable, OSError:
            dark.add(initiative)
            continue
        keys.update(spec_surface_key(initiative, str(slug)) for slug in surfaces)
    return frozenset(keys), frozenset(dark)


def _load_allowlist(path: Path) -> list[tuple[str, str]] | None:
    """``[(pattern, reason)]`` from ``scripts/spec_surface_allowlist.txt``, or
    ``None`` when the file exists but could not be READ -- verbatim parsing
    from the original, with the two failure modes the original never had to
    tell apart deliberately split:

    * **absent** -> ``[]``. The original assumes the file always exists
      in-repo; a library call against an arbitrary target must not, and "no
      allowlist" genuinely means "nothing explicitly exempted".
    * **present but unreadable** (permissions, non-UTF-8) -> ``None``. An
      empty list here would be a LIE with teeth: every allowlisted file is
      then reported FAIL ``ungoverned`` -- whose message literally asserts
      "no allowlist entry" -- and every real entry silently becomes a
      ``stale-allowlist`` FAIL. ``_check_spec_surface`` turns this into a
      ``spec-surface-unevaluable`` WARN and suppresses the unsound coverage
      findings, the same treatment an unreadable SPEC.md surface gets."""
    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return []
    except OSError, UnicodeDecodeError:
        return None
    entries: list[tuple[str, str]] = []
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        pattern, _, reason = line.partition("#")
        entries.append((pattern.strip(), reason.strip() or "(no reason given)"))
    return entries


def _sha1(path: Path) -> str | None:
    """A file's sha1 hex digest, or ``None`` on any read failure -- verbatim
    hashing from the original, but returning ``None`` instead of letting
    ``OSError`` escape: a governed file that vanishes or becomes unreadable
    between listing and hashing must degrade this ONE file's comparison, not
    the whole gather."""
    try:
        return hashlib.sha1(path.read_bytes()).hexdigest()
    except OSError:
        return None


def _memlog_text(memlog: Path) -> str:
    """The memlog's text merged with per-Story bookkeeping files (Story 95.1).

    ``errors="replace"`` already tolerates non-UTF-8 bytes without raising.
    A missing memlog still returns any per-Story bookkeeping under the initiative.
    """
    from pyforge.doctor.memlog_bookkeeping import read_memlog

    return read_memlog(memlog)


def _contract_hash(target: Path, s: dict) -> str:
    """The contract hash a spec's drift is measured against: the sha1 of its ``Surface reconcile`` lines in its
    initiative's memlog (doctor Story 83.4, ``reconcile_lines``), with an optional sentinel's hash -- the logic of the
    original's own ``contract_hash()``, over the Spec's own lines rather than the whole file, since every Spec of an
    initiative shares that file. ``""`` when the memlog is absent."""
    h = ""
    memlog = s["memlog"]
    from pyforge.doctor.memlog_bookkeeping import per_story_files, read_memlog

    has_bookkeeping = bool(per_story_files(memlog))
    if memlog.exists() or has_bookkeeping:
        # PRESENT but unreadable is not the same as ABSENT. Collapsing it to
        # "" (the absent hash) makes the contract hash unconditionally differ
        # from the baseline, so `spec_moved` is always True and every gating
        # `drift` FAIL silently becomes a non-gating `drift-presumed` WARN --
        # the run then reports OK. Raise instead; `_spec_current_state`'s own
        # per-spec try/except turns it into a named unevaluable WARN.
        if memlog.exists():
            try:
                memlog.read_bytes()
            except OSError:
                text = _unhashable(memlog)
                lines = reconcile_lines(text, s["initiative"], s["slug"])
                h = hashlib.sha1("\n".join(lines).encode("utf-8")).hexdigest()
                if s["drift"].startswith("sentinel:"):
                    sentinel = target / s["drift"].split(":", 1)[1].strip()
                    if sentinel.is_file():
                        h += "+" + (_sha1(sentinel) or _unhashable(sentinel))
                    else:
                        h += "+missing"
                return h
        text = read_memlog(memlog)
        lines = reconcile_lines(text, s["initiative"], s["slug"])
        h = hashlib.sha1("\n".join(lines).encode("utf-8")).hexdigest()
    if s["drift"].startswith("sentinel:"):
        sentinel = target / s["drift"].split(":", 1)[1].strip()
        if sentinel.is_file():
            # Same distinction as the memlog above: an unreadable sentinel is
            # not a missing one.
            h += "+" + (_sha1(sentinel) or _unhashable(sentinel))
        else:
            h += "+missing"
    return h


def contract_hash(target: Path, spec: dict) -> str:
    """The contract hash of one Spec ``_collect_surfaces`` read (doctor Story 83.4): what the scoped stamp records for a
    Spec after it appends that Spec's reconcile line."""
    return _contract_hash(target, spec)


def _unhashable(path: Path) -> str:
    """Raise for a file that exists but could not be read -- the honest
    alternative to substituting a hash that silently means something else.
    Never returns (typed ``str`` so it composes with ``or`` above)."""
    raise OSError(f"{path.name} is present but could not be read")


def _tracked_files(target: Path) -> list[str] | None:
    """``git ls-files`` output, or ``None`` when git is unavailable --
    routes through ``cli_bridge.run_git`` (AD-5: the sole subprocess site),
    unlike the original's own direct ``subprocess.run`` call.

    ``-c core.quotePath=false`` and ``-z`` (DW-doctor-38-2): git's DEFAULT
    path quoting wraps any path carrying a non-ASCII byte in double quotes
    and octal-escapes the byte, so ``docs/café.md`` arrived as
    ``"docs/caf\\303\\251.md"`` -- a string no literal ``surface:`` glob and
    no allowlist pattern can match, producing a spurious ``ungoverned`` FAIL
    for a file whose real drift then went unmeasured. Turning the quoting off
    and splitting on NUL instead of newline also makes a path containing a
    newline arrive whole, for the same reason: this list is matched against
    globs and hashed, so every element must be the literal path on disk.
    ``scripts/spec_surface_check.py::tracked_files`` reads git identically
    (DW-FU-6-6-4) -- the stamp and the verdict must see the same file set.

    ``UnicodeDecodeError`` is caught alongside ``CliBridgeError`` because
    ``run_git`` decodes with ``text=True`` -- a tracked path containing a
    non-UTF-8 byte would otherwise raise straight out of this function and
    past the outer ``degrade_on_exception``'s per-call boundary, mirroring
    the exact gap ``sources/ledger.py``'s own ``_git`` wrapper already
    guards against for the same underlying cause."""
    try:
        out = run_git(target, ["-c", "core.quotePath=false", "ls-files", "-z"])
    except CliBridgeError, UnicodeDecodeError:
        return None
    return [path for path in out.split("\0") if path]


def _repo_top_level(target: Path) -> Path | None:
    """``target``'s repository top level, or ``None`` when git cannot say --
    the one probe that tells a monorepo ROOT apart from a SUBDIRECTORY of
    one (DW-FU-6-6-7). Resolved on both sides before the caller compares
    them, so a symlinked checkout (``/tmp`` -> ``/private/tmp``) is not read
    as a subdirectory of itself."""
    try:
        out = run_git(target, ["rev-parse", "--show-toplevel"])
    except CliBridgeError, UnicodeDecodeError:
        return None
    top = out.strip()
    if not top:
        return None
    try:
        return Path(top).resolve()
    except OSError:
        return None


def _governed_and_ungoverned(
    files: list[str], specs: dict[str, dict], allow: list[tuple[str, str]]
) -> tuple[dict[str, list[str]], list[str], dict[str, int]]:
    """(spec -> governed files, ungoverned files, allowlist-pattern hit
    counts) -- verbatim comparison logic from the original's own ``main()``
    body. Pure string/regex matching over already-collected data; cannot
    raise."""
    allow_res = [(_glob_to_re(p), p, r) for p, r in allow]
    governed: dict[str, list[str]] = {}
    ungoverned: list[str] = []
    allow_hits: dict[str, int] = {p: 0 for p, _ in allow}
    for f in files:
        owners = [n for n, s in specs.items() if any(r.match(f) for r in s["res"])]
        if owners:
            for n in owners:
                governed.setdefault(n, []).append(f)
            continue
        for rx, pat, _ in allow_res:
            if rx.match(f):
                allow_hits[pat] += 1
                break
        else:
            ungoverned.append(f)
    return governed, ungoverned, allow_hits


def _spec_current_state(
    target: Path, specs: dict[str, dict], governed: dict[str, list[str]]
) -> tuple[dict[str, dict], list[dict], dict[str, set[str]]]:
    """Every spec's current ``{memlog, files}`` hash state, a WARN item for
    anything that could not be evaluated, and the per-spec set of governed
    paths to EXCLUDE from the baseline diff because they could not be hashed.

    Two nested units, isolated separately -- the distinction matters:

    * **Per SPEC** (the outer try) for the contract hash. An unreadable
      ``.memlog.md`` or sentinel makes the whole spec's drift unmeasurable,
      because every one of its files is compared against that one hash.
    * **Per FILE** (the inner try) for the governed files themselves. One
      unreadable file makes exactly ONE file's comparison unsound. Wrapping
      the whole file loop in the per-spec try instead -- the shape review
      found here -- meant one ``chmod 000`` file discarded every OTHER
      governed file's already-computed drift FAIL and replaced the lot with a
      single non-gating WARN, so the run reported exit 0. Reproduced live
      during review: three gating ``drift`` FAILs collapsed into one WARN.
      This is the same "the fix for a false-clean over-suppressed real
      findings" class the previous pass closed for coverage, one level down.

    The unhashable path is returned in ``skipped`` rather than merely omitted
    from ``files``: omitting it alone would make the baseline diff report it
    ``drift ... removed``, the confidently-wrong finding this branch exists
    to avoid.
    """
    current: dict[str, dict] = {}
    warns: list[dict] = []
    skipped: dict[str, set[str]] = {}
    for name, s in specs.items():
        try:
            files: dict[str, str] = {}
            skip: set[str] = set()
            if s["drift"] != "exempt":
                for f in sorted(governed.get(name, [])):
                    if f in s["exclude"]:
                        continue
                    try:
                        sha = _sha1(target / f)
                        if sha is not None:
                            files[f] = sha
                        elif _is_file(target / f):
                            # Dropping a PRESENT-but-unreadable governed file
                            # from the state is indistinguishable from the
                            # file being deleted -- the baseline diff then
                            # reports it FAIL `drift ... removed`, a
                            # confidently wrong finding about a file that is
                            # still right there. Only a file that is
                            # genuinely GONE may drop out silently (that
                            # `removed` is the true answer).
                            #
                            # `_is_file`, not `exists()`: `exists()` follows a
                            # symlink, so a tracked symlink-to-a-DIRECTORY (or
                            # a gitlink) inside a governed surface hashed to
                            # None, probed True, and permanently took the
                            # whole spec dark. The original skipped exactly
                            # these paths -- `(REPO_ROOT / f).is_file()` --
                            # and this repo tracks one today
                            # (`.agents/skills/pyforge-atlas/active`).
                            _unhashable(target / f)
                    except OSError as exc:
                        skip.add(f)
                        warns.append(
                            {
                                "kind": "spec-surface-unevaluable",
                                "path": f,
                                "detail": (
                                    f"{name}: {f} could not be hashed here "
                                    f"— {exc.__class__.__name__}: {exc}; "
                                    f"its drift alone is not evaluable"
                                ),
                                "warn": True,
                            }
                        )
            current[name] = {"memlog": _contract_hash(target, s), "files": files}
            if skip:
                skipped[name] = skip
        except Exception as exc:  # noqa: BLE001 -- one spec's unreadable
            # contract (memlog/sentinel) must not discard another spec's
            # already-computed state.
            warns.append(
                {
                    "kind": "spec-surface-unevaluable",
                    "path": name,
                    "detail": (f"{name}: could not be evaluated here — {exc.__class__.__name__}: {exc}"),
                    "warn": True,
                }
            )
    return current, warns, skipped


def _drift_findings(
    target: Path,
    specs: dict[str, dict],
    current: dict[str, dict],
    skipped: dict[str, set[str]] | None = None,
) -> tuple[list[dict], list[dict]]:
    """(gating findings, presumed-but-non-gating findings) from comparing
    ``current`` against the committed baseline -- verbatim logic from the
    original's own ``main()`` body (S-13.1/S-13.2/S-13.5 rationale lives in
    that script's own module docstring).

    ``skipped`` names the governed paths ``_spec_current_state`` could not
    hash, per spec. They are dropped from BOTH sides of the comparison: they
    are absent from ``cur["files"]`` but still present in the baseline, so
    without this they would each be reported ``drift ... removed`` -- a
    confidently wrong claim about a file that is still on disk, already
    carrying its own honest WARN.

    Story 42.1 / spec-surface-overlap-tolerance: drift is judged per *path*
    across every co-governing spec, not per spec in isolation. The clean-pass
    bar is unchanged (``spec_moved AND f in named``). One clean co-governor
    clears the path for every spec. If none is clean, the residual finding
    keeps the strongest severity among co-governors (``drift`` beats
    ``drift-presumed``) so a second governor cannot hide a FAIL."""
    findings: list[dict] = []
    presumed: list[dict] = []
    baseline_path = target / BASELINE_REL
    if not baseline_path.is_file():
        findings.append(
            {
                "kind": "no-baseline",
                "path": "",
                "detail": "baseline missing: run --write-baseline",
            }
        )
        return findings, presumed
    try:
        base = json.loads(baseline_path.read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001 -- an unreadable/malformed baseline is
        # "no baseline to compare against", not a crash (Boundaries).
        findings.append(
            {
                "kind": "no-baseline",
                "path": "",
                "detail": f"{baseline_path.relative_to(target)} is unreadable: run --write-baseline",
            }
        )
        return findings, presumed

    # path -> list of (rank, spec-name, kind, payload). rank 0 = clean,
    # 1 = drift (FAIL), 2 = drift-presumed (WARN).
    per_path: dict[str, list[tuple[int, str, str, dict]]] = {}

    for name, cur in current.items():
        b = base.get(name) if isinstance(base, dict) else None
        # A baseline entry that is valid JSON but not an OBJECT (a stray
        # string/list/number from a hand-edit) must be treated as "no usable
        # baseline for this spec", not handed to `.get()` -- the same
        # wrong-shape-but-valid class the `isinstance(base, dict)` guard above
        # and the `b.get("files")` guard below already cover. Unguarded, the
        # AttributeError escapes to `degrade_on_exception` and discards every
        # OTHER spec's already-computed coverage/drift finding.
        # ... and `memlog`'s own value has the same wrong-shape exposure the
        # `files` guard below already covers: a hand-edited entry missing the
        # key, or carrying a list/null, compares unequal to every real
        # contract hash, so `spec_moved` is unconditionally True and every
        # gating `drift` FAIL silently degrades to a `drift-presumed` WARN.
        # The original indexed `b["memlog"]` and raised loudly instead.
        if not isinstance(b, dict) or not isinstance(b.get("memlog"), str):
            b = None
        if b is None:
            findings.append(
                {
                    "kind": "no-baseline",
                    "path": name,
                    "detail": f"{name}: run --write-baseline --spec {name}",
                }
            )
            continue
        spec_moved = b.get("memlog") != cur["memlog"]
        spec = specs[name]
        # Doctor Story 83.4: a path is named by one of the Spec's own reconcile lines (its slug and the full path),
        # never by the memlog text at large, which every Spec of the initiative shares.
        named = reconcile_lines(_memlog_text(spec["memlog"]), spec["initiative"], spec["slug"]) if spec_moved else ()
        memlog_rel = _rel_posix(spec["memlog"], target)
        b_files = b.get("files", {}) if isinstance(b.get("files"), dict) else {}
        skip = (skipped or {}).get(name, frozenset())
        for f in sorted((set(b_files) | set(cur["files"])) - set(skip)):
            old, new = b_files.get(f), cur["files"].get(f)
            if old == new:
                continue
            what = "changed" if old and new else ("added" if new else "removed")
            if spec_moved and any(line_names_path(line, f) for line in named):
                per_path.setdefault(f, []).append((0, name, "clean", {}))
            elif not spec_moved:
                per_path.setdefault(f, []).append(
                    (
                        1,
                        name,
                        "drift",
                        {
                            "kind": "drift",
                            "path": f,
                            "detail": (
                                f"{name}: {f} {what} but no `{SURFACE_RECONCILE}` line naming "
                                f"{spec['slug']} moved on {memlog_rel} — reconcile it (with --accept {f} "
                                f"the stamp appends that line), then --write-baseline --spec {name}"
                            ),
                        },
                    )
                )
            else:
                per_path.setdefault(f, []).append(
                    (
                        2,
                        name,
                        "drift-presumed",
                        {
                            "kind": "drift-presumed",
                            "path": f,
                            "detail": (
                                f"{name}: {f} {what}; a `{SURFACE_RECONCILE}` line naming {spec['slug']} "
                                f"moved on {memlog_rel} but none names this path — name it there, or "
                                f"stamp with --accept {f}"
                            ),
                        },
                    )
                )

    for f in sorted(per_path):
        rows = per_path[f]
        if any(rank == 0 for rank, _, _, _ in rows):
            continue
        rows.sort(key=lambda row: (row[0], row[1]))
        _rank, _spec, kind, payload = rows[0]
        if kind == "drift":
            findings.append(payload)
        else:
            presumed.append(payload)
    return findings, presumed


def _collect_surfaces(target: Path) -> tuple[dict[str, dict], list[dict]]:
    """(spec -> parsed surface state, WARN items for the specs that went
    dark). Split out of ``_check_spec_surface`` so the caller can tell an
    unknown SURFACE from an unknown EXEMPTION list.

    Doctor Story 83.4 (DOCTOR-CAP-88): each Spec's surface is read from the
    nine initiative tickets through the store adapter, where the fold keeps
    ``surface``, ``surface-drift-exclude`` (and, should a ticket write one,
    ``surface-drift``) as mappings by Spec slug; the guild's initiative holds
    the four governance Specs, read here for the first time. A Spec is keyed
    ``<initiative>/<spec slug>`` and its memlog is its initiative's. A
    ticket's own ``surface`` in its story file is a build's declaration
    (ruling (ag)) and is not read.

    Nothing that cannot be read reads as "governs nothing": no store, an
    initiative folder or ticket that cannot be read, and a Spec whose value is
    no list of globs are each a WARN item naming what went dark, so coverage is
    suppressed rather than turned into a confident ``ungoverned`` storm -- the
    silent-governance-loss defect the v6 reader's docstring records having
    fixed, one level up. The adapter's ``initiatives`` answers ``False`` for a
    folder under an unreadable ``tickets/``, so each initiative it does not
    list is probed with ``_probe``, which raises where ``is_dir`` would lie."""
    specs: dict[str, dict] = {}
    unsound: list[dict] = []
    try:
        names = store.initiatives(target)
    except store.StoreUnavailable as exc:
        unsound.append(
            {
                "kind": "spec-surface-unevaluable",
                "path": store.store_rel(),
                "detail": (
                    f"no planning store could be read here — {exc}; every surface is unknown, so coverage is not "
                    f"evaluable"
                ),
                "warn": True,
            }
        )
        return specs, unsound
    for name in store.initiative_names():
        if name in names:
            continue
        try:
            _probe(target / store.initiative_rel(name))
        except OSError as exc:
            unsound.append(_dark_initiative(name, exc))
    for initiative in names:
        try:
            ticket = store.initiative_ticket(target, initiative)
            surfaces = ticket.by_spec("surface")
            excludes = ticket.by_spec("surface-drift-exclude")
            drifts = ticket.by_spec("surface-drift")
            memlog = store.initiative_memlog(target, initiative)
        except (store.StoreUnavailable, OSError) as exc:
            unsound.append(_dark_initiative(initiative, exc))
            continue
        for raw_slug, value in surfaces.items():
            slug = str(raw_slug)
            name = spec_surface_key(initiative, slug)
            try:
                globs = _surface_globs(value, required=True)
                exclude = _surface_globs(excludes.get(raw_slug), required=False)
                drift = drifts.get(raw_slug) or "memlog"
                if not isinstance(drift, str):
                    raise SurfaceUnevaluable(f"its `surface-drift` is a {type(drift).__name__}, not a mode")
            except SurfaceUnevaluable as exc:
                unsound.append(
                    {
                        "kind": "spec-surface-unevaluable",
                        "path": name,
                        "detail": f"{name}: {exc}; its surface is unknown, so coverage is not evaluable",
                        "warn": True,
                    }
                )
                continue
            specs[name] = {
                "globs": globs,
                "drift": drift.strip(),
                "exclude": set(exclude),
                "res": [_glob_to_re(g) for g in globs],
                "memlog": memlog,
                "initiative": initiative,
                "slug": slug,
            }
    return specs, unsound


def spec_surface_state(target: Path) -> tuple[dict[str, dict], dict[str, dict], dict[str, str]]:
    """What a stamp of ``scripts/.spec-surface-baseline.json`` reads (doctor Story 83.4): each readable Spec's parsed
    surface, each stampable Spec's current ``{memlog, files}`` entry, and, by key, why a Spec cannot be stamped (its
    surface or its contract unreadable, or a governed file that could not be hashed). Computed by the very functions
    the verdict computes with, so the stamp and the verdict cannot read a surface two ways. An unreadable initiative
    ticket is reported under its initiative's name; ``git`` unavailable raises ``CliBridgeError``."""
    files = _tracked_files(target)
    if files is None:
        raise CliBridgeError(f"git cannot list the tracked files of {target}")
    specs, unsound = _collect_surfaces(target)
    unevaluable = {item["path"]: item["detail"] for item in unsound}
    governed, _, _ = _governed_and_ungoverned(files, specs, [])
    current, warns, skipped = _spec_current_state(target, specs, governed)
    for name in specs:
        if name not in current:
            unevaluable[name] = next(
                (w["detail"] for w in warns if w["path"] == name), f"{name}: could not be evaluated here"
            )
        elif name in skipped:
            unevaluable[name] = f"{name}: {len(skipped[name])} governed file(s) could not be hashed here"
            del current[name]
    return specs, current, unevaluable


def _stale_surface_findings(specs: dict[str, dict], files: list[str]) -> list[dict]:
    """One non-gating ``stale-surface`` item per distinct ``surface:`` glob of
    a READABLE Spec that matches no tracked file (doctor Story 38.2, CAP-88) --
    the mirror of ``stale-allowlist``, which judged only the allowlist, so a
    retired or misspelt glob stopped governing anything without a word.

    ``specs`` holds only the Specs whose SPEC.md parsed (``_collect_surfaces``
    never admits an unreadable one), so a Spec whose surface is unknown is
    never judged here; the existing ``spec-surface-unevaluable`` WARN names
    it. Judged by ``_glob_to_re``'s own compiled regex -- the matcher
    governance itself uses -- so a glob this reports dead really governs
    nothing: a brace glob is dead, not "live by brace expansion". A match is
    independent of every OTHER Spec's surface, so (like ``stale-allowlist``)
    an unreadable sibling Spec cannot make this a false positive.

    A glob-less trailing-slash entry is NO LONGER among the dead shapes: as
    of DW-FU-12-4 ``_glob_to_re`` expands ``dir/`` to ``dir/**``, so such an
    entry is dead here only when the directory itself holds no tracked file.
    The remedy text below says so."""
    items: list[dict] = []
    for name, s in sorted(specs.items()):
        seen: set[str] = set()
        for glob, rx in zip(s["globs"], s["res"], strict=True):
            if glob in seen:
                continue
            seen.add(glob)
            if any(rx.match(f) for f in files):
                continue
            items.append(
                {
                    "kind": "stale-surface",
                    "path": name,
                    "detail": (
                        f"{name}: surface glob {glob!r} matches no tracked file "
                        "(a '{a,b}' brace is not expanded; write one glob per name. "
                        "A trailing '/' IS read as that directory's subtree, so this "
                        "names a directory holding no tracked file) — fix it in the "
                        "Spec's `surface` in its initiative ticket"
                    ),
                }
            )
    return items


def _check_spec_surface(target: Path, files: list[str]) -> tuple[list[dict], list[dict]]:
    """(gating findings, presumed-but-non-gating findings) -- the full
    coverage + blindness + drift check, minus ``git ls-files`` (``files`` is
    the caller's ALREADY-RESOLVED listing, passed in rather than re-fetched:
    a second, independent ``run_git`` call here could transiently fail after
    the caller's own succeeded, and re-fetching would silently coalesce that
    failure to an empty list via ``or []`` instead of surfacing the correct
    unevaluable WARN -- the caller's single successful fetch is the only one
    this gather is allowed to trust)."""
    specs, unsound = _collect_surfaces(target)
    surface_unknown = bool(unsound)

    allow = _load_allowlist(target / ALLOWLIST_REL)
    allowlist_unknown = allow is None
    if allow is None:
        unsound.append(
            {
                # `.as_posix()`, not `str()`: every other `path` in this source is
                # a forward-slash `git ls-files` path, and `str(Path(...))` would
                # render this one with backslashes on Windows.
                "kind": "spec-surface-unevaluable",
                "path": ALLOWLIST_REL.as_posix(),
                "detail": (
                    f"{ALLOWLIST_REL.as_posix()} exists but could not be read here — "
                    f"the exemptions are unknown, so coverage is not "
                    f"evaluable"
                ),
                "warn": True,
            }
        )
        allow = []
    governed, ungoverned, allow_hits = _governed_and_ungoverned(files, specs, allow)

    findings: list[dict] = list(unsound)
    # Coverage ("is every tracked file governed?") is a GLOBAL computation
    # over every surface plus the allowlist -- unlike drift, which is
    # per-spec -- so an unknown surface or unknown exemption set does make
    # part of it unsound. But the two halves are NOT equally unsound, and
    # suppressing both wholesale (the shape review found here) lets ONE
    # unreadable SPEC.md discard every unrelated file's real coverage FAIL:
    #
    # * `ungoverned` IS unsound under an unknown surface -- a file the dark
    #   spec really owns would be reported "no spec surface".
    # * `stale-allowlist` is NOT. An unknown surface can only ADD candidates
    #   to the allowlist matching loop (the dark spec claims nothing), so it
    #   can only ever INFLATE a pattern's hit count. A pattern at zero hits
    #   here is therefore still at zero with every surface known -- no false
    #   positive is possible, only a missed one. It stays live.
    if not (surface_unknown or allowlist_unknown):
        for f in ungoverned:
            findings.append(
                {
                    "kind": "ungoverned",
                    "path": f,
                    "detail": f"{f}: no spec surface and no allowlist entry",
                }
            )
    elif ungoverned:
        # Never suppress silently: a WARN nobody can see is how "we could not
        # evaluate coverage" gets mistaken for "coverage is clean".
        findings.append(
            {
                "kind": "spec-surface-unevaluable",
                "path": "",
                "detail": (
                    f"coverage suppressed: {len(ungoverned)} candidate "
                    f"ungoverned file(s) not reported because a surface or "
                    f"the exemption list could not be read (see the "
                    f"spec-surface-unevaluable finding(s) naming it)"
                ),
                "warn": True,
            }
        )
    if not allowlist_unknown:
        for pat, n in allow_hits.items():
            if n == 0:
                findings.append(
                    {
                        "kind": "stale-allowlist",
                        "path": pat,
                        "detail": f"{pat!r} matches nothing — remove or fix",
                    }
                )

    # S-13.5 -- a governed surface with no contract behind it (see the
    # original's own module docstring for the full "structurally impossible
    # reconciliation" rationale).
    for name, s in sorted(specs.items()):
        if s["drift"] == "memlog" and governed.get(name) and not s["memlog"].is_file():
            findings.append(
                {
                    "kind": "drift-blind",
                    "path": name,
                    "detail": (
                        f"{name}: governs {len(governed[name])} file(s) with no "
                        f"{s['memlog'].relative_to(target)} — the contract hash is "
                        f"empty, so it can never move and no governed change is "
                        f"reconcilable. Create the memlog, then --write-baseline "
                        f"--spec {name} in the SAME change"
                    ),
                }
            )

    current, current_warns, skipped = _spec_current_state(target, specs, governed)
    findings.extend(current_warns)
    drift_findings, presumed = _drift_findings(target, specs, current, skipped)
    findings.extend(drift_findings)

    # A WARN, so it rides `presumed`: a row in `findings` would make
    # `gather_spec_surface` drop its OK verdict, changing an existing finding.
    presumed.extend(_stale_surface_findings(specs, files))

    return findings, presumed


def gather_spec_surface(target: Path) -> tuple[Finding, ...]:
    """Judge whether every tracked file is governed by a spec surface or an
    allowlist entry, and whether a governed file's content has drifted out
    from under its spec's contract -- the library form of
    ``scripts/spec_surface_check.py``'s own ``main()``, minus the
    print/exit CLI surface AND minus ``--write-baseline`` (Boundaries: this
    gather is read-only judgement only).

    ``drift-presumed`` findings are WARN and non-gating (matching the
    original's own "informational" framing) -- they are still returned, but
    a run with drift-presumed items and nothing else still reports the
    coverage/drift OK verdict, exactly as the original prints "OK" while
    still surfacing its own DRIFT-PRESUMED section. ``stale-surface`` (a
    Spec ``surface:`` glob matching no tracked file, Story 38.2) is the same
    kind of WARN: reported beside the OK verdict, never changing the exit code.

    Doctor Story 94.1 (DOCTOR-CAP-122): WHILE
    ``pyforge.doctor.narrowed_docs_checks`` is on, a ``drift`` finding does
    not gate. The stamp writes nothing in that state, so a later governed-file
    change would otherwise fail ``spec-surface-check`` with no way to land.
    WHILE the flag is off, or it cannot be read, unstamped drift still FAILs.
    """
    return degrade_on_exception(Source.SPEC_SURFACE, "spec-surface", lambda: _gather_spec_surface(target))


def _gather_spec_surface(target: Path) -> tuple[Finding, ...]:
    files = _tracked_files(target)
    if files is None:
        return (
            Finding(
                source=Source.SPEC_SURFACE,
                check="spec-surface-unevaluable",
                status=DoctorStatus.WARN,
                message=(f"git is unavailable or {target} is not a repository — spec surface cannot be evaluated"),
                evidence={"target": str(target)},
            ),
        )

    # DW-FU-6-6-7, reversing this function's earlier "deliberately no root
    # guard" note. The argument for leaving it out was that a subdirectory run
    # trades a loud wrong answer (every file FAIL `ungoverned`) for a quiet
    # one, and that an empty repo root and a subdirectory look alike. Neither
    # half held: git itself tells the two apart in one call
    # (`rev-parse --show-toplevel`), and the FAIL storm is not self-evident at
    # all -- `git ls-files` run in a subdirectory returns paths relative to
    # THAT directory, Spec discovery finds no planning store there, and the
    # output is hundreds of confident "no spec surface and no allowlist entry"
    # FAILs about paths that are governed perfectly well one level up. One
    # WARN naming BOTH paths is the honest answer; the "this repo governs
    # nothing yet" FAIL an unconfigured ROOT should report is untouched,
    # because the guard only fires when the two paths genuinely differ.
    top = _repo_top_level(target)
    try:
        here = target.resolve()
    except OSError:
        here = target
    if top is not None and top != here:
        return (
            Finding(
                source=Source.SPEC_SURFACE,
                check="spec-surface-unevaluable",
                status=DoctorStatus.WARN,
                message=(
                    f"{here} is a subdirectory of the repository rooted at {top}, "
                    f"not its top level — spec surface is evaluated for a whole "
                    f"repository only; re-run from {top}"
                ),
                evidence={"target": str(here), "top_level": str(top)},
            ),
        )

    raw, presumed = _check_spec_surface(target, files)
    # Story 94.1: WHILE the stamp is skipped, drift cannot be cleared by
    # --write-baseline, so it must not FAIL spec-surface-check.
    if narrowed_docs_checks_enabled():
        raw = [item for item in raw if item.get("kind") != "drift"]
    presumed_findings = tuple(
        Finding(
            source=Source.SPEC_SURFACE,
            check=item["kind"],
            status=DoctorStatus.WARN,
            message=item["detail"],
            evidence={"path": item["path"]},
        )
        for item in presumed
    )

    if not raw:
        return (
            *presumed_findings,
            Finding(
                source=Source.SPEC_SURFACE,
                check="spec-surface",
                status=DoctorStatus.OK,
                message="every tracked file governed or allowlisted; no drift",
                evidence={"files": len(files)},
            ),
        )
    return (
        *presumed_findings,
        *(
            Finding(
                source=Source.SPEC_SURFACE,
                check=item["kind"],
                status=DoctorStatus.WARN if item.get("warn") else DoctorStatus.FAIL,
                message=item["detail"],
                evidence={"path": item["path"]},
            )
            for item in raw
        ),
    )


# === gather_deferred_work ======================================================
#
# Ported from scripts/deferred_work_check.py -- see that script's own module
# docstring for the full "why this exists" rationale (bmad-loop's damping
# safety valve writes only to gitignored Tier-3 scratch by default).
#
# Story 7.3 extends the port beyond the original: `_anonymous()` used to run
# only against the TRACKED ledger. It now also runs against the Tier-3 file
# itself, sliced against the grandfather baseline `scripts/deferred_work_
# baseline.py` stamps (Story 7.2) so the pre-existing backlog does not red
# every landing pass on day one -- see spec-deferred-work-visibility's CAP-2/
# CAP-3 and this story's own Design Notes.


@dataclass(frozen=True)
class DeferredWorkHome:
    """One initiative's deferred work (doctor Story 83.7, ``DOCTOR-CAP-36``): what the deferred-work and
    due-for-verification checks, intake and promotion read and write, each path from the store adapter.

    ``initiative`` is the initiative's short name (``doctor``, ``guild``); ``name`` the project a finding names, the
    station's Tier-3 project (``pyforge-doctor``, the key ``scripts/.deferred-work-baseline.json`` is stamped by) or,
    for the guild's initiative, which has no Tier 3, its own name; ``tracked`` the initiative's ledger, which may be
    absent; ``tier3`` the station's gitignored Tier-3 ``deferred-work.md``, which may be absent, or ``None``."""

    initiative: str
    name: str
    tracked: Path
    tier3: Path | None


def deferred_work_homes(target: Path) -> tuple[DeferredWorkHome, ...]:
    """Every initiative the store at ``target`` holds, as a ``DeferredWorkHome``, sorted by ``name`` (doctor Story
    83.7). Raises ``store.StoreUnavailable`` when ``target`` holds no planning store."""
    homes = [
        DeferredWorkHome(
            initiative=initiative,
            name=store.project_slug(initiative),
            tracked=store.deferred_work_ledger_path(target, initiative),
            tier3=store.tier3_deferred_work(target, initiative) if initiative in _ROSTER_STATIONS else None,
        )
        for initiative in store.initiatives(target)
    ]
    return tuple(sorted(homes, key=lambda home: home.name))


def _homes_or_none(target: Path) -> tuple[DeferredWorkHome, ...] | None:
    """``deferred_work_homes``, or ``None`` when ``target`` holds no planning store (a target that is not a checkout
    root): the caller's own cannot-evaluate WARN, never a confident pass."""
    try:
        return deferred_work_homes(target)
    except store.StoreUnavailable:
        return None


#: The committed anonymous-Tier-3-entry grandfather baseline (Story 7.2,
#: ``scripts/deferred_work_baseline.py --write-baseline``) -- a flat
#: ``{project_slug: count}`` JSON sibling of ``BASELINE_REL`` above, read-only
#: here (Boundaries: this story consumes it, never stamps or rewrites it).
DEFERRED_WORK_BASELINE_REL = Path("scripts") / ".deferred-work-baseline.json"

#: A Tier-3 ledger below this is boilerplate -- verbatim from the original.
_SUBSTANTIVE_BYTES = 2048

_DW_RE = re.compile(r"\bDW-[A-Za-z0-9][A-Za-z0-9-]*")
_GENERIC_RE = re.compile(r"^DW-\d+$")
_ENTRY_RE = re.compile(r"^#{2,4}\s+(DW-[A-Za-z0-9][A-Za-z0-9-]*)", re.M)
_ANON_RE = re.compile(r"^-\s+source_spec:", re.M)
_STATUS_RE = re.compile(r"^\s*status:", re.M)

#: The separator a ``DW-<id>`` heading uses before its own trailing title
#: text, if any -- ``### DW-6: <text>`` (colon) and ``## DW-FU-12-4 —
#: <text>`` (em dash) both occur live fleet-wide; a bare ``### DW-FU-11-4``
#: with no title at all is also live, in which case there is nothing here
#: for ``_heading_title`` to strip.
_TITLE_SEP_RE = re.compile(r"^\s*[:—-]\s*")


def _heading_title(line: str, dw_match: re.Match[str]) -> str:
    """The trailing title text on a ``DW-<id>`` heading line, after the id
    and its separator -- ``""`` for a bare heading with no title. Used by
    ``_tier3_entry_already_promoted`` to recognize an ``IDENTIFIED_PLAIN``
    entry (Boundaries: no ``summary:`` field of its own; the summary text
    lives only in the heading) whose content already reached the tracked
    ledger under a different id -- see that function's own docstring for
    why the heading, not a ``summary:`` field, is sometimes the only
    signal available."""
    return _TITLE_SEP_RE.sub("", line[dw_match.end() :]).strip()


def _ids(path: Path) -> set[str]:
    """Every ``DW-*`` id mentioned in ``path`` -- verbatim from the
    original. ``errors="replace"`` already tolerates non-UTF-8 bytes."""
    if not _is_file(path):
        return set()
    text = path.read_text(encoding="utf-8", errors="replace")
    return {m.group(0).rstrip("-") for m in _DW_RE.finditer(text)}


def _entries(path: Path) -> list[tuple[str, bool]]:
    """``(id, has_status)`` for every ID'd entry in a tracked ledger --
    verbatim from the original."""
    if not _is_file(path):
        return []
    text = path.read_text(encoding="utf-8", errors="replace")
    marks = [(m.start(), m.group(1)) for m in _ENTRY_RE.finditer(text)]
    out = []
    for i, (pos, ident) in enumerate(marks):
        end = marks[i + 1][0] if i + 1 < len(marks) else len(text)
        out.append((ident, bool(_STATUS_RE.search(text[pos:end]))))
    return out


def _anonymous(path: Path) -> list[int]:
    """Line numbers of entries with no ``## DW-<id>`` heading of their own --
    the original's positional ``- source_spec:`` disambiguation rule, with
    the header's claim WINDOW bounded (DW-FU-8-1).

    An ID'd header claims the first ``- source_spec:`` bullet in its OWN
    field block. The original bounded that claim only by the next heading,
    so a ``### DW-<n>:`` header whose body uses PLAIN (non-bulleted)
    ``origin:``/``source_spec:`` keys never satisfied ``_ANON_RE`` at all,
    left ``field_taken`` False for the rest of the section, and then claimed
    the next topically unrelated headerless bullet anywhere later --
    silently dropping a real orphan from the count. 38 such headers exist
    fleet-wide and 25 swallow a real orphan this way (this story's own
    measurement, via ``classify_tier3_entries``, which never had the bug).

    The window now closes at the first blank line AFTER the entry's own
    FIELD block has begun, which is where ``classify_tier3_entries`` already
    ends a header's claim. Two blank lines are deliberately NOT that
    boundary, because neither ends a field block: the one every real entry
    has between its heading and its first field line, and the one around an
    ``<!-- id assigned ... -->`` provenance comment, which marshal's own
    ledger puts between the heading and the bullet (lines 170 and 260). So
    ``in_block`` turns on for a KNOWN field key (``_FIELD_BLOCK_LINE_RE``),
    never for arbitrary prose."""
    if not _is_file(path):
        return []
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    out: list[int] = []
    field_taken = False
    in_entry = False
    in_block = False
    for n, ln in enumerate(lines, 1):
        if _ENTRY_RE.match(ln):
            field_taken, in_entry, in_block = False, True, False
        elif _HEADING_RE.match(ln):
            field_taken, in_entry, in_block = False, False, False
        elif not ln.strip():
            if in_block:
                # The entry's own field block ended; nothing after it belongs
                # to that header.
                field_taken, in_entry, in_block = False, False, False
        elif _ANON_RE.match(ln):
            in_block = True
            if in_entry and not field_taken:
                field_taken = True
            else:
                out.append(n)
        elif _FIELD_BLOCK_LINE_RE.match(ln):
            in_block = True
    return out


# --- Story 8.1: classify_tier3_entries -----------------------------------------
#
# Additive to, and independent of, `_anonymous()`/`_entries()`/`_ids()` above --
# none of the three is touched. `_anonymous()` only answers "is this line
# anonymous" for the detector's own count; it cannot classify an entry's SHAPE
# or extract its content, which Story 8.2/8.3 need to mint an id and promote an
# entry verbatim. `_anonymous()` also mishandles a live class of entry: a
# `### DW-<n>:` header whose own body uses plain (non-bulleted)
# `origin:`/`source_spec:`/`severity:`/`status:` keys never satisfies `_ANON_RE`
# (`^-\s+source_spec:`), so its in-entry/field-taken state never advances past
# that header -- and then wrongly treats the NEXT, topically unrelated,
# headerless `- source_spec:` bullet anywhere later in the file as "already
# claimed" by that header, silently dropping a real orphan from the anonymous
# count. Verified live across all 8 projects (this story's own Intent): 38 such
# headers exist, 25 swallow a real, unrelated orphan this way (corrected live
# measurement, via `classify_tier3_entries` itself -- see `DW-FU-8-1`'s own
# evidence) -- marshal's 9
# `### DW-<n>:` headers are a clean, fully-reproducing example (each one
# swallows the next headerless bullet in the file). `classify_tier3_entries`
# below does NOT repeat that bug: a header's claim on its own field block ends
# the moment that block ends (a blank line, a heading, or a sibling bulleted
# line), and nothing later in the file can be attributed back to it.
#
# `_anonymous()`'s own swallow bug is NOT fixed here (Never clause) -- logged
# instead as a deferred-work entry for a future story.

# `## Deferred from: ...` is the majority spelling live, but `## Deferred:
# <title> (<date>)` (no "from") also occurs (warden's tracked ledger, line
# 488) -- both spellings own a scope the same way.
_LEGACY_HEADER_RE = re.compile(r"^#{1,6}\s+Deferred(?:\s+from)?:")
_HEADING_RE = re.compile(r"^#{1,6}\s")
#: Any top-level bulleted line -- shared by every consumer below that needs
#: to recognize "a sibling bulleted field starts here, stop accumulating the
#: current one" (previously three separate inline ``re.match(r"^-\s", ...)``
#: calls).
_BULLET_START_RE = re.compile(r"^-\s")
#: Derives its prefix from `_ANON_RE.pattern` rather than hand-duplicating
#: the same `^-\s+source_spec:` text -- the two must never drift apart, since
#: `_anonymous()`'s own positional disambiguation (module banner above) and
#: this module's LEGACY_FLAT/LEGACY_HEADER detection both key off "is this
#: bullet a `source_spec:` entry-marker", the one field the Boundaries text
#: names as what makes a bullet a real entry (a bullet with no `source_spec:`
#: is freeform prose, never an entry).
_SOURCE_SPEC_BULLET_RE = re.compile(_ANON_RE.pattern + r"\s*(.*)$")
#: Any bulleted `- <key>: value` line, for `_consume_identified_entry`'s own
#: shape check (Story 8.1 patch: an `IDENTIFIED_*` header's first bulleted
#: field need not be `source_spec:` -- marshal's real shape leads with
#: `origin:` on other headers -- so this must not be hardcoded to one key).
_BULLETED_FIELD_RE = re.compile(_BULLET_START_RE.pattern + r"([A-Za-z_][A-Za-z0-9_]*):\s*(.*)$")
_PLAIN_KEY_RE = re.compile(r"^([A-Za-z_][A-Za-z0-9_]*):\s*(.*)$")

#: The closed deferred-work field-key vocabulary a bulleted field block's
#: OWN indented (no-dash) lines are allowed to start a fresh field with --
#: `.agents/skills/bmad-loop-sweep/deferred-work-format.md`'s documented set
#: (`origin`/`location`/`severity`/`reason`/`status`/`resolution`/`decision`/
#: `seen-again`) plus the fields load-bearing elsewhere in this module
#: (`source_spec`/`summary`/`evidence`) plus the verification-annotation
#: fields observed live across the fleet's tracked ledgers (`promoted`/
#: `found_by`/`raised`/`verified`). A generic ``[A-Za-z_]+:`` match
#: over-matches: real deferred-work prose regularly uses a colon as
#: mid-sentence punctuation ("Not pursued in this story: making ...", "the
#: real extractor: `extract-slides.mjs`...", "Not fixed here: the ...
#: signature...") -- each byte-identical in shape AND indentation to a
#: genuine field line (confirmed against the live corpus: every one of these
#: occurs exactly once fleet-wide as an accident of prose, while every name
#: below recurs dozens to hundreds of times as an actual field) -- so only a
#: closed vocabulary disambiguates a continuation line from a fresh field.
_KNOWN_FIELD_KEYS = (
    "source_spec",
    "summary",
    "evidence",
    "origin",
    "location",
    "severity",
    "reason",
    "status",
    "resolution",
    "decision",
    "seen-again",
    "promoted",
    "found_by",
    "raised",
    "verified",
    # "note" added 2026-09-08 (DW-FU-31-6, verified in the fleet sweep): a real
    # `note:` field was silently folded into the preceding `evidence:` block
    # because it was absent here, so the entry's own note was mis-attributed.
    "note",
)
_CONT_KEY_RE = re.compile(r"^\s{2,}(" + "|".join(re.escape(k) for k in _KNOWN_FIELD_KEYS) + r"):\s*(.*)$")

#: Any line that belongs to an entry's own FIELD block -- a known field key,
#: at any indent, bulleted or not. Read by ``_anonymous`` (DW-FU-8-1) to know
#: when an ID'd header's field block has actually begun, so the blank line
#: that ENDS that block can close the header's claim without the blank line
#: before it (or around a provenance comment) closing it early.
_FIELD_BLOCK_LINE_RE = re.compile(r"^\s*(?:-\s+)?(?:" + "|".join(re.escape(k) for k in _KNOWN_FIELD_KEYS) + r"):")


class Tier3Shape(StrEnum):
    """The four structural shapes a Tier-3 (or tracked-ledger) deferred-work
    entry takes across the fleet's 8 projects, verified live this session
    (Story 8.1): ``IDENTIFIED_BULLETED`` (CAP-1's current ``### DW-<id>:``
    header + an immediate bulleted ``- source_spec:`` field),
    ``IDENTIFIED_PLAIN`` (a ``### DW-<n>:`` header with no bulleted field of
    its own -- dominantly pure freeform prose, ``fields={}`` -- 28 of the
    fleet's 38 live headers of this shape, 100% of atlas's; the
    "review-budget-followup" shape with plain, non-bulleted
    ``source_spec:``/etc. keys is a real but minority case),
    ``LEGACY_FLAT`` (a headerless ``- source_spec:`` bullet -- no owning
    ``##``/``###`` ``DW-`` heading anywhere above it), and ``LEGACY_HEADER``
    (a non-DW ``## Deferred from: ...`` heading immediately owning a
    bulleted ``- source_spec:`` field).

    The epics.md AC text describes the fourth shape as "a headed entry with
    more than one `- source_spec:` bullet stacked under it" -- live
    verification across all 8 projects found the real mechanics narrower and
    different (this story's own Design Notes): no genuine
    one-header/multiple-related-bullets shape exists anywhere in the fleet.
    """

    IDENTIFIED_BULLETED = "identified-bulleted"
    IDENTIFIED_PLAIN = "identified-plain"
    LEGACY_FLAT = "legacy-flat"
    LEGACY_HEADER = "legacy-header"


@dataclass(frozen=True)
class LegacyEntry:
    """One entry ``classify_tier3_entries`` read out of a Tier-3 (or tracked
    ledger) file -- additive to, and independent of, ``_anonymous()``/
    ``_entries()``/``_ids()`` above (this story's Never clause: this type
    and its reader change no existing finding, mint nothing, write
    nothing).

    ``id`` is the real ``DW-*`` id for an ``IDENTIFIED_*`` shape, else
    ``None`` for a ``LEGACY_*`` shape (Boundaries). ``fields`` holds every
    ``key: value`` pair the entry carries, with wrapped continuation lines
    already joined into a single string per key -- see
    ``classify_tier3_entries``'s own docstring. ``title`` is an
    ``IDENTIFIED_*`` heading's own trailing text (``""`` for a bare heading
    with no title, and always ``""`` for a ``LEGACY_*`` shape, which has no
    owning heading at all) -- see ``_heading_title``'s own docstring for why
    this is sometimes the ONLY summary text an entry carries (a real,
    dominant live shape: ``IDENTIFIED_PLAIN`` with no ``summary:`` field of
    its own).
    """

    shape: Tier3Shape
    id: str | None
    start_line: int
    end_line: int
    fields: dict[str, str]
    title: str = ""

    def __post_init__(self) -> None:
        object.__setattr__(self, "shape", Tier3Shape(self.shape))
        # Same defensive-copy rationale as `models.Finding.evidence` -- a
        # frozen dataclass only blocks attribute reassignment, not mutation
        # of a referenced mutable dict a caller still holds.
        object.__setattr__(self, "fields", dict(self.fields))


def classify_tier3_entries(path: Path) -> tuple[LegacyEntry, ...]:
    """Every real deferred-work entry in ``path``, one ``LegacyEntry`` each,
    classified into the four live ``Tier3Shape``\\ s (Story 8.1). Feeds
    Story 8.2/8.3's future minting/promotion work; itself a pure read with
    no side effects -- Doctor's ``sources/`` package is read-only by
    construction (Design Notes), so a future ``--fix`` script can safely
    import or duplicate this function without inheriting a write site.

    Reuses ``_ENTRY_RE``'s ``DW-`` heading match and the same
    ``- source_spec:`` bulleted-field convention ``_ANON_RE`` matches
    (``_SOURCE_SPEC_BULLET_RE`` derives its prefix from ``_ANON_RE.pattern``
    directly, so the two cannot drift apart), but tracks full entry spans
    and field text rather than re-deriving ``_anonymous()``'s own positional
    counting logic -- and, unlike ``_anonymous()``, does NOT mistake the
    next unrelated headerless bullet for an ``IDENTIFIED_PLAIN`` header's
    own field: a header's claim on its own field block ends the moment that
    block ends (a blank line, a heading, or a sibling bulleted line), never
    later in the file. An ``IDENTIFIED_*`` header's own field search scans
    FORWARD past blank lines and non-field content (e.g. an interposed
    ``<!-- ... -->`` comment) up to the next heading, rather than giving up
    after one line -- otherwise the header's real content, past the
    interposed lines, misreads as a separate, unrelated orphan (the
    marshal ``DW-1-2-1``/``DW-1-10-7`` bug; see ``_consume_identified_entry``).

    A bullet with no ``source_spec:`` field of its own -- freeform prose,
    e.g. warden's plain markdown bullets under a ``## Deferred from:``
    heading -- is not an entry and is skipped entirely: never returned, and
    never allowed to end an in-progress ``LEGACY_HEADER`` scope (a heading
    may own several such bulleted entries in a row, interleaved with
    freeform prose bullets that are simply skipped).

    ``summary:``/``evidence:`` (and every other) field value joins wrapped
    continuation lines -- a line is a continuation iff it is non-blank, not
    a heading, not a sibling ``- <key>:`` bullet, and does not itself open
    one of ``_KNOWN_FIELD_KEYS``'s known field names (see that constant's
    own docstring for why a generic ``word:`` match over-matches real
    prose).

    ``errors="replace"`` tolerates non-UTF-8 bytes, same as every other
    reader in this module; a missing file, or one that vanishes between the
    existence check and the read (TOCTOU), degrades to ``()``, never
    raises.
    """
    if not _is_file(path):
        return ()
    try:
        lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError:
        # Mirrors `_memlog_text`'s own is_file-then-guarded-read pattern
        # above: `_is_file` can be stale by the time we get here, and a file
        # deleted in between must degrade to "no entries", never raise.
        return ()
    n = len(lines)
    entries: list[LegacyEntry] = []
    # "legacy" while inside a `## Deferred from: ...` heading's span (several
    # separate bulleted entries may live under ONE such heading, each its own
    # LEGACY_HEADER -- see warden's real file); None otherwise -- no owning
    # heading in effect, the LEGACY_FLAT default. A DW- header's own claim
    # never sets `scope`; it is consumed entirely, at most once, by
    # `_consume_identified_entry`, and anything after that claim ends reverts
    # to None -- exactly the fix for `_anonymous()`'s swallow bug (module
    # banner above).
    scope: str | None = None
    i = 0
    while i < n:
        line = lines[i]
        lineno = i + 1

        dw_match = _ENTRY_RE.match(line)
        if dw_match:
            title = _heading_title(line, dw_match)
            i = _consume_identified_entry(
                lines,
                i + 1,
                dw_match.group(1),
                lineno,
                entries,
                title,
            )
            scope = None
            continue

        if _LEGACY_HEADER_RE.match(line):
            scope = "legacy"
            i += 1
            continue

        if _HEADING_RE.match(line):
            scope = None
            i += 1
            continue

        bullet_match = _SOURCE_SPEC_BULLET_RE.match(line)
        if bullet_match:
            shape = Tier3Shape.LEGACY_HEADER if scope == "legacy" else Tier3Shape.LEGACY_FLAT
            i = _consume_bulleted_field_block(
                lines,
                i,
                "source_spec",
                bullet_match.group(1),
                None,
                shape,
                lineno,
                entries,
            )
            continue

        i += 1

    return tuple(entries)


def _consume_identified_entry(
    lines: list[str],
    i: int,
    entry_id: str,
    header_lineno: int,
    entries: list[LegacyEntry],
    title: str = "",
) -> int:
    """Resolve and consume ONE ``### DW-<id>:`` header's own field block --
    ``IDENTIFIED_BULLETED`` if the first field-shaped line found is a
    bulleted ``- <key>: value`` (any key -- marshal's real shape leads with
    ``origin:``, not ``source_spec:``), ``IDENTIFIED_PLAIN`` if it is a
    plain ``key: value`` line, else an empty ``IDENTIFIED_PLAIN`` entry when
    no recognizable field is found before the next heading or EOF. ``title``
    (the heading's own trailing text, ``_heading_title``) is carried onto
    every ``LegacyEntry`` this call produces, regardless of shape -- an
    ``IDENTIFIED_BULLETED``/``IDENTIFIED_PLAIN`` entry with fields can still
    lack a ``summary:`` field of its own (the dominant live shape), in which
    case the heading is the only summary text that exists at all.

    The search window scans FORWARD past blank lines and non-field content
    (e.g. an interposed ``<!-- id assigned ... -->`` HTML comment -- a real
    live convention from the 2026-07-30 verification campaign) up to the
    next heading, rather than giving up after the first non-blank line: a
    header that gives up too early misreads its OWN real content, sitting
    past the interposed lines, as a separate, unrelated ``LEGACY_FLAT``
    orphan (the marshal ``DW-1-2-1``/``DW-1-10-7`` bug, Story 8.1 review
    patch). Returns the index of the first line NOT consumed, so the
    caller's own scan resumes there -- once this returns, the header's
    claim is over for good."""
    n = len(lines)
    j = i
    while j < n:
        line = lines[j]
        if not line.strip():
            j += 1
            continue
        if _HEADING_RE.match(line):
            break
        bullet_match = _BULLETED_FIELD_RE.match(line)
        if bullet_match:
            return _consume_bulleted_field_block(
                lines,
                j,
                bullet_match.group(1),
                bullet_match.group(2),
                entry_id,
                Tier3Shape.IDENTIFIED_BULLETED,
                header_lineno,
                entries,
                title=title,
            )
        if _PLAIN_KEY_RE.match(line):
            return _consume_plain_field_block(
                lines,
                j,
                entry_id,
                header_lineno,
                entries,
                title=title,
            )
        j += 1
    entries.append(
        LegacyEntry(
            Tier3Shape.IDENTIFIED_PLAIN,
            entry_id,
            header_lineno,
            header_lineno,
            {},
            title=title,
        ),
    )
    return j


def _consume_bulleted_field_block(
    lines: list[str],
    i: int,
    first_key: str,
    first_value: str,
    entry_id: str | None,
    shape: Tier3Shape,
    start_lineno: int,
    entries: list[LegacyEntry],
    *,
    title: str = "",
) -> int:
    """Consume one bulleted entry's own field block -- its own first
    ``- <key>: value`` line (any key, not hardcoded to ``source_spec:`` --
    an ``IDENTIFIED_*`` header's own first bulleted field need not lead with
    it) plus every subsequent line that opens one of ``_KNOWN_FIELD_KEYS``'s
    known field names (a fresh key) or wraps the CURRENT key's value --
    stopping at the first blank line, heading, or sibling bulleted line
    that does NOT open a known field of an entry_id-owned (header-owned)
    block (see the ``entry_id is not None`` branch below).

    A line is a continuation of the current key iff it is non-blank, not a
    heading, not a sibling bulleted line, and does not itself open a KNOWN
    field key -- deliberately NOT any indented ``word:``-shaped line: a
    generic match over-matches real prose that uses a colon as mid-sentence
    punctuation (e.g. "Not pursued in this story: ..."), which silently
    truncated ``summary``/``evidence`` and misattributed the remainder to a
    spurious key (Story 8.1 review patch; see ``_KNOWN_FIELD_KEYS``'s own
    docstring for the live examples). Returns the index of the first line
    NOT consumed.

    A HEADER-OWNED block's own dashed field convention (2026-08-28): a real,
    live Tier-3 shape writes every field of an ``IDENTIFIED_*`` entry as its
    own top-level ``- <key>: value`` bullet (``- origin:``, ``- source_spec:``,
    ``- summary:``, ``- status:``, ...) rather than one leading bulleted
    field plus 2-space-indented continuations -- confirmed live in doctor's
    own Tier-3 (``DW-FU-12-4``/``DW-FU-12-5``/``DW-FU-12-5-2``) and steward's
    (``DW-FU-11-4``). Before this fix, a dashed line matching a KNOWN field
    key unconditionally ended the block (the generic "sibling bulleted line"
    rule above), silently truncating the header's own real content to just
    its first field -- directly contradicting ``_consume_identified_entry``'s
    own documented promise that a header's claim "scans FORWARD... up to the
    next heading" -- and then mis-parsing the truncated remainder (including
    ``source_spec:``, which also happens to be the LEGACY_FLAT entry-start
    marker) as a spurious, unrelated headerless orphan with no ``summary:``
    field of its own (live: 202 real `--fix` collisions fleet-wide, 4 of
    which were actually this truncation, not a real "already tracked"
    collision). Fixed: when ``entry_id is not None`` (a header genuinely
    owns this block -- its span is already bounded by the next HEADING, per
    ``_consume_identified_entry``), a dashed line whose key is in
    ``_KNOWN_FIELD_KEYS`` is a continuation, exactly like an indented one.
    A HEADERLESS (``entry_id is None``, LEGACY_FLAT/LEGACY_HEADER) block
    keeps the ORIGINAL behavior unchanged -- it has no heading to bound its
    own span, so a dashed ``source_spec:`` (or any other known-keyed dashed
    line) still, deliberately, ends it: that is the ONLY signal available to
    tell "this is a fresh headerless entry" from "this is a continuation",
    and changing it would merge genuinely separate stacked LEGACY_FLAT
    entries (the dominant real shape fleet-wide, e.g. atlas's own Tier-3)
    into one, a strictly worse regression than the truncation this fixes."""
    n = len(lines)
    fields: dict[str, str] = {first_key: first_value.strip()}
    current_key = first_key
    end_lineno = i + 1
    i += 1
    while i < n:
        line = lines[i]
        if not line.strip() or _HEADING_RE.match(line):
            break
        if entry_id is not None:
            owned_bullet = _BULLETED_FIELD_RE.match(line)
            if owned_bullet is not None and owned_bullet.group(1) in _KNOWN_FIELD_KEYS:
                current_key = owned_bullet.group(1)
                fields[current_key] = owned_bullet.group(2).strip()
                end_lineno = i + 1
                i += 1
                continue
        if _BULLET_START_RE.match(line):
            break
        cont_match = _CONT_KEY_RE.match(line)
        if cont_match:
            current_key = cont_match.group(1)
            fields[current_key] = cont_match.group(2).strip()
        else:
            fields[current_key] = f"{fields[current_key]} {line.strip()}".strip()
        end_lineno = i + 1
        i += 1
    entries.append(LegacyEntry(shape, entry_id, start_lineno, end_lineno, fields, title=title))
    return i


def _consume_plain_field_block(
    lines: list[str],
    i: int,
    entry_id: str,
    header_lineno: int,
    entries: list[LegacyEntry],
    *,
    title: str = "",
) -> int:
    """Consume an ``IDENTIFIED_PLAIN`` header's own plain (non-bulleted)
    ``key: value`` lines -- stopping at the first blank line, heading, or
    bulleted line (the marshal ``DW-1`` case: its plain field block ends at
    the blank line right after ``status: open``, so the unrelated headerless
    bullet that follows it is never absorbed into it). Returns the index of
    the first line NOT consumed."""
    n = len(lines)
    fields: dict[str, str] = {}
    current_key: str | None = None
    end_lineno = header_lineno
    while i < n:
        line = lines[i]
        if not line.strip() or _HEADING_RE.match(line) or _BULLET_START_RE.match(line):
            break
        m = _PLAIN_KEY_RE.match(line)
        if m:
            current_key = m.group(1)
            fields[current_key] = m.group(2).strip()
        else:
            # `current_key` is always set here (never `None`): the caller
            # only enters this function after confirming the FIRST line
            # already matches `_PLAIN_KEY_RE` (`_consume_identified_entry`),
            # so the loop's very first iteration always takes the `if m:`
            # branch above before any continuation line is possible.
            fields[current_key] = f"{fields[current_key]} {line.strip()}".strip()
        end_lineno = i + 1
        i += 1
    entries.append(
        LegacyEntry(
            Tier3Shape.IDENTIFIED_PLAIN,
            entry_id,
            header_lineno,
            end_lineno,
            fields,
            title=title,
        ),
    )
    return i


# --- Story 8.2: mint_id_for_entry ------------------------------------------
#
# Ports the "Minting the id" prose (lines ~81-98 of the review step of `bmad-build-auto`, BMAD 6.11 to 7.2; the
# skill left the estate with steward Story 170.5) into reusable, testable code -- that procedure has so
# far only ever been followed BY HAND, one finding at a time, by an LLM
# agent mid-review-pass, and has already produced three real near-miss
# duplicate-mint incidents (Intent). Pure computation: reads `tier3_path`/
# `tracked_path` to collect existing ids, never writes to either -- Story
# 8.3's future `--fix` mode owns the append.
#
# `station` is an explicit caller-supplied parameter, never resolved from
# `_bmad/scripts/resolve_config.py` or the active-project marker the way
# step-04-review.md's own step 1 does -- see this story's Design Notes for
# why: a library function meant to be called in a loop over all 8 projects
# cannot trust ambient per-worktree state that only ever names ONE active
# project at a time.

#: Two leading numeric groups plus an optional single trailing letter
#: (`<digits>-<digits><letter>?`) -- step-04-review.md step 2, verbatim.
#: `re.match` anchors at position 0 and does not require consuming the rest
#: of the string, so trailing text after the second group (a title slug, a
#: glued extra character) is accepted and discarded, matching the prose's
#: own `spec-2-1-3-way-merge-....md` -> `2-1` (not `2-1-3`) example.
_STORY_KEY_RE = re.compile(r"^(\d+-\d+[A-Za-z]?)")

#: step-04-review.md step 2's sanitize step: everything outside this set
#: becomes `-`.
_SANITIZE_RE = re.compile(r"[^A-Za-z0-9-]+")

#: Generic container stems step-04-review.md step 2 names by name: durable
#: story specs live at `planning-artifacts/specs/spec-<slug>/SPEC.md`, whose
#: stem is the constant `SPEC` -- using it directly would collapse every
#: spec in the fleet onto the same story key. Matched case-insensitively
#: (Review Triage Log 2026-08-15, item 6) -- `Spec.md`/`Readme.md`/
#: `INDEX.md` are the same generic container under a different casing, not
#: a distinct story key.
_GENERIC_STEMS = frozenset({"spec", "readme", "index"})

#: The whole remainder after a base id must be exactly one plain integer to
#: count toward that base's suffix -- step-04-review.md step 3's own
#: `DW-1-10-1` vs base `DW-1-1` example (remainder `0-1`, not a plain
#: integer, counts for nothing).
_PLAIN_INT_RE = re.compile(r"^[0-9]+$")

#: A backtick-quoted span -- the fleet's real `source_spec` values wrap the
#: path in a markdown code span (`` `path.md` ``). Extracting this span
#: FIRST, via search rather than an ends-with-backtick string check, isolates
#: just the filename even when trailing prose follows the closing backtick
#: (Review Triage Log 2026-08-15, item 5c -- confirmed live in pyforge-atlas's
#: real tracked ledger, 19 lines fleet-wide, e.g. `` `cfe-atlas-datapipeline-
#: kedro-migration.md` (Story E1, FR-11) ``, where the original `raw[0] ==
#: "`" and raw[-1] == "`"` check fails because the string does not END in a
#: backtick).
_BACKTICK_SPAN_RE = re.compile(r"`([^`]*)`")


def _strip_spec_prefix(name: str) -> str:
    """Strip a leading ``spec-`` if present -- step-04-review.md step 2's
    own first move, applied identically to a filename stem and to a parent
    directory name (both are named "stripped the same way" in the prose)."""
    return name.removeprefix("spec-")


def _sanitize_story_key(raw: str) -> str:
    """step-04-review.md step 2's sanitize step, verbatim: replace every
    character outside ``[A-Za-z0-9-]`` with ``-``, collapse runs of ``-``,
    and trim leading/trailing ``-`` -- so the id stays a single parseable
    token that no consumer's ``rstrip("-")`` can fold onto a different id."""
    collapsed = re.sub(r"-+", "-", _SANITIZE_RE.sub("-", raw))
    return collapsed.strip("-")


def _derive_story_key(source_spec: str) -> str:
    """Port of step-04-review.md step 2's ``{story}`` derivation rule,
    applied to a ``LegacyEntry.fields["source_spec"]`` value rather than to
    ``{spec_file}`` directly (this story's own scope, Intent) -- the fleet's
    real ledgers wrap that field in a markdown code span (`` `path.md` ``),
    which is stripped before the value is parsed as a path.

    Strips a leading ``spec-`` from the filename stem, then matches exactly
    two leading numeric groups plus an optional single trailing letter
    (``<digits>-<digits><letter>?``); falls back to the whole stem, or (when
    the stem is empty or one of ``_GENERIC_STEMS``) the parent directory
    name, when no such key matches. Sanitized to ``[A-Za-z0-9-]`` either
    way. Raises ``ValueError`` if every avenue still leaves an empty key --
    an empty ``{story}`` would mint an id with nothing after its prefix, the
    same phantom-id failure this function exists to prevent.

    Backtick handling (Review Triage Log 2026-08-15, item 5) is resolved by
    isolating the backtick-quoted span BEFORE any filename/prefix logic
    runs, rather than a plain ``raw[0] == "`" and raw[-1] == "`"`` string
    check: (a) a lone leading or trailing backtick with no matching pair is
    stripped rather than left to corrupt the stem, (b) a trailing backtick
    glued immediately after ``.md`` no longer defeats the ``.md``-suffix
    check (the un-stripped backtick used to make ``filename.lower().
    endswith(".md")`` false), and (c) trailing prose after a backtick-quoted
    filename (real live shape, e.g. `` `name.md` (Story E1, FR-11) ``) no
    longer reaches the derivation at all -- only the quoted span does.
    """
    raw = source_spec.strip()
    if not raw:
        raise ValueError(f"empty source_spec after stripping markdown/whitespace: {source_spec!r}")
    span_match = _BACKTICK_SPAN_RE.search(raw)
    if span_match:
        raw = span_match.group(1).strip()
    elif "`" in raw:
        # A single stray backtick, leading or trailing, with no matching
        # pair -- strip it defensively rather than let it corrupt the
        # filename/prefix logic below.
        raw = raw.strip("`").strip()
    if not raw:
        raise ValueError(f"empty source_spec after stripping markdown/whitespace: {source_spec!r}")

    path = PurePosixPath(raw.replace("\\", "/"))
    filename = path.name
    stem = filename[:-3] if filename.lower().endswith(".md") else filename
    name_for_match = _strip_spec_prefix(stem)

    match = _STORY_KEY_RE.match(name_for_match)
    if match:
        # `_STORY_KEY_RE`'s capture group is `\d+-\d+[A-Za-z]?` -- already
        # restricted to `[A-Za-z0-9-]` and never starts or ends with `-`, so
        # `_sanitize_story_key` is a no-op here and can never empty it
        # (Review Triage Log 2026-08-15, item 8: the prior `if story:` guard
        # after this call was unreachable).
        return _sanitize_story_key(match.group(1))

    candidate = name_for_match
    if not candidate or candidate.lower() in _GENERIC_STEMS:
        candidate = _strip_spec_prefix(path.parent.name)

    story = _sanitize_story_key(candidate)
    if not story:
        # Sanitizing emptied it -- step-04-review.md's own final fallback:
        # the parent directory name, sanitized the same way.
        story = _sanitize_story_key(_strip_spec_prefix(path.parent.name))
    if not story:
        raise ValueError(f"could not derive a non-empty story key from source_spec: {source_spec!r}")
    return story


def _collect_dw_tokens(tier3_path: Path, tracked_path: Path) -> set[str]:
    """Every ``DW-`` token collected from BOTH ``tier3_path`` and
    ``tracked_path`` -- reuses ``_ids()`` (this module's own harvest, "reuse,
    don't reimplement" per this story's Boundaries), never a second
    tokenizer.

    A missing file contributes nothing (``_ids()`` already degrades that
    way). A file that EXISTS but fails to read -- permissions, an unreadable
    ancestor directory -- raises, rather than silently degrading to "this
    file contributes nothing" (Review Triage Log 2026-08-15, item 1): a
    silent empty contribution here can MASK an already-minted id, producing
    exactly the duplicate-mint failure this whole function exists to
    prevent -- the same masking-prevention philosophy ``_probe``/``_is_file``
    already enforce elsewhere in this module (3 documented prior incidents
    of exactly this pattern), and mirroring ``_load_deferred_work_baseline``'s
    own "visible on failure" precedent (there, a named finding; here, since
    this is a pure computation with no findings list to append to, a raised
    ``OSError`` the caller cannot silently ignore). Only ``OSError`` is
    caught and re-raised this way -- a programmer/type error is never
    mistaken for a read failure and must propagate as itself."""
    tokens: set[str] = set()
    for path in (tier3_path, tracked_path):
        try:
            tokens |= _ids(path)
        except OSError as exc:
            raise OSError(
                f"{path} exists but could not be read while collecting "
                "existing DW- ids for minting -- refusing to silently treat "
                "it as contributing zero ids, which could mask an existing "
                f"id and produce a duplicate mint: {exc}"
            ) from exc
    return tokens


def _next_free_suffix(base_id: str, collected: set[str]) -> int | None:
    """step-04-review.md step 3's whole-remainder-must-be-a-plain-integer
    counting rule: a collected id counts toward ``base_id``'s suffix only
    when it IS ``base_id`` (counts as ``1``), or is ``base_id`` followed by
    ``-`` and a remainder that is one plain integer and nothing else --
    judged against the WHOLE remainder, never just its last segment, so
    e.g. ``DW-1-10-1`` never counts toward base ``DW-1-1`` (its remainder
    would be ``0-1``, not a plain integer). Comparison is numeric, never
    lexicographic.

    Returns ``None`` when nothing counts at all -- neither the bare base id
    nor any qualifying suffix was collected -- meaning the base id itself is
    free to mint bare (the caller's call for non-mason stations). Otherwise
    returns one past the highest counting suffix."""
    highest: int | None = 1 if base_id in collected else None
    prefix = base_id + "-"
    for token in collected:
        if not token.startswith(prefix):
            continue
        remainder = token[len(prefix) :]
        if _PLAIN_INT_RE.match(remainder):
            n = int(remainder)
            if highest is None or n > highest:
                highest = n
    return None if highest is None else highest + 1


#: The fleet's 8 real stations (one per `_bmad-output/projects/pyforge-*/`
#: directory). Story 59.6 / CAP-137 replaced this package's own local copy
#: with the one declared roster (``pyforge.core.roster``) -- order-agnostic
#: here since this is a membership set, not a reported table.
_KNOWN_STATIONS = frozenset(_ROSTER_STATIONS)

#: The ninth initiative's name (``store.initiative_names``): it holds the governance Specs and no station, and its
#: plans' deferrals mint ``DW-guild-...`` ids (doctor Story 83.7's review).
_GUILD_INITIATIVE = "guild"


def _normalize_station(station: str) -> str:
    """Normalize a caller-supplied ``station`` defensively: strip
    surrounding whitespace, lowercase, and drop an optional leading
    ``pyforge-`` package-naming prefix (e.g. ``pyforge-mason`` ->
    ``mason``) -- so common variants of the same station resolve
    identically rather than an unnormalized literal comparison silently
    mismatching and taking the wrong branch (Review Triage Log 2026-08-15,
    item 3: ``"pyforge-mason"``, ``"Mason"``, or a garbage/empty value all
    used to silently fall through to the FU-prefixed branch, corrupting
    mason's id shape with no symptom).

    Raises ``ValueError`` naming the original value when it still does not
    match the known 8-station set after normalization -- a loud failure
    instead of a silently-wrong id shape."""
    normalized = station.strip().lower().removeprefix("pyforge-")
    if normalized not in _KNOWN_STATIONS:
        raise ValueError(f"unrecognized station {station!r}; expected one of {sorted(_KNOWN_STATIONS)}")
    return normalized


def mint_id_for_entry(
    entry: LegacyEntry,
    station: str,
    tier3_path: Path,
    tracked_path: Path,
    already_minted: set[str] | None = None,
) -> str:
    """Mint the next free ``DW-`` id for ``entry`` per station convention
    (Story 8.2) -- the reusable, testable form of step-04-review.md's
    "Minting the id" prose. Pure computation: reads ``tier3_path``/
    ``tracked_path`` to collect existing ids via ``_collect_dw_tokens``,
    never writes to either (that's Story 8.3).

    Raises ``ValueError`` if ``entry.id`` is already set -- minting a fresh
    id for an entry that already carries one would produce a redundant,
    orphaned id rather than reusing the entry's real identity (Review
    Triage Log 2026-08-15, item 4).

    Derives ``{story}`` from ``entry.fields["source_spec"]`` via
    ``_derive_story_key``, raising ``ValueError`` if that field is missing
    or blank -- there is no key to derive a story from, and minting an id
    with an empty story segment would be exactly the anonymous-entry
    failure this whole mechanism exists to eliminate.

    ``station`` is normalized/validated via ``_normalize_station`` (Review
    Triage Log 2026-08-15, item 3) -- or is ``guild``, the ninth initiative's
    name, which holds no station and mints ``DW-guild-...`` ids (doctor Story
    83.7's review) -- and always appears in the minted id
    (vocabulary Dream, Ruling 14 -- every NEW ``DW-`` id includes the short
    station token; bare ``DW-1``...``DW-10`` collide across ledgers by
    construction, and this Dream's own ``DW-VOCAB`` sequence split silently
    across steward and marshal for exactly that reason). This replaces the
    former mason/non-mason branch, which minted mason bare (``DW-{story}-
    <n>``, no token at all) and every other station under the generic ``FU``
    placeholder (``DW-FU-{story}...``) instead of its own real station name
    -- both are pre-ruling shapes and are never minted again; the 1338
    existing ids already on disk are untouched (no retro-rename). Mints
    bare ``DW-{station}-{story}`` unless that bare id or a
    ``DW-{station}-{story}-...`` id was already collected, in which case
    ``DW-{station}-{story}-<n>`` one past the highest counting suffix.

    ``already_minted`` is an optional accumulator of ids minted earlier in
    the SAME in-progress batch that have not yet been written to either
    ledger file (Review Triage Log 2026-08-15, item 2 -- the HIGH-severity
    batch-minting collision: calling this function repeatedly for entries
    that share a derived story key, with no way to see each other's
    not-yet-written mints, produced 24x duplication of a single id
    live-verified against the real fleet ledgers). When supplied, its
    contents are folded into the collected-id set exactly as if they had
    already been read from ``tier3_path``/``tracked_path`` -- a caller doing
    bulk minting passes one shared ``set[str]``, adding each returned id to
    it after every call, and never collides within one batch."""
    if entry.id is not None:
        raise ValueError(
            f"entry at line {entry.start_line} already carries id "
            f"{entry.id!r} -- cannot mint a redundant id for an "
            "already-identified entry"
        )
    source_spec = entry.fields.get("source_spec")
    if source_spec is None or not source_spec.strip():
        raise ValueError(
            f"entry at line {entry.start_line} carries no source_spec field -- "
            "cannot derive a story key to mint an id from"
        )
    station_norm = station if station == _GUILD_INITIATIVE else _normalize_station(station)
    story = _derive_story_key(source_spec)
    collected = _collect_dw_tokens(tier3_path, tracked_path)
    if already_minted:
        collected = collected | already_minted

    base_id = f"DW-{station_norm}-{story}"
    n = _next_free_suffix(base_id, collected)
    return base_id if n is None else f"{base_id}-{n}"


#: A zero-padded ISO date (`AGENTS.md` "Dates, tags and versions": dates are
#: zero-padded so they sort correctly as plain text) -- the date segment of
#: a sweep-scoped id.
_SWEEP_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def mint_sweep_id(
    slug: str,
    station: str,
    date_str: str,
    tier3_path: Path,
    tracked_path: Path,
    already_minted: set[str] | None = None,
) -> str:
    """Mint the next free sweep-scoped ``DW-`` id: ``DW-{station}-{SLUG}-
    {date}[-<n>]`` -- the second of the vocabulary Dream's two blessed
    families (Ruling 13; the fleet's own ``DW-VOCAB-2026-09-14-1..7`` is a
    live example of the shape, minus the station token Ruling 14 now
    requires on every new mint). Reuses ``_collect_dw_tokens`` and
    ``_next_free_suffix`` exactly as ``mint_id_for_entry`` does -- same
    counting rule, same pure-computation/no-write contract, same
    ``already_minted`` batch-accumulator convention -- rather than a second
    implementation of either.

    ``station`` is normalized/validated via ``_normalize_station`` (raises
    ``ValueError`` on an unrecognized station). ``slug`` is sanitized via
    ``_sanitize_story_key`` (the same ``[A-Za-z0-9-]`` alphabet the story-
    scoped mint uses); raises ``ValueError`` if sanitizing empties it.
    ``date_str`` must already be a zero-padded ISO date (``YYYY-MM-DD``);
    raises ``ValueError`` otherwise -- this function mints an id for a
    caller-supplied sweep date, it does not stamp "today" itself, so a
    stray non-ISO or unpadded value is rejected rather than silently
    embedded in a `DW-` id.

    This mints a NEW sweep id only. The ~30 existing sweep-scoped ids
    (``DW-<SLUG>-<date>-<n>``, no station token) are untouched -- Ruling 14
    bans the no-token shape for anything minted from here on, and is
    silent on the 1338 ids already on disk."""
    station_norm = _normalize_station(station)
    sweep_slug = _sanitize_story_key(slug)
    if not sweep_slug:
        raise ValueError(f"could not derive a non-empty sweep slug from {slug!r}")
    if not _SWEEP_DATE_RE.match(date_str):
        raise ValueError(f"date_str must be a zero-padded ISO date (YYYY-MM-DD), got {date_str!r}")

    collected = _collect_dw_tokens(tier3_path, tracked_path)
    if already_minted:
        collected = collected | already_minted

    base_id = f"DW-{station_norm}-{sweep_slug}-{date_str}"
    n = _next_free_suffix(base_id, collected)
    return base_id if n is None else f"{base_id}-{n}"


#: The fleet's own real story-number shape, 952/952 (Dream "The shapes"):
#: dotted `<epic>.<story>`, an optional single trailing letter on the story
#: half (e.g. `59.5`, `22.4a`).
_STORY_NUMBER_RE = re.compile(r"^(\d+)\.(\d+[A-Za-z]?)$")


@dataclass(frozen=True)
class StoryIdentity:
    """A new story's three derived spellings (vocabulary Dream, Ruling 12):
    the heading is human-canonical, the ledger key and spec filename are
    both mechanically derived from it -- never authored a second time."""

    heading: str
    ledger_key: str
    spec_filename: str


def slugify_title(title: str) -> str:
    """The one slugify Ruling 12 calls for: lowercase, then every run of
    characters outside ``[a-z0-9]`` collapses to a single ``-``, with
    leading/trailing ``-`` trimmed. Closed over its own alphabet
    (``^[a-z0-9]+(-[a-z0-9]+)*$``) by construction -- unlike the 14 of 952
    existing ledger keys that let an underscore, non-ASCII characters, or a
    collapsed typographic apostrophe through a looser regex (Dream "The
    shapes", finding 3). Raises ``ValueError`` if the title slugifies to
    nothing (e.g. an all-punctuation title).

    Only ever called at mint time, for a NEW story (Ruling 12). The 53
    existing number-pairs whose ledger key and spec filename already carry
    different slugs for the same story are never re-derived through this
    function -- no retro-rename."""
    slug = re.sub(r"[^a-z0-9]+", "-", title.strip().lower()).strip("-")
    if not slug:
        raise ValueError(f"could not derive a non-empty slug from title: {title!r}")
    return slug


def mint_story_identity(number: str, title: str) -> StoryIdentity:
    """Mint a new story's identity from ONE input pair, per Ruling 12: the
    heading is human-canonical (``### Story {number}: {title}``); the
    ledger key and spec filename both derive from it mechanically, via
    ``slugify_title``, rather than being authored independently (the exact
    failure the Dream measured: 53 of 842 existing number-pairs carry a
    different slug in their ledger key than in their spec filename, because
    nothing today derives one from the other).

    ``number`` is the dotted ``<epic>.<story>`` form a heading already uses
    (e.g. ``"59.5"``, ``"22.4a"``) -- raises ``ValueError`` if it does not
    match the fleet's own ``\\d+\\.\\d+[A-Za-z]?`` shape (952/952), or if
    ``title`` is blank or slugifies to nothing.

    Mints a NEW story's identity only -- never applied retroactively. The
    53 existing divergent number-pairs are untouched by construction: this
    function is never called against them."""
    match = _STORY_NUMBER_RE.match(number.strip())
    if not match:
        raise ValueError(f"story number must be dotted <epic>.<story> (e.g. '59.5'), got {number!r}")
    epic, story = match.group(1), match.group(2)
    clean_title = title.strip()
    if not clean_title:
        raise ValueError("story title must not be blank")
    slug = slugify_title(clean_title)
    ledger_key = f"{epic}-{story.lower()}-{slug}"
    return StoryIdentity(
        heading=f"### Story {epic}.{story}: {clean_title}",
        ledger_key=ledger_key,
        spec_filename=f"spec-{ledger_key}.md",
    )


# --- Story 25.6 / CAP-6: spec-frontmatter `deferred:` intake -----------------
#
# Hand-driven ``bmad-build-auto`` runs record deferrals in spec frontmatter;
# bmad-loop's ``Engine._harvest_spec_deferrals`` bridges loop runs into Tier-3
# since 0.9.1. This block closes the hand-driven gap: parse the 6.11-era
# frontmatter shape, detect missing tracked twins, and supply the pure helpers
# ``scripts/deferred_work_intake.py`` uses to append into the tracked ledger.

HARVEST_ORIGIN = "spec-deferred"
_DEFERRED_FIELD = "deferred"
_SUMMARY_LIMIT = 500
_EVIDENCE_LIMIT = 4000
_LOCATION_LIMIT = 200
_SEVERITY_ALIASES = {
    "critical": "critical",
    "blocker": "critical",
    "high": "high",
    "major": "high",
    "medium": "medium",
    "med": "medium",
    "moderate": "medium",
    "low": "low",
    "minor": "low",
    "trivial": "low",
}
_ORIGIN_LINE_RE = re.compile(
    rf"^[ \t]*origin:[ \t]*{re.escape(HARVEST_ORIGIN)}[ \t]+([0-9a-f]{{12}})\b",
    re.MULTILINE | re.IGNORECASE,
)
_FRONTMATTER_SOURCE_SPEC_RE = re.compile(
    r"^[ \t]*(?:[-*][ \t]+)?source_spec:[ \t]*`?([^`\n]+)`?",
    re.MULTILINE | re.IGNORECASE,
)

# Story 33.1 / CAP-86: marshal Story 66.2's follow-up carry predicate, reimplemented
# here (Doctor imports no station internals).
_FOLLOWUP_REVIEW_TRUTHY = frozenset({"true", "yes", "1"})
_FOLLOWUP_REVIEW_CARRY_ORIGINS = frozenset({"dispatch-followup-review", "review-budget-followup"})
_LEDGER_DW_HEADING_RE = re.compile(r"^### (?P<dw_id>DW-[A-Za-z0-9-]+): ", re.MULTILINE)
_NEXT_LEDGER_HEADING_RE = re.compile(r"^#{1,6} ", re.MULTILINE)
_LEDGER_SOURCE_SPEC_FIELD_RE = re.compile(
    r"^[ \t]*(?:-[ \t]+)?source_spec:[ \t]*(?P<value>[^\n]*)$",
    re.MULTILINE,
)
_LEDGER_ORIGIN_FIELD_RE = re.compile(
    r"^[ \t]*(?:-[ \t]+)?origin:[ \t]*(?P<value>[^\n]*)$",
    re.MULTILINE,
)


@dataclass(frozen=True)
class SpecDeferredFinding:
    """One well-formed deferred finding read from a spec's frontmatter.

    Doctor Story 83.7: read from a plan, ``spec_rel`` is the plan's path relative to the checkout root; ``aliases``
    are other file names a ledger row's ``source_spec:`` may give the same file by (``spec-<v6_key>.md``, the v6 story
    spec its entry was converted from, which rows written before the move name), and ``story_key`` the
    ``<epic>-<entry>`` an intake id is minted from (``DW-<station>-<story_key>``), or ``None`` to mint from the
    file's name.

    Marshal Story 142.2: ``bullet`` says in words where a bullet stands (``parse_bullet_deferrals``), and is empty for
    a ``deferred:`` item; ``unread_severity`` is a bullet's last sentence when that begins with ``Severity`` and does
    not give one severity, which ``intake_refusal`` refuses."""

    summary: str
    evidence: str
    location: str
    severity: str
    fingerprint: str
    spec_path: Path
    spec_rel: str
    aliases: tuple[str, ...] = ()
    story_key: str | None = None
    bullet: str = ""
    unread_severity: str = ""


def _flatten_deferred_scalar(value: object, limit: int) -> str:
    """Collapse ``value`` to one whitespace-normalized line, capped at ``limit``.

    DW-FU-21-8-6 fix: a scalar longer than ``limit`` used to be hard-sliced with no
    marker, silently corrupting mid-sentence/mid-word (observed on ``summary`` text
    used verbatim as the ledger's ``###`` heading). Now the head is still capped at
    ``limit`` chars (unchanged budget, so ledger growth stays bounded), but a
    truncation IS marked -- and the marker records the untruncated length, so the
    data loss is visible and the original size is recoverable rather than silently
    guessed at.
    """
    if value is None:
        return ""
    flat = " ".join(str(value).split()).strip()
    if len(flat) <= limit:
        return flat
    return f"{flat[:limit].rstrip()}... [truncated, {len(flat)} chars total]"


def _is_deferred_yaml_scalar(value: object) -> bool:
    return isinstance(value, (str, bytes)) or not isinstance(value, (Mapping, Sequence, Set))


def _deferred_contains_nul(value: object) -> bool:
    return (isinstance(value, str) and "\0" in value) or (isinstance(value, bytes) and b"\0" in value)


def harvest_fingerprint(*parts: str) -> str:
    """Stable short identity over NUL-separated values — mirrors
    ``bmad_loop.devcontract.harvest_fingerprint`` so hand-driven intake
    dedupes the same way loop harvest does."""
    if any("\0" in part for part in parts):
        raise ValueError("fingerprint parts must not contain NUL characters")
    return hashlib.sha1(
        "\0".join(parts).encode("utf-8"),
        usedforsecurity=False,
    ).hexdigest()[:12]


def parse_spec_frontmatter_deferrals(
    spec_path: Path,
    *,
    project_dir: Path | None = None,
) -> tuple[tuple[SpecDeferredFinding, ...], tuple[str, ...]]:
    """Parse a spec file's frontmatter ``deferred:`` list.

    Returns ``(findings, malformed_notes)``. Malformed items cost only
    themselves; well-formed siblings still parse. Mirrors
    ``bmad_loop.devcontract.parse_deferred_findings`` without importing
    bmad-loop (Doctor must stay independent of the orchestrator package).
    """
    fm, unparseable = _frontmatter_parse(spec_path)
    if unparseable or not fm:
        return (), (f"{spec_path.name}: frontmatter missing or unparseable",)
    raw = fm.get(_DEFERRED_FIELD)
    if raw is None:
        return (), ()
    if not isinstance(raw, list):
        return (), (f"{spec_path.name}: `{_DEFERRED_FIELD}:` is not a list (got {type(raw).__name__})",)

    if project_dir is not None:
        try:
            spec_rel = spec_path.relative_to(project_dir).as_posix()
        except ValueError:
            spec_rel = spec_path.name
    else:
        spec_rel = spec_path.name

    findings: list[SpecDeferredFinding] = []
    malformed: list[str] = []
    for i, item in enumerate(raw, start=1):
        if not isinstance(item, dict):
            malformed.append(f"{spec_path.name} item {i}: not a mapping (got {type(item).__name__})")
            continue
        summary_raw = item.get("summary")
        if not _is_deferred_yaml_scalar(summary_raw):
            malformed.append(f"{spec_path.name} item {i}: `summary` is not a scalar (got {type(summary_raw).__name__})")
            continue
        bad_optional = next(
            (field for field in ("evidence", "location") if not _is_deferred_yaml_scalar(item.get(field))),
            None,
        )
        if bad_optional is not None:
            value = item[bad_optional]
            malformed.append(
                f"{spec_path.name} item {i}: `{bad_optional}` is not a scalar (got {type(value).__name__})"
            )
            continue
        raw_text_values = {
            "summary": summary_raw,
            "evidence": item.get("evidence"),
            "location": item.get("location"),
        }
        bad_nul = next(
            (field for field, value in raw_text_values.items() if _deferred_contains_nul(value)),
            None,
        )
        if bad_nul is not None:
            malformed.append(f"{spec_path.name} item {i}: `{bad_nul}` contains a NUL character")
            continue
        summary = _flatten_deferred_scalar(summary_raw, _SUMMARY_LIMIT)
        if not summary:
            malformed.append(f"{spec_path.name} item {i}: no usable `summary`")
            continue
        evidence = _flatten_deferred_scalar(item.get("evidence"), _EVIDENCE_LIMIT)
        location = _flatten_deferred_scalar(item.get("location"), _LOCATION_LIMIT)
        sev_raw = str(item.get("severity", "")).strip().lower()
        severity = _SEVERITY_ALIASES.get(sev_raw, sev_raw if sev_raw else "")
        fp = harvest_fingerprint(summary, location)
        findings.append(
            SpecDeferredFinding(
                summary=summary,
                evidence=evidence or summary,
                location=location,
                severity=severity,
                fingerprint=fp,
                spec_path=spec_path,
                spec_rel=spec_rel,
            )
        )
    return tuple(findings), tuple(malformed)


# --- marshal Story 142.2 (MARSHL-REQ-269): a deferral written as a bullet ------------------------------------------
#
# BMAD v7.3.0 writes no ``deferred:`` list. A build is told to put a problem it leaves "in the result" and is given no
# words for it, so ``_bmad/custom/bmad-agent-dev.toml`` gives it the heading ``## Follow-ups``. The result is a file of
# its own, ``-result.md``, or the Story's ``-plan.md`` where it has one (marshal Story 142.6). An initiative's
# ``deferred-work.md`` holds nothing but deferrals: a build that is asked to defer has no heading for it, and
# ``bmad-code-review`` appends one under ``## Deferred from: code review (<date>)``. The two write there when
# ``core.active_initiative`` is set, which no tracked file of this repository does (``DW-marshal-142-2-1``). One bullet
# is one finding: its first sentence the summary, the whole bullet the evidence, the first file it names that is in the
# repository the location, and ``Severity: low``, ``medium`` or ``high`` at its end the severity.
#
# The reader takes sections, bullets and fences by line, with no markdown parser.

_FOLLOW_UPS_TITLE = "follow-ups"
#: The two frontmatter keys that tell a plan a v7.3.0 build wrote into, at the start of a line. Marshal reads a review's
#: verdict and a blocked stop by the same two (its ``core/dispatch_harness_done.py``).
_V7_3_0_KEY_RE = re.compile(r"""(["']?)(?:review|blocked_reason)\1\s*:""")
_BULLET_HEADING_RE = re.compile(r"^ {0,3}(#{1,6})(?:[ \t]+(.*?))??(?:[ \t]+#+)?[ \t]*$")
_BULLET_ITEM_RE = re.compile(r"^( *(?:[-*+]|\d{1,9}[.)]))(?:( +)(.*))?$")
#: ``***``, ``- - -`` or ``___``: a line across the page. It is no bullet.
_BULLET_BREAK_RE = re.compile(r"^ {0,3}([-*_])(?: *\1){2,}$")
#: A code fence's opening line. A line of three backticks that holds a further backtick is a code span.
_BULLET_FENCE_RE = re.compile(r"^ *(`{3,}(?=[^`]*$)|~{3,})")
_CODE_SPAN_RE = re.compile(r"(`+)(?!`).*?(?<!`)\1(?!`)")
#: A sentence's end: a stop, any closing marks, then a blank or the end of the bullet; the stop of ``e.g.`` is none.
_SENTENCE_END_RE = re.compile(r"(?<!\be\.g)(?<!\bi\.e)[.!?][)\]\"'*_]*(?=\s|$)")
_BULLET_TOKEN_RE = re.compile(r"[^\s`'\"()\[\]{}<>,;|]+")
#: A path and its line or line range, at the head of a token: ``a.py::name`` and ``a.py#L12`` name ``a.py``.
_BULLET_PATH_RE = re.compile(r"([\w@+./-]+)(:\d+(?:-\d+)?)?(?=$|[:#])")
#: A severity's parts, each read in lower case and with a blank for each ``_``. In a last sentence that begins with
#: Severity the marks around the word and the value are free: emphasis, a code span, a parenthesis, the dash of a
#: nested bullet. In any other sentence a ``severity: <value>`` inside a code span is not read.
_SEVERITY_START_RE = re.compile(r"\W*severity\b")
_SEVERITY_VALUE_RE = re.compile(r"\b(?:low|medium|high)\b")
_SEVERITY_END_RE = re.compile(r"\bseverity\W*:\W*(low|medium|high)\W*$")


def _section_bullets(lines: Iterable[str], section: str | None) -> list[tuple[str, str]]:
    """``(heading, text)`` for each top-level bullet of the level-2 sections titled ``section`` (in lower case; letter
    case in the heading is free), or of the whole file when ``section`` is ``None``, the bullet's lines joined by a
    blank. ``heading`` is as written, its number signs included: the section's, or in a whole file the nearest one
    above the bullet, empty with none. A bullet ends at the next one, at a heading, at a thematic break or a fence that
    is not indented into it, or at an unindented line after a blank one; a nested bullet and an indented fence are
    lines of it."""
    found: list[tuple[str, list[str]]] = []
    reading = section is None
    heading, fence = "", ""
    offset: int | None = None  # where the open bullet's text starts, None with no bullet open
    after_blank = False
    for raw in lines:
        line = raw.expandtabs(4).rstrip()
        text = line.strip()
        indent = len(line) - len(line.lstrip())
        inside = offset is not None and indent >= offset
        if fence:
            if text and set(text) == {fence[0]} and len(text) >= len(fence):
                fence = ""
        elif opened := _BULLET_FENCE_RE.match(line):
            fence = opened.group(1)
            if not inside:
                offset = None
        elif not text:
            after_blank = True
            continue
        elif not inside and (title := _BULLET_HEADING_RE.match(line)):
            offset = None
            level, name = title.group(1), (title.group(2) or "").strip()
            if section is None:
                heading = f"{level} {name}"
            elif len(level) <= 2:
                heading, reading = f"{level} {name}", len(level) == 2 and name.casefold() == section
            continue
        elif not inside and _BULLET_BREAK_RE.match(line):
            offset = None
        elif not inside and (item := _BULLET_ITEM_RE.match(line)):
            offset, text = len(item.group(1)) + len(item.group(2) or " "), item.group(3) or ""
            fence = opened.group(1) if (opened := _BULLET_FENCE_RE.match(text)) else ""
            if reading:
                found.append((heading, []))
        elif after_blank and not inside:
            offset = None
        after_blank = False
        if reading and offset is not None:
            found[-1][1].append(text)
    return [(title, " ".join(part for part in parts if part)) for title, parts in found]


def _sentences(text: str) -> list[str]:
    """``text`` cut after each sentence's end; a stop inside a code span ends none."""
    masked = _CODE_SPAN_RE.sub(lambda span: "`" * len(span.group(0)), text)
    cuts = [0, *(end.end() for end in _SENTENCE_END_RE.finditer(masked)), len(text)]
    return [part for start, end in itertools.pairwise(cuts) if (part := text[start:end].strip())]


def _bullet_severity(text: str) -> tuple[str, str]:
    """``(severity, unread)`` of a bullet, both empty when it states none. A last sentence that begins with
    ``Severity`` gives the severity when it holds one of ``low``, ``medium`` and ``high``; with none of them, or two,
    it is ``unread``. Any other bullet gives one when it ends with ``severity: <value>`` outside a code span."""
    last = _sentences(text)[-1]
    plain = last.replace("_", " ").casefold()
    if _SEVERITY_START_RE.match(plain):
        values = set(_SEVERITY_VALUE_RE.findall(plain))
        return (values.pop(), "") if len(values) == 1 else ("", last)
    end = _SEVERITY_END_RE.search(_CODE_SPAN_RE.sub("", text).replace("_", " ").casefold())
    return (end.group(1), "") if end is not None else ("", "")


def _bullet_paths(text: str) -> list[tuple[str, str]]:
    """``(path, line suffix)`` for each token of ``text`` that can name a file of the repository, in order: relative,
    with no ``..`` in it."""
    found = []
    for token in _BULLET_TOKEN_RE.findall(text):
        named = _BULLET_PATH_RE.match(token.strip("*").rstrip(".:!?"))
        if named is None:
            continue
        path = PurePosixPath(named.group(1))
        if not path.is_absolute() and ".." not in path.parts:
            found.append((path.as_posix(), named.group(2) or ""))
    return found


def parse_bullet_deferrals(path: Path, text: str, *, project_dir: Path) -> tuple[SpecDeferredFinding, ...]:
    """The deferrals ``path`` (its text ``text``) holds as bullets: those under ``## Follow-ups`` of a Story's result
    file or plan, letter case free, or every top-level one of any other file (``discover_plan_deferrals`` hands it the
    initiative's ``deferred-work.md``, and of the plans those a v7.3.0 build wrote into).

    A bullet that names no file of the repository under ``project_dir`` is returned with an empty ``location``, and one
    whose severity cannot be read with its last sentence as ``unread_severity``; ``intake_refusal`` refuses both. The
    fingerprint is of the bullet's whole text, its blanks and line breaks made one blank: a row outlives the file it
    cites, and a bullet whose words change is a finding again, because nothing tells it from another problem. A text
    that stands twice in the file is one finding."""
    section = _FOLLOW_UPS_TITLE if path.name.endswith(store.PLAN_SUFFIXES) else None
    findings: list[SpecDeferredFinding] = []
    seen: set[str] = set()
    for heading, bullet in _section_bullets(_body_lines(text), section):
        fingerprint = harvest_fingerprint(" ".join(bullet.split()))
        if not bullet or fingerprint in seen:
            continue
        seen.add(fingerprint)
        paths = _bullet_paths(bullet)
        severity, unread_severity = _bullet_severity(bullet)
        findings.append(
            SpecDeferredFinding(
                summary=_flatten_deferred_scalar(_sentences(bullet)[0], _SUMMARY_LIMIT),
                evidence=_flatten_deferred_scalar(bullet, _EVIDENCE_LIMIT),
                location=next((name + line for name, line in paths if os.path.isfile(project_dir / name)), ""),
                severity=severity,
                fingerprint=fingerprint,
                spec_path=path,
                spec_rel=path.relative_to(project_dir).as_posix(),
                bullet=f"bullet under `{heading}`" if heading else "bullet",
                unread_severity=unread_severity,
            )
        )
    return tuple(findings)


def _body_lines(text: str) -> list[str]:
    """The lines of ``text`` below its frontmatter, a NUL read as a blank; all of them when it has no closed block."""
    lines = _fenced_lines(text.replace("\0", " "))
    split = _split_fenced_block(lines)
    return split[1] if split is not None and split[2] else lines


def _ledger_field_token(raw_value: str) -> str:
    """Text before any ``#`` comment on a ledger field line, stripped."""
    return raw_value.partition("#")[0].strip()


def _normalize_ledger_source_spec_basename(raw: str) -> str:
    name = raw.strip("`").strip()
    if "/" in name:
        name = name.rsplit("/", 1)[-1]
    return name


def _ledger_block_span(text: str, heading_start: int) -> tuple[int, int]:
    next_heading = _NEXT_LEDGER_HEADING_RE.search(text, heading_start + 1)
    end = next_heading.start() if next_heading is not None else len(text)
    return heading_start, end


def parse_followup_review_carried_source_specs(ledger_text: str) -> frozenset[str]:
    """Every spec basename carried as a follow-up recommendation (marshal 66.2)."""
    carried: set[str] = set()
    for heading in _LEDGER_DW_HEADING_RE.finditer(ledger_text):
        start, end = _ledger_block_span(ledger_text, heading.start())
        block = ledger_text[start:end]
        source_line = _LEDGER_SOURCE_SPEC_FIELD_RE.search(block)
        origin_line = _LEDGER_ORIGIN_FIELD_RE.search(block)
        if source_line is None or origin_line is None:
            continue
        origin = _ledger_field_token(origin_line.group("value"))
        if origin not in _FOLLOWUP_REVIEW_CARRY_ORIGINS:
            continue
        carried.add(_normalize_ledger_source_spec_basename(source_line.group("value")))
    return frozenset(carried)


def _followup_review_recommended_from_fields(fm: dict) -> bool:
    raw = fm.get("followup_review_recommended")
    if raw is None:
        return False
    if isinstance(raw, bool):
        return raw
    if isinstance(raw, int) and not isinstance(raw, bool):
        return str(raw) in _FOLLOWUP_REVIEW_TRUTHY
    if isinstance(raw, str):
        return raw.strip().lower() in _FOLLOWUP_REVIEW_TRUTHY
    return False


def _spec_reads_done(fm: dict) -> bool:
    raw = fm.get("status")
    if not isinstance(raw, str):
        return False
    return raw.split("#", 1)[0].strip().lower() == "done"


def _is_followup_review_scope(fm: dict, unparseable: bool) -> bool:
    if unparseable:
        return False
    return _spec_reads_done(fm) and _followup_review_recommended_from_fields(fm)


def discover_plan_deferrals(target: Path, initiative: str) -> tuple[SpecDeferredFinding, ...]:
    """Every deferred finding of ``initiative``'s plans, result files and story files (doctor Story 83.7,
    ``DOCTOR-CAP-36``): the ``deferred:`` list a build before BMAD v7.3.0 wrote in its plan and, since marshal Story
    142.2, the bullets under ``## Follow-ups`` of a result file and those of the initiative's ``deferred-work.md``
    (``parse_bullet_deferrals``). Marshal Story 142.6: that section is read in a plan too when the plan's frontmatter
    has the key ``review`` or ``blocked_reason``, which a v7.3.0 build writes into the plan of a Story that has one.
    In any other plan it is not read.

    The files are the Markdown files of each listed epic's ``tickets/`` folder (``store.ticket_files``), then
    ``store.initiative_deferred_work``, each finding's ``spec_rel`` its path relative to ``target``. A file that joins
    an entry carries the entry's ``spec-<v6_key>.md`` as an alias and mints from the entry's reference (``83.7`` mints
    ``83-7``). Raises ``store.StoreUnavailable`` when the initiative's tree cannot be read."""
    joined: dict[Path, tuple[tuple[str, ...], str]] = {}
    for entry in store.entries(target, initiative):
        aliases: tuple[str, ...] = (f"spec-{entry.v6_key}.md",) if entry.v6_key else ()
        for path in (entry.plan, entry.story_file):
            if path is not None:
                joined[path] = (aliases, entry.ref.replace(".", "-"))
    out: list[SpecDeferredFinding] = []
    notes = store.initiative_deferred_work(target, initiative)
    for spec_path in (*store.ticket_files(target, initiative), notes):
        try:
            text = spec_path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        findings: tuple[SpecDeferredFinding, ...] = ()
        fenced = _split_fenced_block(_fenced_lines(text))
        if fenced is not None and f"{_DEFERRED_FIELD}:" in "\n".join(fenced[0]):
            findings, _malformed = parse_spec_frontmatter_deferrals(spec_path, project_dir=target)
        v7_3_0_plan = (
            fenced is not None
            and spec_path.name.endswith(store.PLAN_SUFFIXES)
            and any(map(_V7_3_0_KEY_RE.match, fenced[0]))
        )
        if spec_path == notes or spec_path.name.endswith(store.RESULT_SUFFIX) or v7_3_0_plan:
            findings += parse_bullet_deferrals(spec_path, text, project_dir=target)
        aliases, story_key = joined.get(spec_path, ((), None))
        out.extend(replace(finding, aliases=aliases, story_key=story_key) for finding in findings)
    return tuple(out)


def _source_spec_cited_in(spec_rel: str, tracked_text: str) -> bool:
    """True when some ``source_spec:`` line in ``tracked_text`` names
    ``spec_rel`` -- basename match allowed (a promoted entry's own
    `source_spec:` value is not always the identical relative path the
    original finding carried). Shared by ``frontmatter_deferral_in_tracked``
    and the Tier-3 content-comparison exemption below, which both need the
    exact same "does this cite that spec" question answered the same way."""
    spec_name = PurePosixPath(spec_rel.replace("\\", "/")).name
    for m in _FRONTMATTER_SOURCE_SPEC_RE.finditer(tracked_text):
        cited = m.group(1).strip()
        if cited == spec_rel or cited.endswith("/" + spec_name) or cited == spec_name:
            return True
    return False


def frontmatter_deferral_in_tracked(finding: SpecDeferredFinding, tracked_text: str) -> bool:
    """True when ``tracked_text`` already carries this finding's provenance.

    Matches bmad-loop harvest dedup: ``origin: spec-deferred <fingerprint>``
    AND a ``source_spec:`` line naming the same spec (basename match allowed).
    """
    if not tracked_text:
        return False
    origin_needle = f"{HARVEST_ORIGIN} {finding.fingerprint}"
    if origin_needle not in tracked_text:
        return False
    return any(_source_spec_cited_in(name, tracked_text) for name in (finding.spec_rel, *finding.aliases))


#: Historical marker stamped on ledger entries admitted before Story 21.8's
#: intake gate. New frontmatter deferrals without a resolvable ``location:``
#: are refused at intake instead of being stamped with this value.
NO_LOCATION_MARKER = "(none cited)"


def _block_names_no_path(text: str) -> bool:
    """Does ``text`` name no file at all?

    Uses the churn filter's OWN extraction rules -- `_PATH_TOKEN_RE` plus
    `_is_path_token`, minus `source_spec:` lines -- so "flagged as uncited"
    and "invisible to CAP-2" are the same predicate by construction, not two
    hand-synced approximations.
    """
    body = _SOURCE_SPEC_LINE_RE.sub("", text)
    return not any(_is_path_token(m.group(1)) for m in _PATH_TOKEN_RE.finditer(body))


def _text_has_resolvable_path(text: str) -> bool:
    """True when ``text`` names at least one file CAP-2 could extract."""
    return not _block_names_no_path(text)


#: A ``location:``'s trailing line or line range, ``:1248`` or ``:12-14`` (doctor Story 84.5).
_LOCATION_LINE_SUFFIX_RE = re.compile(r":\d+(?:-\d+)?$")


def finding_has_resolvable_location(finding: SpecDeferredFinding) -> bool:
    """True when intake can cite at least one checkable repo path. A ``location:``'s line suffix is no part of the
    path it names: ``pixi.toml:1248`` names ``pixi.toml`` (doctor Story 84.5). A bullet has a location when it names a
    file that is in the repository (``parse_bullet_deferrals``), and one that has none is refused."""
    if finding.bullet:
        return bool(finding.location)
    if finding.location:
        loc = _LOCATION_LINE_SUFFIX_RE.sub("", finding.location.strip())
        if _is_path_token(loc) or _text_has_resolvable_path(loc):
            return True
    for part in (finding.summary, finding.evidence):
        if part and _text_has_resolvable_path(part):
            return True
    return False


def format_intake_location_refusal(finding: SpecDeferredFinding) -> str:
    """Explain why a deferral was refused at intake, and what its form (a ``deferred:`` item or a bullet) needs."""
    summary_hint = f" ({finding.summary!r})" if finding.summary else ""
    if finding.bullet:
        return (
            f"refused {finding.spec_rel!r}{summary_hint}: missing resolvable `location:` — the {finding.bullet} "
            f"names no file of this repository; name one by its path from the repository root"
        )
    return (
        f"refused {finding.spec_rel!r}{summary_hint}: missing resolvable "
        f"`location:` — cite a repo file path in `location:` (for example "
        f"src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py) "
        f"or backtick a checkable file path in `summary`/`evidence` "
        f"(for example `scripts/deferred_work_intake.py`); dotted symbols "
        f"such as os.replace do not count"
    )


def intake_refusal(finding: SpecDeferredFinding) -> str:
    """Why intake refuses ``finding``, or an empty text when it takes it: no location it can cite, or a bullet whose
    last sentence is about its severity and does not give one (marshal Story 142.2)."""
    if not finding_has_resolvable_location(finding):
        return format_intake_location_refusal(finding)
    if finding.unread_severity:
        return (
            f"refused {finding.spec_rel!r} ({finding.summary!r}): its last sentence, {finding.unread_severity!r}, "
            f"does not give one severity — end the {finding.bullet} with `Severity: low`, `Severity: medium` or "
            f"`Severity: high`, or leave that sentence out"
        )
    return ""


def format_frontmatter_intake_entry(
    new_id: str,
    finding: SpecDeferredFinding,
    *,
    promoted_date: date | None = None,
) -> str:
    """One tracked-ledger block for a deferred finding, its ``origin:`` naming the form it was written in."""
    promoted = promoted_date or date.today()
    origin = f"{HARVEST_ORIGIN} {finding.fingerprint}"
    source_spec = f"`{finding.spec_rel}`"
    sev_line = f"  severity: {finding.severity}\n" if finding.severity else ""
    location = finding.location
    loc_line = f"  location: {location}\n" if location else ""
    if finding.bullet:
        source, story = f"a {finding.bullet}", "marshal Story 142.2"
        ingested_from = "a bullet"
    else:
        source, story = f"spec frontmatter `{_DEFERRED_FIELD}:`", "hand-driven build-auto; marshal Story 25.6"
        ingested_from = "spec frontmatter"
    return (
        f"### {new_id}: {finding.summary}\n"
        f"\n"
        f"- source_spec: {source_spec}\n"
        f"  summary: {finding.summary}\n"
        f"  evidence: {finding.evidence}\n"
        f"{loc_line}"
        f"  origin: {origin} — ingested from {source} ({story})\n"
        f"{sev_line}"
        f"  promoted: {promoted.isoformat()} — ingested from {ingested_from} by scripts/deferred_work_intake.py\n"
        f"  status: open\n"
    )


def legacy_entry_for_frontmatter_deferral(finding: SpecDeferredFinding) -> LegacyEntry:
    """The anonymous entry intake mints ``finding``'s id from (``mint_id_for_entry``): its ``source_spec`` is the
    file, or, for a plan that joins an entry, ``spec-<story_key>.md``, so the id is ``DW-<station>-<epic>-<entry>``
    as a v6 story spec's was (doctor Story 83.7). Only the id is minted from it; the ledger block names the file."""
    source_spec = f"spec-{finding.story_key}.md" if finding.story_key else finding.spec_rel
    return LegacyEntry(
        shape=Tier3Shape.LEGACY_FLAT,
        id=None,
        start_line=0,
        end_line=0,
        fields={"source_spec": f"`{source_spec}`", "summary": finding.summary},
    )


def _load_deferred_work_baseline(
    target: Path,
) -> tuple[dict[str, int] | None, dict | None]:
    """The committed anonymous-Tier-3-entry grandfather baseline (Story 7.2),
    or ``(None, <finding>)`` when it is missing, unreadable, or not the
    expected ``{project_slug: count}`` shape -- mirrors ``_drift_findings``'s
    own load-and-degrade shape (chain.py:985-1000, Design Notes): loaded ONCE
    here, before ``_deferred_work_findings``'s per-project loop, degrading to
    exactly ONE named finding on failure rather than raising.

    Silently treating a missing/malformed baseline as "every project's count
    is 0" would flood every pre-existing anonymous Tier-3 entry across the
    fleet as a fresh FAIL on the very next landing pass -- the exact
    regression Story 7.2's baseline exists to prevent (Boundaries), so a
    caller that gets ``None`` back here must skip the Tier-3-anonymous check
    entirely, not guess."""
    baseline_path = target / DEFERRED_WORK_BASELINE_REL
    rel = DEFERRED_WORK_BASELINE_REL.as_posix()
    try:
        found = _is_file(baseline_path)
    except Exception:  # noqa: BLE001 -- an unreadable ancestor directory
        # (`_is_file` raises rather than lying, per this module's own
        # `_probe` convention) must degrade the same as a missing file, not
        # propagate past this function and discard every project's
        # already-computed findings via the outer `degrade_on_exception`.
        found = None
    if not found:
        return None, {
            "kind": "no-deferred-work-baseline",
            "detail": (f"{rel} missing: run scripts/deferred_work_baseline.py --write-baseline"),
        }
    try:
        data = json.loads(baseline_path.read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001 -- an unreadable/malformed baseline is
        # "no baseline to compare against", not a crash (Boundaries).
        return None, {
            "kind": "no-deferred-work-baseline",
            "detail": (f"{rel} is unreadable: run scripts/deferred_work_baseline.py --write-baseline"),
        }
    if not isinstance(data, dict) or not all(
        isinstance(k, str) and isinstance(v, int) and not isinstance(v, bool) and v >= 0 for k, v in data.items()
    ):
        return None, {
            "kind": "no-deferred-work-baseline",
            "detail": (
                f"{rel} is not the expected {{project: count}} shape: "
                f"run scripts/deferred_work_baseline.py "
                f"--write-baseline"
            ),
        }
    return data, None


def _normalize_summary(summary: str) -> str:
    """Casefold + collapse-internal-whitespace form of a ``summary:`` value,
    used ONLY for the duplicate-detection comparison below, never for what
    gets reported. Duplicated verbatim from ``scripts/deferred_work_
    promote.py``'s own helper of the same name (that script cannot be
    imported here -- a repo-level script importing INTO an installed
    package's read-only source is backwards; this module already
    duplicates small helpers across exactly this kind of packaging
    boundary, e.g. ``sources/marshal.py``'s own
    ``_GITHUB_MERGE_SUBJECT_RE``). Catches a summary lightly reworded or
    whitespace-normalized during a by-hand promotion pass, without
    attempting full fuzzy/near-duplicate matching (explicitly out of
    scope, same rationale as the original)."""
    return re.sub(r"\s+", " ", summary).strip().casefold()


def _tracked_summaries(tracked_path: Path) -> frozenset[str]:
    """Every normalized ``summary:`` text already in the tracked ledger --
    read via ``classify_tier3_entries`` (which reads a tracked ledger file
    just as well as a Tier-3 one, per its own docstring). Live 2026-08-28:
    confirmed real Tier-3 orphans whose CONTENT is byte-identical to an
    already-tracked entry under a DIFFERENT, independently-minted id (e.g.
    pyforge-atlas's Tier-3 line 7 vs. its own tracked ``DW-A1-6``) -- the
    same class of ID-vs-content mismatch ``deferred_work_promote.py``'s
    own ``_validate_batch`` collision guard already defends against on the
    write side; this is the read-side (detector) analogue, so a Tier-3
    entry that already reached the tracked ledger by some OTHER path (a
    prior promotion run, a hand-edit) is not re-flagged as missing."""
    if not _is_file(tracked_path):
        return frozenset()
    return frozenset(
        _normalize_summary(s)
        for e in classify_tier3_entries(tracked_path)
        if (s := e.fields.get("summary", "").strip())
    )


# Same [0-9a-f]{12} bound as `_ORIGIN_LINE_RE` above -- a bare `\S+` capture
# would let a malformed/truncated origin field (never minted by this repo's
# own tooling, but not impossible on a hand-edited entry) prefix-match an
# unrelated, longer token elsewhere in the tracked ledger's raw text
# (review-pass finding, 2026-08-28).
_TIER3_ORIGIN_FINGERPRINT_RE = re.compile(rf"^{re.escape(HARVEST_ORIGIN)}\s+([0-9a-f]{{12}})\b")

#: A truncated heading ``title`` (check 3 below) must be at least this long
#: before it is trusted as a prefix match. Live measurement (2026-08-29,
#: pyforge-atlas's own ``DW-6`` and pyforge-scribe's ``DW-1``..``DW-4``):
#: bmad-loop's harvest-damping writer truncates a long summary to a hard
#: ~199-200 character budget when it has no room left for a full
#: ``summary:`` field and folds the text into the heading instead. This
#: threshold sits well below that observed floor (room for a differently
#: configured harvester elsewhere) while staying far above any length two
#: UNRELATED real findings could plausibly share as an identical prefix by
#: coincidence -- natural-language prose this specific for 120+ characters
#: is not an accident. A short title (a genuinely short summary, not a
#: truncation artifact) still matches via the exact-equality branch below;
#: this constant only gates the PREFIX branch.
_TRUNCATED_TITLE_MIN_LEN = 120


def _tier3_entry_already_promoted(
    entry: LegacyEntry,
    *,
    tracked_summaries: frozenset[str],
    tracked_text: str,
) -> bool:
    """True when ``entry`` (a Tier-3 entry the position/id-based checks
    below are about to flag) already reached the tracked ledger by some
    OTHER path than the one that would flag it -- three independent
    signals, tried in order:

    1. Its normalized ``summary:`` text already appears in the tracked
       ledger (``_tracked_summaries``'s own docstring) -- the
       ``LEGACY_FLAT``/``IDENTIFIED_BULLETED`` shape with a real summary
       field.
    2. Its ``origin: spec-deferred <fingerprint>`` marker (bmad-loop's own
       harvest-damping output, no ``summary:`` field of its own -- the
       ``IDENTIFIED_PLAIN`` shape) already appears in the tracked ledger,
       AND a ``source_spec:`` line there names the same spec -- mirroring
       ``frontmatter_deferral_in_tracked``'s exact two-part check (via the
       shared ``_source_spec_cited_in``), not just the fingerprint alone:
       a fingerprint is a 48-bit hash of ``(summary, location)``, so two
       genuinely distinct findings sharing identical summary+location text
       (e.g. copy-pasted boilerplate) could otherwise collide (review-pass
       finding, 2026-08-28). Live 2026-08-28: pyforge-atlas's own ``DW-10``
       carries no ``summary:`` field (so check 1 above can never fire for
       it) but its ``origin: spec-deferred 8b4c28559f93`` marker, with a
       matching ``source_spec:``, is already present in the tracked
       ledger, promoted via the spec-frontmatter path (Story 25.6) under a
       different id entirely.
    3. Its heading ``title`` (``_heading_title``) -- for an
       ``IDENTIFIED_PLAIN`` entry with no ``summary:`` field AND an
       ``origin:`` fingerprint that no longer matches (checks 1/2 both
       miss) -- against the tracked summaries, two ways: an exact
       normalized match (a short, untruncated title that IS the whole
       summary), or, only when the title is at least
       ``_TRUNCATED_TITLE_MIN_LEN`` characters, a normalized PREFIX match
       (the harvest-time heading was truncated to a fixed character budget
       but the LATER promotion — ``deferred_work_intake.py``, re-reading
       the spec's current, possibly-edited frontmatter — carries the full,
       untruncated text under a fresh fingerprint the old heading predates).
       Live 2026-08-29: pyforge-atlas's ``DW-6`` (fingerprint
       ``81ca01b1f565``) and pyforge-scribe's ``DW-1``..``DW-4`` all
       reached the tracked ledger this way, as ``DW-FU-17-2-3`` /
       ``DW-FU-3-2``..``DW-FU-3-2-4`` respectively — same finding, edited
       spec, changed fingerprint, unrelated new id. This is deliberately
       NOT a substring-anywhere or fuzzy/edit-distance match (Boundaries):
       only a PREFIX relationship, which is what truncation actually
       produces, and only above the length floor that makes a coincidental
       collision between two unrelated findings implausible.
    """
    summary = entry.fields.get("summary", "").strip()
    if summary and _normalize_summary(summary) in tracked_summaries:
        return True
    origin = entry.fields.get("origin", "").strip()
    match = _TIER3_ORIGIN_FINGERPRINT_RE.match(origin)
    if match is not None and tracked_text:
        needle = f"{HARVEST_ORIGIN} {match.group(1)}"
        source_spec = entry.fields.get("source_spec", "").strip().strip("`")
        if (
            needle in tracked_text
            and source_spec
            and _source_spec_cited_in(
                source_spec,
                tracked_text,
            )
        ):
            return True
    if not summary and entry.title:
        title_norm = _normalize_summary(entry.title)
        if title_norm in tracked_summaries:
            return True
        if len(title_norm) >= _TRUNCATED_TITLE_MIN_LEN and any(
            tracked.startswith(title_norm) for tracked in tracked_summaries
        ):
            return True
    return False


def _check_project_deferred_work(
    target: Path,
    home: DeferredWorkHome,
    findings: list[dict],
    baseline: dict[str, int] | None,
) -> None:
    """Append one initiative's deferred-work findings (``home``, doctor Story 83.7) to the CALLER's
    ``findings`` list -- verbatim logic from the original's own ``scan()``
    body, split out so its caller can isolate one project's failure from the
    rest (mirrors ``_check_project_sharded`` above and
    ``sources/board.py``'s own per-project split).

    Both ledger probes go through ``_is_file``, which raises rather than
    answering ``False`` for an unreadable ancestor -- ``Path.is_file()`` made
    an unreadable ``implementation-artifacts/`` read as "this project defers
    nothing" (two real FAILs became a confident ``deferred-work ok``,
    reproduced live during review) and an unreadable ``planning-artifacts/``
    read as "the tracked ledger does not exist", asserting the WHOLE record
    was gitignored about a project whose ledger is right there. The caller's
    per-project try/except turns both into a named WARN.

    ``baseline`` is the anonymous-Tier-3-entry grandfather baseline (Story
    7.3), already loaded ONCE by ``_deferred_work_findings`` before its
    per-project loop -- ``None`` when it could not be loaded, in which case
    that caller already appended its own ``no-deferred-work-baseline``
    finding and this function's job is simply to skip the Tier-3-anonymous
    check for this project (never to guess count 0)."""
    t3_path = home.tier3
    tracked_path = home.tracked
    has_tier3 = t3_path is not None and _is_file(t3_path)
    # Hoisted here (was read a second time further down, for the
    # spec-frontmatter check) -- also feeds the content-comparison
    # exemption below.
    tracked_text = tracked_path.read_text(encoding="utf-8", errors="replace") if _is_file(tracked_path) else ""

    if t3_path is not None and has_tier3:
        # FILE-level check: an ID-only comparison silently passes a project with
        # NO tracked ledger at all whose Tier-3 entries happen not to use `DW-`
        # ids (verbatim rationale from the original).
        size = t3_path.stat().st_size
        if not _is_file(tracked_path) and size >= _SUBSTANTIVE_BYTES:
            findings.append(
                {
                    "kind": "no-tracked-ledger",
                    "project": home.name,
                    "id": "",
                    "tier3": str(t3_path.relative_to(target)),
                    "tracked": str(tracked_path.relative_to(target)),
                    "tier3_bytes": size,
                    "generic_id": False,
                }
            )

        # Content-comparison exemption (2026-08-28): a Tier-3 entry whose
        # normalized summary already appears in the tracked ledger reached
        # it by SOME path (a prior promotion run, a hand-edit) even though
        # its id/position-based signal below says otherwise -- see
        # `_tracked_summaries`'s own docstring. Computed once per project,
        # shared by both checks below.
        tracked_summaries = _tracked_summaries(tracked_path)
        # Parsed once (review-pass finding, 2026-08-28: two separate calls
        # here cost ~4% on the already-tight speed-budget test) and split
        # into the two lookup shapes each flagging loop below needs.
        t3_entries = classify_tier3_entries(t3_path)
        t3_entries_by_line = {e.start_line: e for e in t3_entries if e.id is None}
        t3_entries_by_id = {e.id: e for e in t3_entries if e.id is not None}

        # Tier-3-anonymous check (Story 7.3, CAP-2/CAP-3): a POSITIONAL slice,
        # not a lookup -- `_anonymous()` returns Tier-3 anonymous entries' line
        # numbers in file order, and the file's append-only discipline makes
        # "beyond the stamped count" equivalent to "new" (Design Notes). Skipped
        # entirely when the baseline could not be loaded, never treated as
        # count 0.
        if baseline is not None:
            count = baseline.get(home.name, 0)
            anonymous = _anonymous(t3_path)
            if count > len(anonymous):
                # DW-7-3-1: the stamp is HIGHER than the live count, so the
                # positional slice above grandfathers entries that are not
                # there -- and will keep grandfathering the next `count -
                # len(anonymous)` entries appended to this file, which are
                # new work nothing will ever name. The slice is only sound
                # while the stamp equals the count it was taken from, so
                # baseline freshness is checked on every run, not assumed.
                findings.append(
                    {
                        "kind": "stale-deferred-work-baseline",
                        "project": home.name,
                        "id": "",
                        "tier3": str(t3_path.relative_to(target)),
                        "baseline": str(DEFERRED_WORK_BASELINE_REL),
                        "stamped": count,
                        "live": len(anonymous),
                        "warn": True,
                        "generic_id": False,
                    }
                )
            for n in anonymous[count:]:
                entry = t3_entries_by_line.get(n)
                if entry is not None and _tier3_entry_already_promoted(
                    entry,
                    tracked_summaries=tracked_summaries,
                    tracked_text=tracked_text,
                ):
                    continue  # already reached the tracked ledger by another path
                findings.append(
                    {
                        "kind": "tier3-entry-unidentified",
                        "project": home.name,
                        "id": f"line {n}",
                        "tier3": str(t3_path.relative_to(target)),
                        "tracked": str(tracked_path.relative_to(target)),
                        "generic_id": False,
                    }
                )

        t3 = _ids(t3_path)
        if t3:
            tracked_ids = _ids(tracked_path)
            for dw in sorted(t3 - tracked_ids):
                entry = t3_entries_by_id.get(dw)
                if entry is not None and _tier3_entry_already_promoted(
                    entry,
                    tracked_summaries=tracked_summaries,
                    tracked_text=tracked_text,
                ):
                    continue  # already reached the tracked ledger by another path
                findings.append(
                    {
                        "kind": "tier3-only-deferral",
                        "project": home.name,
                        "id": dw,
                        "tier3": str(t3_path.relative_to(target)),
                        "tracked": str(tracked_path.relative_to(target)),
                        "generic_id": bool(_GENERIC_RE.match(dw)),
                    }
                )

    if _is_file(tracked_path):
        for entry_id, has_status in _entries(tracked_path):
            if has_status:
                continue
            findings.append(
                {
                    "kind": "ledger-entry-unstatused",
                    "project": home.name,
                    "id": entry_id,
                    "tier3": str(t3_path.relative_to(target)) if t3_path is not None and has_tier3 else "(none)",
                    "tracked": str(tracked_path.relative_to(target)),
                    "generic_id": False,
                }
            )
        for n in _anonymous(tracked_path):
            findings.append(
                {
                    "kind": "ledger-entry-unidentified",
                    "project": home.name,
                    "id": f"line {n}",
                    "tier3": str(t3_path.relative_to(target)) if t3_path is not None and has_tier3 else "(none)",
                    "tracked": str(tracked_path.relative_to(target)),
                    "generic_id": False,
                }
            )

    # Story 25.6 / CAP-6: spec-frontmatter deferrals must reach the tracked
    # ledger without a human relay (loop runs stay on the bmad-loop bridge).
    # `tracked_text` is already read above (shared with the content-
    # comparison exemption). Doctor Story 83.7: a build writes them in its
    # plan, so every plan and story file of the initiative is read. Marshal
    # Story 142.2: a bullet is a finding here as it is to the intake.
    for finding in discover_plan_deferrals(target, home.initiative):
        if frontmatter_deferral_in_tracked(finding, tracked_text):
            continue
        findings.append(
            {
                "kind": "spec-frontmatter-only-deferral",
                "project": home.name,
                "id": finding.fingerprint,
                "tier3": finding.spec_rel,
                "tracked": str(tracked_path.relative_to(target)),
                "summary": finding.summary[:120],
                "form": finding.bullet or "spec-frontmatter",
                "generic_id": False,
            }
        )


def _followup_review_findings(target: Path) -> list[dict]:
    """Story 33.1 / CAP-86, moved to the ticket tree by doctor Story 83.6 (CAP-104): every ``done`` plan with an
    explicit follow-up flag is carried on its initiative's deferred-work ledger (marshal 66.2's predicate).

    Each initiative's entries come from the store adapter; an entry with no plan is read from its story file. A
    ledger row carries a plan when its ``origin:`` is a follow-up carry and its ``source_spec:`` names the plan's
    file, or the v6 story spec its entry was converted from (``spec-<v6_key>.md``: the rows written before the move
    name that file, and the conversion left them as written). A store, or an initiative, the adapter cannot read is
    one ``deferred-work-unevaluable`` WARN each (``store.unevaluable``), never a silent pass."""

    def unevaluable(reason: str) -> dict:
        finding = store.unevaluable(Source.DEFERRED_WORK, f"the follow-up-review check: {reason}")
        return {
            "kind": finding.check,
            "project": "",
            "id": "",
            "warn": True,
            "detail": finding.message,
            **finding.evidence,
        }

    try:
        names = store.initiatives(target)
    except store.StoreUnavailable as exc:
        return [unevaluable(str(exc))]
    findings: list[dict] = []
    for name in names:
        # Doctor Story 84.5: tickets that cannot be read and a ledger that cannot be are two causes, each named.
        try:
            entries = store.entries(target, name)
        except store.StoreUnavailable as exc:
            findings.append(unevaluable(f"{store.project_slug(name)}'s tickets cannot be read: {exc}"))
            continue
        try:
            ledger = store.deferred_work_ledger(target, name)
            ledger_text = ledger.read_text(encoding="utf-8") if ledger is not None else ""
        except (store.StoreUnavailable, OSError, UnicodeDecodeError) as exc:
            findings.append(unevaluable(f"{store.project_slug(name)}'s deferred-work ledger cannot be read: {exc}"))
            continue
        carried = parse_followup_review_carried_source_specs(ledger_text)
        tracked_rel = ledger.relative_to(target).as_posix() if ledger is not None else "(none)"
        for entry in entries:
            if entry.plan is not None:
                path, fm = entry.plan, entry.plan_frontmatter
            elif entry.story_file is not None:
                path, fm = entry.story_file, entry.story_frontmatter
            else:
                continue
            if not _is_followup_review_scope(dict(fm or {}), False):
                continue
            v6_key = entry.v6_key
            if path.name in carried or (v6_key and f"spec-{v6_key}.md" in carried):
                continue
            findings.append(
                {
                    "kind": "followup-review-uncarried",
                    "project": store.project_slug(name),
                    "id": path.name,
                    "tier3": path.relative_to(target).as_posix(),
                    "tracked": tracked_rel,
                    "generic_id": False,
                }
            )
    return findings


def _deferred_work_findings(target: Path) -> tuple[list[dict], int, int]:
    """``(findings, grandfathered, resolution_grandfathered)``: every project's
    deferred-work findings, plus the fleet-wide count of pre-cutoff
    ``verified:`` lines that cite nothing (Story 38.1) and of pre-cutoff
    ``resolution:`` lines that lack their verdict's evidence (Story 77.1) --
    never failed, carried on the OK finding's evidence. Each project is evaluated
    inside its own try/except: one project's unreadable Tier-3/tracked
    ledger must not discard another, ALREADY-COMPUTED project's real
    findings -- the same isolation discipline as ``_sharded_findings`` above,
    structured in from the first draft (Design Notes).

    The Tier-3-anonymous grandfather baseline (Story 7.3) is loaded ONCE
    here, before the per-project loop, mirroring ``_drift_findings``'s own
    shape (Design Notes): a missing/malformed baseline appends exactly ONE
    ``no-deferred-work-baseline`` finding and every project below is then
    passed ``baseline=None``, which skips its own Tier-3-anonymous check
    rather than guessing count 0."""
    # Doctor Story 83.6: the follow-up-review check reads the ticket tree, once for the whole store.
    findings: list[dict] = _followup_review_findings(target)
    grandfathered = 0
    resolution_grandfathered = 0
    # Doctor Story 83.7: one unit per initiative, its ledger and Tier-3 file from the store adapter; a target with no
    # store is `_gather_deferred_work`'s cannot-evaluate WARN (the follow-up check above has already said so).
    homes = _homes_or_none(target)
    if homes is None:
        return findings, grandfathered, resolution_grandfathered
    known_ids = tracked_ledger_entry_ids(target)
    baseline, baseline_finding = _load_deferred_work_baseline(target)
    if baseline_finding is not None:
        findings.append(baseline_finding)
    for home in homes:
        try:
            _check_project_deferred_work(target, home, findings, baseline)
            grandfathered += _check_project_verified_citations(target, home, findings)
            resolution_grandfathered += _check_project_resolution_citations(target, home, findings, known_ids)
        except Exception as exc:  # noqa: BLE001 -- one project's unreadable
            # ledger must not discard findings already appended for a
            # different project.
            findings.append(
                {
                    "kind": "deferred-work-unevaluable",
                    "project": home.name,
                    "id": "",
                    "detail": (f"{home.name}: could not be evaluated here — {exc.__class__.__name__}: {exc}"),
                    "warn": True,
                }
            )
    return findings, grandfathered, resolution_grandfathered


def _deferred_work_message(item: dict) -> str:
    """Human-readable message text per finding kind -- verbatim from the
    original's own ``main()`` print branches (plus the two Story 7.3
    branches, ``tier3-entry-unidentified``/``no-deferred-work-baseline``,
    which have no origin script to be verbatim from)."""
    kind = item["kind"]
    if kind == "no-tracked-ledger":
        return (
            f"{item['project']}: {item['tier3']} holds "
            f"{item['tier3_bytes'] / 1024:.0f} KB of deferred work and "
            f"{item['tracked']} does not exist — the WHOLE record is gitignored."
        )
    if kind == "ledger-entry-unstatused":
        return (
            f"{item['project']}/{item['id']}: no `status:` line in "
            f"{item['tracked']} — it cannot be counted as open or closed."
        )
    if kind == "ledger-entry-unidentified":
        return (
            f"{item['project']} {item['id']} of {item['tracked']}: an entry "
            f"with no `## DW-<scope>-<n>` heading — it cannot be cited, "
            f"deduped, or individually closed."
        )
    if kind == "tier3-entry-unidentified":
        return (
            f"{item['project']} {item['id']} of {item['tier3']}: an entry "
            f"with no `## DW-<scope>-<n>` heading, beyond the grandfathered "
            f"baseline count — it cannot be cited, deduped, or individually "
            f"closed."
        )
    if kind == "tier3-only-deferral":
        hint = ""
        if item.get("generic_id"):
            hint = (
                "  — a generic id: bmad-loop's own damping output. Rename it "
                "to the ledger's DW-<story>-<n> convention on promotion, or "
                "the next damped story collides with it."
            )
        return f"{item['project']}/{item['id']}: present in {item['tier3']} but NOT in {item['tracked']}{hint}"
    if kind == "spec-frontmatter-only-deferral":
        summary = item.get("summary", "")
        hint = f" — {summary!r}" if summary else ""
        return (
            f"{item['project']}/{item['form']} {item['id']}: deferred finding in "
            f"{item['tier3']} has no tracked twin in {item['tracked']}"
            f"{hint} — run `python scripts/deferred_work_intake.py --fix` "
            f"(Story 21.8 refuses deferrals with no resolvable repo path)"
        )
    if kind == "followup-review-uncarried":
        return (
            f"{item['project']}: plan {item['tier3']} reads `status: done` with "
            f"`followup_review_recommended: true` but {item['tracked']} carries no "
            f"`DW-` row whose `source_spec:` names it and whose `origin:` is "
            f"`dispatch-followup-review` or `review-budget-followup` — carry it "
            f"(a `DW-FRR-<story>` row via marshal's renderer) or run the follow-up "
            f"review, which leaves the flag `false`."
        )
    if kind == "verified-line-uncited":
        return (
            f"{item['project']}/{item['id']}: {item['uncited_lines']} `verified:` "
            f"line(s) dated {item['cutoff']} or later in {item['tracked']} cite "
            f"neither a `path:line` nor a backtick-quoted command with its exit "
            f"code — a verdict written from now on says what it read "
            f"(spec-deferred-work-resolution-sweep CAP-4)"
        )
    if kind == "resolution-line-uncited":
        return (
            f"{item['project']}/{item['id']}: the `resolution:` line at {item['tracked']}:{item['line']}, "
            f"dated {item['dated']} ({item['verdict']}), lacks {item['missing']} — a resolution written on "
            f"or after {item['cutoff']} carries the evidence its verdict needs (spec-pyforge-doctor CAP-29)"
        )
    if kind == "stale-deferred-work-baseline":
        return (
            f"{item['project']}: {item['baseline']} stamps "
            f"{item['stamped']} anonymous Tier-3 entries but {item['tier3']} "
            f"now holds {item['live']} — a stale-high stamp grandfathers "
            f"entries that are not there, and will grandfather the next "
            f"{item['stamped'] - item['live']} appended to that file. "
            f"Re-stamp with `python scripts/deferred_work_baseline.py "
            f"--write-baseline --project {item['project']}`."
        )
    if kind == "no-deferred-work-baseline":
        return item["detail"]
    return item.get("detail", f"{item['project']}: {kind}")


def gather_deferred_work(target: Path) -> tuple[Finding, ...]:
    """Judge whether every Tier-3 (gitignored) deferred-work id has a
    durable, tracked twin -- the library form of
    ``scripts/deferred_work_check.py``'s own ``main()``, minus the
    print/exit CLI surface. Every violation becomes one FAIL ``Finding``; no
    Tier-3 ledgers at all (or all fully promoted) degrades to a vacuous OK
    rather than raising.
    """
    return degrade_on_exception(Source.DEFERRED_WORK, "deferred-work", lambda: _gather_deferred_work(target))


def _gather_deferred_work(target: Path) -> tuple[Finding, ...]:
    raw, grandfathered, resolution_grandfathered = _deferred_work_findings(target)
    if not raw:
        # Never empty on a target with no planning store (not a monorepo root): the follow-up-review check reports
        # that store as one `deferred-work-unevaluable` WARN, so "every Tier-3 deferral has a tracked twin", a
        # true-but-vacuous claim about zero deferrals, is never said there (doctor Story 83.7).
        homes = _homes_or_none(target) or ()
        scanned = [home.name for home in homes if home.tier3 is not None and home.tier3.is_file()]
        message = "every Tier-3 deferral has a tracked twin"
        if grandfathered:
            message += f" ({grandfathered} pre-cutoff verified: lines cite nothing; grandfathered)"
        if resolution_grandfathered:
            message += (
                f" ({resolution_grandfathered} pre-cutoff resolution: lines lack their verdict's evidence;"
                f" grandfathered)"
            )
        return (
            Finding(
                source=Source.DEFERRED_WORK,
                check="deferred-work",
                status=DoctorStatus.OK,
                message=message,
                evidence={
                    "projects_scanned": len(scanned),
                    "grandfathered_uncited_verified_lines": grandfathered,
                    "grandfathered_uncited_resolution_lines": resolution_grandfathered,
                },
            ),
        )
    return tuple(
        Finding(
            source=Source.DEFERRED_WORK,
            check=item["kind"],
            status=DoctorStatus.WARN if item.get("warn") else DoctorStatus.FAIL,
            message=_deferred_work_message(item),
            evidence={k: v for k, v in item.items() if k not in ("kind", "warn")},
        )
        for item in raw
    )


# === Story 21.5: deferred-work ``source_spec`` resolution =====================
#
# The 2026-09-02 operator-directed mechanical re-verification stamped herald's
# ``DW-FU-15-1`` as "source_spec path absent at HEAD" even though the spec file
# is present at its project-relative path. These helpers centralise the
# project-root fallback so future mechanical passes never re-stamp ``still-open``
# on a resolver miss alone.


class SourceSpecResolutionStatus(StrEnum):
    """Outcome of resolving a ledger ``source_spec`` field at HEAD."""

    PRESENT = "present"
    ABSENT = "absent"
    TIER3 = "tier3"
    NOT_LOCATED = "not_located"


@dataclass(frozen=True)
class SourceSpecResolution:
    """Where a ``source_spec`` value resolved, and how."""

    status: SourceSpecResolutionStatus
    resolved_path: Path | None
    resolution_basis: str | None
    normalized: str


def _normalize_source_spec_path(raw: str) -> str:
    """Strip markdown/backticks from a ledger ``source_spec`` field value."""
    text = raw.strip()
    if not text:
        return ""
    span_match = _BACKTICK_SPAN_RE.search(text)
    if span_match:
        text = span_match.group(1).strip()
    elif "`" in text:
        text = text.strip("`").strip()
    return text.replace("\\", "/")


def resolve_source_spec(
    raw: str,
    *,
    repo_root: Path,
    project: str | None = None,
) -> SourceSpecResolution:
    """Resolve a deferred-work ``source_spec`` at HEAD.

    Tries the repo root first (paths already recorded as repo-relative, e.g.
    ``_bmad-output/projects/<slug>/planning-artifacts/specs/...``), then the
    owning project's directory (project-relative paths such as
    ``planning-artifacts/specs/...``). A resolver miss without project
    context is ``NOT_LOCATED``, not ``ABSENT`` -- a failed lookup is not
    evidence the spec file is missing (Story 21.5).
    """
    normalized = _normalize_source_spec_path(raw)
    if not normalized:
        return SourceSpecResolution(
            status=SourceSpecResolutionStatus.NOT_LOCATED,
            resolved_path=None,
            resolution_basis=None,
            normalized=normalized,
        )

    if store.tier3_folder_name() in normalized:
        return SourceSpecResolution(
            status=SourceSpecResolutionStatus.TIER3,
            resolved_path=None,
            resolution_basis=None,
            normalized=normalized,
        )

    repo_candidate = Path(normalized)
    if not repo_candidate.is_absolute():
        repo_candidate = repo_root / normalized
    if _is_file(repo_candidate):
        return SourceSpecResolution(
            status=SourceSpecResolutionStatus.PRESENT,
            resolved_path=repo_candidate.resolve(),
            resolution_basis="repo_root",
            normalized=normalized,
        )

    if project:
        project_candidate = repo_root / "_bmad-output" / "projects" / project / normalized
        if _is_file(project_candidate):
            return SourceSpecResolution(
                status=SourceSpecResolutionStatus.PRESENT,
                resolved_path=project_candidate.resolve(),
                resolution_basis="project_root",
                normalized=normalized,
            )
        return SourceSpecResolution(
            status=SourceSpecResolutionStatus.ABSENT,
            resolved_path=None,
            resolution_basis=None,
            normalized=normalized,
        )

    return SourceSpecResolution(
        status=SourceSpecResolutionStatus.NOT_LOCATED,
        resolved_path=None,
        resolution_basis=None,
        normalized=normalized,
    )


def source_spec_verdict_phrase(resolution: SourceSpecResolution) -> str:
    """Mechanical re-verification wording for a ``source_spec`` check."""
    if resolution.status is SourceSpecResolutionStatus.PRESENT:
        return "source_spec present"
    if resolution.status is SourceSpecResolutionStatus.TIER3:
        return "source_spec is Tier-3 (gitignored, not in clone)"
    if resolution.status is SourceSpecResolutionStatus.ABSENT:
        return "spec absent at HEAD"
    return "spec not located by this resolver"


def source_spec_mechanical_still_open_eligible(
    resolution: SourceSpecResolution,
) -> bool:
    """Whether a mechanical pass may map ledger status to ``still-open`` on
    the strength of the ``source_spec`` check alone."""
    return resolution.status is SourceSpecResolutionStatus.ABSENT


# === gather_due_for_verification ===============================================
#
# Epic 11/CAP-1 (Story 11.1). Tracked `deferred-work-ledger.md` entries are
# claims about code truth AT AUTHORING TIME; nothing previously batched
# "which entries have never been re-checked, or were re-checked too long
# ago" without hand-enumerating ~400+ entries across the fleet's 8 projects.
# This selector answers that, per project, mirroring `gather_deferred_work`'s
# shape end to end (Code Map) -- but it INFORMS rather than gates: status is
# always WARN, never FAIL (Boundaries), and every ID'd entry is considered
# regardless of its `status:` (closed/done entries are not exempt -- the
# 2026-07-30 precedent found regressions among them too).

#: Resolved (Design Notes): no fleet precedent judges "code-claim
#: re-verification cadence" directly (checked warden's
#: `DEFAULT_FEED_MAX_AGE_DAYS=7`, `DB_MAX_AGE_DAYS=7`,
#: `_REGISTRY_MAX_AGE_DAYS=180`, `waiver_default_expiry_days=14` -- none
#: fits) -- roughly double the closest human-judgment analog
#: (`waiver_default_expiry_days=14`), rounded to a full month, since
#: re-verifying 400+ entries fleet-wide is heavier than one waiver review.
#: A named constant so it can be retuned later without touching any call
#: site (review finding, patch: the prior comment's "double 14" read as
#: 28, not 30 -- corrected to "roughly double, rounded to a month").
DUE_FOR_VERIFICATION_STALENESS_DAYS = 30

_VERIFIED_RE = re.compile(r"^\s*verified:\s*(.+)$", re.M)


def _verification(path: Path) -> list[tuple[str, str | None]]:
    """``(id, raw_verified_text)`` for every ID'd entry in a tracked ledger --
    duplicates ``_entries()``'s own ~10-line boundary-walk shape rather than
    extracting a shared primitive from a function documented as "verbatim
    from the original" (Design Notes: `_entries()` stays untouched).
    ``raw_verified_text`` is the entry's own MOST RECENT ``verified:`` line,
    unparsed (``None`` when the entry carries no such line at all) -- date
    PARSING happens one layer up (`_parse_verified_date`), so a malformed
    date degrades to "never-verified" rather than raising here.

    Takes the LAST ``verified:`` line in the entry's span, not the first:
    reconciliation appends a fresh ``verified:`` line rather than replacing
    the old one (review finding, patch), so the first match would pin
    staleness to an entry's OLDEST re-check forever, even after a genuinely
    fresh re-verification landed right below it."""
    if not _is_file(path):
        return []
    text = path.read_text(encoding="utf-8", errors="replace")
    marks = [(m.start(), m.group(1)) for m in _ENTRY_RE.finditer(text)]
    out = []
    for i, (pos, ident) in enumerate(marks):
        end = marks[i + 1][0] if i + 1 < len(marks) else len(text)
        matches = list(_VERIFIED_RE.finditer(text[pos:end]))
        out.append((ident, matches[-1].group(1).strip() if matches else None))
    return out


def _parse_verified_date(raw: str) -> date | None:
    """The leading ``YYYY-MM-DD`` token of a raw ``verified:`` line's value,
    or ``None`` when it cannot be parsed as one -- a malformed date must fail
    toward re-checking ("never-verified"), never raise (I/O matrix).

    A date AFTER today is still returned here, not discarded: each caller
    (the due selector and the coverage sweep, DW-FU-11-1) needs it to name
    the future date in its own finding. What must never happen is
    SILENTLY reading it as fresh, which is the caller's branch to get right,
    not this one's."""
    token = raw.strip().split(maxsplit=1)[0] if raw.strip() else ""
    try:
        return date.fromisoformat(token)
    except ValueError:
        return None


# --- Story 38.1: a `verified:` line written from now on cites what it read ----
#
# CAP-29's success clause says every `verified:` line cites a `file:line` or a
# reproduced/measured fact, but 11.1 reads the line only for its DATE
# (`_parse_verified_date`). Re-verification passes wrote "still open" after the
# fix had landed (DW-FU-42-3-9, DW-FU-46-1-6) and checked the wrong file
# (DW-10-3-1) -- DW-OPS-2026-10-01-4. This section is the check that was
# missing; it joins `_deferred_work_findings`'s per-project loop (the
# deferred-work gather FAILs on it) and leaves 11.1's "due" selector alone.

#: The first date a `verified:` line must cite what it read. A module
#: constant, not a policy knob: lines dated BEFORE it are grandfathered and
#: never failed (no ledger line is rewritten). It is 2026-10-02, not the
#: story's landing day: measured 2026-10-01 over the eight tracked ledgers,
#: 937 `verified:` lines carry that date (the deferral burn-down's bulk pass)
#: and 374 of them cite nothing (measured with the shipped predicate), so a
#: 2026-10-01 cutoff would red `main`. The first day after the burn-down is
#: the earliest cutoff that does not.
VERIFIED_CITATION_CUTOFF = date(2026, 10, 2)

#: Extensionless filenames this grammar recognises as paths on their own
#: (DW-doctor-38-1-2). A CLOSED list on purpose: without an extension or a
#: `/`, nothing distinguishes a filename from an ordinary capitalised word,
#: so a bare `Note: 12` must not read as a citation. Add a name here only
#: when a ledger line really cites that file.
_EXTENSIONLESS_FILENAMES = (
    "CODEOWNERS",
    "Containerfile",  # at this repo's root (Story 41.1)
    "Dockerfile",
    "Justfile",
    "LICENSE",
    "Makefile",
    "NOTICE",
    "Procfile",
)

#: A citation anywhere in a `verified:` line's value: a path followed by
#: either `:<n>` / `:<n>-<m>` (a line or line range) or `::<symbol>` (an
#: anchor-style cite, the shape the ledgers already use for "this function
#: in this module" -- DW-doctor-38-1-2).
#:
#: A path is recognised three ways, because a citation's job is to be
#: followable and all three shapes are: it carries an EXTENSION that starts
#: with a letter (`chain.py`, so a version or an address -- `3.14:5`,
#: `127.0.0.1:8080` -- is not read as a file); or it is a DOTFILE
#: (`.gitignore:3`); or it contains a `/`, which proves it is a path whatever
#: its last segment looks like (`docs/MAP:3`). `_EXTENSIONLESS_FILENAMES`
#: covers the one remaining real shape, a bare `Makefile:12`.
#:
#: `(?<![\w.])` keeps a match from starting mid-word or mid-extension, while
#: a leading `./`, `../` or `.github/` is part of the path.
#:
#: KNOWN over-acceptance of the `/` alternative (found implementing Story
#: 41.1): slash-bearing PROSE followed by `:<n>` reads as a citation --
#: `Phase 2/3:1`, `and/or:1`, `N/A:1`. Nothing in the grammar distinguishes
#: those from `docs/MAP:3`, which is a real live citation style, so tightening
#: this needs a clause-boundary decision rather than a tighter character
#: class. Measured 2026-10-03: zero `verified:` lines in any tracked ledger
#: match any of these shapes. Tracked as DW-doctor-41-1-2, not fixed blind.
_VERIFIED_PATH_LINE_RE = re.compile(
    r"(?<![\w.])"
    r"(?:"
    r"[\w./-]*\w\.[A-Za-z][A-Za-z0-9]*"
    r"|\.[A-Za-z][\w-]*"
    r"|[\w.-]*/[\w./-]*[A-Za-z0-9_-]"
    r"|(?:" + "|".join(_EXTENSIONLESS_FILENAMES) + r")"
    r")"
    r"(?:::[A-Za-z_]\w*|:\d+(?:-\d+)?)"
)

#: A backtick-quoted command followed (within a short gap, so `` `cmd` -> exit
#: 0 `` and `` `cmd` (exit code 1) `` both count) by an exit code: `exit 0`,
#: `exits 2`, `exited 1`, `exited with 1`, `exited with code 1`, `exit code 1`,
#: `exit_code 1`, `exit status 0`, `exit=0` (any letter case; scoped `(?i:...)`
#: around the `exit` forms only), `rc=0` or `returncode 1` (both
#: case-sensitive). This is a PROXIMITY heuristic, not a proof that the code
#: belongs to the quoted command: the gap and the command span never cross a
#: backtick or a newline, and the exit token must sit within 24 characters of
#: a closing backtick, but nothing ties it to that span's command.
_VERIFIED_COMMAND_EXIT_RE = re.compile(
    r"`[^`\n]+`[^`\n]{0,24}?\b"
    r"(?:(?i:exit(?:ed\s+with(?:\s+code)?|ed|s)?(?:[ _-]?(?:code|status))?)|rc|returncode)"
    r"\b\s*[=:]?\s*\d+(?!\s+(?:retries|times|attempts|more)\b)"
)


def verified_line_cites(raw: str) -> bool:
    """Does a raw ``verified:`` value cite what it read -- a ``path:line``
    (``path:n-m``, ``path::symbol``) reference, or a backtick-quoted command
    followed by its exit code (Story 38.1)?

    PUBLIC, unlike its neighbours here (DW-doctor-38-1): this predicate is
    the rule, and ``scripts/apply_verification_verdicts.py`` -- the one
    sanctioned writer of a ``verified:`` line -- must refuse a line that
    this would FAIL. A writer that cannot see the rule writes lines the
    reader then reds, so the two share ONE definition rather than a copy
    that drifts. Everything else in this module stays private; a public
    name here is what makes "never a copy" possible across the
    read-only/mutation boundary."""
    return bool(_VERIFIED_PATH_LINE_RE.search(raw) or _VERIFIED_COMMAND_EXIT_RE.search(raw))


def _verified_citation_scan(path: Path) -> tuple[list[tuple[str, int]], int]:
    """``([(id, uncited_lines)], grandfathered)`` for a tracked ledger.

    EVERY ``verified:`` line in an entry is judged, not just the latest
    (``_verification``'s choice): reconciliation appends a fresh line rather
    than replacing the old one, so a bare post-cutoff line stays a bare line
    even once a cited one lands below it. A line dated on or after
    ``VERIFIED_CITATION_CUTOFF`` that cites nothing counts toward its entry's
    ``uncited_lines``; one dated BEFORE the cutoff that cites nothing is only
    counted in ``grandfathered`` (the OK finding's evidence), never failed. A
    line whose leading token is not a ``YYYY-MM-DD`` date is neither failed
    nor counted -- it already reads as never-verified in 11.1. Duplicates
    ``_verification()``'s boundary walk rather than extracting a shared
    primitive (that function stays untouched).

    The span BEFORE the first ``DW-`` heading is judged too, under the id
    ``(before the first entry)`` (found implementing Story 41.1): the
    walk used to start at the first mark, so a bare post-cutoff line written
    into a ledger's preamble -- or into a ledger with no entry headings at
    all -- was neither failed nor counted as grandfathered. It read as clean
    while the grandfather total under-reported it."""
    if not _is_file(path):
        return [], 0
    text = path.read_text(encoding="utf-8", errors="replace")
    marks = [(m.start(), m.group(1)) for m in _ENTRY_RE.finditer(text)]
    if not marks or marks[0][0] > 0:
        marks.insert(0, (0, "(before the first entry)"))
    uncited: list[tuple[str, int]] = []
    grandfathered = 0
    for i, (pos, ident) in enumerate(marks):
        end = marks[i + 1][0] if i + 1 < len(marks) else len(text)
        bare = 0
        for m in _VERIFIED_RE.finditer(text[pos:end]):
            raw = m.group(1).strip()
            verified_on = _parse_verified_date(raw)
            if verified_on is None or verified_line_cites(raw):
                continue
            if verified_on >= VERIFIED_CITATION_CUTOFF:
                bare += 1
            else:
                grandfathered += 1
        if bare:
            uncited.append((ident, bare))
    return uncited, grandfathered


def _check_project_verified_citations(target: Path, home: DeferredWorkHome, findings: list[dict]) -> int:
    """Append one ``verified-line-uncited`` finding per tracked-ledger entry
    of ``home`` that carries a post-cutoff ``verified:`` line citing nothing
    (Story 38.1); return the project's grandfathered (pre-cutoff, bare) line
    count for the OK finding's evidence."""
    tracked_path = home.tracked
    uncited, grandfathered = _verified_citation_scan(tracked_path)
    for entry_id, count in uncited:
        findings.append(
            {
                "kind": "verified-line-uncited",
                "project": home.name,
                "id": entry_id,
                "tracked": str(tracked_path.relative_to(target)),
                "uncited_lines": count,
                "cutoff": VERIFIED_CITATION_CUTOFF.isoformat(),
                "generic_id": False,
            }
        )
    return grandfathered


# --- Story 77.1: a `resolution:` line written from now on carries its verdict's evidence ----
#
# CAP-29, amended 2026-11-29. Story 38.1 holds a `verified:` line to a citation, but nothing read
# a `resolution:` line: the deferral burn-down of PR #2460 wrote 486 of them dated 2026-11-29, and
# 365 cite neither a path:line nor a commit. This section is the reader. Each verdict needs its own
# evidence (the gap analysis's section 3, item 1); a line dated before the cutoff is grandfathered
# and counted, never failed, the way Story 38.1 treats a `verified:` line.

#: The first date a `resolution:` line must carry its verdict's evidence: the day this check
#: landed. Every resolution line on `main` then is dated 2026-11-29 or earlier, and 365 of that
#: day's lines cite nothing, so a 2026-11-29 cutoff would red `main` at once. A module constant,
#: not a policy knob; moving it is a reviewed act (a unit test pins it).
RESOLUTION_CITATION_CUTOFF = date(2026, 11, 30)

#: The first day a `resolution:` line a branch writes must cite only what exists (Story 78.1, CAP-29 and CAP-102
#: amended 2026-11-30): `hunk-survival` judges a line its range writes when the line's own date, or the committer date
#: of the commit that wrote it, is on or after this day, and counts every other line as grandfathered. The day the
#: rule landed, a zero-padded ISO date compared as text; moving it is a reviewed act (a unit test pins it).
RESOLUTION_EVIDENCE_CUTOFF = "2026-12-01"

#: A `resolution:` field's first line, bulleted (`- resolution:`) or not, at any indent.
_RESOLUTION_START_RE = re.compile(r"^[ \t]*(?:-[ \t]+)?resolution:[ \t]*(.*)$")

#: A line that ends a `resolution:` value: a blank line, a heading, a bullet, or the next
#: `<key>:` field. Anything else is the value wrapping onto its next line.
_RESOLUTION_STOP_RE = re.compile(r"^\s*$|^#|^\s*-\s|^\s*[A-Za-z_][\w-]*:(?:\s|$)")

#: The leading date of a resolution value, and the separator after it (`— `, `, `, `: `).
_RESOLUTION_DATE_RE = re.compile(r"(\d{4}-\d{2}-\d{2})(?!\d)[\s—–,:;-]*")

#: The verdict that opens a resolution value after its date. `duplicate of` captures its target
#: id when it names one; a verdict that is none of these is held to one cited fact.
_RESOLUTION_VERDICT_RE = re.compile(
    r"(?P<verdict>already[ \t]+fixed|fixed|obsolete|duplicate[ \t]+of)\b"
    r"(?:[ \t]+(?P<target>DW-[A-Za-z0-9]+(?:-[A-Za-z0-9]+)*))?",
    re.I,
)
_RESOLUTION_WORD_RE = re.compile(r"[A-Za-z][\w-]*")

#: A commit SHA: 10 to 40 lower-case hex characters standing alone (not inside a longer hash, a
#: path or a word). An all-digit run of that length also reads as one; no ledger line cites such a
#: number otherwise.
_RESOLUTION_SHA_RE = re.compile(r"(?<![\w./-])[0-9a-f]{10,40}(?![\w/-])")

#: A test node, backticked: `` `tests/x.py::test_y` `` (any path, any `Class::` chain, a
#: parametrize id or a `*` after the name), `` `::test_y` ``, or a bare `` `test_y` ``. A test FILE
#: alone (`` `tests/x.py` ``, `` `test_x.py` ``) is not a node.
_RESOLUTION_TEST_NODE_RE = re.compile(r"`(?:[^`\n]*?::(?:[A-Za-z_]\w*::)*test_\w+[^`\n]*|test_\w+(?:\[[^\]`\n]*\])?)`")

_MISSING_WHERE = "a path:line or a commit SHA"
_MISSING_NODE = "a test node"
_MISSING_OBSOLETE = "a path:line, a commit SHA or a backticked command with its exit code"
_MISSING_TARGET = "an existing target row"
_MISSING_FACT = "one cited fact"


def _cites_where(text: str) -> bool:
    """A path:line (``path:n-m``, ``path::symbol``) or a commit SHA: where the fix or the fact is."""
    return bool(_VERIFIED_PATH_LINE_RE.search(text) or _RESOLUTION_SHA_RE.search(text))


def _cites_fact(text: str) -> bool:
    """One cited fact: a path:line, a commit SHA, a backticked command with its exit code, or a
    test node."""
    return bool(verified_line_cites(text) or _RESOLUTION_SHA_RE.search(text) or _RESOLUTION_TEST_NODE_RE.search(text))


def resolution_line_gap(value: str, known_ids: Set[str] | None) -> tuple[str, str] | None:
    """``(verdict, missing)`` when a ``resolution:`` value lacks the evidence its verdict needs,
    else ``None`` (Story 77.1). The date is not judged here; the caller applies the cutoff.

    - ``fixed`` (``fixed (test only)`` too): a path:line or a commit SHA, plus a test node. A test
      node names a ``path::symbol`` too, but it is not also the fix's location: the path:line or
      SHA is judged on the text with every test node taken out.
    - ``already fixed``: a path:line or a commit SHA.
    - ``obsolete``: a path:line, a commit SHA, or a backticked command with its exit code.
    - ``duplicate of DW-<id>``: the target heads an entry in ``known_ids``, plus one cited fact
      (``known_ids`` ``None``: the ids could not all be read, so the target is not judged).
    - any other verdict word: one cited fact (a path:line, a commit SHA, a command with its exit
      code, or a test node).

    PUBLIC for the reason ``verified_line_cites`` is: a writer of resolution lines must refuse a
    line this would FAIL, so the two share one definition. It reuses that predicate's own
    path:line and command patterns."""
    dated = _RESOLUTION_DATE_RE.match(value)
    body = value[dated.end() :] if dated else value
    verdict_match = _RESOLUTION_VERDICT_RE.match(body)
    if verdict_match is None:
        word = _RESOLUTION_WORD_RE.match(body)
        verdict = word.group(0).lower() if word else "(no verdict word)"
        return None if _cites_fact(body) else (verdict, _MISSING_FACT)
    kind = " ".join(verdict_match.group("verdict").lower().split())
    missing: list[str] = []
    if kind == "fixed":
        verdict = "fixed"
        if not _cites_where(_RESOLUTION_TEST_NODE_RE.sub(" ", body)):
            missing.append(_MISSING_WHERE)
        if not _RESOLUTION_TEST_NODE_RE.search(body):
            missing.append(_MISSING_NODE)
    elif kind == "already fixed":
        verdict = kind
        if not _cites_where(body):
            missing.append(_MISSING_WHERE)
    elif kind == "obsolete":
        verdict = kind
        if not (_cites_where(body) or _VERIFIED_COMMAND_EXIT_RE.search(body)):
            missing.append(_MISSING_OBSOLETE)
    else:
        target = verdict_match.group("target")
        verdict = f"duplicate of {target}" if target else "duplicate of"
        if target is None or (known_ids is not None and target not in known_ids):
            missing.append(_MISSING_TARGET)
        if not _cites_fact(body[verdict_match.end() :]):
            missing.append(_MISSING_FACT)
    return (verdict, ", and ".join(missing)) if missing else None


#: A URL: a scheme, `://`, then anything up to a space, a backtick, a quote or a closing bracket. A path citation
#: inside one is part of the URL, never a file of this repository (Story 78.1).
_RESOLUTION_URL_RE = re.compile(r"[A-Za-z][A-Za-z0-9+.-]*://[^\s`'\")\]>]+")

#: A host name as a path's first segment (`ghcr.io`, `github.com`): dotted labels ending in an alphabetic one.
_RESOLUTION_HOST_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9-]*(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}")


def resolution_line_citations(
    value: str, extensions: Set[str] | None = None, directories: Set[str] | None = None
) -> tuple[tuple[str, ...], tuple[str, ...], tuple[str, ...]]:
    """``(paths, nodes, shas)``: the citations of a ``resolution:`` value that ``hunk-survival`` resolves in head's
    tree (Story 78.1, CAP-29 and CAP-102 amended 2026-11-30), each in order and once.

    - ``paths``: each path with ``:n``, ``:n-m`` or ``::symbol`` that Story 77.1's pattern finds, read on the text
      with every test node taken out. Not a path citation: a token inside a URL (after ``://``, or starting
      ``//``); a token whose first segment is a host name (``ghcr.io/...``) and, when ``directories`` (the directory
      names head's tree carries) is given, names no tracked directory (``jaraco.classes/recipe.yaml:12`` is a path);
      and, when ``extensions`` (the file
      suffixes head's tree carries) is given, a token with no ``/`` whose suffix no tracked file carries (a dotted
      module name such as ``pyforge.doctor.sources.factory::gather``).
    - ``nodes``: each backticked test node, without its backticks, as 77.1's pattern finds it.
    - ``shas``: each commit SHA 77.1's pattern finds, but an all-digit token, which may be a run id.

    PUBLIC for the reason ``resolution_line_gap`` is: a writer of resolution lines and its reader share one
    definition of a citation, built on the same patterns."""
    nodes = tuple(dict.fromkeys(m.group(0)[1:-1] for m in _RESOLUTION_TEST_NODE_RE.finditer(value)))
    prose = _RESOLUTION_TEST_NODE_RE.sub(" ", value)
    urls = [m.span() for m in _RESOLUTION_URL_RE.finditer(prose)]
    paths: list[str] = []
    for m in _VERIFIED_PATH_LINE_RE.finditer(prose):
        token = m.group(0)
        if token.startswith("//") or any(start <= m.start() < end for start, end in urls):
            continue
        cited = re.split(r"::|:(?=\d)", token, maxsplit=1)[0]
        if "/" in cited:
            first = cited.split("/", 1)[0]
            if _RESOLUTION_HOST_RE.fullmatch(first) and (directories is None or first not in directories):
                continue
        elif extensions is not None:
            suffix = PurePosixPath(cited).suffix
            if suffix and suffix not in extensions:
                continue
        paths.append(token)
    shas = [sha for sha in _RESOLUTION_SHA_RE.findall(value) if not sha.isdigit()]
    return tuple(dict.fromkeys(paths)), nodes, tuple(dict.fromkeys(shas))


def tracked_ledger_entry_ids(target: Path) -> frozenset[str] | None:
    """Every ``DW-`` id that heads an entry in a project's tracked ledger under ``target``, fleet
    wide: a ``duplicate of`` resolution may name a row of another station's ledger (Story 77.1).

    ``None`` when any project's tracked ledger cannot be read: a target missing from a partial
    set may be in the unread ledger, so no target is judged, and that project's own scan reports
    the unreadable ledger (never a confident "no such row")."""
    ids: set[str] = set()
    try:
        homes = _homes_or_none(target)
        if homes is None:
            return frozenset()
        for home in homes:
            path = home.tracked
            if not _is_file(path):
                continue
            text = path.read_text(encoding="utf-8", errors="replace")
            ids.update(m.group(1) for m in _ENTRY_RE.finditer(text))
    except OSError:
        return None
    return frozenset(ids)


def _resolution_values(span: str, offset_line: int) -> Iterator[tuple[int, str]]:
    """``(line_number, value)`` for each ``resolution:`` field in ``span``, its wrapped
    continuation lines joined on a space. ``offset_line`` is the span's first line number."""
    lines = span.splitlines()
    i = 0
    while i < len(lines):
        start = _RESOLUTION_START_RE.match(lines[i])
        if start is None:
            i += 1
            continue
        parts = [start.group(1).strip()]
        j = i + 1
        while j < len(lines) and not _RESOLUTION_STOP_RE.match(lines[j]):
            parts.append(lines[j].strip())
            j += 1
        yield offset_line + i, " ".join(p for p in parts if p)
        i = j


def _resolution_citation_scan(
    path: Path, known_ids: frozenset[str] | None
) -> tuple[list[tuple[str, int, str, str, str]], int]:
    """``([(id, line, dated, verdict, missing)], grandfathered)`` for a tracked ledger.

    Every ``resolution:`` line of every entry is judged, and the span before the first ``DW-``
    heading too (under ``(before the first entry)``), as ``_verified_citation_scan`` does. A line
    whose value does not open with a ``YYYY-MM-DD`` date is neither failed nor counted: its date
    cannot be read, the way an undated ``verified:`` line is not judged."""
    if not _is_file(path):
        return [], 0
    text = path.read_text(encoding="utf-8", errors="replace")
    marks = [(m.start(), m.group(1)) for m in _ENTRY_RE.finditer(text)]
    if not marks or marks[0][0] > 0:
        marks.insert(0, (0, "(before the first entry)"))
    uncited: list[tuple[str, int, str, str, str]] = []
    grandfathered = 0
    for i, (pos, ident) in enumerate(marks):
        end = marks[i + 1][0] if i + 1 < len(marks) else len(text)
        for line_no, value in _resolution_values(text[pos:end], text.count("\n", 0, pos) + 1):
            dated = _RESOLUTION_DATE_RE.match(value)
            if dated is None:
                continue
            try:
                resolved_on = date.fromisoformat(dated.group(1))
            except ValueError:
                continue
            gap = resolution_line_gap(value, known_ids)
            if gap is None:
                continue
            if resolved_on >= RESOLUTION_CITATION_CUTOFF:
                uncited.append((ident, line_no, resolved_on.isoformat(), gap[0], gap[1]))
            else:
                grandfathered += 1
    return uncited, grandfathered


def _check_project_resolution_citations(
    target: Path, home: DeferredWorkHome, findings: list[dict], known_ids: frozenset[str] | None
) -> int:
    """Append one ``resolution-line-uncited`` finding per post-cutoff ``resolution:`` line of
    ``home``'s tracked ledger that lacks its verdict's evidence (Story 77.1); return the project's
    grandfathered (pre-cutoff, short) line count for the OK finding's evidence."""
    tracked_path = home.tracked
    uncited, grandfathered = _resolution_citation_scan(tracked_path, known_ids)
    for entry_id, line_no, dated, verdict, missing in uncited:
        findings.append(
            {
                "kind": "resolution-line-uncited",
                "project": home.name,
                "id": entry_id,
                "tracked": str(tracked_path.relative_to(target)),
                "line": line_no,
                "dated": dated,
                "verdict": verdict,
                "missing": missing,
                "cutoff": RESOLUTION_CITATION_CUTOFF.isoformat(),
                "generic_id": False,
            }
        )
    return grandfathered


# --- Story 11.2: churn-based cost filtering ------------------------------------
#
# A due entry is a claim about code truth AT AUTHORING TIME (module banner
# above); most of the ~400+ due entries fleet-wide name code that has not
# moved SINCE that claim was made, so the next story's (11.3) expensive
# mechanical/agent re-verification would be spending budget on entries
# nothing could have invalidated. This section computes -- but never acts
# on -- that signal: which due entries have zero git commits, anywhere in
# this repo, to any of their own ledger-cited code paths since the entry's
# churn window opened. It tags the SAME 11.1 finding with an ADDITIVE
# `skip_reason: "no-churn"` evidence key; it never adds, removes, or
# reshapes a Finding (Boundaries).

#: A backtick-quoted token that names a code path: a bare word (an id, a
#: flag, a function name) is ambiguous prose, but a `/` path separator or a
#: known file extension is not -- optionally followed by a `:<LINE>` locator
#: (`foo.py:10`), captured OUTSIDE the path group and discarded, since git
#: operates on files, never on lines within one. Matching only WITHIN
#: backticks (never bare prose) mirrors how every ledger entry already
#: cites code today. Candidates are then filtered by `_is_path_token`.
_PATH_TOKEN_RE = re.compile(r"`([\w][\w./-]*(?:\.[A-Za-z0-9]+|/[\w.-]+))(?::\d+)?`")

#: Trailing segments that mark a dotless-but-dotted token as a real FILE
#: rather than an attribute access. DERIVED, not invented: every one of
#: these was measured (2026-09-08) against all eight tracked ledgers as a
#: trailing segment that resolves to a real file, and the set is held
#: honest by `test_path_extensions_cover_every_cited_tracked_file`.
#:
#: This pattern used to accept ANY `.<alnum>` tail on the reasoning that
#: over-matching was "safe by design" -- a non-path simply fails to resolve
#: in `_churn_since` step 1 and falls back to "not skipped". Safe, but
#: measured useless: of 1,450 dotted-only tokens, 471 were attribute
#: accesses and version strings (`os.replace`, `Finding.path`,
#: `CurrencyEngine.run`, `0.73.0`, `github.com`), and the resulting
#: unresolvable candidates are why the churn filter skipped ZERO entries
#: across the fleet's first full sweep. Rejecting them up front is what
#: makes a "not skipped" verdict mean "this code moved" instead of "this
#: token was never a path".
#:
#: `db` and `jsonl` name real artifacts here (`conda_forge_atlas.db`,
#: `journal.jsonl`) that are gitignored runtime state rather than tracked
#: files, so the meta-test cannot see them; they are listed deliberately.
#: `csv`, `j2`, `mjs`, `patch` and `tpl` were added BY that meta-test on its
#: first run -- a hand-written list omits the rarest thing, which is the
#: whole reason the guard exists. It did so again for `gz`: a ledger row
#: cites `v7-governed.json.gz`, the tracked cutover-parity fixture of
#: `tests/fixtures/spec_surface_cutover/` (doctor Story 83.4), by its basename.
_PATH_EXTENSIONS = frozenset(
    {
        "bat",
        "cfg",
        "css",
        "csv",
        "db",
        "gz",
        "html",
        "ini",
        "j2",
        "js",
        "json",
        "jsonl",
        "lock",
        "md",
        "mjs",
        "parquet",
        "patch",
        "py",
        "sh",
        "sql",
        "toml",
        "tpl",
        "txt",
        "xml",
        "yaml",
        "yml",
    }
)


def _is_path_token(token: str) -> bool:
    """Does ``token`` name a file, rather than an attribute access?

    A `/` settles it outright -- no Python expression carries one. Without
    a slash, only a known file extension does; `pyforge.doctor.sources`
    and `Path.glob` are module and method paths that no `git log` can
    follow to a file.
    """
    if "/" in token:
        return True
    return token.rsplit(".", 1)[-1].lower() in _PATH_EXTENSIONS


#: Any physical line carrying a `source_spec:` field, bulleted (`-
#: source_spec: ...`) or plain (`source_spec: ...`) -- both shapes occur
#: live (`Tier3Shape`'s own docstring above). `_entry_named_paths` strips
#: these lines before extracting path tokens: `source_spec:` names WHERE
#: the entry came from, not the code under its claim, so a `.md` spec path
#: living there must never become a churn-check candidate (Boundaries).
_SOURCE_SPEC_LINE_RE = re.compile(r"^.*\bsource_spec:.*$", re.M)


def _entry_named_paths(path: Path) -> list[tuple[str, list[str]]]:
    """``(id, [paths])`` for every ID'd entry in a tracked ledger --
    duplicates ``_verification()``'s own boundary-walk shape rather than
    extracting a shared primitive (Design Notes: neither `_entries()` nor
    `_verification()` is touched by this story).

    ``paths`` are the entry's own body's `_PATH_TOKEN_RE` matches that
    `_is_path_token` accepts as naming a file (rather than an attribute
    access), in first-seen order with duplicates removed, computed AFTER
    stripping any
    `source_spec:` line from the body (`_SOURCE_SPEC_LINE_RE`) so that
    field's own path-shaped value is never a candidate. The strip removes
    the WHOLE physical line, not just the field's value (review finding:
    documented precisely, since the ledger format's one-field-per-line
    convention means no real entry co-locates a legitimate code citation
    on the same line as `source_spec:` -- narrowing the strip to just the
    value would add regex complexity for a case that does not occur)."""
    if not _is_file(path):
        return []
    text = path.read_text(encoding="utf-8", errors="replace")
    marks = [(m.start(), m.group(1)) for m in _ENTRY_RE.finditer(text)]
    out = []
    for i, (pos, ident) in enumerate(marks):
        end = marks[i + 1][0] if i + 1 < len(marks) else len(text)
        body = _SOURCE_SPEC_LINE_RE.sub("", text[pos:end])
        seen: list[str] = []
        for m in _PATH_TOKEN_RE.finditer(body):
            token = m.group(1)
            if token not in seen and _is_path_token(token):
                seen.append(token)
        out.append((ident, seen))
    return out


#: The ref ``_churn_since``/``_authored_date`` read history from
#: (DW-FU-11-2-2). A bare ``git log`` sees only what is reachable from the
#: CHECKED-OUT branch, so a change that landed on ``main`` but has not been
#: merged into the worktree the sweep runs from was invisible to ``--since``
#: and the entry was wrongly tagged ``skip_reason: no-churn`` -- a false
#: "nothing could have invalidated this claim" in the one direction that
#: silently retires a real finding. Every sweep here runs from a worktree
#: branched off ``origin/main``, so that remote-tracking ref is the honest
#: history; ``HEAD`` is the fallback when it does not exist (a fresh clone
#: with no remote, or a test fixture's bare ``git init``).
_CHURN_PREFERRED_REF = "refs/remotes/origin/main"


def _churn_ref(target: Path) -> str:
    """``refs/remotes/origin/main`` when it exists in ``target``, else
    ``HEAD`` -- resolved once per sweep by ``_ChurnCache`` below, never per
    entry."""
    try:
        run_git(target, ["rev-parse", "--verify", "--quiet", _CHURN_PREFERRED_REF])
    except CliBridgeError, UnicodeDecodeError:
        return "HEAD"
    return _CHURN_PREFERRED_REF


@dataclass
class _ChurnCache:
    """One sweep's memo of the git history reads ``_churn_since`` and
    ``_authored_date`` make (DW-FU-11-2).

    Both used to spawn a fresh ``git log`` per ledger entry with no sharing,
    so a commonly-cited path -- ``chain.py`` itself, ``pixi.toml`` -- cited
    by many due entries fleet-wide paid for one identical subprocess per
    citing entry, working directly against this filter's own stated
    cost-reduction purpose. Keyed by exactly what the answer depends on:
    ``(rel, since)`` for churn, ``(rel, entry_id)`` for authoring, and the
    ref once.

    Scoped to ONE sweep (constructed in ``_due_for_verification_findings``,
    discarded with it) rather than a module-level cache: Doctor's gathers are
    read-only but not immutable -- a long-lived process gathering twice would
    otherwise answer the second run from the first run's git state."""

    target: Path
    ref: str
    churn: dict[tuple[str, date], bool] = field(default_factory=dict)
    authored: dict[tuple[str, str], date | None] = field(default_factory=dict)

    @classmethod
    def for_target(cls, target: Path) -> _ChurnCache:
        return cls(target=target, ref=_churn_ref(target))


def _authored_date(target: Path, tracked_path: Path, entry_id: str, cache: _ChurnCache | None = None) -> date | None:
    """The date ``entry_id`` was first introduced into ``tracked_path``'s
    own git history -- the "since authoring" churn-window start for a
    never-verified entry, which carries no ``verified:`` date of its own.

    The ``-G`` pickaxe pattern anchors the id's right boundary with
    ``[^A-Za-z0-9-]`` (any character NOT in the id charset, ``_ENTRY_RE``'s
    own ``[A-Za-z0-9-]``) rather than searching for the bare id via ``-S``:
    verified live (Boundaries) that a plain substring search for a SHORTER
    id collides with any LONGER id sharing the same prefix (``DW-1-1-1`` is
    a left-anchor prefix of ``DW-1-1-10``) and silently returns the WRONG,
    earlier introduction date -- the longer id's own commit, not the
    entry's own. The id charset contains no regex metacharacters (Design
    Notes), so ``entry_id`` needs no escaping before interpolation.

    ``--reverse`` + first line gives the EARLIEST matching commit -- the
    entry's own introduction, not a later edit. ``--follow`` is a no-op
    unless git detects ``tracked_path`` was renamed somewhere in its
    history, in which case it lets the search see the pre-rename history
    too -- safe to always pass, and closes an otherwise-real gap: without
    it, a ledger rename would truncate the search to only post-rename
    history and could resolve too LATE a date, narrowing the churn window
    and masking real earlier churn (review finding, patch). Returns
    ``None`` -- never raises -- on any git failure, an empty match (the
    ledger was never committed, or genuinely has no commit whose diff
    introduced this id's literal text), or an unparseable date, so the
    caller fails toward "not skipped" (I/O matrix).

    ``cache`` memoizes the answer per ``(path, entry_id)`` and supplies the
    explicit history ref (DW-FU-11-2 / DW-FU-11-2-2); ``None`` resolves its
    own, which is what a direct unit-test call does."""
    rel = str(tracked_path.relative_to(target))
    cache = cache if cache is not None else _ChurnCache.for_target(target)
    key = (rel, entry_id)
    if key in cache.authored:
        return cache.authored[key]
    try:
        out = run_git(
            target,
            [
                "log",
                cache.ref,
                "--reverse",
                "--follow",
                "--format=%ad",
                "--date=short",
                "-G",
                f"{entry_id}[^A-Za-z0-9-]",
                "--",
                rel,
            ],
        )
    except CliBridgeError, UnicodeDecodeError:
        cache.authored[key] = None
        return None
    first = out.splitlines()[0].strip() if out.strip() else ""
    try:
        authored = date.fromisoformat(first) if first else None
    except ValueError:
        authored = None
    cache.authored[key] = authored
    return authored


def _churn_since(target: Path, rel_paths: list[str], since: date, cache: _ChurnCache | None = None) -> bool:
    """``True`` only when EVERY path in ``rel_paths`` is both tracked in
    this repo's history (step 1) and untouched since ``since`` (step 2) --
    the two-step algorithm the Boundaries section spells out, short-
    circuiting to ``False`` on the first disqualifying path so an entry
    citing several paths does not pay for git calls on the rest once one
    has already blocked the skip.

    Step 1, ``git log --oneline -1 -- <path>``: empty means the path has
    NO history in this repo at all -- a typo, an external package, or a
    cross-repo reference -- and must NOT read as churn-free (I/O matrix:
    "path never tracked here"). Step 2, ``git log --oneline -1 --since
    <date> -- <path>``: non-empty means at least one commit landed inside
    the window, i.e. the path DID change -- ``-1`` here too, since only
    existence-inside-the-window is asked, never the full matching set (a
    frequently-touched path would otherwise pay for git to enumerate every
    matching commit just to answer a yes/no question, working against the
    story's own cost-bound purpose -- review finding, patch).

    A ``run_git`` failure for ANY path -- ``CliBridgeError`` or
    ``UnicodeDecodeError`` -- degrades the WHOLE check to ``False`` (not
    churn-free), indistinguishable by design from a path with no tracked
    history, never raised past this function.

    Both reads name an explicit ref (``cache.ref``, DW-FU-11-2-2) instead of
    whatever branch happens to be checked out, and the PER-PATH answer is
    memoized per ``(path, since)`` (DW-FU-11-2), so one path cited by many
    due entries costs one pair of ``git log`` calls per sweep, not one pair
    per citing entry. The memo is per path, not per path LIST, so entries
    citing overlapping sets share every path they have in common.
    ``cache=None`` resolves a fresh one, which is what a direct unit-test
    call does."""
    cache = cache if cache is not None else _ChurnCache.for_target(target)
    for rel in rel_paths:
        key = (rel, since)
        if key in cache.churn:
            if not cache.churn[key]:
                return False
            continue
        cache.churn[key] = _path_churn_free(target, rel, since, cache.ref)
        if not cache.churn[key]:
            return False
    return True


def _path_churn_free(target: Path, rel: str, since: date, ref: str) -> bool:
    """One path's half of ``_churn_since``'s two-step test -- split out so
    the memo above has exactly one value to store per ``(path, since)``."""
    try:
        tracked = run_git(target, ["log", ref, "--oneline", "-1", "--", rel])
    except CliBridgeError, UnicodeDecodeError:
        return False
    if not tracked.strip():
        return False
    try:
        since_out = run_git(
            target,
            [
                "log",
                ref,
                "--oneline",
                "-1",
                "--since",
                since.isoformat(),
                "--",
                rel,
            ],
        )
    except CliBridgeError, UnicodeDecodeError:
        return False
    return not since_out.strip()


def _attach_churn_skip(
    target: Path,
    item: dict,
    paths: list[str],
    since: date | None,
    cache: _ChurnCache | None = None,
) -> None:
    """Mutate ``item`` IN PLACE, adding ``skip_reason``/
    ``churn_checked_paths`` when every one of ``paths`` is confirmed
    churn-free since ``since`` -- ADDITIVE only, ``item`` is otherwise left
    exactly as 11.1 built it (Boundaries: the SAME finding, never a new or
    removed one).

    ``since is None`` (an unresolvable never-verified authoring date) or
    ``not paths`` (nothing extractable) both fail toward "not skipped"
    WITHOUT attempting a git call at all -- the zero-path and unresolvable-
    date I/O matrix rows, and a real cost saving: most due entries cite no
    path at all, and every avoided git call matters at ~400+ entries
    fleet-wide.

    Any OTHER exception here -- a hiccup this function's own callees did
    not already catch internally -- still degrades to "not skipped" for
    THIS entry alone: it must never propagate to the project-level
    try/except in ``_due_for_verification_findings``, which exists to
    isolate a whole project's unreadable LEDGER, not a routine per-entry
    git-call failure (Boundaries)."""
    if since is None or not paths:
        return
    try:
        churn_free = _churn_since(target, paths, since, cache)
    except Exception:  # noqa: BLE001 -- see docstring: isolate per-entry.
        return
    if churn_free:
        item["skip_reason"] = "no-churn"
        item["churn_checked_paths"] = list(paths)


# --- Story 11.3: mechanical verification of grep-recomputable claims ----------
#
# Story 11.2's churn filter leaves genuinely due entries -- but every one
# still costs a human/agent read, even when the entry's own claim is a fact
# a grep can recompute deterministically today. This section recognizes ONE
# such claim shape -- a backtick-quoted bare identifier claimed "unused" (or
# a synonym) -- and mechanically recomputes its live call-site count,
# tagging the SAME 11.1/11.2 finding with `mechanical_verdict`: "still-open"
# (count still 0) or "escalate" (count now nonzero, Story 11.4's agent
# judges why). Never `"resolved"` -- this story's own vocabulary never
# asserts a positive resolution (Boundaries).

#: A backtick-quoted BARE identifier -- no dot, no slash, so it never
#: collides with `_PATH_TOKEN_RE`'s own dotted/path-shaped matches -- followed,
#: within 80 characters with no intervening backtick, by an "unused"-family
#: phrase. The identifier group requires the closing backtick to immediately
#: follow the identifier chars, so a dotted symbol (`` `Foo.bar` ``) never
#: matches at all: the first char after the identifier's word-chars must be
#: a backtick, and no backtick is ever immediately adjacent to a dotted
#: symbol's own trailing segment (Boundaries: "Never recognize a DOTTED
#: symbol").
_UNUSED_CLAIM_RE = re.compile(
    r"`([A-Za-z_][A-Za-z0-9_]*)`[^`]{0,80}?"
    r"\b(?:unused|unreferenced|never called|no callers|has no callers|dead code)\b",
    re.IGNORECASE,
)


def _entry_unused_symbol_claims(path: Path) -> list[tuple[str, str | None]]:
    """``(id, symbol)`` for every ID'd entry in a tracked ledger -- ``symbol``
    is the bare identifier the entry claims is unused, or ``None`` when the
    entry's body carries no recognizable claim of that shape. Duplicates
    ``_verification()``'s own boundary-walk shape rather than extracting a
    shared primitive (Design Notes: neither ``_entries()`` nor
    ``_verification()`` is touched by this story).

    DW-FU-11-3-2: the symbol is read from ALL of an entry's matches, not
    ``search()``'s FIRST in document order, and an entry whose matches
    DISAGREE yields ``None``.

    Because ``_UNUSED_CLAIM_RE``'s own gap class is ``[^`]{0,80}?``, each
    individual match already binds a phrase to its nearest PRECEDING
    backticked identifier -- no backtick can sit between them. What
    ``search()`` got wrong was choosing among an entry's several phrase
    occurrences: the row's own example, "`` `_helper` `` unused? No,
    actually `` `_foo` `` is unused.", yields two matches, and the first
    names ``_helper`` -- the subject that sentence explicitly rejects.
    Picking by smallest gap does not fix it either (``_helper`` sits one
    character from its phrase, ``_foo`` four from its own), and "take the
    last" is a guess about prose order, not a reading of it.

    So when an entry's matches name two different identifiers, this
    mechanism does not know which the entry meant, and says so by returning
    ``None``: that entry gets no ``mechanical_verdict`` and stays fully due
    for a human read. This is the same "an honest unevaluable beats a
    confident wrong answer" rule the rest of this module applies, and it is
    what makes the claim never name the WRONG subject. Live, no entry's
    matches disagree (measured over all eight tracked ledgers: five entries
    carry a claim, one has two matches and both name the same symbol), so
    this costs no verdict anything is relying on today."""
    if not _is_file(path):
        return []
    text = path.read_text(encoding="utf-8", errors="replace")
    marks = [(m.start(), m.group(1)) for m in _ENTRY_RE.finditer(text)]
    out = []
    for i, (pos, ident) in enumerate(marks):
        end = marks[i + 1][0] if i + 1 < len(marks) else len(text)
        claimed = {m.group(1) for m in _UNUSED_CLAIM_RE.finditer(text[pos:end])}
        out.append((ident, claimed.pop() if len(claimed) == 1 else None))
    return out


#: The symbol's own declaration line -- ``async def``, ``def``, or ``class``.
#: A declaration is not a call site (Boundaries: "call sites means usages,
#: not the declaration"); ``async def`` is included alongside ``def`` since
#: an unused async function is exactly as valid an "unused function" claim
#: as a sync one (review finding, patch: the original pattern only matched
#: bare ``def``/``class``, so an async function's own declaration line was
#: miscounted as a live call site, permanently forcing `escalate` even when
#: genuinely dead).
_DECLARATION_RE_TEMPLATE = r"^\s*(?:async\s+def|def|class)\s+{}\b"


#: A line whose content is a COMMENT or a bare docstring/string line, not
#: code -- a textual mention of a symbol, never a call (DW-FU-11-3). Matched
#: against the line's own content as `git grep` returns it: a `#` comment
#: line in any of the repo's line-comment languages, a `//` or `*` line
#: (JS/TS, C, a block-comment continuation), or a line that opens or
#: continues a triple-quoted string. Deliberately a LINE-shape test, not a
#: language parse: a trailing comment after real code (`foo()  # see _bar`)
#: still counts, because the line does contain a call.
_PROSE_LINE_RE = re.compile(r"^\s*(?:#|//|\*(?=\s|/|$)|\"\"\"|'''|<!--|--\s)")


def _symbol_search_scope(cited_paths: list[str]) -> list[str]:
    """The ``git grep`` pathspecs that scope a symbol search to the PACKAGE
    of an entry's own cited paths (DW-FU-11-3), or ``[]`` when the entry
    cites nothing usable and the whole repo is the only honest scope.

    An unscoped whole-repo search attributed any whole-word textual
    occurrence of a short, generic name (``_run``, ``_helper``, ``_probe``)
    to whichever entry happened to claim it, so two unrelated functions
    sharing one name counted each other's usages. The entry already names
    where its own code lives; the package root of those paths is the
    narrowest scope that cannot exclude a real call site within the same
    package.

    The package root is the first three segments of a
    ``src/shared/packages/<pkg>/`` path and the first two of anything else
    (``scripts/x.py`` -> ``scripts``, ``src/platform/...`` -> ``src/platform``),
    so an entry citing one station's module searches that station, not the
    fleet. A cited path at the repo root (``pixi.toml``) yields no scope of
    its own and is skipped -- it would otherwise widen the search back to
    everything."""
    scopes: list[str] = []
    for rel in cited_paths:
        parts = PurePosixPath(rel).parts
        if len(parts) < 2:
            continue
        depth = 4 if parts[:3] == ("src", "shared", "packages") else 2
        root = "/".join(parts[:depth])
        if root not in scopes:
            scopes.append(root)
    return [f"{root}/**" for root in scopes]


def _call_site_count(target: Path, symbol: str, cited_paths: list[str] | None = None) -> tuple[int, bool] | None:
    """``(call_sites, has_declaration)`` for ``symbol`` across the repo --
    ``git grep -z -n -w -I --untracked --no-exclude-standard -- <symbol>``
    (whole-word, binary-excluded, including not-yet-committed
    files) via ``run_git``, with ``ok_exit_codes={0, 1}`` since git grep's
    exit code 1 ("no matches") is the expected, common "still-open" outcome
    here, never an error (Boundaries).

    Every ``**/deferred-work-ledger.md`` (any project, any depth) is
    EXCLUDED from the search via a git pathspec (review finding, patch: a
    tracked ledger is committed prose, and an entry's own claim text
    backtick-cites the very symbol it is claiming is unused -- e.g. "Claim:
    `` `_foo` `` is unused" -- so without this exclusion the entry's own
    citation of itself was counted as a live call site, making
    ``still-open`` unreachable for almost any real, committed claim; verified
    empirically against a real ``git init`` fixture with a committed ledger).
    Ledger prose is never code, in any project, so the exclusion is global,
    not scoped to the current project's own ledger alone.

    ``--untracked`` (review finding, patch): without it, a symbol wired up
    in a freshly-created, not-yet-``git add``-ed file was invisible to the
    search, so a genuinely-now-used symbol could mechanically report
    ``still-open`` -- the one outcome this story's own vocabulary must never
    produce as a false confirm. ``--no-exclude-standard`` (follow-up review
    finding, patch): ``--untracked`` alone still honors ``.gitignore`` --
    verified empirically that a symbol referenced only from a new, untracked
    file under a gitignored directory was still invisible without this flag,
    reopening the exact false-``still-open`` gap ``--untracked`` was added to
    close.

    ``has_declaration`` is ``True`` only when at least one matched line is
    the symbol's own declaration (``_DECLARATION_RE_TEMPLATE``); those lines
    are excluded from ``call_sites``, except for any FURTHER occurrence of
    the symbol on that same line (follow-up review finding, patch: a
    single-line recursive declaration, e.g. ``def _foo(x): return
    _foo(x - 1)``, is one matched line that is both the declaration AND a
    genuine self-call -- excluding the whole line undercounted that call;
    verified empirically). The caller uses ``has_declaration`` to require a
    real, found function/class before asserting any verdict (Boundaries) --
    a bare identifier that resolves to no declaration at all (e.g. a
    variable/constant, or a typo) is not confidently "an unused function"
    and must not get a mechanical verdict.

    Returns ``None`` -- never raises -- on any OTHER git failure, so the
    caller degrades THIS entry's check to "not evaluated" (I/O matrix: "git
    grep hard failure").

    2026-08-30 fix: ``--no-exclude-standard`` (see docstring above for why
    it's needed) also un-ignores every huge, never-first-party-source
    directory ``.gitignore`` normally hides -- measured live: ``.pixi/``
    alone is 32GB, and a single call with no further exclusion did not
    return within 4 minutes (a fleet with ~10 mechanical-verdict-eligible
    entries would then need 40+ minutes just for this one check, well past
    ``fleet_picture.py``'s 90s subprocess budget -- exactly the "could not
    check verification staleness" degrade users were seeing). Excludes
    ``env_hygiene.py``'s own ``_PRUNED_DIR_NAMES`` (the SAME curated,
    battle-tested "never holds first-party source" list the discovery-walk
    pruning already trusts, not a second independently-maintained list) via
    additional pathspecs, so the untracked-file recall `--no-exclude-standard`
    exists for is preserved everywhere EXCEPT these known-huge vendor/cache/
    worktree trees.

    ``cited_paths`` (DW-FU-11-3) scopes the search to the package of the
    entry's own cited paths -- see ``_symbol_search_scope``. ``None`` or an
    empty list searches the whole repo, as before, because an entry that
    names no path gives nothing to narrow to.

    Comment and bare docstring lines are not counted (``_PROSE_LINE_RE``,
    DW-FU-11-3): ``-w`` matches any whole-word textual occurrence, so a
    comment or a docstring MENTIONING the symbol inflated the live count and
    pushed a genuinely dead symbol to ``escalate`` -- the one direction that
    costs an agent read for nothing.

    ``-z`` makes git emit ``<path>NUL<lineno>NUL<content>`` per record
    (verified against this repo's own git), so the path and the line number
    are split on NUL rather than by the two chained ``partition(":")`` calls
    this used to do (DW-FU-11-3-3). Those mis-split any matched path that
    itself contains a colon -- one tracked path here does
    (``docs/intake/gists/.../BMAD-METHOD SPEC: Enterprise Monorepo....md``)
    -- shifting the line's CONTENT into the line-number field, so the
    declaration regex could not recognise a real ``def``/``class`` line in
    such a file. Records stay newline-separated; a line's own content never
    contains one."""
    prune_pathspecs = [f":(exclude,glob)**/{name}/**" for name in sorted(_PRUNED_DIR_NAMES)]
    try:
        out = run_git(
            target,
            [
                "grep",
                "-z",
                "-n",
                "-w",
                "-I",
                "--untracked",
                "--no-exclude-standard",
                "--",
                symbol,
                *_symbol_search_scope(cited_paths or []),
                ":(exclude,glob)**/deferred-work-ledger.md",
                *prune_pathspecs,
            ],
            ok_exit_codes=frozenset({0, 1}),
        )
    except CliBridgeError, UnicodeDecodeError:
        return None
    decl_re = re.compile(_DECLARATION_RE_TEMPLATE.format(re.escape(symbol)))
    escaped = re.escape(symbol)
    symbol_re = re.compile(rf"\b{escaped}\b")
    count = 0
    has_declaration = False
    for record in out.split("\n"):
        if not record:
            continue
        _, _, rest = record.partition("\0")
        _, _, content = rest.partition("\0")
        if decl_re.match(content):
            has_declaration = True
            count += len(symbol_re.findall(content)) - 1
            continue
        if _PROSE_LINE_RE.match(content):
            continue
        count += 1
    return count, has_declaration


def _attach_mechanical_verdict(
    target: Path,
    item: dict,
    symbol: str | None,
    cited_paths: list[str] | None = None,
) -> None:
    """Mutate ``item`` IN PLACE, adding ``mechanical_verdict``/
    ``mechanical_symbol``/``mechanical_call_sites`` when ``symbol`` names a
    recognized claim, its live call-site count is resolvable, AND a real
    declaration for it was found -- ADDITIVE only, mirroring
    ``_attach_churn_skip``'s own shape (Design Notes: same flat-key style as
    ``skip_reason``/``churn_checked_paths``).

    ``symbol is None`` (no recognizable claim) returns without attempting a
    git call at all -- the "no recognizable claim" I/O matrix row. A
    ``_call_site_count`` failure (``None``) also leaves ``item`` untouched --
    isolated exactly like ``_churn_since``'s own per-path degradation
    (Boundaries), never raising past this function. ``has_declaration is
    False`` (review finding, patch: the symbol never resolved to a real
    ``def``/``class``/``async def`` anywhere -- e.g. it names a variable or
    constant, whose "declaration" is an assignment this function does not
    attempt to recognize) also leaves ``item`` untouched: this story
    mechanically checks "an unused function" claims specifically (the
    epic AC's own framing), not any bare identifier, so a claim that cannot
    be confirmed as being about a real function/class is left for Story
    11.4's agent rather than risk a variable's own assignment line being
    miscounted as a call site.

    ``cited_paths`` are the entry's OWN cited paths, forwarded so the search
    is scoped to their package rather than the whole repo (DW-FU-11-3)."""
    if symbol is None:
        return
    try:
        result = _call_site_count(target, symbol, cited_paths)
    except Exception:  # noqa: BLE001 -- see docstring: isolate per-entry.
        return
    if result is None:
        return
    count, has_declaration = result
    if not has_declaration:
        return
    item["mechanical_verdict"] = "still-open" if count == 0 else "escalate"
    item["mechanical_symbol"] = symbol
    item["mechanical_call_sites"] = count


# --- Story 11.5: verification reaches across project boundaries ---------------
#
# A due entry in project A can genuinely be fixed by a commit in project B
# (the real `atlas DW-I5-1` case: an atlas ledger entry resolved in marshal's
# `core/policy.py`) -- nothing before this story told a verifying agent to
# look beyond the owning project's own tree, and there was no discoverable,
# machine-readable map of sibling project code roots, only tribal knowledge
# (`_bmad-output/projects/<slug>/` <-> `src/shared/packages/<slug>/` by
# directory-name convention). This section adds ONE small, pure, read-only
# helper that resolves that map, and surfaces it as a new, ADDITIVE
# `other_project_roots` evidence key on every `due-for-verification` item --
# never a new finding, never a changed message/shape for any case that
# doesn't touch this key (Boundaries).


def _known_project_code_roots(target: Path) -> dict[str, str]:
    """``{slug: relative_code_root}`` for every project directory under
    ``target/_bmad-output/projects/`` that has a matching
    ``target/src/shared/packages/<slug>/`` directory -- mirrors
    ``apply_verification_verdicts.py``'s own ``_known_projects()`` precedent
    of discovering the real project set from the filesystem, extended here to
    additionally resolve each project's own CODE root by the same
    directory-name convention every fleet project already follows.

    A project slug with no matching code-root directory is SILENTLY OMITTED
    from the returned map -- never guessed, never included with an empty or
    fabricated path (Boundaries: "degrade to omitting it, never guess or
    hallucinate a path"; I/O matrix: "Project with no code root"). ``target``
    not being a monorepo root at all (no ``_bmad-output/projects/``) degrades
    to ``{}`` -- the same vacuous-degrade shape
    ``_due_for_verification_findings``'s own guard already uses one layer up
    (I/O matrix: "Unreadable/missing `_bmad-output/projects/`").

    A single project isolated in a per-project ``try/except`` (review
    finding, patch): this function recomputes the WHOLE map fresh on every
    project's own turn through ``_check_project_due_for_verification`` (see
    that function's own docstring for why), so an unguarded probe that
    raised on ONE broken sibling -- a permission-denied
    ``src/shared/packages/<slug>/`` ancestor, or a ``_bmad-output/projects/``
    entry that is a symlink resolving outside ``target`` (``relative_to``
    raises ``ValueError`` for that case) -- would abort evaluation of EVERY
    project's own turn, not just the broken one, because the caller's own
    per-project isolation ``try/except`` (``_due_for_verification_findings``)
    has no way to tell "this project's own ledger is fine, a SIBLING's
    directory is broken" apart from "this project's own ledger is broken".
    Mirrors ``_collect_dreams``'s own per-unit ``try/except OSError`` shape
    (this module's established convention for exactly this class of
    problem), extended to ``ValueError`` for the symlink-escape case.

    Filesystem reads only -- no ``git`` call, and no import of any station
    package -- pure and read-only by construction, mirroring this module's
    own independence rationale in its header docstring (Boundaries)."""
    homes = _homes_or_none(target)  # doctor Story 83.7: the projects are the initiatives the store holds
    if homes is None:
        return {}
    roots: dict[str, str] = {}
    for home in homes:
        code_root = target / "src" / "shared" / "packages" / home.name
        try:
            if _is_dir(code_root):
                roots[home.name] = str(code_root.relative_to(target))
        except OSError, ValueError:
            # Per-sibling isolation is the point (docstring above); one
            # broken sibling must never poison every other project's own
            # turn.
            continue
    return roots


def _check_project_due_for_verification(
    target: Path,
    home: DeferredWorkHome,
    findings: list[dict],
    today: date,
    *,
    cache: _ChurnCache | None = None,
) -> None:
    """Append one project's due-for-verification findings to the CALLER's
    ``findings`` list -- mirrors ``_check_project_deferred_work``'s own
    per-project shape (Design Notes/Code Map); one project's unreadable
    ledger is isolated by this function's own CALLER, not here.

    Story 11.2: each finding this appends is additionally offered to
    ``_attach_churn_skip``, using the SAME already-parsed ``verified:``
    date as the churn window's start for a stale entry, or
    ``_authored_date``'s proxy for a never-verified one -- computed only
    when the entry has at least one extracted path, so an entry with
    nothing to check never pays for a git call it cannot use.

    Story 11.3: a finding that did NOT get 11.2's ``skip_reason: "no-churn"``
    (i.e. it survives the churn filter) is additionally offered to
    ``_attach_mechanical_verdict`` with its own ``_entry_unused_symbol_claims``
    result -- a churn-skipped entry is never evaluated (Boundaries: "same
    cost-bound purpose CAP-2 established").

    Story 11.5: every ``due-for-verification`` item this appends additionally
    carries ``other_project_roots`` -- ``_known_project_code_roots(target)``'s
    map minus this project's own ``home.name`` entry. Computed via ``target``
    (already a parameter here) rather than accepted as a NEW parameter of its
    own: this function's call signature is exercised by a monkeypatch in
    ``test_one_unevaluable_project_does_not_hide_another_projects_real_finding``
    that replaces it with a fixed-arity stand-in -- adding a parameter at the
    call site in ``_due_for_verification_findings`` would break that ALREADY-
    PASSING isolation test even with a keyword-optional default, since the
    stand-in accepts no extra argument at all (Boundaries: "no regression in
    ... existing ~48 tests"). Recomputing per project is a handful of cheap
    directory stats, not a per-entry cost, so nothing here pays per-entry for
    it (Design Notes).

    Each item gets its OWN ``dict(other_roots)`` copy below, not the shared
    ``other_roots`` reference (review finding, patch): ``Finding``'s own
    ``__post_init__`` shallow-copies ``evidence``, which protects the TOP
    level dict but not a nested mutable value inside it -- without this
    per-item copy, every finding this project produces (and the caller's own
    ``raw`` list) would alias the SAME ``other_project_roots`` dict object,
    so an in-place edit of one finding's evidence would silently corrupt
    every sibling finding's evidence too.

    Paired with ``zip``, POSITIONALLY, not via an id-keyed dict: ``_verification()``,
    ``_entry_named_paths()``, and ``_entry_unused_symbol_claims()`` all walk the
    SAME ``_ENTRY_RE`` marks over the SAME file text, so they produce entries in
    identical order and count -- but a ledger with a duplicate (malformed,
    invariant-violating) id would silently collapse to one dict entry,
    pairing an EARLIER duplicate's finding with a LATER duplicate's paths
    (review finding, patch). Positional pairing is correct regardless of
    whether ids repeat.

    DW-FU-11-2: ``cache`` is the sweep-wide git-history memo -- keyword-only
    so the four positional parameters stay the whole calling contract, and
    defaulted so calling this helper directly (every unit test here does)
    still works and simply gets a cache of its own."""
    cache = cache if cache is not None else _ChurnCache.for_target(target)
    tracked_path = home.tracked
    other_roots = {slug: root for slug, root in _known_project_code_roots(target).items() if slug != home.name}
    paths_by_entry = _entry_named_paths(tracked_path)
    claims_by_entry = _entry_unused_symbol_claims(tracked_path)
    for (entry_id, raw_verified), (_, paths), (_, symbol) in zip(
        _verification(tracked_path),
        paths_by_entry,
        claims_by_entry,
        strict=True,
    ):
        parsed = _parse_verified_date(raw_verified) if raw_verified else None
        if parsed is None or parsed > today:
            # DW-FU-11-1: a `verified:` line dated after today -- a typo'd
            # year (`2126-07-15` for `2026-07-15`) is the live shape --
            # parses cleanly and yields a large NEGATIVE `days_stale`, so the
            # entry read as permanently fresh and was silently exempt from
            # ever being selected again: exactly the class of gap this epic
            # exists to catch. It is due, like a never-verified entry, and
            # its `reason` names the defect instead of hiding it inside the
            # never-verified bucket.
            item = {
                "kind": "due-for-verification",
                "reason": "verified-date-in-future" if parsed else "never-verified",
                "project": home.name,
                "id": entry_id,
                "tracked": str(tracked_path.relative_to(target)),
                "other_project_roots": dict(other_roots),
            }
            if parsed:
                item["verified_on"] = parsed.isoformat()
                item["today"] = today.isoformat()
            # The churn window cannot open at a date that has not happened;
            # fall back to the authoring proxy, as for a never-verified entry.
            since = _authored_date(target, tracked_path, entry_id, cache) if paths else None
            _attach_churn_skip(target, item, paths, since, cache)
            if item.get("skip_reason") != "no-churn":
                _attach_mechanical_verdict(target, item, symbol, paths)
            findings.append(item)
            continue
        days_stale = (today - parsed).days
        if days_stale > DUE_FOR_VERIFICATION_STALENESS_DAYS:
            item = {
                "kind": "due-for-verification",
                "reason": "stale",
                "project": home.name,
                "id": entry_id,
                "tracked": str(tracked_path.relative_to(target)),
                "days_stale": days_stale,
                "other_project_roots": other_roots,
            }
            _attach_churn_skip(target, item, paths, parsed, cache)
            if item.get("skip_reason") != "no-churn":
                _attach_mechanical_verdict(target, item, symbol, paths)
            findings.append(item)


# --- Story 11.6: near-duplicate entries surface as one defect class -----------
#
# The real 2026-07-30 campaign found ONE root defect (`bmad-ui` losing its
# local `./build_artifacts` channel) independently hit and fixed three
# separate times across three different projects' tracked ledgers -- two of
# the three entries still read `open`, because nothing connected them; each
# sat alone as an unremarkable, independent, low-priority "already fixed?"
# line. Stories 11.1-11.5 already select, filter, and verify due entries ONE
# AT A TIME; this section adds a read-only POST-PROCESSING pass over the
# already-gathered `due-for-verification` items, correlating entries in
# DIFFERENT projects that name the same backtick-quoted code path/symbol
# token, or carry normalized-identical claim text, into one additive
# `due-for-verification-cluster` Finding -- never fuzzy/semantic, the same
# narrow, exact-normalized-equality proxy `apply_verification_verdicts.py`'s
# own anti-restatement check (`_normalize`) already established for exactly
# this kind of judgment-adjacent text comparison.

#: Duplicated (not imported) from `apply_verification_verdicts.py`'s own
#: `_FIELD_RE` -- narrowed to `summary`/`reason` only (Boundaries: "Never
#: compare on the evidence: field -- only summary:/reason: (the entry's own
#: CLAIM, not its proof-of-verification text)"). Matches a field line in
#: either live shape: the identified-bulleted format's 2-space bullet
#: continuation (`  summary: ...`) or the flat, unindented
#: "review-budget-followup" format (`reason: ...`, no `summary:` at all) --
#: both occur live across the fleet's tracked ledgers, mirroring that
#: module's own documented cross-boundary convention (Code Map).
_CLAIM_FIELD_RE = re.compile(r"^\s*(?:-\s+)?(summary|reason):\s*(.*)$")


def _entry_claim_text(path: Path) -> dict[str, str]:
    """``{id: claim_text}`` for every ID'd entry in a tracked ledger that
    carries a recognizable claim -- ``summary:`` preferred, falling back to
    ``reason:`` for the flat "review-budget-followup" shape that carries no
    ``summary:`` at all (Tasks & Acceptance: "preferring summary: then
    reason:"); the FIRST physical line matching either key wins for that key
    (mirrors ``apply_verification_verdicts.py``'s own ``_entry_spans``
    first-found-wins dict-building convention: ``if m and m.group(1) not in
    fields``). An entry with NEITHER field, or whose only matched field's
    value is empty/whitespace-only, is silently OMITTED from the returned
    dict -- never included with an empty or fabricated claim (Tasks &
    Acceptance: "entries with neither omitted"; mirrors
    ``_known_project_code_roots``'s own "omit, never guess" precedent).

    Duplicates ``_verification()``/``_entry_named_paths()``/
    ``_entry_unused_symbol_claims()``'s own ``_ENTRY_RE``-only boundary walk
    (bounded by the NEXT ``DW-`` mark, not ``apply_verification_verdicts.py``'s
    own heading-bounded ``_entry_spans`` span) -- that module's wider,
    heading-bounded span exists specifically so a NEW ``verified:`` line is
    INSERTED in the right place among interleaved non-``DW-`` headings (its
    own docstring); this function only ever READS a claim's text back out,
    so the narrower, already-established local convention is the correct,
    simpler shape here (Design Notes: neither ``_entries()`` nor
    ``_verification()`` is touched by this story)."""
    if not _is_file(path):
        return {}
    text = path.read_text(encoding="utf-8", errors="replace")
    marks = [(m.start(), m.group(1)) for m in _ENTRY_RE.finditer(text)]
    out: dict[str, str] = {}
    for i, (pos, ident) in enumerate(marks):
        end = marks[i + 1][0] if i + 1 < len(marks) else len(text)
        fields: dict[str, str] = {}
        for line in text[pos:end].splitlines():
            m = _CLAIM_FIELD_RE.match(line)
            if m and m.group(1) not in fields:
                fields[m.group(1)] = m.group(2).strip()
        claim = fields.get("summary") or fields.get("reason")
        if claim:
            out[ident] = claim
    return out


def _normalize_claim(text: str) -> str:
    """Casefold + collapse-internal-whitespace form of a due entry's own
    claim text (``_entry_claim_text``) -- mirrors
    ``apply_verification_verdicts.py``'s own ``_normalize`` byte-for-byte
    (Boundaries: "Never implement fuzzy/semantic text similarity ... EXACT
    equality only, mirroring apply_verification_verdicts.py's own
    _normalize"): used ONLY for the cross-project comparison, never surfaced
    as anything a human would read as the claim's own text. Duplicated, not
    imported (Boundaries: never import another script's private symbol) --
    this story's own text-similarity channel needs the identical narrow
    proxy for the identical reason, over a narrower field set
    (``summary:``/``reason:`` here, never ``evidence:``)."""
    return re.sub(r"\s+", " ", text).strip().casefold()


def _correlate_due_for_verification(target: Path, items: list[dict]) -> list[dict]:
    """Every ``due-for-verification-cluster`` item found by correlating
    ``items`` (the SAME dicts ``_due_for_verification_findings`` already
    built, including any ``due-for-verification-unevaluable`` ones --
    filtered out HERE rather than by the caller, so the caller can pass its
    whole ``findings`` list unchanged) across TWO independent channels:

    1. **Path/symbol** -- ``_entry_named_paths`` (Story 11.2's own, reused
       UNMODIFIED per Boundaries) re-read per project, indexed token ->
       every item whose own id cites that token.
    2. **Claim text** -- ``_entry_claim_text`` re-read per project, indexed
       ``_normalize_claim(claim)`` -> every item whose own id carries that
       normalized text.

    Each project's tracked ledger is re-read ONCE per channel (grouping
    ``items`` by ``project`` first), regardless of how many due items that
    project contributed -- the same per-project-not-per-entry cost
    discipline ``_check_project_due_for_verification``'s own docstring
    already establishes for ``_known_project_code_roots``.

    A key (token or normalized text) becomes a cluster only when its members
    span AT LEAST TWO DISTINCT projects (Boundaries: "a cluster requires
    members from at least two DIFFERENT projects ... a shared token/text
    within one project's own ledger never clusters") -- ALL items sharing
    that key are included as members once the key qualifies, not merely the
    cross-project pairs, so a key hit by two entries in project A and one in
    project B still yields one 3-member cluster.

    The two channels are evaluated, and their clusters emitted,
    INDEPENDENTLY: a pair matching on BOTH a shared path token AND
    normalized-identical text produces TWO separate cluster items, never one
    merged group (Boundaries: "Never merge overlapping clusters ... out of
    scope for this story's narrow, mechanical shape").

    The WHOLE pass is wrapped in one try/except degrading to ``[]`` on ANY
    failure (Boundaries: "Isolate the whole correlation pass in one
    try/except: a problem reading any project's ledger during this pass
    degrades to 'no clusters found' ... never crashes or discards the
    already-computed per-entry findings" -- mirrors the review-driven fix
    already applied to ``_known_project_code_roots`` in Story 11.5). This is
    a single blanket try/except around the ENTIRE pass, not per-project
    isolation within it: one broken project during correlation forfeits
    every cluster this pass would have found, not just that project's own --
    correlation is inherently cross-project, so a partial result built on an
    incomplete index would risk reporting a cluster that is missing a
    member, or omitting one that a fully-read fleet would have found.

    ``matched_value`` for the ``"summary"`` channel is the representative
    member's ORIGINAL (non-normalized) claim text, never the casefolded/
    whitespace-collapsed form ``_normalize_claim`` produces (review finding,
    patch): that normalized form exists ONLY to compute the grouping key
    (``_normalize_claim``'s own docstring), and surfacing it as
    ``evidence["matched_value"]`` -- which flows straight into
    ``Finding.evidence``, a human/agent-facing surface -- would violate that
    same docstring's own "never surfaced as anything a human would read"
    promise. The first (sort-order-first) member's own claim text is used,
    deterministically, for the representative value.

    A ledger with a duplicate, invariant-violating id (two physical entries
    sharing one ``DW-`` id -- ``_check_project_due_for_verification``'s own
    docstring names this "malformed") is a residual, KNOWN limitation, not
    silently mishandled: ``_entry_named_paths``/``_entry_claim_text`` both
    return one ``{id: ...}`` dict per project (collapsing to the LAST
    physical occurrence), so both duplicate items would look up that same
    occurrence's data rather than each carrying its own -- the same
    id-keyed-collapse class of problem
    ``_check_project_due_for_verification`` itself already documents and
    solves with POSITIONAL pairing for its own per-entry attachments. This
    pass does not attempt that same positional-correctness fix (it operates
    on an already-filtered, already-flattened ``items`` list decoupled from
    per-ledger physical order, for an advisory-only, WARN-never-FAIL
    Source), but DOES deduplicate ``members`` by ``(project, id)`` below so
    a duplicate-id ledger can, at worst, produce an under-informative or
    slightly misattributed cluster -- never a member double-counted in one
    cluster's own list."""
    try:
        due_items = [it for it in items if it.get("kind") == "due-for-verification"]
        by_project: dict[str, list[dict]] = {}
        for it in due_items:
            by_project.setdefault(it["project"], []).append(it)

        path_index: dict[str, list[dict]] = {}
        text_index: dict[str, list[dict]] = {}
        text_display: dict[str, str] = {}
        for project_items in by_project.values():
            tracked_path = target / project_items[0]["tracked"]
            paths_by_id = dict(_entry_named_paths(tracked_path))
            claims_by_id = _entry_claim_text(tracked_path)
            for it in project_items:
                for token in paths_by_id.get(it["id"], []):
                    path_index.setdefault(token, []).append(it)
                claim = claims_by_id.get(it["id"])
                if claim is None:
                    continue
                normalized = _normalize_claim(claim)
                if normalized:
                    text_index.setdefault(normalized, []).append(it)
                    text_display.setdefault(normalized, claim)

        clusters: list[dict] = []
        for matched_on, index in (("path", path_index), ("summary", text_index)):
            for key, members in index.items():
                if len({m["project"] for m in members}) < 2:
                    continue
                deduped = sorted(
                    {(m["project"], m["id"]) for m in members},
                )
                display_value = key if matched_on == "path" else text_display[key]
                clusters.append(
                    {
                        "kind": "due-for-verification-cluster",
                        "matched_on": matched_on,
                        "matched_value": display_value,
                        "members": [{"project": project, "id": entry_id} for project, entry_id in deduped],
                    }
                )
        return clusters
    except Exception:  # noqa: BLE001 -- see docstring: isolate the whole pass.
        return []


# --- Story 11.7: aggregate coverage, not just per-entry WARNs ------------------
#
# Stories 11.1-11.6 already know, per project, which INDIVIDUAL tracked entries
# are due for re-verification -- but nothing before this story batched that
# into the AGGREGATE picture ("38% of doctor's 42 tracked entries verified
# within 30 days") that would have made the real six-week fleet-wide
# staleness gap (this whole epic's own motivation) visible ambiently, instead
# of only via a pointed, manual campaign. This section adds ONE small,
# read-only, per-project coverage computation, reusing Story 11.1's own
# `_verification`/`_parse_verified_date` primitives UNMODIFIED (Boundaries:
# "no new ledger reads beyond what Story 11.1 already parses" -- meaning no
# new PARSING SHAPE: every byte this pass reads is already read by
# `_check_project_due_for_verification`'s own `_verification()` call earlier
# in the same `gather_due_for_verification` chain. Review finding, patch:
# this IS a second physical read of each project's tracked ledger, not a
# reuse of the first one's result -- correcting the earlier docstring's
# overclaim. Left unmerged deliberately (Design Notes below), since the
# extra cost is one small markdown-file read + regex pass per project (no
# `git` subprocess involved), negligible next to the churn/mechanical-verdict
# git work Stories 11.2/11.3 already do per entry).


def _verification_coverage(target: Path, *, today: date | None = None) -> list[dict]:
    """One ``verification-coverage`` item per project with at least one
    tracked ledger entry -- ``{project, total, verified_within_window,
    window_days, pct}`` (``pct`` rounded to the nearest whole percent).

    ``today`` is the injectable "as of" date, matching every other selector
    in this module's own convention (``_due_for_verification_findings``) --
    ``None`` resolves to ``date.today()`` here, at this function's own call
    boundary.

    Each project is evaluated inside its own try/except: one project's
    unreadable tracked ledger must not discard another, ALREADY-COMPUTED
    project's coverage item (Tasks & Acceptance: "per-project try/except
    isolation").

    A project with ZERO tracked entries is silently skipped -- no item is
    emitted for it (Boundaries: "a '0% of 0' line is noise, not signal").

    An entry counts as "verified within the window" only when it carries a
    ``verified:`` line that PARSES to a real date (``_parse_verified_date``)
    AND that date is no more than ``DUE_FOR_VERIFICATION_STALENESS_DAYS``
    days before ``today`` -- the exact same "fresh" boundary
    ``_check_project_due_for_verification``'s own ``days_stale >
    DUE_FOR_VERIFICATION_STALENESS_DAYS`` test uses, just read the other way
    round, so a project's coverage percentage and its own per-entry due
    findings always agree about which entries are "due" versus "fresh".

    A date AFTER ``as_of`` does NOT count as verified (DW-FU-11-1): its
    ``(as_of - parsed).days`` is negative, which the one-sided test above
    read as "comfortably inside the window" and so as coverage this project
    had not earned. The per-entry selector reports the same entry due, so
    without this the two halves disagreed about the same entry."""
    as_of = today if today is not None else date.today()  # noqa: DTZ011 --
    # mirrors `_due_for_verification_findings`'s own identical, deliberately
    # unfixed `today is not None else date.today()` call boundary below.
    items: list[dict] = []
    homes = _homes_or_none(target)  # doctor Story 83.7
    if homes is None:
        return items
    for home in homes:
        try:
            entries = _verification(home.tracked)
            total = len(entries)
            if total == 0:
                continue
            verified_within_window = 0
            for _entry_id, raw_verified in entries:
                if not raw_verified:
                    continue
                parsed = _parse_verified_date(raw_verified)
                if parsed is None or parsed > as_of:
                    continue
                if (as_of - parsed).days <= DUE_FOR_VERIFICATION_STALENESS_DAYS:
                    verified_within_window += 1
            items.append(
                {
                    "kind": "verification-coverage",
                    "project": home.name,
                    "total": total,
                    "verified_within_window": verified_within_window,
                    "window_days": DUE_FOR_VERIFICATION_STALENESS_DAYS,
                    "pct": round(100 * verified_within_window / total),
                }
            )
        except Exception:  # noqa: BLE001, S110 -- one project's unreadable
            # ledger must not discard another, already-computed project's
            # coverage item (Tasks & Acceptance: "per-project try/except
            # isolation"); nothing to log here that the finding itself
            # (this project's simple absence from `items`) doesn't already
            # say, mirroring `_known_project_code_roots`'s own identical
            # per-sibling isolation shape above.
            pass
    return items


def _due_for_verification_findings(
    target: Path,
    *,
    today: date | None = None,
) -> list[dict]:
    """Every project's due-for-verification findings. Each project is
    evaluated inside its own try/except: one project's unreadable tracked
    ledger must not discard another, ALREADY-COMPUTED project's real
    findings -- the same isolation discipline as ``_deferred_work_findings``
    above (Design Notes).

    ``today`` is the injectable "as of" date (Boundaries) -- ``None``
    resolves to ``date.today()`` HERE, at the one call boundary, so every
    inner helper stays deterministic and every test can pass a fixed date
    rather than depending on wall-clock time.

    Story 11.5: every per-project ``due-for-verification`` item this produces
    (via ``_check_project_due_for_verification``, below) additionally carries
    an ``other_project_roots`` evidence key naming every OTHER known
    project's code root (``_known_project_code_roots``) -- never on a
    ``due-for-verification-unevaluable`` item, which is built entirely in
    THIS function's own except-branch, below, and never reaches that helper
    at all.

    Story 11.6: after every project's own per-entry findings are appended,
    THIS function additionally extends ``findings`` with
    ``_correlate_due_for_verification(target, findings)``'s own return --
    zero or more additive ``due-for-verification-cluster`` items grouping
    near-duplicate entries across projects (Tasks & Acceptance: "wire the
    correlation pass into `_due_for_verification_findings` ... extending
    `findings` with its result before returning"). Called ONCE, after the
    per-project loop, on the now-complete ``findings`` list -- correlation is
    inherently cross-project, so it cannot run per-project the way Stories
    11.2/11.3/11.5's own per-item attachments do."""
    as_of = today if today is not None else date.today()
    findings: list[dict] = []
    homes = _homes_or_none(target)  # doctor Story 83.7: one unit per initiative
    if homes is None:
        return findings
    # DW-FU-11-2: ONE memo for the whole sweep, so a path many projects'
    # entries cite (`pixi.toml`, `chain.py`) is read from git once, not once
    # per citing entry. Keyword-passed so a positional stand-in in a test
    # keeps its existing arity (see the callee's own docstring).
    cache = _ChurnCache.for_target(target)
    for home in homes:
        try:
            _check_project_due_for_verification(target, home, findings, as_of, cache=cache)
        except Exception as exc:  # noqa: BLE001 -- one project's unreadable
            # ledger must not discard findings already appended for a
            # different project.
            findings.append(
                {
                    "kind": "due-for-verification-unevaluable",
                    "project": home.name,
                    "id": "",
                    "detail": (f"{home.name}: could not be evaluated here — {exc.__class__.__name__}: {exc}"),
                    "warn": True,
                }
            )
    findings.extend(_correlate_due_for_verification(target, findings))
    return findings


def _due_for_verification_message(item: dict) -> str:
    """Human-readable message text per finding.

    Story 11.2: when ``_attach_churn_skip`` tagged this item, the message
    additionally reports the skip decision -- spelling the literal
    ``skip_reason: no-churn`` value (Design Notes: the epic's own wording
    names the VALUE, not the evidence key) so a human scanning WARN output
    can tell a "no churn, deprioritized" entry apart from one still fully
    due, without opening the evidence dict.

    Story 11.3: when ``_attach_mechanical_verdict`` tagged this item, the
    message additionally reports the mechanical verdict -- spelling the
    live call-site count so a human scanning WARN output can tell a
    mechanically-confirmed entry (``still-open``) apart from one that now
    needs Story 11.4's agent judgment (``escalate``), without opening the
    evidence dict.

    Story 11.6: a ``due-for-verification-cluster`` item's message names every
    member (``project/id``), the shared signal (a cited code path/symbol
    token, or normalized-identical claim text), and the project count --
    handled in its OWN branch, before the generic ``item.get("detail", ...)``
    fallback below, since a cluster item carries no top-level ``project`` key
    (it spans MULTIPLE projects by construction) and the fallback's own
    ``f"{item['project']}: {kind}"`` would raise ``KeyError`` on it."""
    kind = item["kind"]
    if kind == "due-for-verification":
        if item["reason"] == "never-verified":
            message = (
                f"{item['project']}/{item['id']}: no `verified:` line "
                f"in {item['tracked']} — never re-checked against live "
                f"code."
            )
        elif item["reason"] == "verified-date-in-future":
            message = (
                f"{item['project']}/{item['id']}: its `verified:` line in "
                f"{item['tracked']} is dated {item['verified_on']}, after "
                f"today ({item['today']}) — a date that has not happened "
                f"cannot be a re-check, and reads as permanently fresh. Fix "
                f"the date, then re-check against live code."
            )
        else:
            message = (
                f"{item['project']}/{item['id']}: last verified "
                f"{item['days_stale']} days ago in {item['tracked']} "
                f"(> {DUE_FOR_VERIFICATION_STALENESS_DAYS}-day threshold) — "
                f"due for re-check."
            )
        if item.get("skip_reason") == "no-churn":
            message += (
                " Named code path(s) have no commits since then — skip_reason: no-churn (deprioritized, not resolved)."
            )
        verdict = item.get("mechanical_verdict")
        if verdict == "still-open":
            message += (
                f" Mechanical check: `{item['mechanical_symbol']}` still has "
                f"0 live call sites — mechanical_verdict: still-open "
                f"(confirmed without an agent)."
            )
        elif verdict == "escalate":
            message += (
                f" Mechanical check: `{item['mechanical_symbol']}` now has "
                f"{item['mechanical_call_sites']} live call site(s) — "
                f"mechanical_verdict: escalate (needs agent judgment)."
            )
        return message
    if kind == "due-for-verification-cluster":
        members = item["members"]
        projects = sorted({m["project"] for m in members})
        member_names = ", ".join(f"{m['project']}/{m['id']}" for m in members)
        value = item["matched_value"]
        # Truncated for message readability only -- the full, untruncated
        # value is always available in evidence["matched_value"] (Design
        # Notes: this WARN text is a scannable summary, not the record).
        excerpt = value if len(value) <= 80 else f"{value[:77]}..."
        signal = (
            f"code path/symbol `{excerpt}`"
            if item["matched_on"] == "path"
            else f'near-identical claim text ("{excerpt}")'
        )
        return (
            f"{len(members)} due entries across {len(projects)} project(s) "
            f"({', '.join(projects)}) name the same {signal} — likely one "
            f"shared defect surfacing independently, not {len(members)} "
            f"separate ones: {member_names}."
        )
    if kind == "verification-coverage":
        return (
            f"{item['project']}: {item['pct']}% of {item['total']} tracked "
            f"entries verified within {item['window_days']} days."
        )
    return item.get("detail", f"{item['project']}: {kind}")


def gather_due_for_verification(target: Path) -> tuple[Finding, ...]:
    """Batch every tracked ledger entry due for re-verification, per
    project -- the library form the story's own Intent names, mirroring
    ``gather_deferred_work``'s DISPATCH-facing wrapper shape end to end.
    Status is always WARN, never FAIL -- this selector informs, it never
    gates (Boundaries). No due entries anywhere degrades to a vacuous OK
    rather than an empty tuple (I/O matrix), mirroring
    ``gather_deferred_work``'s own vacuous-OK shape.
    """
    return degrade_on_exception(
        Source.DUE_FOR_VERIFICATION,
        "due-for-verification",
        lambda: _gather_due_for_verification(target),
    )


def _wrap_as_findings(items: list[dict]) -> tuple[Finding, ...]:
    """Every ``item`` dict's own ``Finding`` wrap -- the SAME shape both
    ``_gather_due_for_verification``'s per-entry branch and its Story 11.7
    coverage branch need (review finding, patch: these two call sites
    previously duplicated this comprehension almost verbatim, one of them
    with a needlessly hardcoded ``check`` literal instead of the item's own
    ``kind``, which already carries the correct value for every item either
    call site ever produces)."""
    return tuple(
        Finding(
            source=Source.DUE_FOR_VERIFICATION,
            check=item["kind"],
            status=DoctorStatus.WARN,
            message=_due_for_verification_message(item),
            evidence={k: v for k, v in item.items() if k not in ("kind", "warn")},
        )
        for item in items
    )


def _gather_due_for_verification(target: Path) -> tuple[Finding, ...]:
    raw = _due_for_verification_findings(target)
    if not raw:
        homes = _homes_or_none(target)
        # No planning store at all: `target` is not a monorepo root -- a
        # true-but-vacuous "nothing is due" reads as a clean bill of health
        # (doctor Story 83.7: the store, where a station's tree was).
        if homes is None:
            return (
                Finding(
                    source=Source.DUE_FOR_VERIFICATION,
                    check="due-for-verification-unevaluable",
                    status=DoctorStatus.WARN,
                    message=f"no planning store under {target} — due-for-verification cannot be evaluated here",
                    evidence={"target": str(target)},
                ),
            )
        scanned = [home.name for home in homes if home.tracked.is_file()]
        base: tuple[Finding, ...] = (
            Finding(
                source=Source.DUE_FOR_VERIFICATION,
                check="due-for-verification",
                status=DoctorStatus.OK,
                message="no tracked ledger entry is due for re-verification",
                evidence={"projects_scanned": len(scanned)},
            ),
        )
    else:
        base = _wrap_as_findings(raw)
    # Story 11.7: the aggregate coverage picture is appended HERE, at the
    # outer gather boundary -- not mixed into `raw`/`_due_for_verification_
    # findings`'s own return above -- so every one of Stories 11.1-11.6's
    # existing tests that call `_due_for_verification_findings` directly (the
    # per-entry raw list) keeps seeing EXACTLY the same, unchanged result
    # (Boundaries: "no regression in Stories 11.1-11.6's existing tests").
    # `gather_due_for_verification` (this function's own public wrapper)
    # still additively carries a `verification-coverage` item per project
    # with tracked entries, satisfying the Intent unconditionally.
    coverage = _wrap_as_findings(_verification_coverage(target))
    return base + coverage
