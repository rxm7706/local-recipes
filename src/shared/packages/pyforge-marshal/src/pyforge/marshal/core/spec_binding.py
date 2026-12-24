"""Parses a tracked story spec's own Success signal (Story 2.7, AD-4/AD-49).

Every spec authored under ``planning-artifacts/specs/`` this project has
produced already carries a ``## Verification`` section with a
``**Commands:**`` sub-list, in exactly this shape (verified live against
``spec-3-7-escalation-deferral-and-resume.md``/
``spec-3-8-stage-bound-durability-and-fleet-launch-wiring.md``, the two
specs tracked at the time this module was written)::

    ## Verification

    **Commands:**
    - `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` -- expected: ...
    - `pixi run --frozen -e pyforge-marshal lint-imports ...` -- expected: ...

    **Manual checks (if no CLI):**
    - ...

That section IS the spec's machine-parseable Success signal -- the promise
its author made about what a green gate means. ``parse_success_signal``
extracts the backtick-quoted command from each bullet under
``**Commands:**``, pure, no I/O (AD-4): the caller (``cli/gate.py``) already
read the spec file's bytes.

``None`` vs. an empty tuple is a deliberate, meaningful distinction,
mirroring Story 2.3's own ``spec_surface`` "no declared surface" vs.
"declared empty surface" discipline (``core/gate.py::
compute_effective_surface``'s own docstring):

- ``None`` -- no ``## Verification`` heading exists AT ALL. There is
  nothing to bind against; the caller (``core/gate.py::check_spec_binding``)
  treats this the same as "no tracked spec at all".
- ``()`` -- a ``## Verification`` heading exists but no ``**Commands:**``
  sub-list under it (or the sub-list has zero backtick-quoted commands). The
  spec explicitly promises nothing machine-checkable; that is a real,
  parsed answer, not a parse failure.

A malformed bullet (a ``- `` list item with no backtick-quoted command) is
skipped, not treated as the end of the list or a parse failure for the
whole section -- the I/O matrix's own "degrades gracefully" row.

Marshal Story 142.4 (MARSHL-REQ-270): BMAD v7.3.0's ``bmad-agent-dev`` asks a
build for no ``**Commands:**`` list. The build records what it ran in the
third column of the table under ``## Verification & AC Proof``, in its result
file or in the plan the Story already has
(``.agents/skills/bmad-agent-dev/references/finalize.md``).
``read_story_file`` says what a file binds to, and ``parse_proof_table`` reads
the table. A cell of it is a record of the build, often in prose: nothing here
runs one.
"""

from __future__ import annotations

import re

# Any ATX heading (# through ######) -- the boundary that ends the
# `## Verification` section, regardless of the ending heading's own level.
_HEADING = re.compile(r"^#{1,6}[ \t]", re.MULTILINE)

# The exact heading this module targets (Design Notes: not a new frontmatter
# field -- the existing `## Verification` section already is the canonical
# Success signal). Matched against a WHOLE line, no trailing content.
_VERIFICATION_HEADING = re.compile(r"^## Verification[ \t]*$", re.MULTILINE)

# The `**Commands:**` sub-heading immediately under `## Verification`, per
# every spec this project has tracked so far.
_COMMANDS_SUBHEADING = re.compile(r"^\*\*Commands:\*\*[ \t]*$", re.MULTILINE)

# A markdown bullet whose text begins with a backtick-quoted command --
# `- \`<command>\` ...` (with 0+ leading whitespace, matched against an
# already-stripped line). The command is everything up to the NEXT
# backtick, never crossing one -- a command itself is never expected to
# contain a literal backtick.
_BULLET_COMMAND = re.compile(r"^-\s+`([^`]+)`")


