#!/usr/bin/env python3
"""Rewrite every live citation of a capability outside the store to its prefixed id (steward Story 165.13,
STEWRD-CAP-195; operator rulings 2026-12-07 (aj): 'v7.2 ids everywhere (Recommended)' and (be): 'Prefix every Spec').

Outside the program store a citation is the plain prefixed id. This script reads the other forms a writer may use:
``spec-x CAP-n``, ``spec-x:CAP-n``, a short alias with a colon (``fnd:CAP-12``), a bare ``CAP-n`` beside a Spec's
name, and a list one of these begins, and writes each as the id the map gives it. It holds no prefix or id of its own:

* the map, ``docs/foundry/capability-id-map.yaml``, is read through ``ad_citation_check._read_id_map``: a form
  resolves when a row's ``cited_as`` lists it, or the map's ``dated_forms`` does and its id is still a row (the rule
  of the check, so the two never disagree on what a form names); a qualifier is one the table's ``cited_by`` lists;
* a line is cut into citations by ``line_tokens``: a list is ids with only list glue between two neighbours;
* a station's bare name (``steward CAP-165``) names that station's own Spec (steward bug 164.21): the stations are the
  table's rows whose initiative bears the Spec's own name, and ``cite_tokens`` below reads the form for this script
  and for the check.

Four kinds of citation are rewritten, each to the id the map gives its form:

* qualified: a ``CAP-n`` after a qualifier the table lists, with a colon, a space, a possessive or markup between
  (``spec-x CAP-n``, ``spec-x:CAP-n``, ``fnd:CAP-n``, ``pyforge-x:CAP-n``, ```spec-x` CAP-n``, ``spec-x's CAP-n``),
  or right after a station's bare name, with no colon and no possessive (``doctor CAP-n``);
* continued: a bare ``CAP-n`` that continues a list a qualified or a prefixed id begins (``spec-x CAP-1 and CAP-2``);
* named: any other bare ``CAP-n`` on a line that names a Spec before it, read as that Spec's when every Spec the line
  names before it is the same one and no other owner's word stands just before it (``unifying CAP-6`` is listed);
* qualifier: a Spec's name (or a short alias) left in front of its own prefixed id (``spec-x:X-CAP-n``): outside the
  store a citation is the plain prefixed id (operator ruling (ch), 2026-12-17, 'Plain prefixed id (Recommended)').

A citation loses its qualifier where the qualifier stands alone before it: ``spec-x CAP-n`` and ```spec-x` CAP-n``
become ``X-CAP-n``, and a Spec's name that stands before a short alias of the same Spec goes with it
(``spec-x fnd:CAP-n``). Where a bracket stands between, the qualifier stays and the id after it takes the prefix. A citation the map holds no row for stays as written and is listed with its reason, so
every id written is a row of the map. Two guards keep a reading from naming the wrong owner: a bare id is not read as
the line's Spec's (a named or a continued one) when the same file cites that number with the same item marker
(``CAP-6 (c)``) under another prefix; and a list one id of which cannot be placed stays whole as written, never half in
the new form (``spec-x CAP-7; CAP-282`` does not become ``X-CAP-7; CAP-282``).

Two kinds stay as written, with a list they begin, and are listed, because a person writes the id. A station's
possessive (``doctor's CAP-93``) means that station's own capability or another Spec's that the station carries out. A
citation split over two lines has its Spec's or station's name, whole or cut at a hyphen (``spec-pyforge-``), at the
end of the line above the ``CAP-n``, and the person takes the name out of that line.

A ``CAP-n`` on a line that names no Spec before it is no form this script can place: it is neither counted nor changed.
Forms the table does not list (an absorbed Spec's ``spec-marshal-token-economy CAP-22``, ``hub:CAP-3``) are not the
map's and are left, as the check leaves them.

Where: every tracked text file outside the store (``pyforge.core.planning_store.store_root``) that the list
``scripts/cap_citation_files.toml`` does not set aside. The list is the judgment of which files are live: its
``[dated]`` entries are dated records (Dream entries, memlogs, retros, change logs, files named by their date; a ``[live]`` entry, such as team memory, wins over a dated glob), its ``[elsewhere]`` entries are files another Story rewrites (named in each reason), and its ``[kept]``
entries hold the other forms as their subject (the map, the checks that read the forms, their tests and stamped
records); every other file is live. In a Python file only comments and docstrings are read: a
string constant is behaviour (help, output, a pattern, a fixture). In a team-memory record the ``**Why:**`` paragraph
keeps the form it had (the Story's rule; the rule and its *How to apply* take the prefixed id).

    python scripts/cap_citation_rewrite.py            # what --write would change, and each citation it cannot place
    python scripts/cap_citation_rewrite.py --write    # rewrite the live files
    python scripts/cap_citation_rewrite.py --list     # each file holding another form than the id, and its judgment

The counts it prints hold ``before = written + not resolved``. A second ``--write`` changes nothing. Exit 0 done;
2 it cannot run (no git work tree, an unreadable map or list).
"""

from __future__ import annotations

import argparse
import ast
import io
import re
import subprocess
import sys
import tokenize
import tomllib
from dataclasses import dataclass, field
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
_SCRIPTS = Path(__file__).resolve().parent
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

import ad_citation_check
from pyforge.core import planning_store

LIST_REL = "scripts/cap_citation_files.toml"
MAP_REL = ad_citation_check._ID_MAP_RELPATH

