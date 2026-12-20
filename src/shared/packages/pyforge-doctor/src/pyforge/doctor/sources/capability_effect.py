"""Capability effect check (Stories 21.9/21.10, ``spec-capability-effect-check``).

Story 21.9 (CAP-1): caller-outside-its-own-tests reach — joins a capability
to the code its citing story's ``Surface`` names, and scans for whole-word
references outside the defining module and outside tests.

Story 21.10 (CAP-2): read an optional ``verified: <date> — <what/where>`` line
on each declared CAP in ``SPEC.md``, render it beside the capability, and
report a ``shipped``/``realized`` Spec whose CAP carries none. Read-only —
never authors a ``verified:`` line (doctor NFR-1).

``REGISTRY`` registration landed in Story 21.10; ``__main__`` dispatch,
``detectors``, and fleet-picture wiring landed in Story 21.11.

Doctor Story 83.3 moved both reads to the BMAD v7 store, through the store
adapter (``sources/store.py``): a capability is a requirement line
``<PREFIX>-CAP-<n>`` of an initiative ticket, its ``verified:`` line an
indented line under it (a line of the capability's section in the initiative's capabilities companion once the
rewrite of converted history has moved it there, doctor Story 84.6), and its Spec's status the initiative ticket's
``status`` (``done`` is terminal beside ``shipped`` and ``realized``). Caller
reach joins a capability to the entries whose ``covers`` names its id; the
last such entry's ``Surface`` is its plan's ``surface``, else its story
file's, else the ``**Surface:**`` field its ``description`` carries from v6.

Doctor Story 83.15 made that join the one both readers share
(``_initiative_capabilities``): caller reach reads the last covering entry's
``Surface``, and the flag inventory (``scripts/flag_inventory.py``) reads every
covering entry with its status. The v6 text joins over ``epics.md`` and story
specs left with it, and doctor Story 84.5 removed the v6 ``SPEC.md`` reader
(``parse_spec_capability_verified_rows``), which no source reached.
"""

from __future__ import annotations

import re
from collections.abc import Collection, Mapping, Sequence
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from pathlib import Path
from types import MappingProxyType
from typing import TYPE_CHECKING

from ..checks.env_hygiene import _PRUNED_DIR_NAMES
from ..cli_bridge import CliBridgeError, run_git
from ..models import UNEVALUABLE_EVIDENCE_KEY, DoctorStatus, Finding, Source
from ..skill_tree import SKILLS_ROOT, SKILLS_ROOT_REL
from . import degrade_on_exception
from .board import _CAP_MAX_RANGE_SPAN

if TYPE_CHECKING:
    from . import store

# The store adapter (doctor Story 83.3) is imported where it is used: ``scripts/flag_inventory.py`` loads this
# module's join from this checkout's source tree when Doctor is not installed.

__all__ = (
    "TERMINAL_SPEC_STATUSES_FOR_VERIFIED",
    "CapabilityVerifiedRow",
    "gather",
    "gather_caller_reach",
    "gather_verified_line",
    "iter_capability_verified_rows",
    "missing_verified_findings",
    "render_verified_beside_cap",
)

# Spec frontmatter statuses for which a missing ``verified:`` line on a CAP
# is reportable (Story 21.10 I/O matrix).
# Doctor Story 83.3: an initiative ticket's ``done`` is the v7 status of a delivered Spec.
TERMINAL_SPEC_STATUSES_FOR_VERIFIED = frozenset({"shipped", "realized", "done"})
#: A capability line's prefixed id (doctor Story 83.3).
_PREFIXED_CAP_RE = re.compile(r"^(?P<prefix>[A-Z][A-Z0-9]{0,5})-CAP-(?P<n>[0-9]+)$")

_CHECK_VERIFIED = "capability-effect-verified"
_CHECK_NO_CALLER = "capability-effect-no-caller"
_CHECK_DOCUMENT_SURFACE = "capability-effect-document-surface"
_CHECK_UNREADABLE_EPICS = "capability-effect-unreadable-epics"
_CHECK_ABSENT_SURFACE = "capability-effect-absent-surface-path"
_CHECK_NO_SURFACE = "capability-effect-no-surface-line"

