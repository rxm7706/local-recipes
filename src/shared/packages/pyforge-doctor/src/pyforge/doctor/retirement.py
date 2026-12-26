"""The retirement map -- one shape, one parser.

A pull request that removes a ``done`` Story whose result is gone from the tree ships
``retired-<YYYY-MM-DD>.md`` beside the initiative's ticket, where a re-key map sits, and
lists the Story's key in it. ``sources/ledger.py`` (the ``ledger-regression`` verdict) is
the one reader: a ``done`` key that a map new in the judged range lists, and that is
absent at the head, is a retirement, reported as a warning, and not a regression. A
Story that lives on under another key is moved by a re-key map (``rekey.py``), never
retired.

The grammar is as small as the re-key map's:

    # comments and blank lines are ignored
    one-key

A key is what ``sources/ledger.py``'s ``plan_key`` judges a plan under: a ledger key
(``67-2-five-decks``, ``36-2``) or, for a plan that has neither a ledger key nor an epic
id, the plan's repository-relative path. Anything else on a line is *malformed*, reported
by position and never guessed at; a key listed twice is reported too. The map lists KEYS
and only keys: it carries no status, so it cannot turn a ``done`` Story that is still in
the tree into anything else.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

__all__ = (
    "RetirementMap",
    "parse_retirement",
)

#: Where a map sits and how it is named is the store adapter's (``sources/store.py``,
#: ``tracked_retirement_maps``). A line is one key: a ledger key, or a plan's path, whose
#: segments are joined by ``/`` and none of which is empty.
_LEDGER_KEY = r"[A-Za-z0-9][A-Za-z0-9._-]*"
_PLAN_PATH = r"(?:[A-Za-z0-9._-]+/)+[A-Za-z0-9._-]+"
_LINE_RE = re.compile(rf"^(?:{_LEDGER_KEY}|{_PLAN_PATH})$")


@dataclass(frozen=True)
class RetirementMap:
    """A parsed map plus everything the parser refused to guess about."""

    #: The keys the map lists, in the order it lists them, each once.
    keys: tuple[str, ...] = ()
    #: ``(line_no, text)`` for every line that is neither blank, comment nor one key.
    malformed: tuple[tuple[int, str], ...] = ()
    #: ``(line_no, key)`` for a key listed again.
    duplicates: tuple[tuple[int, str], ...] = ()

    @property
    def clean(self) -> bool:
        return not (self.malformed or self.duplicates)


def parse_retirement(text: str) -> RetirementMap:
    """Parse one map file's text. Never raises."""
    keys: list[str] = []
    malformed: list[tuple[int, str]] = []
    duplicates: list[tuple[int, str]] = []
    for no, raw in enumerate(text.splitlines(), start=1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if _LINE_RE.match(line) is None:
            malformed.append((no, raw))
            continue
        if line in keys:
            duplicates.append((no, line))
            continue
        keys.append(line)
    return RetirementMap(keys=tuple(keys), malformed=tuple(malformed), duplicates=tuple(duplicates))