#: The words that, standing just before a bare ``CAP-n``, name an owner the line's Spec names may not be: the shorthand
#: for the Specs the estate cited by a word (``unifying CAP-6``). Such a citation is listed. A station's name is none
#: of them: it names the station's own Spec (``Forms.stations``).
OWNER_WORDS = frozenset(
    {
        "core",
        "guild",
        "unifying",
        "foundry",
        "cutover",
        "platform",
        "kit",
    }
)
_OWNER_BEFORE = re.compile(r"(?<![A-Za-z0-9_-])([a-z]+)(?:'s|’s)?[`*]*\s+[`*(\[]*$")
#: The word a bare ``CAP-n`` stands right after, read as a station's name when ``Forms.stations`` holds it: the gap is
#: the one read after a Spec's name, without the colon. A word after a dot or a slash is part of a module's
#: name or a path, and a name that ends in ``s`` may take the apostrophe alone (``atlas'``).
_WORD_BEFORE = re.compile(
    r"(?<![A-Za-z0-9_./-])(?P<word>[A-Za-z]+)[`*]*(?P<possessive>['’][sS]|(?<=[sS])['’])?[`*]*\s+[`*(\[]*$"
)
#: What stands before the first word of a line that goes on with the line above: its comment marker.
_LINE_MARKER = re.compile(r"^\s*(?:#:?|//|\*|>)?\s*")
#: A Spec's name cut at a hyphen by a line's end (``spec-pyforge-``).
_CUT_NAME = re.compile(r"(?<![A-Za-z0-9_-])spec-(?:[a-z0-9]+-)*$")
_SPEC_NAME = re.compile(r"(?<![A-Za-z0-9_-])(spec-[a-z][a-z0-9]*(?:-[a-z0-9]+)*)")
_QUALIFIER_GAP = re.compile(
    r"(?P<close>[`*]*)(?:'s|’s)?(?P<close2>[`*]*)(?P<sep>:\s*|\s+)(?P<open>[`*]*)"
)
_WHY = re.compile(r"^\*\*Why:\*\*")
_HOW = re.compile(r"^\*\*How to apply:\*\*")


class CannotRun(Exception):
    """The script cannot judge (exit 2)."""


# --------------------------------------------------------------------------------------------- the tokens of a line

_CAP = re.compile(r"(?<![A-Za-z0-9_])CAP-(\d+)(?![0-9])")
#: A citation's qualifier, read back from the token: ``spec-<slug>`` (a colon, a space or a possessive between) or a
#: short ``<word>:`` prefix; ``spec-<digit>…`` is a story spec's file name, never a qualifier.
QUAL_SPEC = re.compile(
    r"(?<![A-Za-z0-9_-])(spec-[a-z][a-z0-9]*(?:-[a-z0-9]+)*)[`*]*(?:'s|’s)?[`*]*(?::|\s)\s*[`*(\[]*$"
)
QUAL_WORD = re.compile(r"(?<![A-Za-z0-9_-])([a-z][a-z0-9]*(?:-[a-z0-9]+)*):[`*]*$")
_GLUED_BEFORE = re.compile(r"(?<![A-Za-z0-9_-])([A-Z][A-Z0-9]{0,5})-$")
#: A list is CAP ids with only list glue between two neighbours (a comma, a semicolon, ``/``, ``&``, ``+``, ``and``,
#: ``or``, ``to``, ``through``, a dash, ``..``, ``…``), markup, a possessive and one parenthetical remark allowed.
_GLUE = re.compile(
    r"^(?:'s|’s)?[`*)\]]*\s*(?:\([^()]*\))?\s*(?:,\s*and|,\s*or|;\s*and|,|;|/|&|\+|and|or|to|through|–|—|-|\.\.+|…)?"
    r"\s*[`*(\[]*(?:[A-Z][A-Z0-9]{0,5}-)?$"
)
#: What ``_GLUE`` counts as a separator.
_LIST_SEPARATOR = re.compile(r",|;|/|&|\+|\band\b|\bor\b|\bto\b|\bthrough\b|–|—|-|\.\.|…")
_LINE_OPENING = re.compile(r"[\s>*`(\[-]*$")  # what may stand before the first id of a line
_ARROW = re.compile(r"(?:←|<-|→|->)\s*[`*(\[]*$")
#: What follows an id on the left-hand side of a re-key, ``CAP-1 -> CAP-288``: a forward arrow, then a capability id
#: (or the line's end, where the re-key wraps).
_REKEY = re.compile(
    r"^[`*)\]]*\s*(?:→|->)\s*(?:[`*(\[]*(?:(?:spec-[a-z][a-z0-9-]*[`*]*[:\s]\s*|[a-z][\w-]*:)[`*]*)?"
    r"(?:[A-Z][A-Z0-9]{0,5}-)?CAP-\d+|$)"
)


def _starts_pair(line: str, tok: dict, prev: dict, between: str) -> bool:
    """A bare id on the left of a re-key (`CAP-1 -> CAP-288`) opens its own pair, never a list the id before it ends:
    when only a bracket joins the two (`CAP-291 (CAP-1 -> ...`), or when the list before it is led by an arrow (the
    targets of one re-key and the left-hand id of the next, `CAP-288, CAP-2 -> CAP-289`), on this line or, when the
    list opens the line, at the end of the line before (a re-key wrapped after its arrow)."""
    if _REKEY.match(line[tok["end"]:]) is None:
        return False
    head = prev.get("head", prev)
    cut = head["start"] - (len(head["prefix"]) + 1 if head["prefix"] else 0)
    return _LIST_SEPARATOR.search(between) is None or _ARROW.search(line[:cut]) is not None or _LINE_OPENING.match(line[:cut]) is not None