# A ``Surface:`` field opens on a line of its own: ``**Surface:**`` in epics.md, bare ``Surface:`` in a story
# spec. The remainder of that line is the field's first text; ``_surface_field`` reads any continuation.
_SURFACE_START_RE = re.compile(r"^(?:\*\*Surface:\*\*|Surface:)[ \t]*(.*)$")
# The next ``**Field:**`` line or a heading ends a multi-line ``Surface:`` field.
_FIELD_BOUNDARY_RE = re.compile(r"^(?:\*\*[^*\n]+:\*\*|#{1,6}\s)")
# A bullet item that opens with a backticked path, optionally followed by its ``(...)`` annotation.
_BULLET_LEAD_RE = re.compile(r"^`[^`]+`(?:\s*\([^)]*\))?")
_BULLET_MARKER_RE = re.compile(r"^\s*[-*]\s+")
_PARENT_LINE_RE = re.compile(r"^(?:\*\*)?Parent:(?:\*\*)?\s*(.*)$")
_SURFACE_SYMBOL_RE = re.compile(r"`([A-Za-z_][A-Za-z0-9_]*)`")
_DECLARATION_RE_TEMPLATE = r"^\s*(?:async\s+def|def|class)\s+{}\b"
_DOCUMENT_SURFACE_SUFFIXES = (
    ".md",
    ".yaml",
    ".yml",
    ".toml",
    ".json",
    ".html",
    ".dc.html",
)

# ``**verified:**`` or plain ``verified:`` on an indented CAP sub-line.
_VERIFIED_LINE_RE = re.compile(
    r"^\s*(?:-\s*)?(?:\*\*)?verified:(?:\*\*)?\s*(.+)$",
    re.IGNORECASE,
)


@dataclass(frozen=True)
class CapabilityVerifiedRow:
    """One declared CAP's verified-column state for rendering and findings."""

    project: str
    spec_slug: str
    cap_n: int
    spec_status: str | None
    verified_text: str | None
    #: The capability line's prefixed id (doctor Story 83.3); empty for a row parsed from v6 text.
    cap: str = ""

    @property
    def rendered(self) -> str:
        return render_verified_beside_cap(self.cap_n, self.verified_text)


def render_verified_beside_cap(cap_n: int, verified_text: str | None) -> str:
    """Mechanical realized-versus-verified column cell for one CAP."""
    if verified_text:
        return f"CAP-{cap_n} — verified: {verified_text}"
    return f"CAP-{cap_n} — (no verified line)"


def _parse_verified_in_cap_block(block: str) -> str | None:
    """The CAP block's most recent ``verified:`` line, unparsed."""
    matches: list[str] = []
    for line in block.splitlines():
        match = _VERIFIED_LINE_RE.match(line)
        if match:
            matches.append(match.group(1).strip())
    return matches[-1] if matches else None


def _prefix_specs(target: Path) -> dict[str, str]:
    """Each prefix's Spec slug from the id map's prefix table, every id space's (doctor Story 84.5: the unifying
    strategy's ``pap`` and ``daf`` prefixes, ``PLTFRM`` and ``ACCEL``, name its Spec as ``CAP`` prefixes do); empty when
    the map cannot be read."""
    from . import store

    try:
        return {row.prefix: row.spec for row in store.capability_map(target).prefixes}
    except store.StoreUnavailable:
        return {}


def iter_capability_verified_rows(target: Path) -> tuple[CapabilityVerifiedRow, ...]:
    """Every capability line of the initiative tickets with its last ``verified:`` line (doctor Story 83.3), through
    the store adapter: from the capability's section of its initiative's capabilities companion when that holds one,
    from the line's indented sub-lines otherwise (doctor Story 84.6); none when there is no store, and an initiative
    whose ticket or companion cannot be read gives none."""
    from . import store

    try:
        names = store.initiatives(target)
    except store.StoreUnavailable:
        return ()
    specs = _prefix_specs(target)
    rows: list[CapabilityVerifiedRow] = []
    for initiative in names:
        try:
            ticket = store.initiative_ticket(target, initiative)
            sections = store.capability_sections(target, initiative)
        except store.StoreUnavailable:
            continue
        status = str(ticket.frontmatter.get("status") or "").strip() or None
        for requirement in ticket.requirements:
            match = _PREFIXED_CAP_RE.match(requirement.id)
            if match is None:
                continue
            # A capability's records move with its former text into its companion section (doctor Story 84.6): the
            # section's lines when it exists, the line's indented sub-lines otherwise.
            section = sections.get(requirement.id)
            records = section.detail if section is not None else requirement.detail
            rows.append(
                CapabilityVerifiedRow(
                    project=store.project_slug(initiative),
                    spec_slug=specs.get(match["prefix"], match["prefix"]),
                    cap_n=int(match["n"]),
                    spec_status=status,
                    verified_text=_parse_verified_in_cap_block("\n".join(records)),
                    cap=requirement.id,
                )
            )
    return tuple(rows)