def parse_success_signal(spec_text: str) -> tuple[str, ...] | None:
    """Extract the ordered tuple of commands named under a tracked spec's
    ``## Verification`` -> ``**Commands:**`` section. Pure, no I/O (AD-4).

    Returns ``None`` when ``spec_text`` has no ``## Verification`` heading
    at all -- "nothing to bind against", not "bound to nothing" (see this
    module's own docstring). Returns ``()`` when the heading exists but no
    ``**Commands:**`` sub-list is found under it (before the next heading),
    or when that sub-list has no bullet whose text opens with a
    backtick-quoted command. Every OTHER bullet under ``**Commands:**`` --
    up to the next bolded sub-heading (e.g. ``**Manual checks...**``), a
    blank line followed by non-bullet prose, or the next ATX heading --
    contributes its command in declaration order; a malformed bullet (no
    backtick-quoted command) is skipped, not a parse failure for the whole
    section.

    Line endings are normalized to bare ``\\n`` FIRST (review finding, P4):
    ``re.MULTILINE``'s ``$`` matches immediately before a ``\\n`` but NOT
    before a trailing ``\\r``, so every heading regex here (anchored on
    ``$``) failed to match a CRLF-terminated spec file at all -- a genuinely
    present ``## Verification`` section silently fell through to ``None``
    ("nothing to bind against") purely because of how the file's line
    endings were saved. Normalizing once, up front, fixes every anchored
    regex in this module at once rather than making each one CRLF-aware.
    """
    spec_text = spec_text.replace("\r\n", "\n").replace("\r", "\n")

    heading_match = _VERIFICATION_HEADING.search(spec_text)
    if heading_match is None:
        return None

    next_heading = _HEADING.search(spec_text, heading_match.end())
    section_end = next_heading.start() if next_heading is not None else len(spec_text)
    section = spec_text[heading_match.end() : section_end]

    commands_match = _COMMANDS_SUBHEADING.search(section)
    if commands_match is None:
        return ()

    commands: list[str] = []
    for line in section[commands_match.end() :].split("\n"):
        stripped = line.strip()
        if not stripped:
            continue
        if stripped.startswith("**"):
            # A sibling bolded sub-heading (e.g. "**Manual checks...**")
            # closes the Commands list.
            break
        bullet = _BULLET_COMMAND.match(stripped)
        if bullet is not None:
            commands.append(bullet.group(1))
        elif not stripped.startswith("-"):
            # Non-bullet prose after the list (rare, but not itself a
            # bullet the malformed-bullet tolerance is meant to cover) also
            # closes the list, rather than being scanned forever.
            break
        # A bullet with no backtick-quoted command (`stripped.startswith("-")`
        # but the regex above did not match) is silently skipped -- the I/O
        # matrix's "malformed bullet" row -- and the loop continues.
    return tuple(commands)


# --- marshal Story 142.4: the proof table a BMAD v7.3.0 build writes -----------

_RESULT_FILE_SUFFIX = "-result.md"
_PROOF_SECTION_RE = re.compile(r"^ {0,3}## Verification & AC Proof[ \t]*$")
#: A level-1 or level-2 heading ends the section; a deeper one is part of it.
_SECTION_END_RE = re.compile(r"^ {0,3}##?(?:[ \t]|$)")
_FENCE_RE = re.compile(r"^ {0,3}(`{3,}(?=[^`]*$)|~{3,})")
#: The tags that open an HTML block, or close one, in CommonMark 0.31 (its kind 6).
_HTML_BLOCK_TAGS = (
    "address|article|aside|base|basefont|blockquote|body|caption|center|col|colgroup|dd|details|dialog|dir|div|dl|dt"
    "|fieldset|figcaption|figure|footer|form|frame|frameset|h[1-6]|head|header|hr|html|iframe|legend|li|link|main|menu"
    "|menuitem|nav|noframes|ol|optgroup|option|p|param|search|section|summary|table|tbody|td|tfoot|th|thead|title|tr"
    "|track|ul"
)
#: What begins another block right below a table: a heading, a quote, a list item, a thematic break or an HTML block.
_BLOCK_START_RE = re.compile(
    r"^ {0,3}(?:#{1,6}(?:[ \t]|$)|>|(?:[-+*]|\d{1,9}[.)])(?:[ \t]|$)|([-*_])(?:[ \t]*\1){2,}[ \t]*$"
    r"|<(?:!--|[?]|![A-Za-z]|!\[CDATA\[|(?i:pre|script|style|textarea)(?:[ \t>]|$)"
    rf"|/?(?i:{_HTML_BLOCK_TAGS})(?:[ \t>]|/>|$)))"
)
#: A line of a code block that no fence marks.
_INDENTED_RE = re.compile(r"^(?: {4}| {0,3}\t)")
_DELIMITER_CELL_RE = re.compile(r":?-+:?")
#: What v7.3.0 marks an item with that the build did not run.
_NOT_VERIFIED_RE = re.compile(r"\bNOT\s+VERIFIED\b")
#: What names no command when a cell holds nothing else: blanks, the marks of emphasis and code, and dashes.
_NO_COMMAND = (
    " \t*_`-\N{HYPHEN}\N{NON-BREAKING HYPHEN}\N{FIGURE DASH}\N{EN DASH}\N{EM DASH}\N{HORIZONTAL BAR}\N{MINUS SIGN}"
)