def line_tokens(line: str) -> list[dict]:
    """Every `CAP-<n>` of one line with how it is cited: `prefixed` (`<PREFIX>-CAP-n`), `qualified` (a Spec name or a
    short prefix stands before it), `continued` (it continues a list), `bare`, or `glued` (part of another word)."""
    out: list[dict] = []
    prev: dict | None = None
    for m in _CAP.finditer(line):
        tok = {"start": m.start(), "end": m.end(), "n": int(m.group(1)), "kind": "bare", "qual": "", "prefix": ""}
        head = line[: m.start()]
        glued = _GLUED_BEFORE.search(head)
        after = line[m.end(): m.end() + 2]
        if re.match(r"-[A-Za-z0-9]", after):
            tok["kind"] = "glued"
        elif glued:
            tok["kind"], tok["prefix"] = "prefixed", glued.group(1)
            qual_head = head[: glued.start()]
            qm = QUAL_SPEC.search(qual_head) or QUAL_WORD.search(qual_head)
            tok["qual"] = qm.group(1) if qm else ""
        elif head.endswith("-"):
            tok["kind"] = "glued"
        elif (qm := QUAL_SPEC.search(head)) is not None and not re.match(r"spec-\d", qm.group(1)) or (qm := QUAL_WORD.search(head)) is not None:
            tok["kind"], tok["qual"] = "qualified", qm.group(1)
        if tok["kind"] in ("bare", "prefixed") and prev is not None and prev["kind"] != "glued" and not tok["qual"]:
            between = line[prev["end"]: m.start() - (len(tok["prefix"]) + 1 if tok["prefix"] else 0)]
            listed = tok["kind"] == "bare" or prev["kind"] in ("qualified", "continued", "prefixed")
            pair = tok["kind"] == "bare" and _starts_pair(line, tok, prev, between)
            if _GLUE.match(between) and listed and not pair:
                if tok["kind"] == "bare":
                    tok["kind"] = "continued" if prev["kind"] in ("qualified", "continued", "prefixed") else "bare"
                tok["head"] = prev.get("head", prev)
        out.append(tok)
        prev = tok
    return out


# ----------------------------------------------------------------------------------------------------- the map


@dataclass(frozen=True)
class Forms:
    """What the map says: each other form -> its prefixed id, the ids, each qualifier's prefix, and each
    station's bare name -> the qualifier of its own Spec."""

    by_form: dict[str, str]
    ids: frozenset[str]
    qualifier_prefix: dict[str, str]
    prefixes: frozenset[str]
    stations: dict[str, str] = field(default_factory=dict)

    def qualified(self, qualifier: str, n: int) -> str | None:
        """The id of ``qualifier`` and number ``n``: the colon form, else the space form (a ``spec-`` name's)."""
        return self.by_form.get(f"{qualifier}:CAP-{n}") or self.by_form.get(
            f"{qualifier} CAP-{n}"
        )

    def prefixed(self, prefix: str, n: int) -> str | None:
        found = f"{prefix}-CAP-{n}"
        return found if found in self.ids else None


def load_forms(root: Path) -> Forms:
    try:
        data = ad_citation_check._read_id_map(root)
    except (OSError, ValueError) as exc:
        raise CannotRun(f"{MAP_REL} is unreadable: {exc}") from None
    ids = frozenset(str(row["id"]) for row in data["capabilities"])
    by_form = {
        str(form): str(row["id"])
        for row in data["capabilities"]
        for form in row.get("cited_as") or ()
    }
    # a dated form resolves while its id is still a row of the map (marshal Story 139.19's rule)
    by_form.update(
        {
            str(e["form"]): str(e["id"])
            for e in data.get("dated_forms", [])
            if str(e["id"]) in ids
        }
    )
    qualifier_prefix = {
        str(q): str(row["prefix"])
        for row in data["prefixes"]
        for q in row.get("cited_by") or ()
    }
    # a station's own Spec is the one its initiative is named after; ``pyforge-core``, in marshal's, takes no bare name
    stations = {
        str(row["spec"]).removeprefix("pyforge-"): str(row["spec"])
        for row in data["prefixes"]
        if row.get("initiative") == f"initiative-{row.get('spec')}"
    }
    return Forms(
        by_form,
        ids,
        qualifier_prefix,
        frozenset(str(row["prefix"]) for row in data["prefixes"]),
        stations,
    )


def cite_tokens(line: str, forms: Forms, above: str = "") -> list[dict]:
    """``line_tokens`` of one line, and one form more: a bare ``CAP-n`` right after a station's name is qualified by
    that station's own Spec (``station``), and the bare ids of a list it begins continue it. A token after the name's
    possessive says so (``possessive``): its Spec is one reading of two. The line's first citation may begin on the
    line ``above`` it (``split``)."""
    toks = line_tokens(line)
    if toks:
        toks[0].update(_split_citation(above, line, toks[0], forms))
    for tok in toks:
        if tok["kind"] != "bare":
            continue
        m = _WORD_BEFORE.search(line[: tok["start"]])
        if m is not None and (spec := forms.stations.get(m["word"].lower())):
            tok["kind"], tok["qual"] = "qualified", spec
            tok["station"], tok["possessive"] = True, m["possessive"] is not None
        elif tok.get("head", tok)["kind"] == "qualified":
            tok["kind"] = "continued"
    return toks


def _split_citation(above: str, line: str, tok: dict, forms: Forms) -> dict:
    """What a line's first citation is when the name that qualifies it, whole or cut at a hyphen, ends the line
    ``above``: the reading of the two as one line, and the text it has there (``split``); empty when the line above
    ends in no such name."""
    if not above.strip():
        return {}
    word, own = above.split()[-1], _LINE_MARKER.sub("", line, count=1)
    joined = word + ("" if word[-1] in "-:" else " ") + own
    moved = len(joined) - len(line)
    cut_name = _CUT_NAME.search(word)
    if cut_name and tok["prefix"] and own.startswith(f"{tok['prefix']}-CAP-"):
        return {"split": joined[cut_name.start() : tok["end"] + moved]}
    at = tok["start"] + moved
    read = next((r for r in cite_tokens(joined, forms) if r["start"] == at), None)
    if read is None or not read["qual"]:
        return {}
    start, span = _qualifier_span(joined, read, forms)
    if start >= len(word):
        return {}
    if read["prefix"] and (
        span is None or forms.qualifier_prefix.get(read["qual"]) != read["prefix"]
    ):
        return {}  # a bracket between, or a name of another Spec
    return {
        "kind": read["kind"],
        "qual": read["qual"],
        "possessive": read.get("possessive", False),
        "split": joined[start : read["end"]],
    }