def missing_verified_findings(
    rows: tuple[CapabilityVerifiedRow, ...],
    *,
    source: Source,
) -> tuple[Finding, ...]:
    """WARN findings for terminal-spec CAPs with no ``verified:`` line."""
    findings: list[Finding] = []
    for row in rows:
        if row.spec_status not in TERMINAL_SPEC_STATUSES_FOR_VERIFIED:
            continue
        if row.verified_text:
            continue
        spec_ref = f"{row.project}/{row.spec_slug}"
        name = row.cap or f"CAP-{row.cap_n}"
        findings.append(
            Finding(
                source=source,
                check=_CHECK_VERIFIED,
                status=DoctorStatus.WARN,
                message=(f"{spec_ref} {name} is in a {row.spec_status!r} Spec but carries no `verified:` line"),
                evidence={
                    "project": row.project,
                    "spec_slug": row.spec_slug,
                    "cap_n": row.cap_n,
                    "cap": row.cap,
                    "spec_status": row.spec_status,
                    "rendered": row.rendered,
                },
            )
        )
    return tuple(findings)


def gather_verified_line(target: Path) -> tuple[Finding, ...]:
    """CAP-2: missing ``verified:`` lines on terminal-status Spec CAPs only."""
    return missing_verified_findings(
        iter_capability_verified_rows(target),
        source=Source.CAPABILITY_EFFECT,
    )


def _is_test_path(path: Path) -> bool:
    parts = path.parts
    if "tests" in parts:
        return True
    name = path.name
    return name.startswith("test_") or name.endswith("_test.py")


def _is_code_reference_path(rel: str) -> bool:
    """Only Python modules count as call sites — not epics/spec prose mentions."""
    return rel.endswith(".py")


def _clean_surface_fragment(fragment: str) -> str:
    return fragment.strip().strip("`")


def _is_document_surface_fragment(fragment: str) -> bool:
    stripped = _clean_surface_fragment(fragment)
    lowered = stripped.lower()
    if lowered.startswith(("docs/", "_bmad-output/")):
        return True
    if any(lowered.endswith(suffix) for suffix in _DOCUMENT_SURFACE_SUFFIXES):
        return True
    return f"{SKILLS_ROOT_REL}/" in lowered and not lowered.endswith(".py")


def _strip_surface_annotation(fragment: str) -> str:
    """Drop parenthetical symbol/line annotations from one surface fragment."""
    return re.sub(r"\([^)]*\)", "", fragment).strip()


def _surface_path_token(fragment: str) -> str:
    token = _clean_surface_fragment(_strip_surface_annotation(fragment))
    token = re.sub(r":\d+.*$", "", token).strip()
    # `path.py::symbol_name` (pytest-style module::symbol addressing) names a
    # path plus a symbol, not a literal path ending in "::symbol_name" — drop
    # the suffix so the path half resolves. The digit-suffix strip above
    # doesn't catch this: `::identifier` has no digit immediately after the
    # colon.
    token = re.sub(r"::[A-Za-z_][A-Za-z0-9_]*$", "", token).strip()
    return token.strip("`")


def _named_symbols_in_fragment(fragment: str) -> set[str]:
    paren = re.search(r"\(([^)]*)\)", fragment)
    if not paren:
        return set()
    return set(_SURFACE_SYMBOL_RE.findall(paren.group(1)))


def _split_surface_fragments(surface: str) -> list[str]:
    fragments: list[str] = []
    depth = 0
    start = 0
    for idx, char in enumerate(surface):
        if char in "({":
            depth += 1
        elif char in ")}":
            depth = max(depth - 1, 0)
        elif char == "," and depth == 0:
            piece = surface[start:idx].strip()
            if piece:
                fragments.append(piece)
            start = idx + 1
    tail = surface[start:].strip()
    if tail:
        fragments.append(tail)
    return fragments


