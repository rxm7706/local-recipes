#!/usr/bin/env python3
"""Name every tracked file that holds a term ``docs/governance/canonical-names.toml`` rules out.

That file is the one source of the estate's names. Each of its ``[[term]]`` tables gives a term's ``id``, the
``pattern`` that finds it, what a writer ``use``s in its place, and the path prefixes the term may stand under
(``exempt``). A term marked ``state_only`` tells of the past, which a dated record may do: it is not judged in a
file that a glob of ``[check] records`` names (``*`` matches across folders). The same holds for a section that a
``[[check.record_section]]`` row names by its heading, and for a line that holds the text of a ``[[check.quote]]`` row.
A ``[[check.skip]]`` row may name a ``glob`` in place of a path. Its ``[[check.skip]]`` tables name what this check never reads: a ``path`` (a file, or a folder and all
under it), ``inactive_versions``, which stands for every compiled skill version its skill's ``active`` link does not
name, or a ``lock``, which stands for every skill folder that lock pins by content hash, since that text is its
publisher's and an edit breaks the hash. This check holds no name, pattern or exception of its own, and there is
no list of files that may keep a term: a match is removed, or the names file says why it stays.

It reads the path of every other tracked file, and the content of each that is text (``git ls-files``), line by line; a
match in a path is reported at line 0. A file with a NUL byte is
binary, and a link is read where the file it leads to is tracked.

    python scripts/canonical_names_check.py                 # each match, then the count of each term
    python scripts/canonical_names_check.py --summary       # the counts alone
    python scripts/canonical_names_check.py --term <id>     # one term

A match is one line, ``path:line: <term id>: <matched text>``. Exit 0: no match. Exit 1: at least one. Exit 2: it
cannot judge (no git work tree, a names file or a lock that is missing or does not parse, a pattern that does not
compile, a term the file does not hold).
"""

from __future__ import annotations

import argparse
import json
import os
import re
import stat
import subprocess
import sys
import tomllib
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass, replace
from fnmatch import fnmatchcase
from functools import partial
from pathlib import Path

# Read by ``scripts/detectors.py``: a repo-scope detector, run by ``detectors-ci``.
DETECTOR = {"scope": "repo"}

ROOT = Path(__file__).resolve().parents[1]
NAMES_REL = "docs/governance/canonical-names.toml"
#: Where a skills lock's folders are: each key of its ``skills`` table is a folder here.
SKILLS_ROOT = ".agents/skills"
#: A compiled skill version folder.
VERSION_RE = re.compile(r"\d+\.\d+\.\d+")
#: The fewest files worth one more process: the tracked tree is some 250 MB of text, 80 s of one core.
FILES_A_WORKER = 500


class CannotJudge(Exception):
    """The check cannot judge (exit 2)."""


@dataclass(frozen=True)
class Term:
    id: str
    pattern: re.Pattern[str]
    exempt: tuple[str, ...]
    #: Path globs of dated records in which this term is not judged: the ``records`` list, for a ``state_only`` term.
    records: tuple[str, ...] = ()


@dataclass(frozen=True)
class Rules:
    terms: tuple[Term, ...]
    skip: tuple[str, ...]
    #: Globs of files set aside whole (a ``glob`` skip row).
    skip_globs: tuple[str, ...] = ()
    #: ``(path glob, heading prefix)``: a dated record inside a state document, from that heading to the next
    #: heading of its level or above. A ``state_only`` term is not judged in it.
    sections: tuple[tuple[str, str], ...] = ()
    #: ``(path, text)``: a line of that file holding that text is a tool's own words. A ``state_only`` term is not
    #: judged on it.
    quotes: tuple[tuple[str, str], ...] = ()


@dataclass(frozen=True)
class Match:
    path: str
    line: int
    term: str
    text: str

    def __str__(self) -> str:
        return f"{self.path}:{self.line}: {self.term}: {self.text}"


def pinned_skill_folders(lock: Path) -> tuple[str, ...]:
    """Each skill folder the ``lock`` pins by content hash, from the repository's root."""
    try:
        skills = json.loads(lock.read_text(encoding="utf-8"))["skills"]
        return tuple(
            f"{SKILLS_ROOT}/{name}"
            for name, entry in sorted(skills.items())
            if entry.get("computedHash")
        )
    except (OSError, ValueError, KeyError, AttributeError) as exc:
        raise CannotJudge(
            f"{lock.name}: the skills lock cannot be read: {exc!r}"
        ) from exc