def _by_hand(tok: dict, found: str) -> tuple[str, str] | None:
    """The kind of a citation ``--write`` leaves to a person, and what the person writes; None for any other."""
    if tok.get("possessive"):
        return "possessive", (
            f"write the prefixed id by hand: {found} is one reading, "
            "another Spec's capability the station carries out the other"
        )
    if "split" in tok:
        return "split", (
            f"write {found} by hand, without the name: the citation stands on two lines"
        )
    return None


# ----------------------------------------------------------------------------------------------------- the list


@dataclass(frozen=True)
class Judgment:
    """What the list says of one file: its class (``live``, ``dated``, ``elsewhere`` or ``kept``), why, the lines of a
    live file kept as written, and the citations of a live file recorded as not resolved (form -> why)."""

    judged: str
    reason: str = ""
    keep_lines: tuple[str, ...] = ()
    unresolved: dict[str, str] = field(default_factory=dict)


#: The classes of the list that judge a file, in the order they win over one another.
_CLASSES = ("live", "dated", "elsewhere", "kept")


@dataclass(frozen=True)
class Judgments:
    """The tracked list: per class, a path or glob -> its reason (a ``[kept]`` table may keep lines only)."""

    dated: dict[str, str]
    elsewhere: dict[str, str]
    kept: dict[str, str | dict]
    unresolved: dict[str, dict[str, str]] = field(default_factory=dict)
    live: dict[str, str] = field(default_factory=dict)

    def entries(self) -> list[tuple[str, str]]:
        """Every key of the list with its class (for the check's stale-entry rule)."""
        out = [(k, name) for name in _CLASSES for k in getattr(self, name)]
        return out + [(k, "unresolved") for k in self.unresolved]

    def of(self, rel: str) -> Judgment:
        """The judgment of ``rel``. An exact path wins over a glob; among either the class order is live, dated,
        elsewhere, kept. A file no key names is live."""
        found: tuple[str, str | dict] | None = None
        for name in _CLASSES:
            table = getattr(self, name)
            if rel in table:
                found = (name, table[rel])
                break
        if found is None:
            path = PurePosixPath(rel)
            for name in _CLASSES:
                for pattern, value in getattr(self, name).items():
                    if _is_glob(pattern) and path.full_match(pattern):
                        found = (name, value)
                        break
                if found:
                    break
        unresolved = self.unresolved.get(rel, {})
        if found is None:
            return Judgment("live", unresolved=unresolved)
        name, value = found
        if isinstance(value, dict):  # a [kept] table: the named lines only
            return Judgment(
                "live", str(value["reason"]), tuple(value["lines"]), unresolved
            )
        if name == "live":  # a file a dated glob would catch by its name, judged live
            return Judgment("live", value, (), unresolved)
        return Judgment(name, value)


def _is_glob(key: str) -> bool:
    return any(ch in key for ch in "*?[")


def load_judgments(root: Path, path: Path | None = None) -> Judgments:
    path = path or root / LIST_REL
    try:
        data = tomllib.loads(path.read_text(encoding="utf-8"))
    except (OSError, tomllib.TOMLDecodeError) as exc:
        raise CannotRun(f"{LIST_REL} is unreadable: {exc}") from None
    tables: dict[str, dict] = {}
    for name in (*_CLASSES, "unresolved"):
        table = data.get(name, {})
        if not isinstance(table, dict):
            raise CannotRun(f"{LIST_REL}: [{name}] is not a table")
        for key, value in table.items():
            if name == "kept" and isinstance(value, dict):
                ok = (
                    isinstance(value.get("reason"), str)
                    and value["reason"].strip()
                    and isinstance(value.get("lines"), list)
                    and value["lines"]
                    and all(isinstance(v, str) and v for v in value["lines"])
                    and not _is_glob(key)
                )
            elif name == "unresolved":
                ok = (
                    isinstance(value, dict)
                    and value
                    and all(isinstance(v, str) and v.strip() for v in value.values())
                    and not _is_glob(key)
                )
            else:
                ok = isinstance(value, str) and value.strip()
            if not ok:
                raise CannotRun(
                    f"{LIST_REL}: [{name}] {key!r} carries no reason (or a [kept] table no lines)"
                )
        tables[name] = dict(table)
    return Judgments(
        tables["dated"],
        tables["elsewhere"],
        tables["kept"],
        tables["unresolved"],
        tables["live"],
    )


# ----------------------------------------------------------------------------------------------------- one text


@dataclass(frozen=True)
class Change:
    line: int  # 1-based
    form: str  # the text the citation had, its qualifier included
    id: str
    kind: str  # qualified, continued, named or qualifier


@dataclass(frozen=True)
class Unplaced:
    line: int
    form: str
    reason: str
    kind: (
        str  # qualified, continued, named, possessive, split, or one a list holds whole, as written: list, or held
        # where a station's name begins the list
    )
    recorded: bool = False  # the list records it, with this reason


@dataclass
class Plan:
    text: str
    changes: list[Change] = field(default_factory=list)
    unplaced: list[Unplaced] = field(default_factory=list)

    @property
    def before(self) -> int:
        return len(self.changes) + len(self.unplaced)


def _line_starts(text: str) -> list[int]:
    starts, pos = [], 0
    for line in text.split("\n"):
        starts.append(pos)
        pos += len(line) + 1
    return starts