def _lines_outside_fences(text: str) -> list[str]:
    """The lines of ``text``, a blank one in place of each line of a code fence."""
    lines: list[str] = []
    fence: str | None = None
    for line in text.replace("\r\n", "\n").replace("\r", "\n").split("\n"):
        opened = _FENCE_RE.match(line)
        if fence is None and opened is None:
            lines.append(line)
            continue
        if fence is None and opened is not None:
            fence = opened.group(1)
        elif opened is not None and fence is not None and opened.group(1).startswith(fence):
            if not line.strip().strip(fence[0]):
                fence = None
        lines.append("")
    return lines


def _cells(line: str) -> list[str]:
    """The cells of a line of a table; a line with no pipe is one cell. ``\\|`` is a pipe inside a cell."""
    cells = re.split(r"(?<!\\)\|", line.strip())
    if not cells[0]:
        del cells[0]
    if len(cells) > 1 and not cells[-1]:
        del cells[-1]
    return [cell.strip().replace("\\|", "|") for cell in cells]


def _is_proof_header(cells: list[str]) -> bool:
    """Whether the third column is v7.3.0's ``Executed Test / Command``, in any letter case and spacing."""
    return len(cells) > 2 and re.sub(r"[\s*_`]", "", cells[2]).casefold() == "executedtest/command"


def read_story_file(
    text: str, file_name: str | None
) -> tuple[tuple[str, ...] | None, tuple[bool, tuple[tuple[str, str, str], ...] | None] | None]:
    """What a story's file binds to: ``(declared commands, proof)``. Pure, no I/O.

    The proof is whether the file carries ``## Verification & AC Proof`` outside a code fence, and the rows of
    ``parse_proof_table``. It is ``None`` for a file that has no such section and is not named ``-result.md``: that one
    binds by the commands of its ``## Verification`` (``parse_success_signal``). A ``-result.md`` binds by its proof
    alone, whatever else it holds, so its declared commands are ``None``. A plan that a v7.3.0 build put its proof in
    binds by both."""
    declared = parse_success_signal(text)
    is_result = file_name is not None and file_name.endswith(_RESULT_FILE_SUFFIX)
    has_section = any(_PROOF_SECTION_RE.match(line) for line in _lines_outside_fences(text))
    if not is_result and not has_section:
        return declared, None
    return (None if is_result else declared), (has_section, parse_proof_table(text))


def _row_state(command: str, observed: str) -> str:
    """``not-verified`` for a row the build marked ``NOT VERIFIED``, which says why it may name no command;
    ``no-command`` for one whose third cell is empty or only a dash; else ``ran``."""
    if _NOT_VERIFIED_RE.search(f"{command} | {observed}"):
        return "not-verified"
    return "ran" if command.strip(_NO_COMMAND) else "no-command"


def parse_proof_table(text: str) -> tuple[tuple[str, str, str], ...] | None:
    """The rows of each proof table under ``## Verification & AC Proof``, in order; ``None`` when there is no proof
    table there, and ``()`` when none has a row. Pure, no I/O.

    A row is ``(name, command, state)``: its first cell, or ``row <n>`` of its table when that cell is empty; its third
    cell; and ``_row_state`` of that cell and the fourth, with any past it, since a bare pipe splits a cell.

    A table is a header line, a delimiter line with as many cells, and the lines below, up to a blank one, a code
    fence, or a line that begins a heading, a quote, a list item, a thematic break or an HTML block. Any other line
    with no pipe is a row with one cell. Another table of the section is passed over."""
    rows: list[tuple[str, str, str]] | None = None
    in_section = in_table = False
    above: list[str] = []
    row_number = 0
    for line in _lines_outside_fences(text):
        if _SECTION_END_RE.match(line):
            in_section, in_table, above = _PROOF_SECTION_RE.match(line) is not None, False, []
            continue
        if not in_section:
            continue
        cells = _cells(line)
        if in_table and rows is not None and line.strip() and not _BLOCK_START_RE.match(line):
            row_number += 1
            first, _implementation, command = [*cells, "", ""][:3]
            rows.append((first or f"row {row_number}", command, _row_state(command, " | ".join(cells[3:]))))
            continue
        in_table = (
            _is_proof_header(above)
            and len(cells) == len(above)
            and all(_DELIMITER_CELL_RE.fullmatch(cell) for cell in cells)
        )
        if in_table:
            rows, row_number = rows if rows is not None else [], 0
        above = cells if not _INDENTED_RE.match(line) else []
    return None if rows is None else tuple(rows)