def _resolve_surface_paths(
    target: Path, fragment: str, *, project: str, initiative_folder: Path | None = None
) -> list[Path]:
    token = _surface_path_token(fragment)
    if not token:
        return []
    if "**" in token or "*" in token:
        try:
            return sorted(p for p in target.glob(token) if p.exists() and "__pycache__" not in p.parts)
        except OSError:
            return []
    candidates = [target / token]
    if project.startswith("pyforge-"):
        station = project.removeprefix("pyforge-")
        pkg_root = target / "src" / "shared" / "packages" / project / "src" / "pyforge" / station
        candidates.append(pkg_root / token)
        # Package root (not the nested src/pyforge/<station> tree) — covers a
        # Surface fragment written relative to the package itself, most often
        # its own tests/ dir (a sibling of src/, never reachable via pkg_root).
        package_root = target / "src" / "shared" / "packages" / project
        candidates.append(package_root / token)
    if initiative_folder is not None:
        # The project's own initiative folder (doctor Story 83.3) -- covers a
        # Surface fragment naming one of its companions by a relative path.
        candidates.append(initiative_folder / token)
    for path in candidates:
        # A directory is a legitimate Surface target (e.g. a package to
        # delete, or a docs subtree) — `is_file()` alone made every directory
        # fragment a permanent false positive.
        if path.exists():
            return [path]
    return []


def _build_python_corpus(target: Path) -> dict[str, list[str]]:
    """Rel path -> source lines for bounded whole-word caller scans."""
    corpus: dict[str, list[str]] = {}
    for root in (target / "src", target / "scripts", target / SKILLS_ROOT):
        if not root.is_dir():
            continue
        try:
            paths = root.rglob("*.py")
        except OSError:
            continue
        for path in paths:
            if "__pycache__" in path.parts:
                continue
            rel = path.relative_to(target).as_posix()
            try:
                corpus[rel] = path.read_text(encoding="utf-8").splitlines()
            except OSError, UnicodeDecodeError:
                continue
    return corpus


def _external_reference_count_in_corpus(
    corpus: dict[str, list[str]],
    *,
    symbol: str,
    defining_rel_paths: set[str],
) -> int:
    decl_re = re.compile(_DECLARATION_RE_TEMPLATE.format(re.escape(symbol)))
    symbol_re = re.compile(rf"\b{re.escape(symbol)}\b")
    count = 0
    for rel, lines in corpus.items():
        if not _is_code_reference_path(rel):
            continue
        if rel in defining_rel_paths:
            for line in lines:
                if decl_re.match(line):
                    count += len(symbol_re.findall(line)) - 1
            continue
        if _is_test_path(Path(rel)):
            continue
        for line in lines:
            if decl_re.match(line):
                count += len(symbol_re.findall(line)) - 1
                continue
            if symbol_re.search(line):
                count += 1
    return count


def _git_grep_symbol_lines(
    target: Path,
    symbol: str,
    *,
    grep_cache: dict[str, list[tuple[str, str]] | None],
) -> list[tuple[str, str]] | None:
    """``[(repo-relative path, line content), ...]`` via ``run_git`` (AD-5).

    The one positive pathspec, ``:(glob)**/*.py``, opens only the files whose hits the count keeps
    (``_is_code_reference_path``; doctor Story 80.1): ``--untracked --no-exclude-standard`` reach ignored files too,
    and ``git grep`` loads such a file whole, so a 10 GB ignored data file once drove each of the side-by-side greps
    to about 9.3 GB. An ignored Python file is still read, as before.
    """
    if symbol in grep_cache:
        return grep_cache[symbol]
    prune_pathspecs = [f":(exclude,glob)**/{name}/**" for name in sorted(_PRUNED_DIR_NAMES)]
    try:
        out = run_git(
            target,
            [
                "grep",
                "-n",
                "-w",
                "-I",
                "--untracked",
                "--no-exclude-standard",
                "--",
                symbol,
                ":(glob)**/*.py",
                ":(exclude,glob)**/deferred-work-ledger.md",
                *prune_pathspecs,
            ],
            ok_exit_codes=frozenset({0, 1}),
        )
    except CliBridgeError, UnicodeDecodeError:
        grep_cache[symbol] = None
        return None
    hits: list[tuple[str, str]] = []
    for line in out.splitlines():
        file_part, _, rest = line.partition(":")
        _, _, content = rest.partition(":")
        hits.append((file_part.strip(), content))
    grep_cache[symbol] = hits
    return hits