_DOC_OWNERS = (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)
_BLOCKS = ("body", "orelse", "finalbody", "handlers", "cases")


def _docstrings(tree: ast.Module) -> list[ast.Constant]:
    """Each docstring: the string a module, class or function body starts with. Only statements are walked."""
    found: list[ast.Constant] = []
    stack: list[ast.AST] = [tree]
    while stack:
        node = stack.pop()
        body = getattr(node, "body", None)
        if isinstance(node, _DOC_OWNERS) and body:
            first = body[0]
            if (
                isinstance(first, ast.Expr)
                and isinstance(first.value, ast.Constant)
                and isinstance(first.value.value, str)
            ):
                found.append(first.value)
        for block in _BLOCKS:
            children = getattr(node, block, None)
            if isinstance(children, list):
                stack.extend(
                    c
                    for c in children
                    if isinstance(c, (ast.stmt, ast.excepthandler, ast.match_case))
                )
    return found


class PythonScope:
    """Which characters of a Python file are a comment or a docstring, worked out only when a citation asks: the
    docstrings through ``ast`` (statements only), the comments through ``tokenize`` (the file read once, and only
    when a citation outside every docstring needs it). A file that does not parse has no scope."""

    def __init__(self, text: str) -> None:
        self.text = text
        self._lines = text.split("\n")
        self._starts = _line_starts(text)
        self._docstrings: list[tuple[int, int]] | None = None
        self._comments: list[tuple[int, int]] | None = None
        self.parses = True

    def _char(self, row: int, col: int, *, utf8: bool) -> int:
        if utf8:
            line = self._lines[row - 1]
            col = len(line.encode("utf-8")[:col].decode("utf-8", errors="ignore"))
        return self._starts[row - 1] + col

    def _docstring_spans(self) -> list[tuple[int, int]]:
        if self._docstrings is None:
            try:
                tree = ast.parse(self.text)
            except (SyntaxError, ValueError):
                self.parses, self._docstrings = False, []
                return self._docstrings
            spans = []
            for v in _docstrings(tree):
                assert v.end_lineno is not None and v.end_col_offset is not None
                spans.append(
                    (
                        self._char(v.lineno, v.col_offset, utf8=True),
                        self._char(v.end_lineno, v.end_col_offset, utf8=True),
                    )
                )
            self._docstrings = spans
        return self._docstrings

    def _comment_spans(self) -> list[tuple[int, int]]:
        if self._comments is None:
            try:
                tokens = tokenize.generate_tokens(io.StringIO(self.text).readline)
                self._comments = [
                    (self._char(*t.start, utf8=False), self._char(*t.end, utf8=False))
                    for t in tokens
                    if t.type == tokenize.COMMENT
                ]
            except (tokenize.TokenError, SyntaxError, ValueError):
                self.parses, self._comments = False, []
        return self._comments

    def holds(self, at: int) -> bool:
        """True when character ``at`` is inside a comment or a docstring."""
        if any(a <= at < b for a, b in self._docstring_spans()):
            return self.parses
        return self.parses and any(a <= at < b for a, b in self._comment_spans())


def memory_kept_zones(text: str) -> list[tuple[int, int]]:
    """A team-memory record's ``**Why:**`` paragraph, up to its ``**How to apply:**``: it keeps the form it had."""
    zones, starts, lines = [], _line_starts(text), text.split("\n")
    open_at: int | None = None
    for i, line in enumerate(lines):
        if _WHY.match(line) and open_at is None:
            open_at = starts[i]
        elif _HOW.match(line) and open_at is not None:
            zones.append((open_at, starts[i]))
            open_at = None
    if open_at is not None:
        zones.append((open_at, len(text)))
    return zones


def _is_memory_record(rel: str) -> bool:
    parts = PurePosixPath(rel).parts
    return (
        len(parts) >= 4
        and parts[:2] == (".agents", "memory")
        and parts[2] != "hubs"
        and rel.endswith(".md")
    )


def _qualifier_span(
    line: str, tok: dict, forms: Forms
) -> tuple[int, tuple[int, int] | None]:
    """Where a citation's qualifier starts, and the span to drop with it: the qualifier, the markup around it and the
    separator; None where it must stay (a bracket or other text between, or markup that does not pair). A short alias
    (``fnd:``) takes the Spec's name that stands before it with it, when that name is the same Spec's
    (``spec-python-foundry-cutover fnd:CAP-8``): the whole qualifier goes (operator ruling (ch), 2026-12-17)."""
    # a prefixed id (``DOCTOR-CAP-22``) has its prefix glued to the number: the qualifier stands before the prefix
    anchor = tok["start"] - (len(tok["prefix"]) + 1 if tok["prefix"] else 0)
    head = line[:anchor]
    m = QUAL_SPEC.search(head)
    alias = False
    if m is None or re.match(r"spec-\d", m.group(1)):
        m = QUAL_WORD.search(head)
        alias = m is not None
        m = m or _WORD_BEFORE.search(head)
    assert m is not None, "the tokenizer read a qualifier here"
    start = m.start(1)
    gap = _QUALIFIER_GAP.fullmatch(head[m.end(1) :])
    if gap is None:
        return start, None
    close = gap.group("close") + gap.group("close2")
    if close:
        if not head[:start].endswith(close):
            return start, None
        start -= len(close)
    if alias:
        named = _spec_before_alias(head[: m.start(1)], m.group(1), forms)
        start = start if named is None else named
    return start, (start, anchor - len(gap.group("open")))