def inactive_skill_versions(root: Path, rel: str) -> tuple[str, ...]:
    """Each compiled version folder beside an ``active`` link, under ``rel``, that the link does not name."""
    found: list[str] = []
    for link in sorted((root / rel).glob("*/active")):
        if not link.is_symlink():
            continue
        current = Path(os.readlink(link)).name
        found += [
            f"{rel}/{link.parent.name}/{folder.name}"
            for folder in sorted(link.parent.iterdir())
            if VERSION_RE.fullmatch(folder.name)
            and not folder.is_symlink()
            and folder.name != current
        ]
    return tuple(found)


def strings(value: object, what: str) -> tuple[str, ...]:
    """``value`` as the list of texts the names file must give: a text would be read letter by letter."""
    if not isinstance(value, list) or not all(isinstance(item, str) for item in value):
        raise CannotJudge(f"{NAMES_REL}: {what} is not a list of texts")
    return tuple(value)


def read_rules(root: Path) -> Rules:
    """The terms and the paths set aside, as the names file of ``root`` gives them."""
    try:
        data = tomllib.loads((root / NAMES_REL).read_text(encoding="utf-8"))
    except OSError as exc:
        raise CannotJudge(f"{NAMES_REL} cannot be read: {exc}") from exc
    except (tomllib.TOMLDecodeError, UnicodeDecodeError) as exc:
        raise CannotJudge(f"{NAMES_REL} does not parse: {exc}") from exc
    try:
        return _rules(root, data)
    except (KeyError, TypeError, AttributeError) as exc:
        raise CannotJudge(f"{NAMES_REL}: a row is malformed: {exc!r}") from exc


def _rules(root: Path, data: dict) -> Rules:
    skip: list[str] = []
    skip_globs: list[str] = []
    for entry in data.get("check", {}).get("skip", []):
        if "lock" in entry:
            skip += pinned_skill_folders(root / entry["lock"])
        elif "inactive_versions" in entry:
            skip += inactive_skill_versions(
                root, str(entry["inactive_versions"]).rstrip("/")
            )
        elif "glob" in entry:
            skip_globs.append(str(entry["glob"]))
        else:
            skip.append(str(entry["path"]).rstrip("/"))
    sections = tuple(
        (str(entry.get("glob") or entry["path"]), str(entry["heading"]))
        for entry in data.get("check", {}).get("record_section", [])
    )
    quotes = tuple(
        (str(entry["path"]), str(entry["text"]))
        for entry in data.get("check", {}).get("quote", [])
    )
    records = strings(data.get("check", {}).get("records", []), "[check] records")
    terms: list[Term] = []
    for entry in data.get("term", []):
        name = entry.get("id")
        if not name:
            raise CannotJudge(f"{NAMES_REL}: a [[term]] has no id")
        try:
            pattern = re.compile(entry["pattern"])
        except (KeyError, re.error) as exc:
            raise CannotJudge(
                f"{NAMES_REL}: term {name}: its pattern does not compile: {exc!r}"
            ) from exc
        in_records = records if entry.get("state_only") else ()
        exempt = strings(entry.get("exempt", []), f"term {name}: its exempt")
        terms.append(Term(name, pattern, exempt, in_records))
    if not terms:
        raise CannotJudge(f"{NAMES_REL} names no [[term]]")
    return Rules(tuple(terms), tuple(skip), tuple(skip_globs), sections, quotes)


def tracked(root: Path) -> list[str]:
    proc = subprocess.run(
        ["git", "-C", str(root), "ls-files", "-z"],
        capture_output=True,
        check=False,
    )
    if proc.returncode != 0:
        stderr = proc.stderr.decode("utf-8", errors="replace").strip()
        raise CannotJudge(f"git ls-files failed in {root}: {stderr}")
    # A file's name is bytes: ``fsdecode`` keeps one that is not UTF-8 readable, where a text read would raise.
    return sorted(filter(None, os.fsdecode(proc.stdout).split("\0")))


def is_skipped(rel: str, skip: frozenset[str]) -> bool:
    """True for a path of ``skip`` and for anything under a folder of it."""
    return rel in skip or any(
        rel[:at] in skip for at, char in enumerate(rel) if char == "/"
    )


