"""``seed/derive/projects_index.py`` -- derives ``_bmad-output/PROJECTS.md``'s
Projects table from the planning store's initiatives (Story 11.2; marshal
Story 139.17).

**The gap this closes.** `_bmad-output/PROJECTS.md`'s Projects table was
100% hand-maintained prose until Story 11.2, so it silently went stale as
projects were added or removed. ``derive_projects_table`` computes the
table's body (wired into ``verbs.adopt._default_commit``'s and
``verbs.update``'s ``projects-table`` region), so the table is derived, not
typed.

**Where the rows come from (marshal Story 139.17).** After the move to
BMAD v7 a project is an initiative of the program: one ``[[initiative]]``
table of the program's ``tickets/tickets.toml``, found through
``pyforge.core.planning_store.store_root`` (the estate's one resolver of
the store's paths, never a path of this module's own). A row is the
initiative's slug, the ``status`` of the initiative's own ticket file
(``tickets/<slug>/<slug>.md``), and the entry's ``description`` (its
``title`` when the description is empty). The v6 source, one row per
``_bmad-output/projects/*/.bmad-config.toml``, is no longer read.

**What left with the move.** This module also managed the active-project
marker (``resolve_active_project``) and the two top-level BMAD artifact
links (``ensure_symlinks``, ``detect_symlink_desync``). v7 has no
``planning_artifacts`` key and selects a project by ``BMAD_ACTIVE_PROJECT``
alone, so nothing read either, and marshal Story 139.17 removed them with
the ``seed.fs.symlink`` primitive they alone used.

**Why ``tomllib``, not a third-party TOML library.** The stdlib parser, no
new dependency, matching every other ``.toml``-reading module in this
package (``cli/config.py``, ``cli/loop_run.py``, ``cli/init.py``).

**Inherited limitation (review finding, pass 2): the table is re-derived
only when a verb rewrites the region.** ``detect/inventory.py``'s
``_classify_hybrid`` treats a hybrid region as conformant by MARKER
PRESENCE, never by content -- so once ``projects-table`` is inserted, a
later ``check`` does not notice the set of initiatives has changed. This is
a characteristic of every ``hybrid-managed-region`` entry, not something
specific to ``projects-table``."""

from __future__ import annotations

import tomllib
from pathlib import Path

import yaml
from pyforge.core import planning_store

from ..errors import PreconditionFailure

# The folder under the program (and under each initiative) that holds a
# container's `tickets.toml` and its children's folders -- v7's layout.
_TICKETS = "tickets"


def _escape_cell(value: str) -> str:
    """One markdown table cell, safe to splice into a ``| ... | ... |``
    row: every literal ``|`` is escaped to ``\\|`` (markdown's own escape
    for a pipe inside a table cell, so an unescaped one can never be
    mistaken for a column boundary), every ``\\r\\n``/``\\r``/``\\n`` is
    replaced with a single space -- never dropped outright, which could
    silently splice two unrelated words together -- and every literal
    backtick is escaped to ``\\``` (review finding, pass 2: the slug column
    wraps its value in a markdown code span, ```` `{slug}` ````, so an
    unescaped backtick would prematurely close that span). This is the ONE
    uniform escaping rule this module applies to every column (slug,
    status, AND description)."""
    return value.replace("\r\n", " ").replace("\r", " ").replace("\n", " ").replace("|", "\\|").replace("`", "\\`")


def _one_segment(slug: str) -> bool:
    """Whether ``slug`` names one folder under the program's ``tickets/``: no separator, not ``.`` or ``..``."""
    return bool(slug) and slug not in (".", "..") and "/" not in slug and "\\" not in slug


def _initiative_status(ticket: Path) -> str:
    """The ``status`` of the initiative ticket at ``ticket`` (its YAML frontmatter), or ``""`` when the file is
    absent, unreadable, has no frontmatter, or sets no ``status`` -- an empty cell, never a guess."""
    try:
        text = ticket.read_text(encoding="utf-8")
    except OSError, UnicodeDecodeError:
        return ""
    if not text.startswith("---\n"):
        return ""
    end = text.find("\n---", 4)
    if end == -1:
        return ""
    try:
        frontmatter = yaml.safe_load(text[4:end])
    except yaml.YAMLError:
        return ""
    if not isinstance(frontmatter, dict):
        return ""
    status = frontmatter.get("status")
    return "" if status is None else str(status).strip()


def _initiative_rows(repo_root: Path) -> list[tuple[str, str, str]]:
    """One ``(slug, status, description)`` per ``[[initiative]]`` table of the program's ``tickets.toml``, in the
    file's order; an empty list when the file is absent or unreadable."""
    store = planning_store.store_root(repo_root)
    try:
        document = tomllib.loads((store / _TICKETS / "tickets.toml").read_text(encoding="utf-8"))
    except OSError, UnicodeDecodeError, tomllib.TOMLDecodeError:
        return []
    tables = document.get("initiative")
    if not isinstance(tables, list):
        return []
    rows: list[tuple[str, str, str]] = []
    seen: set[str] = set()
    for table in tables:
        if not isinstance(table, dict):
            continue
        slug = str(table.get("slug") or "").strip()
        if not slug:
            continue
        if slug in seen:
            raise PreconditionFailure(
                f"duplicate initiative slug {slug!r} in {store / _TICKETS / 'tickets.toml'}",
                remedy="give each [[initiative]] of the program's tickets.toml a distinct slug",
            )
        seen.add(slug)
        description = str(table.get("description") or "").strip() or str(table.get("title") or "").strip()
        status = _initiative_status(store / _TICKETS / slug / f"{slug}.md") if _one_segment(slug) else ""
        rows.append((slug, status, description))
    return rows


def derive_projects_table(repo_root: Path) -> str:
    """The Projects table's body -- a markdown table with one row per
    initiative of the planning store under ``repo_root``, sorted
    deterministically by slug.

    A missing or unreadable program ``tickets.toml`` produces the header-only
    table (no crash). Every cell of every column is escaped via
    ``_escape_cell`` before rendering. Two ``[[initiative]]`` tables with one
    slug raise ``PreconditionFailure`` naming it, rather than rendering two
    identical-looking rows -- this package's "ambiguity is refused loudly"
    convention.

    This function never writes anything -- it returns a plain ``str``, the
    region BODY ``verbs.adopt._default_commit`` and ``verbs.update`` splice
    into ``_bmad-output/PROJECTS.md`` through the real ``regions.apply``
    machinery."""
    rows = sorted(_initiative_rows(repo_root), key=lambda row: row[0])
    lines = ["| Slug | Status | Description |", "|------|--------|-------------|"]
    for slug, status, description in rows:
        lines.append(f"| `{_escape_cell(slug)}` | {_escape_cell(status)} | {_escape_cell(description)} |")
    return "\n".join(lines) + "\n"