def _spec_before_alias(before: str, alias: str, forms: Forms) -> int | None:
    """Where the Spec's name that stands just before a short alias starts (markup included), when it names the same
    Spec as the alias; None otherwise (a name of another Spec, a bracket or other text between)."""
    m = QUAL_SPEC.search(before)
    if m is None or re.match(r"spec-\d", m.group(1)):
        return None
    prefix = forms.qualifier_prefix.get(alias)
    if prefix is None or forms.qualifier_prefix.get(m.group(1)) != prefix:
        return None
    gap = _QUALIFIER_GAP.fullmatch(before[m.end(1) :])
    if gap is None or gap.group("open"):
        return None
    close = gap.group("close") + gap.group("close2")
    start = m.start(1)
    if close:
        if not before[:start].endswith(close):
            return None
        start -= len(close)
    return start


def _owners_before(
    line: str, toks: list[dict], tok: dict, forms: Forms
) -> dict[str, str]:
    """The Specs a line names before ``tok``: prefix -> the qualifier text that named it (``""`` for a prefixed id,
    ``?<name>`` keys for a qualifier the table does not list, for a station's possessive and for a name that ends the
    line above)."""
    owners: dict[str, str] = {}
    for other in toks:
        if other["start"] >= tok["start"]:
            break
        if other["kind"] == "prefixed":
            key = (
                other["prefix"]
                if other["prefix"] in forms.prefixes
                else f"?{other['prefix']}"
            )
            owners.setdefault(key, "")
        elif other["kind"] == "qualified":
            prefix = forms.qualifier_prefix.get(other["qual"])
            if other.get("possessive") or "split" in other:
                prefix = None
            owners.setdefault(prefix or f"?{other['qual']}", other["qual"])
    for m in _SPEC_NAME.finditer(line[: tok["start"]]):
        # a name that cites no capability counts only when the table lists it (`spec-surface` is a check, not a Spec)
        if (prefix := forms.qualifier_prefix.get(m.group(1))) is not None:
            owners.setdefault(prefix, m.group(1))
    return owners


_PREFIXED = re.compile(r"(?<![A-Za-z0-9_-])[A-Z][A-Z0-9]{0,5}-CAP-\d")


def _could_cite(text: str, forms: Forms) -> bool:
    """A cheap first look: every citation this script reads needs a qualifier the table lists, a Spec's name (which a
    line's end may cut), a prefixed id or a station's name in its text (to qualify it, begin its list or name its
    Spec), so a text with none of them is not read."""
    lowered = text.lower()
    return (
        "spec-" in text
        or any(q in text for q in forms.qualifier_prefix)
        or _PREFIXED.search(text) is not None
        or any(name in lowered for name in forms.stations)
    )


#: An item of a capability a number is followed by: ``CAP-6 (c)``. The same number and item under two prefixes in one
#: file are most likely one capability, so a bare id is not read as the line's Spec's when the file cites its item
#: under another.
_ITEM_MARKER = re.compile(r"\s*(\((?:[a-z]|[ivx]{1,4}|\d{1,2})\))")


def _item_marker(line: str, end: int) -> str:
    found = _ITEM_MARKER.match(line, end)
    return found.group(1) if found else ""


def _prefix_of(cap_id: str) -> str:
    return cap_id.split("-CAP-", 1)[0]


@dataclass
class _Item:
    """One citation of a line, judged: the edit and the change that write it, or why it is not placed."""

    group: int  # a list is one group: the start of the citation that begins it
    edit: tuple[int, int, str] | None = None
    change: Change | None = None
    bad: Unplaced | None = None
    station: bool = False  # a station's name begins it


