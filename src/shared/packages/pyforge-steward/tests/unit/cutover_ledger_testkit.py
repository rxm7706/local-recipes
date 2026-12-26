"""The notation the capability-ledger tests write a fixture's capabilities in, one line each.

``- **CAP-2 — all IO is catalog-declared.** (ready 2026-10-18)`` is a capability with its number, its handle and its
marker; ``pap:`` or ``daf:`` before ``CAP`` is an id space of its own. The tests turn each into a requirement line of an
initiative ticket and a row of the capability id map.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

_LINE = re.compile(r"^- \*\*(?:(?P<space>pap|daf):)?CAP-(?P<n>\d+) — (?P<handle>.+?)\*\*(?P<rest>.*)$", re.MULTILINE)
#: A dated status group wins over any other status word of the line.
_PINNED = re.compile(r"\((?:ready|shipped|retired) \d{4}-\d{2}-\d{2}[^)]*\)")
_STATUS_WORD = re.compile(r"\((?:ready|shipped|retired|minted|unbuilt|deleted|never built)\b[^)]*\)?", re.IGNORECASE)
_BARE_RETIRED = re.compile(r"RETIRED \d{4}-\d{2}-\d{2}")


@dataclass(frozen=True)
class Capability:
    """One capability of a fixture: its id space (``""``, ``pap`` or ``daf``), number, handle and marker."""

    space: str
    n: int
    handle: str
    marker: str

    def ledger(self, spec: str) -> str:
        """Its unprefixed ledger id: the id space's, else its Spec's."""
        return f"{self.space or spec}:CAP-{self.n}"


def capabilities(body: str) -> list[Capability]:
    """The capabilities ``body`` writes, in order."""
    found: list[Capability] = []
    for hit in _LINE.finditer(body):
        line = hit.group(0)
        status = _PINNED.search(line) or _STATUS_WORD.search(line) or _BARE_RETIRED.search(line)
        found.append(Capability(hit["space"] or "", int(hit["n"]), hit["handle"], status.group(0) if status else ""))
    return found