def text_of(path: Path) -> str | None:
    """The file's text; ``None`` for a link, a file that is not in the work tree and a binary file. A file that is there
    and cannot be read is ``CannotJudge``: passing over it would report a tree clean that was not read."""
    try:
        if not stat.S_ISREG(path.lstat().st_mode):
            return None
        data = path.read_bytes()
    except FileNotFoundError, NotADirectoryError:
        return None
    except OSError as exc:
        raise CannotJudge(f"{path} cannot be read: {exc}") from exc
    return None if b"\0" in data else data.decode("utf-8", errors="replace")


def record_lines(text: str, headings: list[str], quotes: list[str]) -> set[int]:
    """The line numbers of ``text`` a ``state_only`` term is not judged on: each line of a record section (from a
    heading that starts with one of ``headings`` to the next heading of its level or above) and each line that holds
    one of ``quotes``."""
    found: set[int] = set()
    level = 0
    for number, line in enumerate(text.split("\n"), start=1):
        marks = len(line) - len(line.lstrip("#"))
        if marks and line[marks : marks + 1] == " ":
            if any(line.startswith(heading) for heading in headings):
                level = marks
            elif level and marks <= level:
                level = 0
        if level or any(quote in line for quote in quotes):
            found.add(number)
    return found


def matches(root: Path, rules: Rules, rel: str) -> list[Match]:
    """Every match of the rules' terms in the path ``rel`` (line 0) and then in the file's text, in the order of its
    lines. A path is read whatever the file holds: a binary file and a link have a name too."""
    terms = rules.terms
    judged = [
        term
        for term in terms
        if not (term.exempt and rel.startswith(term.exempt))
        and not any(fnmatchcase(rel, glob) for glob in term.records)
    ]
    in_path = [
        Match(rel, 0, term.id, hit.group(0))
        for term in judged
        for hit in term.pattern.finditer(rel)
    ]
    text = text_of(root / rel)
    if not text:
        return in_path
    headings = [heading for glob, heading in rules.sections if fnmatchcase(rel, glob)]
    quotes = [quote for path, quote in rules.quotes if path == rel]
    set_aside = record_lines(text, headings, quotes) if headings or quotes else set()
    found: list[tuple[int, Match]] = []
    for term in judged:
        for hit in term.pattern.finditer(text):
            line = text.count("\n", 0, hit.start()) + 1
            if line in set_aside and term.records:
                continue
            found.append((hit.start(), Match(rel, line, term.id, hit.group(0))))
    return in_path + [match for _, match in sorted(found, key=lambda pair: pair[0])]


def scan(root: Path, rules: Rules, workers: int | None = None) -> list[Match]:
    """Every match in the tracked files the rules do not set aside, by path and line."""
    skip = frozenset(rules.skip)
    files = [
        rel
        for rel in tracked(root)
        if not is_skipped(rel, skip)
        and not any(fnmatchcase(rel, glob) for glob in rules.skip_globs)
    ]
    if workers is None:
        workers = min(os.process_cpu_count() or 1, len(files) // FILES_A_WORKER)
    read = partial(matches, root, rules)
    if workers < 2:
        return [match for rel in files for match in read(rel)]
    with ProcessPoolExecutor(workers) as pool:
        return [m for found in pool.map(read, files, chunksize=64) for m in found]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--root",
        type=Path,
        default=ROOT,
        help="the work tree to judge (default: this checkout)",
    )
    parser.add_argument(
        "--summary", action="store_true", help="print the count of each term alone"
    )
    parser.add_argument("--term", metavar="<id>", help="check this term alone")
    args = parser.parse_args(argv)
    root = args.root.resolve()
    try:
        rules = read_rules(root)
        if args.term is not None:
            chosen = tuple(term for term in rules.terms if term.id == args.term)
            if not chosen:
                known = ", ".join(term.id for term in rules.terms)
                raise CannotJudge(
                    f"{NAMES_REL} holds no term `{args.term}` (it holds {known})"
                )
            rules = replace(rules, terms=chosen)
        found = scan(root, rules)
    except CannotJudge as exc:
        print(f"canonical-names-check: cannot judge: {exc}", file=sys.stderr)
        return 2
    if not args.summary:
        for match in found:
            print(str(match).encode("utf-8", "backslashreplace").decode("utf-8"))
    for term in rules.terms:
        print(f"{term.id}: {sum(match.term == term.id for match in found)}")
    if not args.summary:
        files = len({match.path for match in found})
        print(
            f"canonical-names-check: {len(found)} match(es) in {files} file(s)"
            if found
            else "canonical-names-check: ok"
        )
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
