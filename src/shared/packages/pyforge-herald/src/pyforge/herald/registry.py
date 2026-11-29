"""A deck README's § *PowerPoint template* section (Story 23.3).

A deck that fills a ``.potx`` template for its "deck" PPTX target declares
the template in its ``presentations/<slug>/README.md`` under a fixed
``## PowerPoint template (the .potx path)`` heading, one line: the
repo-root-relative POSIX path to the template. This module is that
section's sole owner: ``register_potx_template`` appends or replaces it,
and ``read_potx_template`` reads it back for
``deck_pipeline.select_exporter``.

``readme_path`` is always an explicit ``Path`` argument -- this module never
assumes a cwd. AD-6 governs every failure: a write against a missing README
raises ``errors.HeraldError`` naming the path (this module never fabricates
a whole README), and a read raises when the heading is present but its body
is not the one-line shape -- a hand-edit that broke the section is
corruption, not "no template declared".

Heading detection is an exact-string, whole-line match, and a section is
bounded by the next ``#``-prefixed line of any level. A hand-edited variant
of the heading is not recognized as the section, and content inside a
fenced code example is not distinguished from real structure: both are
rare, out-of-scope hand-edit shapes.

The README's ``## Design project`` section and its parser, the dated
push-and-prove Ledger rows and the excluded-projects list retired on
2026-11-28 with the Claude Design bridge (spec-pyforge-herald CAP-4, CAP-29,
CAP-34; herald Story 67.3).
"""

from __future__ import annotations

from pathlib import Path, PurePosixPath

from pyforge.core.atomic_write import atomic_write_text

from . import errors


def _find_heading(lines: list[str], heading: str) -> int | None:
    """The index of ``heading``'s line, or ``None`` when absent.

    Only the first occurrence is considered -- ``register_potx_template``
    never produces more than one of its own heading, so a second one can
    only come from a hand-edit, which is outside this module's parsing
    contract (see the module docstring)."""
    for index, line in enumerate(lines):
        if line == heading:
            return index
    return None


def _section_span_end(lines: list[str], heading_index: int) -> int:
    """The index one past the section's last body line: the next
    ``#``-prefixed line (any heading level) after ``heading_index``, or
    ``len(lines)`` when none follows -- the story's own "heading line
    through the next ``#``-prefixed line or EOF" span definition."""
    for index in range(heading_index + 1, len(lines)):
        if lines[index].startswith("#"):
            return index
    return len(lines)


_POTX_SECTION_HEADING = "## PowerPoint template (the .potx path)"
"""The fixed heading text this pair of functions owns -- matched as a
whole line. Single-line body: the repo-root-relative POSIX path to the
deck's ``.potx``/``.pptx`` template."""


def register_potx_template(readme_path: Path, template_path: str) -> None:
    """Append or replace the § *PowerPoint template* section in
    ``readme_path``, declaring the repo-root-relative POSIX path to a
    deck's ``.potx`` template (Story 23.3, deck_pipeline.py's
    ``select_exporter`` reads it back). Against a README with no such
    section, appends it at the end, separated from the content before it by
    exactly one blank line; against one that already carries it, replaces
    the span from the heading through the next ``#``-prefixed line or EOF
    in place -- the heading is never duplicated. Writes atomically
    (``pyforge.core.atomic_write_text``), preserving the README's permission
    bits.

    Raises ``errors.HeraldError`` naming ``readme_path`` when
    ``template_path`` is not a non-empty, single-line, UTF-8-encodable
    string, when it starts with ``#`` (would read back as the heading that
    ends the section), when the file does not exist, or when the
    filesystem otherwise refuses the read or the write."""
    could_not = f"potx template could not be registered in {readme_path}"
    if not isinstance(template_path, str) or not template_path or template_path.splitlines() != [template_path]:
        raise errors.HeraldError(
            f"{could_not}: template_path must be a non-empty, single-line string, got {template_path!r}"
        )
    try:
        template_path.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise errors.HeraldError(f"{could_not}: template_path is not encodable as UTF-8 ({exc})") from exc
    if template_path.startswith("#"):
        raise errors.HeraldError(
            f"{could_not}: template_path must not start with '#' -- it sits "
            f"on a line of its own, and a '#'-prefixed line would read back "
            f"as the heading that ends the section"
        )
    posix_path = PurePosixPath(template_path)
    if posix_path.is_absolute() or ".." in posix_path.parts:
        raise errors.HeraldError(
            f"{could_not}: template_path must be a repo-root-relative POSIX "
            f"path with no '..' segments, got {template_path!r} -- "
            f"deck_pipeline.py's PptxTemplateExporter joins it onto "
            f"repo_root, and an absolute path silently discards repo_root "
            f"entirely"
        )

    try:
        text = readme_path.read_text(encoding="utf-8")
        original_mode = readme_path.stat().st_mode
    except FileNotFoundError as exc:
        raise errors.HeraldError(f"{could_not}: file does not exist") from exc
    except (OSError, UnicodeDecodeError) as exc:
        raise errors.HeraldError(f"{could_not}: {exc}") from exc

    lines = text.splitlines()
    section = [_POTX_SECTION_HEADING, template_path]
    heading_index = _find_heading(lines, _POTX_SECTION_HEADING)
    if heading_index is None:
        prefix = list(lines)
        while prefix and prefix[-1] == "":
            prefix.pop()
        new_lines = [*prefix, "", *section] if prefix else section
    else:
        span_end = _section_span_end(lines, heading_index)
        following = lines[span_end:]
        separator = [""] if following else []
        new_lines = [*lines[:heading_index], *section, *separator, *following]
    new_text = "\n".join(new_lines) + "\n"

    try:
        atomic_write_text(readme_path, new_text, mode=original_mode & 0o7777)
    except (OSError, ValueError) as exc:
        raise errors.HeraldError(f"{could_not}: {exc}") from exc


def read_potx_template(readme_path: Path) -> str | None:
    """The § *PowerPoint template* section's declared path, or ``None``
    when ``readme_path`` does not exist or carries no such section (both
    are "no template declared", never an error -- the routing default).

    Raises ``errors.HeraldError`` naming ``readme_path`` when the heading
    is present but its body is not exactly one line (a hand-edit broke
    it), when that line is an absolute or ``..``-containing path (the same
    guard ``register_potx_template`` applies on write -- re-applied here
    because this section can be hand-edited directly, bypassing that
    write-time check entirely), or when the filesystem otherwise refuses
    the read."""
    try:
        text = readme_path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return None
    except (OSError, UnicodeDecodeError) as exc:
        raise errors.HeraldError(f"potx template could not be read from {readme_path}: {exc}") from exc

    lines = text.splitlines()
    heading_index = _find_heading(lines, _POTX_SECTION_HEADING)
    if heading_index is None:
        return None
    span_end = _section_span_end(lines, heading_index)
    body = lines[heading_index + 1 : span_end]
    while body and body[-1] == "":
        body.pop()

    if len(body) != 1:
        raise errors.HeraldError(
            f"potx template section in {readme_path} is malformed: expected exactly one body line, found {len(body)}"
        )
    template_path = body[0]
    posix_path = PurePosixPath(template_path)
    if posix_path.is_absolute() or ".." in posix_path.parts:
        raise errors.HeraldError(
            f"potx template section in {readme_path} is malformed: "
            f"template_path must be a repo-root-relative POSIX path with "
            f"no '..' segments, got {template_path!r} -- "
            f"deck_pipeline.py's PptxTemplateExporter joins it onto "
            f"repo_root, and an absolute path silently discards repo_root "
            f"entirely"
        )
    return template_path