def _prefetch_symbol_greps(
    target: Path,
    symbols: Sequence[str],
    *,
    grep_cache: dict[str, list[tuple[str, str]] | None],
) -> None:
    """Run the ``git grep`` of every symbol not yet in ``grep_cache`` side by side (doctor Story 68.1).

    Each symbol's grep is its own subprocess over the whole tree; run in turn, the fleet's 45 took 14 of this
    detector's 15.6 s. Each runs exactly as ``_git_grep_symbol_lines`` would, into a cache of its own, and the
    results then fill the shared cache, so every later lookup reads the same hits it would have read before.
    """
    todo = [symbol for symbol in dict.fromkeys(symbols) if symbol not in grep_cache]
    if len(todo) < 2:
        return
    with ThreadPoolExecutor(max_workers=min(8, len(todo))) as pool:
        results = list(pool.map(lambda symbol: _git_grep_symbol_lines(target, symbol, grep_cache={}), todo))
    grep_cache.update(zip(todo, results, strict=True))


def _external_reference_count(
    target: Path,
    *,
    symbol: str,
    defining_rel_paths: set[str],
    grep_cache: dict[str, list[tuple[str, str]] | None],
    corpus_holder: list[dict[str, list[str]] | None],
) -> int:
    """Whole-word reference count outside defining modules and outside tests."""
    hits = _git_grep_symbol_lines(target, symbol, grep_cache=grep_cache)
    if hits is None:
        if corpus_holder[0] is None:
            corpus_holder[0] = _build_python_corpus(target)
        return _external_reference_count_in_corpus(
            corpus_holder[0],
            symbol=symbol,
            defining_rel_paths=defining_rel_paths,
        )
    decl_re = re.compile(_DECLARATION_RE_TEMPLATE.format(re.escape(symbol)))
    symbol_re = re.compile(rf"\b{re.escape(symbol)}\b")
    count = 0
    for rel, content in hits:
        if not _is_code_reference_path(rel):
            continue
        if rel in defining_rel_paths:
            if decl_re.match(content):
                count += len(symbol_re.findall(content)) - 1
            continue
        if _is_test_path(Path(rel)):
            continue
        if decl_re.match(content):
            count += len(symbol_re.findall(content)) - 1
            continue
        count += 1
    return count


def _surface_field(block: str) -> str | None:
    """The text of the first ``Surface:`` field in ``block``, joined to one line.

    Two shapes: an inline field (``**Surface:** a, b`` — an indented wrapped line continues it) and a bullet-list
    field (``**Surface:**`` alone, then ``- `path` ...`` items, nested bullets and wrapped lines included). A
    bullet item contributes only its leading backticked path (with its ``(...)`` annotation): the rest of the
    item is prose, and prose fed to the comma splitter would read as absent paths. The field ends at the next
    ``**Field:**`` line, a heading, or the first non-continuation line.
    """
    lines = block.splitlines()
    for idx, line in enumerate(lines):
        start = _SURFACE_START_RE.match(line)
        if start:
            break
    else:
        return None
    first = start.group(1).strip()
    bullet_form = not first
    inline_parts = [first] if first else []
    items: list[str] = []
    current: str | None = None
    seen_blank = False
    for line in lines[idx + 1 :]:
        if not line.strip():
            if not bullet_form:
                break
            seen_blank = True
            continue
        if _FIELD_BOUNDARY_RE.match(line):
            break
        indented = line[0] in " \t"
        is_bullet = bool(_BULLET_MARKER_RE.match(line))
        if bullet_form:
            if not (indented or is_bullet):
                break
            if is_bullet:
                if current is not None:
                    items.append(current)
                current = _BULLET_MARKER_RE.sub("", line).strip()
            elif current is not None:
                current += " " + line.strip()
            seen_blank = False
        else:
            if not indented or seen_blank:
                break
            inline_parts.append(line.strip())
    if current is not None:
        items.append(current)
    if not bullet_form:
        return " ".join(inline_parts)
    leads = [m.group(0) for item in items if (m := _BULLET_LEAD_RE.match(item))]
    return ", ".join(leads) if leads else None


