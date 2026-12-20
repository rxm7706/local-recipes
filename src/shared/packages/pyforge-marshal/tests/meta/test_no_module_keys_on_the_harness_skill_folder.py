"""Meta test -- Story 139.21 (MARSHL-CAP-6 amended 2026-12-07, operator ruling (bd): 'One real tree for everything').

Since steward Story 164.9 every skill is a real folder under ``.agents/skills/``, and ``.claude/skills/`` holds only
one tracked link for each skill. git names no path below a link, so a matcher, a default or a write keyed on the old
folder matches nothing a commit names and writes where no skill lives. The canonical tree is one declared constant
(``core.skill_projection.CANONICAL_SKILL_TREE_REL``, asserted in ``tests/unit/test_skill_projection.py``); no module of
the package holds the literal ``.claude/skills`` outside a dated comment. This test reads every text file of the
package's own source and names each match that is not one.

A dated comment is a ``#`` comment (a Python comment token; in any other file, text after a ``#`` on the line) that
carries a ``YYYY-MM-DD`` date: history may say where a skill used to live, nothing else may.
"""

from __future__ import annotations

import io
import re
import tokenize
from pathlib import Path

import pyforge.marshal
from pyforge.marshal.seed.model.kit import CAVEMAN_SKILL_LINK_RELPATH

#: The harness folder Claude Code reads, as the one module that must name it builds it (the seed kit's link to the
#: caveman skill sits directly in it); this test holds no spelling of its own (steward Story 165.4's guard).
LITERAL = CAVEMAN_SKILL_LINK_RELPATH.rsplit("/", 1)[0]
_DATE = re.compile(r"\b\d{4}-\d{2}-\d{2}\b")
_PACKAGE = Path(pyforge.marshal.__file__).resolve().parent


def _python_matches(text: str) -> list[tuple[int, str, bool]]:
    """``(line, token text, allowed)`` for each token holding the literal."""
    found: list[tuple[int, str, bool]] = []
    for token in tokenize.generate_tokens(io.StringIO(text).readline):
        if LITERAL in token.string:
            allowed = token.type == tokenize.COMMENT and bool(_DATE.search(token.string))
            found.append((token.start[0], token.string, allowed))
    return found


def _text_matches(text: str) -> list[tuple[int, str, bool]]:
    found: list[tuple[int, str, bool]] = []
    for number, line in enumerate(text.splitlines(), start=1):
        at = line.find(LITERAL)
        if at < 0:
            continue
        hash_at = line.find("#")
        allowed = 0 <= hash_at < at and bool(_DATE.search(line[hash_at:]))
        found.append((number, line, allowed))
    return found


def literal_matches(root: Path) -> list[tuple[str, int, str, bool]]:
    """Every match of the literal under ``root``: ``(relative path, line, text, allowed)``."""
    matches: list[tuple[str, int, str, bool]] = []
    for path in sorted(root.rglob("*")):
        if not path.is_file() or "__pycache__" in path.parts:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError, OSError:
            continue
        if LITERAL not in text:
            continue
        rows = _python_matches(text) if path.suffix == ".py" else _text_matches(text)
        rel = path.relative_to(root).as_posix()
        matches.extend((rel, line, snippet.strip(), allowed) for line, snippet, allowed in rows)
    return matches


def test_no_module_of_the_package_holds_the_harness_skill_folder_outside_a_dated_comment() -> None:
    offending = [f"{rel}:{line}: {snippet}" for rel, line, snippet, allowed in literal_matches(_PACKAGE) if not allowed]
    assert not offending, (
        f"{LITERAL!r} names the harness folder of links; git names no path below a link, so name the real tree "
        "through core.skill_projection.CANONICAL_SKILL_TREE_REL, or keep the old folder only in a dated comment:\n"
        + "\n".join(offending)
    )


def test_the_scan_names_a_match_and_accepts_only_a_dated_comment(tmp_path: Path) -> None:
    """The scan can fail: a planted value, an undated comment and a docstring are each named; a dated comment is
    not."""
    from pyforge.marshal.core.skill_projection import CANONICAL_SKILL_TREE_REL

    assert LITERAL.endswith("/skills") and LITERAL != CANONICAL_SKILL_TREE_REL  # a harness folder, never the real tree
    planted = tmp_path / "planted.py"
    planted.write_text(
        f'"""Docstring naming {LITERAL}."""\n'
        f'TREE = "{LITERAL}"\n'
        f"# names {LITERAL} with no date\n"
        f"# 2026-12-16: the canonical tree was {LITERAL} before the move\n",
        encoding="utf-8",
    )
    (tmp_path / "manifest.yaml").write_text(
        f'path: "{LITERAL}/**"\n# 2026-12-16 (Story 139.21): was {LITERAL}/**\n', encoding="utf-8"
    )
    named = [(rel, line) for rel, line, _snippet, allowed in literal_matches(tmp_path) if not allowed]
    kept = [(rel, line) for rel, line, _snippet, allowed in literal_matches(tmp_path) if allowed]
    assert named == [("manifest.yaml", 1), ("planted.py", 1), ("planted.py", 2), ("planted.py", 3)]
    assert kept == [("manifest.yaml", 2), ("planted.py", 4)]


def test_the_canonical_constant_is_declared_in_one_module_only() -> None:
    """``CANONICAL_SKILL_TREE_REL`` is assigned once, in ``core/skill_projection.py``; every other module imports it."""
    assigned = sorted(
        path.relative_to(_PACKAGE).as_posix()
        for path in _PACKAGE.rglob("*.py")
        if re.search(r"^CANONICAL_SKILL_TREE_REL\s*[:=]", path.read_text(encoding="utf-8"), re.MULTILINE)
    )
    assert assigned == ["core/skill_projection.py"]
