"""factory-status page data — reads the BMAD ticket tree, agent-readably (§ 13.2).

Renders, as ONE deterministic semantic table, the factory state from atlas's ticket tree,
read from the repository root the page is given (atlas Story 54.2):
  * one row for each ticket ``pyforge.core.ticket_tree.read_statuses`` returns for atlas, in
    build order (the ticket's reference and status), the tracked tree a fresh clone and CI
    show the same as an operator's checkout does (atlas Story 54.1),
  * one row for the initiative ticket's own frontmatter ``status``.

The table carries a **build timestamp** (AD-17 — authoring-feeding pages carry build
stamps). The stamp is INJECTED (``build_stamp`` argument), never read from
``datetime.now()`` at import, so the page is deterministic under the gate.

All reads are plain filesystem + YAML/TOML (offline, no process). A tree that is absent or
does not parse, or an initiative ticket with no status, degrades to an empty contribution
(never a crash, never fabricated status).
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

import pandas as pd
import yaml
from pyforge.core import planning_store, ticket_tree

FRAME_COLUMNS = ["source", "artifact", "key", "status"]
STATION = "atlas"
TICKET_SOURCE = "ticket-tree"


class _StrictSafeLoader(yaml.SafeLoader):
    """A SafeLoader that additionally rejects YAML aliases (billion-laughs / entity-expansion
    resource exhaustion) and duplicate mapping keys — the BMAD artifacts are developer-owned but
    the loader hardening is cheap defense-in-depth (Gemini #87)."""

    def compose_node(self, parent, index):  # type: ignore[override]
        if self.check_event(yaml.AliasEvent):
            raise yaml.YAMLError("YAML aliases are not allowed")
        return super().compose_node(parent, index)

    def construct_mapping(self, node, deep=False):  # type: ignore[override]
        seen: set = set()
        for key_node, _ in node.value:
            key = self.construct_object(key_node, deep=deep)
            if key in seen:
                raise yaml.YAMLError(f"duplicate key {key!r}")
            seen.add(key)
        return super().construct_mapping(node, deep=deep)


def default_repo_root() -> Path:
    # Walk up to the repo root so this resolves whether run from the source tree or an installed
    # layout (a hardcoded parents[N] is fragile). Anchor on ``.git`` — a UNIQUE repo-root marker:
    # ``pixi.toml`` is NOT unique (the pyforge-atlas member ships its own), so a pixi.toml walk
    # would stop at the member dir and miss ``_bmad-output/`` (Gemini #87, corrected).
    current = Path(__file__).resolve()
    for parent in current.parents:
        if (parent / ".git").exists() or (parent / "_bmad-output").is_dir():
            return parent
    # Fallback: the historical source-tree depth (dashboard→atlas→pyforge→src→member→packages
    # →shared→src→root).
    return current.parents[8] if len(current.parents) > 8 else current


def _parse_frontmatter(text: str) -> dict[str, Any]:
    """Parse a leading ``---``-delimited YAML frontmatter block; {} if absent/malformed."""
    if not text.startswith("---"):
        return {}
    parts = text.split("---", 2)
    if len(parts) < 3:
        return {}
    try:
        parsed = yaml.load(parts[1], Loader=_StrictSafeLoader)
    except yaml.YAMLError:
        return {}
    return parsed if isinstance(parsed, dict) else {}


def _ticket_rows(root: Path) -> list[dict[str, str]]:
    """One row for each ticket of atlas's initiative, in build order; none when the tree is absent or does not
    parse."""
    try:
        tickets = ticket_tree.read_statuses(root, STATION)
    except ticket_tree.TicketTreeError, OSError, UnicodeDecodeError:
        return []
    return [
        {"source": TICKET_SOURCE, "artifact": "ticket", "key": ticket.ref, "status": ticket.status}
        for ticket in tickets
    ]


def _initiative_row(root: Path) -> dict[str, str] | None:
    """The initiative ticket's frontmatter ``status`` as a row, sourced by the file's name; None when the file is
    missing or unreadable, does not parse, or carries no status."""
    folder = planning_store.initiative_dir(root, STATION)
    path = folder / f"{folder.name}.md"
    try:
        text = path.read_text(encoding="utf-8-sig")
    except OSError, UnicodeDecodeError:
        return None
    status = _parse_frontmatter(text).get("status")
    if status is None:
        return None
    return {"source": path.name, "artifact": "frontmatter", "key": "status", "status": str(status)}


def build_factory_status_frame(*, build_stamp: str, planning_root: str | Path | None = None) -> pd.DataFrame:
    """The deterministic factory-status table (AD-17 build stamp is row 0).

    ``build_stamp`` is injected (deterministic under test); ``planning_root`` is the repository root a ticket tree
    is read from, ``default_repo_root()`` by default, and injectable for the gate's fixtures.
    """
    root = Path(planning_root) if planning_root is not None else default_repo_root()
    rows: list[dict[str, str]] = [
        # AD-17: the build timestamp travels IN the rendered surface, row 0.
        {"source": "build", "artifact": "build_stamp", "key": "generated_at", "status": build_stamp}
    ]
    rows.extend(_ticket_rows(root))
    # Only contribute a row when the initiative ticket actually yields a status — a missing/malformed
    # ticket contributes ZERO rows, exactly like the tree above.
    # (Reviewer-B S1: appending str(None) rendered a literal "None" status an agent could
    # not distinguish from a real None; the "never fabricated status" contract wins.)
    initiative = _initiative_row(root)
    if initiative is not None:
        rows.append(initiative)
    return pd.DataFrame(rows, columns=FRAME_COLUMNS)