@dataclass(frozen=True)
class StorySurfaceCitation:
    """One entry's claim on a capability (doctor Story 83.15): the entry whose ``covers`` names it, by its ``ref``
    (``<epic>.<entry>``), the ``Surface`` it carries (:func:`_entry_surface`; None when it carries none) and its
    status as the store adapter reads it."""

    story: str
    surface: str | None
    status: str


@dataclass(frozen=True)
class InitiativeCapabilities:
    """Doctor's one capability join over one initiative (doctor Story 83.15): the initiative's folder, its ticket's
    ``status``, the prefixed capability ids its requirement lines declare (``<PREFIX>-CAP-<n>``, in ticket order) and,
    for each id an entry's ``covers`` names, every such entry in build order. Caller reach reads the last entry's
    ``Surface``; the flag inventory (``scripts/flag_inventory.py``) reads every entry and its status."""

    folder: Path
    status: str | None
    declared: tuple[str, ...]
    citations: Mapping[str, tuple[StorySurfaceCitation, ...]]


# A prefixed capability citation in a ticket's text (doctor Story 83.15): ``MARSHL-CAP-5``, a range
# ``MARSHL-CAP-91..93`` or ``MARSHL-CAP-148..MARSHL-CAP-152``, or a slash group ``MARSHL-CAP-1/2/3``.
_PREFIXED_CITATION_RE = re.compile(
    r"(?<![A-Za-z0-9_-])(?P<prefix>[A-Z][A-Z0-9]{0,5})-CAP-(?P<n>\d+)"
    r"(?:\.\.(?:(?P=prefix)-CAP-|CAP-)?(?P<end>\d+)|(?P<slash>(?:/\d+)+))?\b"
)


def _prefixed_caps_cited(text: str) -> set[str]:
    """Every prefixed capability id ``text`` cites (doctor Story 83.15): a bare id, a range (``P-CAP-3..5``,
    ``P-CAP-3..P-CAP-5``) or a slash group (``P-CAP-3/4``), as board's v6 ``_expand_cap_token`` read the unprefixed
    forms (removed in doctor Story 84.5): a reversed range, or one wider than ``_CAP_MAX_RANGE_SPAN``, cites nothing."""
    cited: set[str] = set()
    for match in _PREFIXED_CITATION_RE.finditer(text):
        start = int(match["n"])
        numbers: Collection[int] = (start,)
        if match["end"] is not None:
            end = int(match["end"])
            numbers = range(start, end + 1) if start <= end and end - start <= _CAP_MAX_RANGE_SPAN else ()
        elif match["slash"]:
            numbers = (start, *(int(n) for n in match["slash"].split("/")[1:]))
        cited.update(f"{match['prefix']}-CAP-{n}" for n in numbers)
    return cited


def _parent_text(text: str) -> str:
    """A ticket file's ``Parent:`` line plus its wrapped continuation lines (up to the next blank line)."""
    lines = text.splitlines()
    for idx, line in enumerate(lines):
        match = _PARENT_LINE_RE.match(line)
        if match:
            parts = [match.group(1)]
            for follow in lines[idx + 1 :]:
                if not follow.strip():
                    break
                parts.append(follow.strip())
            return " ".join(parts)
    return ""


def _entry_surface(entry: store.EntryTicket) -> str | None:
    """An entry's ``Surface``, as one comma-separated line of backticked paths: its plan's ``surface``, else its story
    file's, else the ``**Surface:**`` field of its ``description`` (the v6 story text the conversion carried)."""
    for frontmatter in (entry.plan_frontmatter, entry.story_frontmatter):
        value = frontmatter.get("surface") if frontmatter is not None else None
        if isinstance(value, list) and value:
            # `path (annotation)` keeps its annotation outside the backticks, as an epics.md Surface line writes it.
            return ", ".join(
                f"`{head}`{' ' + rest if rest else ''}"
                for head, _, rest in (str(item).partition(" ") for item in value)
            )
        if isinstance(value, str) and value.strip():
            return value.strip()
    return _surface_field(entry.description) if entry.description else None