def plan_text(
    rel: str, text: str, forms: Forms, judgment: Judgment | None = None
) -> Plan:
    """What ``--write`` makes of one file's text: the new text, each citation it rewrote and each it could not place."""
    if "CAP-" not in text or not _could_cite(text, forms):
        return Plan(text)
    scope = PythonScope(text) if rel.endswith(".py") else None
    judgment = judgment or Judgment("live")
    kept = memory_kept_zones(text) if _is_memory_record(rel) else []
    plan = Plan(text)
    lines, starts = text.split("\n"), _line_starts(text)
    cited_items: dict[tuple[int, str], dict[str, str]] | None = None

    def unplaced(number: int, form: str, why: str, kind: str) -> Unplaced:
        recorded = judgment.unresolved.get(form)
        return Unplaced(number, form, recorded or why, kind, recorded is not None)

    def admit(found: str | None) -> str | None:
        """An id is written only when it is a row of the map; any other answer is a citation not placed."""
        return found if found is not None and found in forms.ids else None

    def items_cited() -> dict[tuple[int, str], dict[str, str]]:
        """Each (number, item) the file cites with a qualifier or a prefix: prefix -> id (read once, when asked)."""
        nonlocal cited_items
        if cited_items is None:
            cited_items = {}
            for above, line in zip(["", *lines], lines, strict=False):
                if "CAP-" not in line:
                    continue
                for tok in cite_tokens(line, forms, above):
                    marker = _item_marker(line, tok["end"])
                    if not marker:
                        continue
                    if tok["kind"] == "prefixed":
                        cap_id = admit(forms.prefixed(tok["prefix"], tok["n"]))
                    elif tok["kind"] == "qualified":
                        cap_id = admit(forms.qualified(tok["qual"], tok["n"]))
                    else:
                        continue
                    if cap_id is not None:
                        cited_items.setdefault((tok["n"], marker), {})[
                            _prefix_of(cap_id)
                        ] = cap_id
        return cited_items

    def foreign(line: str, tok: dict, found: str) -> str | None:
        """Why a bare id is another Spec's than ``found``'s, when the file cites its item under another prefix."""
        marker = _item_marker(line, tok["end"])
        if not marker:
            return None
        others = {
            prefix: cap_id
            for prefix, cap_id in items_cited().get((tok["n"], marker), {}).items()
            if prefix != _prefix_of(found)
        }
        if not others:
            return None
        other = min(others.values())
        return f"the file cites {other} {marker} too, so it may be that Spec's and not {found}'s"

    out: list[str] = []
    for number, (start, line) in enumerate(zip(starts, lines, strict=True), start=1):
        if "CAP-" not in line or any(keep in line for keep in judgment.keep_lines):
            out.append(line)
            continue
        above = lines[number - 2].rstrip() if number > 1 else ""
        if above and scope and not scope.holds(starts[number - 2] + len(above) - 1):
            above = ""  # a line of code names no Spec
        toks = cite_tokens(line, forms, above)
        items: list[_Item] = []
        for tok in toks:
            at = start + tok["start"]
            if scope is not None and not scope.holds(at):
                continue
            if any(a <= at < b for a, b in kept):
                continue
            n, kind, cap = tok["n"], tok["kind"], line[tok["start"] : tok["end"]]
            if kind == "qualified":
                prefix = forms.qualifier_prefix.get(tok["qual"])
                if prefix is None:
                    continue  # a qualifier the table does not list: no form of the map's
                found = admit(forms.qualified(tok["qual"], n))
                if "split" in tok:
                    form, cut = tok["split"], None
                else:
                    qstart, cut = _qualifier_span(line, tok, forms)
                    form = line[qstart : tok["end"]]
                if found is None:
                    items.append(
                        _Item(
                            tok["start"],
                            bad=unplaced(
                                number,
                                form,
                                f"the map has no row for {tok['qual']}:{cap}",
                                kind,
                            ),
                        )
                    )
                    continue
                if (hand := _by_hand(tok, found)) is not None:
                    items.append(
                        _Item(
                            tok["start"], bad=unplaced(number, form, hand[1], hand[0])
                        )
                    )
                    continue
                edit = (
                    (cut[0], tok["end"], found)
                    if cut is not None
                    else (tok["start"], tok["end"], found)
                )
                items.append(
                    _Item(
                        tok["start"],
                        edit,
                        Change(number, form, found, "qualified"),
                        station="station" in tok,
                    )
                )
            elif kind == "prefixed":
                # a Spec's name left before its own prefixed id (``spec-x:X-CAP-n``): the plain id outside the store
                found = admit(forms.prefixed(tok["prefix"], n))
                if found is not None and (hand := _by_hand(tok, found)) is not None:
                    items.append(
                        _Item(
                            tok["start"],
                            bad=unplaced(number, tok["split"], hand[1], hand[0]),
                        )
                    )
                elif (
                    tok["qual"]
                    and forms.qualifier_prefix.get(tok["qual"]) == tok["prefix"]
                ):
                    qstart, cut = _qualifier_span(line, tok, forms)
                    if found is not None and cut is not None:
                        items.append(
                            _Item(
                                tok["start"],
                                (cut[0], tok["end"], found),
                                Change(
                                    number,
                                    line[qstart : tok["end"]],
                                    found,
                                    "qualifier",
                                ),
                            )
                        )
            elif kind == "continued":
                head = tok["head"]
                if head["kind"] == "prefixed":
                    if head["prefix"] not in forms.prefixes:
                        continue
                    found, named = (
                        admit(forms.prefixed(head["prefix"], n)),
                        f"{head['prefix']}-",
                    )
                elif (
                    head["kind"] == "qualified"
                    and head["qual"] in forms.qualifier_prefix
                ):
                    found, named = (
                        admit(forms.qualified(head["qual"], n)),
                        f"{head['qual']}:",
                    )
                else:
                    continue
                group = head["start"]
                if found is None:
                    items.append(
                        _Item(
                            group,
                            bad=unplaced(
                                number,
                                cap,
                                f"it continues a list of {named}, which the map gives no {cap}",
                                kind,
                            ),
                        )
                    )
                    continue
                if (why := foreign(line, tok, found)) is not None:
                    items.append(_Item(group, bad=unplaced(number, cap, why, kind)))
                    continue
                items.append(
                    _Item(
                        group,
                        (tok["start"], tok["end"], found),
                        Change(number, cap, found, "continued"),
                    )
                )
            elif kind == "bare":
                owners = _owners_before(line, toks, tok, forms)
                if not owners:
                    continue  # no Spec named before it: no form this script can place
                if any(key.startswith("?") for key in owners) and not any(
                    not k.startswith("?") for k in owners
                ):
                    continue  # only Specs the table does not list: no form of the map's
                if len(owners) > 1:
                    names = ", ".join(sorted(k.lstrip("?") for k in owners))
                    items.append(
                        _Item(
                            tok["start"],
                            bad=unplaced(
                                number,
                                cap,
                                f"its line names more than one Spec before it ({names})",
                                "named",
                            ),
                        )
                    )
                    continue
                word = _OWNER_BEFORE.search(line[: tok["start"]])
                if word is not None and word.group(1) in OWNER_WORDS:
                    items.append(
                        _Item(
                            tok["start"],
                            bad=unplaced(
                                number,
                                cap,
                                f"`{word.group(1)}` stands just before it",
                                "named",
                            ),
                        )
                    )
                    continue
                prefix, qual = next(iter(owners.items()))
                found = admit(
                    forms.qualified(qual, n) if qual else forms.prefixed(prefix, n)
                )
                if found is None:
                    items.append(
                        _Item(
                            tok["start"],
                            bad=unplaced(
                                number,
                                cap,
                                f"its line names {qual or prefix}, which the map gives no {cap}",
                                "named",
                            ),
                        )
                    )
                    continue
                if (why := foreign(line, tok, found)) is not None:
                    items.append(
                        _Item(tok["start"], bad=unplaced(number, cap, why, "named"))
                    )
                    continue
                items.append(
                    _Item(
                        tok["start"],
                        (tok["start"], tok["end"], found),
                        Change(number, cap, found, "named"),
                    )
                )
        # a list one citation of which the map cannot place stays whole as written: never half in the new form
        broken = {item.group: item.bad for item in items if item.bad is not None}
        edits: list[tuple[int, int, str]] = []
        for item in items:
            if item.change is not None and item.group in broken:
                culprit = broken[item.group]
                assert culprit is not None
                plan.unplaced.append(
                    unplaced(
                        number,
                        item.change.form,
                        f"its list holds `{culprit.form}`, which the map cannot place, so the list stays as written",
                        "held" if item.station else "list",
                    )
                )
            elif item.change is not None:
                assert item.edit is not None
                edits.append(item.edit)
                plan.changes.append(item.change)
            elif item.bad is not None:
                plan.unplaced.append(item.bad)
        for a, b, new in sorted(edits, reverse=True):
            line = line[:a] + new + line[b:]
        out.append(line)
    plan.text = "\n".join(out)
    return plan


