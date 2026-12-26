"""Cut a line into the capability ids it cites, each with how it is cited.

``cite_tokens`` is the one reading of a capability citation: ``scripts/cap_citation_rewrite.py`` and, through it,
``scripts/cap_citation_check.py`` build on it. An id is cited by its prefix (``STEWRD-CAP-12``), after a qualifier (a
Spec's name or a short word, ``spec-x CAP-n``, ``fnd:CAP-n``), as the next item of a list one of these begins, or bare.
The module reads text and nothing else: which Spec a word names is its caller's to say.
"""

from __future__ import annotations

import re

CAP = re.compile(r"(?<![A-Za-z0-9_])CAP-(\d+)(?![0-9])")
#: A citation's qualifier, read back from the id: ``spec-<slug>`` (a colon, a space or a possessive between) or a
#: short ``<word>:``. ``spec-<digit>...`` is a file's name, never a qualifier.
QUAL_SPEC = re.compile(r"(?<![A-Za-z0-9_-])(spec-[a-z][a-z0-9]*(?:-[a-z0-9]+)*)[`*]*(?:'s|’s)?[`*]*(?::|\s)\s*[`*(\[]*$")
QUAL_WORD = re.compile(r"(?<![A-Za-z0-9_-])([a-z][a-z0-9]*(?:-[a-z0-9]+)*):[`*]*$")
#: The prefix of a prefixed id, read back from its ``CAP-<n>``.
GLUED_BEFORE = re.compile(r"(?<![A-Za-z0-9_-])([A-Z][A-Z0-9]{0,5})-$")
#: A list is ids with only list glue between two neighbours (a comma, a semicolon, ``/``, ``&``, ``+``, ``and``, ``or``,
#: ``to``, ``through``, a dash, ``..``), markup, a possessive and one parenthetical remark allowed.
GLUE = re.compile(
    r"^(?:'s|’s)?[`*)\]]*\s*(?:\([^()]*\))?\s*(?:,\s*and|,\s*or|;\s*and|,|;|/|&|\+|and|or|to|through|–|—|-|\.\.+|…)?"
    r"\s*[`*(\[]*(?:[A-Z][A-Z0-9]{0,5}-)?$")
#: What ``GLUE`` counts as a separator.
LIST_SEPARATOR = re.compile(r",|;|/|&|\+|\band\b|\bor\b|\bto\b|\bthrough\b|–|—|-|\.\.|…")
#: What may stand before the first id of a line, and the arrow an id is the target of.
LINE_OPENING = re.compile(r"[\s>*`(\[-]*$")
ARROW = re.compile(r"(?:←|<-|→|->)\s*[`*(\[]*$")
#: What follows the left-hand id of a re-key, ``CAP-1 -> CAP-288``: a forward arrow, then a capability id (or the line's
#: end, where the re-key wraps).
REKEY = re.compile(
    r"^[`*)\]]*\s*(?:→|->)\s*(?:[`*(\[]*(?:(?:spec-[a-z][a-z0-9-]*[`*]*[:\s]\s*|[a-z][\w-]*:)[`*]*)?"
    r"(?:[A-Z][A-Z0-9]{0,5}-)?CAP-\d+|$)"
)


def starts_pair(line: str, tok: dict, prev: dict, between: str) -> bool:
    """A bare id on the left of a re-key (`CAP-1 -> CAP-288`) opens its own pair, never a list the id before it ends:
    when only a bracket joins the two (`CAP-291 (CAP-1 -> ...`), or when the list before it is led by an arrow (the
    targets of one re-key and the left-hand id of the next, `CAP-288, CAP-2 -> CAP-289`), on this line or, when the
    list opens the line, at the end of the line before (a re-key wrapped after its arrow)."""
    if REKEY.match(line[tok["end"]:]) is None:
        return False
    head = prev.get("head", prev)
    cut = head["start"] - (len(head["prefix"]) + 1 if head["prefix"] else 0)
    return LIST_SEPARATOR.search(between) is None or ARROW.search(line[:cut]) is not None or LINE_OPENING.match(line[:cut]) is not None


def cite_tokens(line: str) -> list[dict]:
    """Every `CAP-<n>` of one line with how it is cited: `prefixed` (`<PREFIX>-CAP-n`), `qualified` (a Spec name or a
    short prefix stands before it), `continued` (it continues a list), `bare`, or `glued` (part of another word)."""
    out: list[dict] = []
    prev: dict | None = None
    for m in CAP.finditer(line):
        tok = {"start": m.start(), "end": m.end(), "n": int(m.group(1)), "kind": "bare", "qual": "", "prefix": ""}
        head = line[: m.start()]
        glued = GLUED_BEFORE.search(head)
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
            if GLUE.match(between) and (tok["kind"] == "bare" or prev["kind"] in ("qualified", "continued", "prefixed")) \
                    and not (tok["kind"] == "bare" and starts_pair(line, tok, prev, between)):
                if tok["kind"] == "bare":
                    tok["kind"] = "continued" if prev["kind"] in ("qualified", "continued", "prefixed") else "bare"
                tok["head"] = prev.get("head", prev)
        out.append(tok)
        prev = tok
    return out