def _initiative_capabilities(target: Path, initiative: str) -> InitiativeCapabilities:
    """Doctor's one capability join for ``initiative`` (doctor Story 83.15), through the store adapter: its ticket's
    capability lines and status, and each entry whose ``covers`` names a capability, with its ``Surface`` and status.
    Raises ``store.StoreUnavailable`` when the ticket or the tree cannot be read."""
    from . import store

    ticket = store.initiative_ticket(target, initiative)
    entries = store.entries(target, initiative)
    folder = store.initiative_folder(target, initiative)
    citations: dict[str, list[StorySurfaceCitation]] = {}
    for entry in entries:
        covers = entry.table.get("covers")
        if not isinstance(covers, list):
            continue
        citation = StorySurfaceCitation(entry.ref, _entry_surface(entry), entry.status)
        for cap in dict.fromkeys(str(item) for item in covers):
            citations.setdefault(cap, []).append(citation)
    return InitiativeCapabilities(
        folder=folder,
        status=str(ticket.frontmatter.get("status") or "").strip() or None,
        declared=tuple(r.id for r in ticket.requirements if _PREFIXED_CAP_RE.match(r.id)),
        citations=MappingProxyType({cap: tuple(cited) for cap, cited in citations.items()}),
    )


def _last_surface(citations: Sequence[StorySurfaceCitation]) -> str | None:
    """The ``Surface`` of the last citing entry that carries one; None when none does (caller reach, Story 83.3)."""
    return next((c.surface for c in reversed(citations) if c.surface is not None), None)


def _caller_reach_findings_for_project(
    target: Path,
    *,
    initiative: str,
    grep_cache: dict[str, list[tuple[str, str]] | None],
    corpus_holder: list[dict[str, list[str]] | None],
    source: Source,
) -> tuple[Finding, ...]:
    """CAP-1 for one initiative (doctor Story 83.3): each capability line its ticket holds that an entry's ``covers``
    names, judged by the last such entry's ``Surface`` (Doctor's one join, :func:`_initiative_capabilities`, doctor
    Story 83.15). A ticket or tree that cannot be read is one ``capability-effect-unreadable-epics`` WARN."""
    from . import store

    project = store.project_slug(initiative)
    try:
        capabilities = _initiative_capabilities(target, initiative)
    except store.StoreUnavailable as exc:
        return (
            Finding(
                source=source,
                check=_CHECK_UNREADABLE_EPICS,
                status=DoctorStatus.WARN,
                message=f"{project} tickets are unreadable — capability caller reach cannot evaluate ({exc})",
                evidence={"project": project, "reason": str(exc)},
            ),
        )
    folder = capabilities.folder
    surface_by_cap = {cap: _last_surface(cited) for cap, cited in capabilities.citations.items()}
    specs = _prefix_specs(target)

    findings: list[Finding] = []
    for cap in capabilities.declared:
        if cap not in surface_by_cap:
            continue
        match = _PREFIXED_CAP_RE.match(cap)
        assert match is not None  # declared holds prefixed ids only
        slug, cap_n = specs.get(match["prefix"], match["prefix"]), int(match["n"])
        spec_ref = f"{project}/{slug}"
        surface = surface_by_cap[cap]
        if surface is None:
            findings.append(
                Finding(
                    source=source,
                    check=_CHECK_NO_SURFACE,
                    status=DoctorStatus.WARN,
                    message=f"{spec_ref} {cap} is covered by an entry but its citing story carries no Surface: line",
                    evidence={"project": project, "spec_slug": slug, "cap_n": cap_n, "cap": cap},
                )
            )
            continue

        fragments = _split_surface_fragments(surface)
        if not fragments:
            findings.append(
                Finding(
                    source=source,
                    check=_CHECK_NO_SURFACE,
                    status=DoctorStatus.WARN,
                    message=f"{spec_ref} {cap} has an empty Surface: line",
                    evidence={"project": project, "spec_slug": slug, "cap_n": cap_n, "cap": cap},
                )
            )
            continue

        code_fragments = [
            frag
            for frag in fragments
            # Check the annotation-stripped fragment, not the raw one: a doc file followed by a `(...)` annotation
            # does not END in a document suffix until the annotation is removed.
            if not _is_document_surface_fragment(_strip_surface_annotation(frag))
        ]
        if not code_fragments:
            findings.append(
                Finding(
                    source=source,
                    check=_CHECK_DOCUMENT_SURFACE,
                    status=DoctorStatus.WARN,
                    message=(
                        f"{spec_ref} {cap}: not applicable, document surface (no code module to scan for callers)"
                    ),
                    evidence={"project": project, "spec_slug": slug, "cap_n": cap_n, "cap": cap, "surface": surface},
                )
            )
            continue

        missing_paths: list[str] = []
        symbol_to_defining: dict[str, set[str]] = {}
        for fragment in code_fragments:
            paths = _resolve_surface_paths(target, fragment, project=project, initiative_folder=folder)
            if not paths:
                token = _surface_path_token(fragment)
                if token and "**" not in token and "*" not in token:
                    missing_paths.append(token)
                continue
            named = _named_symbols_in_fragment(fragment)
            if not named:
                # Whole-module surface fragments without a named symbol are intentionally skipped: CAP-1 targets
                # declared success-criterion symbols, not every ``def`` in a multi-thousand-line module.
                continue
            for path in paths:
                rel = path.relative_to(target).as_posix()
                for symbol in named:
                    symbol_to_defining.setdefault(symbol, set()).add(rel)

        for missing in missing_paths:
            findings.append(
                Finding(
                    source=source,
                    check=_CHECK_ABSENT_SURFACE,
                    status=DoctorStatus.WARN,
                    message=f"{spec_ref} {cap} Surface: names absent path {missing!r}",
                    evidence={
                        "project": project,
                        "spec_slug": slug,
                        "cap_n": cap_n,
                        "cap": cap,
                        "missing_path": missing,
                        "surface": surface,
                    },
                )
            )

        _prefetch_symbol_greps(target, sorted(symbol_to_defining), grep_cache=grep_cache)
        for symbol, defining_paths in sorted(symbol_to_defining.items()):
            external = _external_reference_count(
                target,
                symbol=symbol,
                defining_rel_paths=defining_paths,
                grep_cache=grep_cache,
                corpus_holder=corpus_holder,
            )
            if external > 0:
                continue
            defining_display = ", ".join(sorted(defining_paths))
            findings.append(
                Finding(
                    source=source,
                    check=_CHECK_NO_CALLER,
                    status=DoctorStatus.WARN,
                    message=(
                        f"{spec_ref} {cap}: `{symbol}` has no caller outside its own module and outside tests "
                        f"(bounded whole-word textual scan, not a call graph) — defined in {defining_display}"
                    ),
                    evidence={
                        "project": project,
                        "spec_slug": slug,
                        "cap_n": cap_n,
                        "cap": cap,
                        "symbol": symbol,
                        "defining_paths": defining_display,
                        "scan": "whole-word-textual",
                    },
                )
            )
    return tuple(findings)