# ----------------------------------------------------------------------------------------------------- the tree


def candidates(root: Path) -> list[str]:
    """Every tracked text file outside the store that holds ``CAP-`` (``git grep``, binary files left out)."""
    proc = subprocess.run(
        ["git", "-C", str(root), "grep", "-l", "-I", "-z", "-F", "CAP-", "--", "."],
        capture_output=True,
        text=True,
        check=False,
    )
    if proc.returncode not in (0, 1):
        raise CannotRun(f"git grep failed in {root}: {proc.stderr.strip()}")
    store = planning_store.store_root(root).relative_to(root).as_posix() + "/"
    return sorted(
        rel for rel in proc.stdout.split("\0") if rel and not rel.startswith(store)
    )


@dataclass
class Run:
    plans: dict[str, Plan] = field(default_factory=dict)
    set_aside: dict[str, tuple[str, str, int]] = field(
        default_factory=dict
    )  # rel -> (class, reason, forms held)

    @property
    def before(self) -> int:
        return sum(p.before for p in self.plans.values())

    @property
    def written(self) -> int:
        return sum(len(p.changes) for p in self.plans.values())

    @property
    def unplaced(self) -> list[tuple[str, Unplaced]]:
        return [(rel, u) for rel, p in sorted(self.plans.items()) for u in p.unplaced]


def survey(root: Path, forms: Forms, judgments: Judgments) -> Run:
    """Plan every candidate file: the live ones fully; the set-aside ones only to count what they hold."""
    run = Run()
    for rel in candidates(root):
        path = root / rel
        if path.is_symlink() or not path.is_file():
            continue
        try:
            text = path.read_bytes().decode("utf-8")
        except UnicodeDecodeError:
            continue
        judgment = judgments.of(rel)
        plan = plan_text(
            rel, text, forms, judgment if judgment.judged == "live" else None
        )
        if not plan.before:
            continue
        if judgment.judged == "live":
            run.plans[rel] = plan
        else:
            run.set_aside[rel] = (judgment.judged, judgment.reason, plan.before)
    return run


def write(root: Path, run: Run) -> list[str]:
    changed = []
    for rel, plan in sorted(run.plans.items()):
        path = root / rel
        if plan.changes and plan.text != path.read_bytes().decode("utf-8"):
            path.write_bytes(plan.text.encode("utf-8"))
            changed.append(rel)
    return changed


def _station(rel: str) -> str:
    parts = PurePosixPath(rel).parts
    if len(parts) > 3 and parts[:3] == ("src", "shared", "packages"):
        return parts[3]
    return parts[0] if len(parts) > 1 else "(root)"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n", 1)[0])
    ap.add_argument("--write", action="store_true", help="rewrite the live files")
    ap.add_argument(
        "--list",
        action="store_true",
        help="each file holding another form than the prefixed id, judged",
    )
    ap.add_argument("--root", type=Path, default=ROOT, help=argparse.SUPPRESS)
    ap.add_argument("--list-file", type=Path, default=None, help=argparse.SUPPRESS)
    args = ap.parse_args(argv)
    root = args.root.resolve()
    try:
        forms, judgments = load_forms(root), load_judgments(root, args.list_file)
        run = survey(root, forms, judgments)
    except CannotRun as exc:
        print(f"[cap-citation-rewrite] cannot run: {exc}", file=sys.stderr)
        return 2
    if args.list:
        rows = [(rel, "live", "", p.before) for rel, p in run.plans.items()]
        rows += [(rel, c, r, n) for rel, (c, r, n) in run.set_aside.items()]
        for rel, judged, reason, n in sorted(rows):
            print(f"{judged}\t{n}\t{rel}" + (f"\t{reason}" if reason else ""))
        return 0
    for rel, u in run.unplaced:
        print(
            f"[cap-citation-rewrite] not resolved: {rel}:{u.line}: `{u.form}`: {u.reason}"
            + (" (recorded)" if u.recorded else "")
        )
    by_station: dict[str, int] = {}
    by_form: dict[str, int] = {}
    for rel, plan in run.plans.items():
        for c in plan.changes:
            by_station[_station(rel)] = by_station.get(_station(rel), 0) + 1
            by_form[c.kind] = by_form.get(c.kind, 0) + 1
    changed = (
        write(root, run)
        if args.write
        else sorted(rel for rel, p in run.plans.items() if p.changes)
    )
    verb = "rewritten" if args.write else "to rewrite"
    print(
        f"[cap-citation-rewrite] {len(changed)} file(s) {verb}; by station: "
        + (", ".join(f"{k} {v}" for k, v in sorted(by_station.items())) or "none")
    )
    print(
        "[cap-citation-rewrite] by form: "
        + (", ".join(f"{k} {v}" for k, v in sorted(by_form.items())) or "none")
    )
    print(
        f"[cap-citation-rewrite] citations before: {run.before} = written {run.written} + not resolved "
        f"{len(run.unplaced)}; {len(run.set_aside)} file(s) the list sets aside"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