def gather_caller_reach(target: Path) -> tuple[Finding, ...]:
    """CAP-1: report symbols on covered capabilities' surfaces with no external callers (doctor Story 83.3: over
    the initiatives the store holds; none when there is no store)."""
    from . import store

    try:
        names = store.initiatives(target)
    except store.StoreUnavailable:
        return ()
    grep_cache: dict[str, list[tuple[str, str]] | None] = {}
    corpus_holder: list[dict[str, list[str]] | None] = [None]
    findings: list[Finding] = []
    for initiative in names:
        findings.extend(
            _caller_reach_findings_for_project(
                target,
                initiative=initiative,
                grep_cache=grep_cache,
                corpus_holder=corpus_holder,
                source=Source.CAPABILITY_EFFECT,
            )
        )
    return tuple(findings)


def gather(target: Path) -> tuple[Finding, ...]:
    """Capability-effect gather — verified-line pass plus caller reach (CAP-1/2)."""

    def _run() -> tuple[Finding, ...]:
        from . import store

        try:
            store.initiatives(target)
        except store.StoreUnavailable as exc:
            # Story 56.4 (DOCTOR-CAP-93), doctor Story 83.3: no planning store, no subject -- one
            # cannot-evaluate WARN, never an empty result.
            return (
                Finding(
                    source=Source.CAPABILITY_EFFECT,
                    check="capability-effect-unevaluable",
                    status=DoctorStatus.WARN,
                    message="no planning store here — capability effect cannot be evaluated",
                    evidence={"reason": str(exc), UNEVALUABLE_EVIDENCE_KEY: True},
                ),
            )
        return gather_verified_line(target) + gather_caller_reach(target)

    return degrade_on_exception(
        Source.CAPABILITY_EFFECT,
        "capability-effect",
        _run,
    )
