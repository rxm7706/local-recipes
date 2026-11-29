#!/usr/bin/env python3
"""Derive a presentation deck's Infographic Deck from its standalone poster.

The Infographic Deck (``project/<Persona> - Infographic Deck.dc.html``) is the
standalone poster's sections re-laid as 1920x1080 slides, in document order:
one masthead slide (``data-label="Cover"``, when the standalone carries
content before its first act/section), one ``<section data-label>`` per act
band (``<div class="act">``, never split), one-or-more per numbered section
(``<section class="sec">``, split only when its own rendered content
overflows a slide's content budget, packed at its own direct-child
boundaries), and one closing-band slide (``data-label="Close"``, when the
standalone carries content after its last act/section) -- each wrapped in the
family's own ``width:1240px`` page frame so content renders at the same width
as the standalone (no reflow, no redesign; a section slide carries the
section's direct children, not the ``<section class="sec">`` tag itself, so
that tag's own CSS does not apply on the slide). A non-numbered full-bleed
banner sitting BETWEEN act/section
elements (e.g. a mid-deck "doctrine" band) is neither a masthead, a closing
band, nor a numbered section, and produces no slide.

The Design-wrapped Infographic head (``<Persona> - Infographic.dc.html``, the
``x-dc`` wrapper with the styles in its helmet) retired with the Claude Design
bridge (spec-pyforge-herald CAP-20 as amended, CAP-4; herald Story 67.7): it
existed to carry the poster into Design, and the standalone is the poster. The
verb writes no head, and ``--head`` is an unknown flag.

The Deck is a pure function of the standalone's current bytes and the tools that
lay it out: an unchanged standalone produces byte-identical output on rerun, and
the write is skipped (no rewrite, mtime untouched) when the derived bytes already
match what's on disk. Its stamp (``<deck>.stamp.json``, ``pyforge.herald.stamps``)
records the hashes of its inputs (``refresh.trio_target``: the standalone, the
bundled fonts the layout is measured with, and the deck folder's ``support.js``
and ``deck-stage.js``, each when it ships one, and each referenced from the Deck
only then) and the tools (``refresh.trio_tools``: this script's hash and the
herald modules that rewrite the bytes); when both still match, the run
measures nothing and writes nothing (herald Story 67.5, CAP-33, CAP-66). The layout is measured in the pinned Playwright headless
shell the pixi lock installs into the Guild environment, never a system Chrome --
absent, the run reports ``derive-skipped: no chrome`` and exits 0 -- with every
remote request refused and the bundled fonts served inline (CAP-55). The verb
refuses rather than guesses on any malformed input (missing/ambiguous poster, no
locatable ``<style>`` block, no act bands, no numbered sections, an empty
act/section label, a section with zero direct children, a measured-vs-parsed
section-count mismatch) and never writes to the standalone under any code path.

Usage (the ``scripts/deck_facts.py`` / ``deck_export.py`` precedent -- one
script, one pixi task)::

    pixi run -e pyforge-guild deck-trio <slug> --deck [--force]

``--force`` derives even when the stamp still matches (the refresh flag's fallback).
"""
from __future__ import annotations

import argparse
import os
import sys
from html.parser import HTMLParser
from pathlib import Path

from pyforge.herald import refresh, stamps

ROOT = Path(__file__).resolve().parent.parent
POSTER_SUFFIX = " Infographic standalone.html"
DECK_SUFFIX = " - Infographic Deck.dc.html"
PREVIEW_WIDTH = 1240

# The family's own documented page frame (infographic-standard.md's Authoring
# template): content renders at the same width as the standalone, no reflow.
PAGE_FRAME_STYLE = "width:1240px; margin:0 auto; padding:56px 56px 0; box-sizing:border-box"
PAGE_FRAME_PADDING_TOP = 56
PAGE_FRAME_PADDING_BOTTOM = 0

SLIDE_WIDTH = 1920
SLIDE_HEIGHT = 1080
# The vertical space actually available for a slide's content once the page
# frame's own top+bottom padding is subtracted (Design Notes § Overflow split).
SLIDE_CONTENT_BUDGET = SLIDE_HEIGHT - PAGE_FRAME_PADDING_TOP - PAGE_FRAME_PADDING_BOTTOM

_MEASURE_CONTAINER_ID = "__deck_trio_frame__"
# Reads back, in one round-trip, the container's own total content height
# (``scrollHeight``, compared against SLIDE_CONTENT_BUDGET after subtracting
# the frame's own padding) plus each DIRECT child's own effective height,
# measured as the delta between consecutive children's own
# ``getBoundingClientRect().top`` -- or to the container's own bottom edge
# for the last child -- rather than an isolated
# ``getBoundingClientRect().height``. The isolated-rect *height* measurement
# excludes inter-sibling margins that CSS margin-collapse makes real, so a
# "fitting" packed group's true height once isolated could exceed the
# budget; this position-delta technique captures the real gap instead
# (Design Notes § Overflow split). A same-page ``offsetTop`` delta would
# capture the identical gap, but ``offsetTop`` is an ``HTMLElement``
# property that ``SVGElement`` never carries -- ``undefined`` on an
# inline ``<svg>`` root in every browser, poisoning the delta with ``NaN``
# (seen live against the Warden poster's own inline diagrams) -- and every
# real poster in this family carries inline SVGs (infographic-standard.md's
# own floor is >= 3), so ``getBoundingClientRect().top`` (defined on every
# ``Element``, SVG included) is used instead. Both children's rects and the container's
# own bottom are read in the same synchronous pass, so no scroll can occur
# between them and no positioned-ancestor requirement applies.
_MEASURE_SCRIPT = (
    "(() => { "
    "const el = document.getElementById(" + repr(_MEASURE_CONTAINER_ID) + "); "
    "const kids = Array.from(el.children); "
    "const containerBottom = el.getBoundingClientRect().top + el.scrollHeight; "
    "const tops = kids.map(c => c.getBoundingClientRect().top); "
    "const children = kids.map((c, i) => "
    "(i + 1 < kids.length ? tops[i + 1] : containerBottom) - tops[i]); "
    "return {total: el.scrollHeight, children}; })()"
)

# HTML5 void elements: never have a closing tag, so a generic open/close
# depth-tracking stack must never push (and never expect a pop for) one.
_VOID_ELEMENTS = frozenset(
    {
        "area", "base", "br", "col", "embed", "hr", "img", "input",
        "link", "meta", "param", "source", "track", "wbr",
    }
)


# ------------------------------------------------------------------ parsing

class _PosterStructure(HTMLParser):
    """Locates, by raw offset into the poster's decoded text, what the Deck
    needs: every ``<link>`` tag and ``<style>`` block inside ``<head>`` (carried
    into the Deck's ``<helmet>`` verbatim), and the inner content of ``<body>``
    (which bounds the masthead and closing band). Mirrors deck_facts.py's
    ``_MarkSpans`` offset-tracking technique (``getpos()`` +
    ``get_starttag_text()``), not its class -- this is a different, simpler
    shape (no splicing, only the spans the Deck needs).
    """

    def __init__(self, text: str) -> None:
        super().__init__(convert_charrefs=True)
        self.text = text
        self._line_start = [0]
        i = text.find("\n")
        while i >= 0:
            self._line_start.append(i + 1)
            i = text.find("\n", i + 1)
        self.links: list[tuple[int, int]] = []
        self.style_spans: list[tuple[int, int]] = []
        self.body_inner: tuple[int, int] | None = None
        self._in_head = False
        self._style_start: int | None = None
        self._body_start: int | None = None

    def _at(self) -> int:
        """Absolute offset of the construct being handled (getpos() is
        1-based line + characters since the last \\n)."""
        line, col = self.getpos()
        return self._line_start[line - 1] + col

    def handle_starttag(self, tag: str, attrs) -> None:  # noqa: ANN001
        start = self._at()
        end = start + len(self.get_starttag_text() or "")
        if tag == "head":
            self._in_head = True
        elif tag == "link" and self._in_head:
            self.links.append((start, end))
        elif tag == "style" and self._in_head:
            self._style_start = start
        elif tag == "body" and self._body_start is None:
            self._body_start = end

    def handle_endtag(self, tag: str) -> None:
        start = self._at()
        if tag == "head":
            self._in_head = False
        elif tag == "style" and self._style_start is not None:
            close = self.text.find(">", start)
            end = len(self.text) if close < 0 else close + 1
            self.style_spans.append((self._style_start, end))
            self._style_start = None
        elif tag == "body" and self._body_start is not None and self.body_inner is None:
            self.body_inner = (self._body_start, start)


class _Act:
    """One ``<div class="act">`` band: its own full outer source span (wrapped
    verbatim, never split -- Boundaries & Constraints, Always #4) plus its
    nested ``.lbl``/``.ttl`` text (the ``.lbl`` text is the slide's
    ``data-label``, Always #5)."""

    __slots__ = ("lbl", "span", "ttl")

    def __init__(self, span: tuple[int, int], lbl: str, ttl: str) -> None:
        self.span = span
        self.lbl = lbl
        self.ttl = ttl


class _Section:
    """One ``<section class="sec">``: its own full outer source span (``span``
    -- used only to bound the masthead/closing-band search, never as slide
    content), its first ``<h2>`` text (the slide's ``data-label``), and the
    raw source spans of its own DIRECT children -- not the section's inner
    content as one span, but sliced per child so the overflow-split path
    (Design Notes § Overflow split) can pack them onto consecutive slides
    without ever splitting inside an element."""

    __slots__ = ("children", "heading", "span")

    def __init__(
        self, heading: str, children: list[tuple[int, int]], span: tuple[int, int]
    ) -> None:
        self.heading = heading
        self.children = children
        self.span = span


class _DeckStructure(HTMLParser):
    """Locates, by raw offset into the poster's decoded text, every act band
    (``<div class="act">``) and numbered section (``<section class="sec">``)
    inside the poster, in document order -- exactly what the deck-derivation
    transform needs. Mirrors ``_PosterStructure``'s offset-tracking technique
    (``getpos()`` + ``get_starttag_text()``), not its class -- a new,
    purpose-built subclass for an unrelated shape (spec-21-1's own Code Map
    note: reuse the PATTERN, not the class).

    A small open-tag depth stack (mirroring a real DOM stack, HTML5 void
    elements excluded per ``_VOID_ELEMENTS``) identifies: the tag that closes
    an open act/section at its own opening depth (so nested markup inside
    either construct never confuses the boundary), and every tag that opens
    at exactly depth+1 relative to an open section's own depth -- its DIRECT
    children, sliced by their own start/end offsets for the overflow-split
    path.

    The masthead (content before the first act/section) and closing band
    (content after the last) are NOT captured by this parser directly -- the
    caller (``main()``) derives their spans from ``items[0]``/``items[-1]``'s
    own ``span``, the poster's shared ``_PosterStructure.body_inner``, and
    (Design Notes § Ambient wrapper exclusion) this parser's own
    ``first_item_outer_chain``/``last_item_outer_chain``/``close_starts`` --
    the open-tag ancestry (excluding ``<body>``) at the first item's own open
    and the last item's own close, used to detect and strip the family's
    standard whole-body wrapper div rather than slice straight through its
    own tag pair.
    """

    def __init__(self, text: str) -> None:
        super().__init__(convert_charrefs=True)
        self.text = text
        self._line_start = [0]
        i = text.find("\n")
        while i >= 0:
            self._line_start.append(i + 1)
            i = text.find("\n", i + 1)

        self.acts: list[_Act] = []
        self.sections: list[_Section] = []
        # Combined, in document order -- acts and sections never nest or
        # overlap, so appending each at its own close preserves source order.
        self.items: list[tuple[str, object]] = []

        self._stack: list[str] = []
        self._open_act: dict | None = None
        self._open_section: dict | None = None
        # Stack of [str] accumulators; handle_data appends to the innermost
        # active one (a .lbl/.ttl span or a section's first <h2>).
        self._text_targets: list[list[str]] = []

        # Ambient wrapper exclusion (Design Notes): a parallel (tag, start,
        # open_tag_end) stack, tracked in lockstep with ``_stack``, for
        # every tag still open once inside ``<body>`` (``_body_depth`` marks
        # where inside-body entries begin) -- plus a start-offset -> own
        # close-tag-start map so a wrapper identified via
        # first/last_item_outer_chain can be resolved to its own closing
        # tag's own start offset.
        self._tag_spans: list[tuple[str, int, int]] = []
        self._body_depth: int | None = None
        self.close_starts: dict[tuple[str, int], int] = {}
        self.first_item_outer_chain: list[tuple[str, int, int]] | None = None
        self.last_item_outer_chain: list[tuple[str, int, int]] | None = None

    def _at(self) -> int:
        line, col = self.getpos()
        return self._line_start[line - 1] + col

    @staticmethod
    def _class_of(attrs) -> str:  # noqa: ANN001
        for name, value in attrs:
            if name == "class":
                return value or ""
        return ""

    def handle_starttag(self, tag: str, attrs) -> None:  # noqa: ANN001
        start = self._at()
        cls = self._class_of(attrs)
        depth = len(self._stack)

        is_new_item = (tag == "div" and cls == "act" and self._open_act is None) or (
            tag == "section" and cls == "sec" and self._open_section is None
        )
        if is_new_item and self.first_item_outer_chain is None:
            self.first_item_outer_chain = list(self._tag_spans[self._body_depth or 0 :])

        if tag == "div" and cls == "act" and self._open_act is None:
            self._open_act = {"start": start, "depth": depth, "lbl": None, "ttl": None}
        elif tag == "section" and cls == "sec" and self._open_section is None:
            self._open_section = {"start": start, "depth": depth, "h2": None, "children": []}
        elif self._open_section is not None and depth == self._open_section["depth"] + 1:
            # A direct child of the open section's own content.
            self._open_section["children"].append([start, None])

        if self._open_act is not None:
            if tag == "span" and cls in ("lbl", "n", "act-num") and self._open_act["lbl"] is None:
                self._open_act["lbl"] = []
                self._text_targets.append(self._open_act["lbl"])
            elif tag == "span" and cls in ("ttl", "t", "act-title") and self._open_act["ttl"] is None:
                self._open_act["ttl"] = []
                self._text_targets.append(self._open_act["ttl"])
        if self._open_section is not None and tag == "h2" and self._open_section["h2"] is None:
            self._open_section["h2"] = []
            self._text_targets.append(self._open_section["h2"])

        if tag not in _VOID_ELEMENTS:
            # get_starttag_text() is the tag's exact source text (as
            # _PosterStructure.handle_starttag already uses), so a ">" inside
            # a quoted attribute value can never end the span early.
            tag_open_end = start + len(self.get_starttag_text() or "")
            self._tag_spans.append((tag, start, tag_open_end))
            self._stack.append(tag)
            if tag == "body" and self._body_depth is None:
                self._body_depth = len(self._stack)

    def handle_data(self, data: str) -> None:
        if self._text_targets:
            self._text_targets[-1].append(data)

    def handle_endtag(self, tag: str) -> None:
        start = self._at()
        close = self.text.find(">", start)
        end = len(self.text) if close < 0 else close + 1

        if tag not in _VOID_ELEMENTS and self._stack:
            self._stack.pop()
            if self._tag_spans:
                popped_tag, popped_start, _popped_open_end = self._tag_spans.pop()
                self.close_starts[(popped_tag, popped_start)] = start
        depth = len(self._stack)

        # Close whichever text capture this tag's own end belongs to, before
        # any boundary bookkeeping below.
        if self._open_act is not None and self._text_targets and tag == "span":
            top = self._text_targets[-1]
            # Identity, not equality: two still-empty accumulators are `==`
            # (both `[]`) but must never be confused for one another.
            if top is self._open_act.get("lbl") or top is self._open_act.get("ttl"):
                self._text_targets.pop()
        if (
            self._open_section is not None
            and tag == "h2"
            and self._text_targets
            and self._text_targets[-1] is self._open_section.get("h2")
        ):
            self._text_targets.pop()

        if (
            self._open_section is not None
            and self._open_section["children"]
            and depth == self._open_section["depth"] + 1
            and self._open_section["children"][-1][1] is None
        ):
            self._open_section["children"][-1][1] = end

        if self._open_act is not None and tag == "div" and depth == self._open_act["depth"]:
            lbl = "".join(self._open_act["lbl"] or []).strip()
            ttl = "".join(self._open_act["ttl"] or []).strip()
            act = _Act(span=(self._open_act["start"], end), lbl=lbl, ttl=ttl)
            self.acts.append(act)
            self.items.append(("act", act))
            self._open_act = None
            self.last_item_outer_chain = list(self._tag_spans[self._body_depth or 0 :])
        elif self._open_section is not None and tag == "section" and depth == self._open_section["depth"]:
            heading = "".join(self._open_section["h2"] or []).strip()
            children = [(s, e) for s, e in self._open_section["children"] if e is not None]
            section = _Section(
                heading=heading, children=children, span=(self._open_section["start"], end)
            )
            self.sections.append(section)
            self.items.append(("sec", section))
            self._open_section = None
            self.last_item_outer_chain = list(self._tag_spans[self._body_depth or 0 :])


# ---------------------------------------------------------------- transform

def _helmet_content(parser: _PosterStructure, poster_text: str) -> str:
    """The verbatim font/stylesheet ``<link>`` + ``<style>`` relocation the
    Deck carries in its ``<head>`` (Boundaries & Constraints, Always #3):
    every ``<link>``/``<style>`` span the parser found inside ``<head>``,
    joined in source order."""
    spans = sorted(parser.links + parser.style_spans)
    return "\n".join(poster_text[start:end] for start, end in spans)


def _escape_attr(text: str) -> str:
    """Re-escape a label pulled from decoded ``handle_data`` text (entities
    already resolved) back into a well-formed HTML attribute value."""
    return text.replace("&", "&amp;").replace('"', "&quot;")


def _pack_children(heights: list[int], budget: int) -> list[list[int]]:
    """Greedily packs child indices, in source order, into as few consecutive
    groups as needed so no group's cumulative height exceeds ``budget`` --
    closing the current group and opening a new one exactly when the next
    child would overflow it. A single child that alone exceeds the budget
    still becomes its own best-effort group; no deeper split is attempted
    (Design Notes § Overflow split)."""
    groups: list[list[int]] = []
    current: list[int] = []
    current_height = 0
    for i, h in enumerate(heights):
        if current and current_height + h > budget:
            groups.append(current)
            current = []
            current_height = 0
        current.append(i)
        current_height += h
    if current:
        groups.append(current)
    return groups


def _build_deck_slides(
    parser: _DeckStructure,
    poster_text: str,
    measurements: list[tuple[int, list[int]]],
    masthead: str | None,
    closing: str | None,
) -> list[tuple[str, str]]:
    """Assembles the full, in-order slide list (Boundaries & Constraints,
    Always #1-#2, #30-#31): an optional masthead bookend, one slide per act
    band (never split), one-or-more per numbered section (split only when its
    own rendered content overflows the slide's content budget -- Design
    Notes § Overflow split), and an optional closing-band bookend.
    ``measurements`` is aligned index-for-index with ``parser.sections``.
    ``masthead``/``closing`` are the already-decided (``None`` when absent)
    raw source spans -- never split, matching an act band's treatment, not a
    section's overflow-split one."""
    slides: list[tuple[str, str]] = []
    if masthead is not None:
        slides.append(("Cover", masthead))

    section_i = 0
    for kind, obj in parser.items:
        if kind == "act":
            act: _Act = obj  # type: ignore[assignment]
            slides.append((act.lbl, poster_text[act.span[0] : act.span[1]]))
            continue

        section: _Section = obj  # type: ignore[assignment]
        total, child_heights = measurements[section_i]
        section_i += 1
        child_htmls = [poster_text[s:e] for s, e in section.children]

        if total <= SLIDE_CONTENT_BUDGET:
            slides.append((section.heading, "\n".join(child_htmls)))
            continue

        groups = _pack_children(child_heights, SLIDE_CONTENT_BUDGET)
        n = len(groups)
        for i, group in enumerate(groups, start=1):
            label = section.heading if i == 1 else f"{section.heading} (cont. {i}/{n})"
            content = "\n".join(child_htmls[j] for j in group)
            slides.append((label, content))

    if closing is not None:
        slides.append(("Close", closing))
    return slides


_SLIDE_STYLE = (
    "box-sizing:border-box; width:100%; height:100%; background:var(--color-bg); "
    "color:var(--color-text); font-family:var(--font-body); overflow:hidden;"
)


def render_deck(
    helmet_content: str, slides: list[tuple[str, str]], *, support_js: bool = False, deck_stage: bool = False
) -> str:
    """The pure transform (Boundaries & Constraints, Always #4-#7, #34): given
    the already-collected ``<helmet>`` content and an ordered list of
    ``(label, content_html)`` slide tuples, the derived deck's full text --
    the family's own skeleton (the slides inside ``<x-dc>``) with every slide
    laid out at the family's own page frame so content renders at the same
    width as the standalone -- no reflow, no redesign. Never fabricates
    ``data-speaker-notes`` (Never #4): the attribute is simply never emitted.
    Neither reference names a file the deck's folder does not ship: the
    ``<script src="./support.js">`` tag (the ``x-dc`` runtime) is written only
    when ``support_js`` says the folder has that file (``refresh.SUPPORT_JS``),
    and the slides are wrapped in ``<x-import component-from-global-scope=
    "deck-stage" from="./deck-stage.js" ...>`` only when ``deck_stage`` says
    the folder has ``refresh.DECK_STAGE_JS``; without it they sit directly in
    ``<x-dc>``.
    """
    slide_markup = "\n\n".join(
        f'  <section data-label="{_escape_attr(label)}" style="{_SLIDE_STYLE}">\n'
        f'    <div style="{PAGE_FRAME_STYLE}">\n{content}\n    </div>\n  </section>'
        for label, content in slides
    )
    stage_open = (
        f'<x-import component-from-global-scope="deck-stage" from="./{refresh.DECK_STAGE_JS}" '
        f'width="{SLIDE_WIDTH}" height="{SLIDE_HEIGHT}" hint-size="100%,100%" data-uneditable="">\n\n'
        if deck_stage
        else ""
    )
    stage_close = "</x-import>\n" if deck_stage else ""
    return (
        "<!DOCTYPE html>\n"
        "<html>\n"
        "<head>\n"
        '<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        + (f'<script src="./{refresh.SUPPORT_JS}"></script>\n' if support_js else "")
        + "</head>\n"
        "<body>\n"
        "<x-dc>\n"
        "<helmet>\n"
        f"{helmet_content}\n"
        "</helmet>\n"
        f"{stage_open}"
        f"{slide_markup}\n\n"
        f"{stage_close}"
        "</x-dc>\n"
        "</body>\n"
        "</html>\n"
    )


# ------------------------------------------------------------------ measure

class NoChrome(RuntimeError):
    """The pinned Playwright headless shell is not installed in the Guild
    environment: the derive is skipped (``derive-skipped: no chrome``), never
    run in a system Chrome."""


def _launch(p, repo_root: Path):
    """Launch the pinned Playwright headless shell the pixi lock installs into the
    Guild environment (``refresh.headless_shell``) -- never ``channel="chrome"``
    and never Playwright's own download. ``NoChrome`` when it is absent; any other
    launch failure (``SystemExit`` included: playwright's own internals have raised
    it live, see ``deck_qa.py``'s render_gate) is a ``RuntimeError``."""
    shell = refresh.headless_shell(refresh.guild_prefix(repo_root))
    if shell is None:
        raise NoChrome(f"no {refresh.HEADLESS_SHELL_PACKAGE} in {refresh.guild_prefix(repo_root)}")
    try:
        return p.chromium.launch(executable_path=str(shell), timeout=30_000)
    except (Exception, SystemExit) as exc:  # noqa: BLE001 -- no usable browser at all
        raise RuntimeError(f"no usable chromium: {exc}") from exc


def _offline(route) -> None:
    """Refuse every remote request (a web font among them): the layout is measured
    with the bundled fonts alone, so it cannot depend on the network (CAP-55)."""
    url = route.request.url
    if url.startswith(("http://", "https://")):
        route.abort()
    else:
        route.continue_()


def measure_section(page, helmet_content: str, child_htmls: list[str]) -> tuple[int, list[int]]:
    """Renders one section's (or, in principle, any) direct-child source
    spans inside the family's own 1240px page frame (``PAGE_FRAME_STYLE``)
    and reads back, in one round-trip, the container's total content height
    (frame padding subtracted, so it compares directly against
    ``SLIDE_CONTENT_BUDGET``) and each child's own effective height via the
    margin-collapse-safe ``getBoundingClientRect().top``-delta technique
    (``_MEASURE_SCRIPT``) -- ``_build_deck_slides``'s greedy packer turns
    these into a slide count.

    Waits for ``wait_until="networkidle"`` + ``document.fonts.ready`` before
    reading the layout: an unfixed font-load race wouldn't just jitter a cosmetic height
    number here, it could change which children land on which slide between
    runs, breaking the "second run changes nothing" AC outright. Takes an
    already-open ``page`` so ``measure_all_sections`` can reuse a single one
    across every section in a ``--deck`` run instead of launching Chromium
    per section.
    """
    html = (
        "<!DOCTYPE html>\n<html>\n<head>\n"
        '<meta charset="utf-8">\n'
        f"{helmet_content}\n"
        "</head>\n<body>\n"
        f'<div id="{_MEASURE_CONTAINER_ID}" style="{PAGE_FRAME_STYLE}">\n'
        + "\n".join(child_htmls)
        + "\n</div>\n</body>\n</html>\n"
    )
    try:
        page.set_content(html, wait_until="networkidle")
        page.evaluate("document.fonts.ready")
        result = page.evaluate(_MEASURE_SCRIPT)
    except (Exception, SystemExit) as exc:  # noqa: BLE001 -- render/measurement failure
        raise RuntimeError(f"section measurement failed: {exc}") from exc

    total = round(result["total"]) - PAGE_FRAME_PADDING_TOP - PAGE_FRAME_PADDING_BOTTOM
    children = [round(h) for h in result["children"]]
    return total, children


def measure_all_sections(
    sections: list[_Section], poster_text: str, helmet_content: str
) -> list[tuple[int, list[int]]]:
    """Launches the pinned headless shell ONCE (``_launch``) and reuses a
    single page across every section's measurement, mirroring
    ``deck_qa.py``'s ``render_gate`` (one browser, reused across many units
    of work) -- a ``--deck`` run may measure ~20-30 sections, so a
    per-section launch/teardown would be needlessly slow. Every remote request
    is refused (``_offline``). Isolated as its own function so tests can
    monkeypatch it wholesale and run fully offline (no live browser). Returns
    one ``(total, child_heights)`` tuple per section, aligned index-for-index
    with ``sections`` -- the caller (``main()``) guards against a monkeypatch
    (or future bug) returning a mismatched length rather than assuming the
    alignment holds. Raises ``NoChrome`` when the pinned shell is absent.
    """
    try:
        from playwright.sync_api import sync_playwright
    except Exception as exc:  # noqa: BLE001 -- an unimportable/broken install
        raise RuntimeError(f"playwright is not usable: {exc}") from exc

    with sync_playwright() as p:
        browser = _launch(p, ROOT)
        try:
            try:
                page = browser.new_page(viewport={"width": PREVIEW_WIDTH, "height": 800})
                page.route("**/*", _offline)
            except (Exception, SystemExit) as exc:  # noqa: BLE001 -- page creation failure
                raise RuntimeError(f"page creation failed: {exc}") from exc
            try:
                return [
                    measure_section(
                        page, helmet_content, [poster_text[s:e] for s, e in section.children]
                    )
                    for section in sections
                ]
            finally:
                page.close()
        finally:
            browser.close()


# --------------------------------------------------------------------- main

def _write_if_changed(slug: str, root: Path, path: Path, new_bytes: bytes) -> bool:
    """Compare-before-write idempotency: skip the write (mtime untouched) when
    the derived bytes already match what's on disk. Temp file +
    ``os.replace``: an interrupted write never leaves a truncated artifact,
    mirroring ``deck_facts.py``'s own poster-rewrite idiom. Returns ``True``
    when bytes were written."""
    if path.is_file() and path.read_bytes() == new_bytes:
        print(f"{slug}: unchanged {path.relative_to(root).as_posix()}")
        return False
    tmp = path.with_name(path.name + ".deck-trio.tmp")
    tmp.write_bytes(new_bytes)
    os.replace(tmp, path)
    print(f"{slug}: wrote {path.relative_to(root).as_posix()}")
    return True


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("slug", help="deck directory under presentations/")
    ap.add_argument(
        "--deck",
        action="store_true",
        help="derive the Infographic Deck (*.dc.html, slides re-laid from the "
        "standalone poster's masthead/acts/sections/closing band)",
    )
    ap.add_argument(
        "--force",
        action="store_true",
        help="derive even when the stamp records the current inputs and tools "
        "(herald deck sync-all passes it when pyforge.herald.deck_refresh is off)",
    )
    args = ap.parse_args(argv)
    if not args.deck:
        ap.error("specify --deck")

    root = ROOT
    hits = sorted((root / "presentations" / args.slug / "project").glob(f"*{POSTER_SUFFIX}"))
    if not hits:
        ap.error(f"no poster: presentations/{args.slug}/project/*{POSTER_SUFFIX}")
    if len(hits) > 1:
        ap.error(
            f"ambiguous poster: presentations/{args.slug}/project/*{POSTER_SUFFIX} matches "
            f"{', '.join(p.name for p in hits)}"
        )
    poster = hits[0]
    rel_poster = poster.relative_to(root).as_posix()
    persona = poster.name[: -len(POSTER_SUFFIX)]
    deck_path = poster.parent / f"{persona}{DECK_SUFFIX}"
    tools = refresh.trio_tools(root)
    # The inputs are the derive plan's (refresh.trio_target): the standalone, the
    # bundled fonts the layout is measured with, and the deck folder's support.js
    # and deck-stage.js, each when it ships one -- so this side and herald deck
    # sync-all agree on them.
    target = refresh.trio_target(root, args.slug)
    if target is None or target.output != deck_path:
        ap.error(f"{rel_poster}: the derive plan names no Infographic Deck for this poster")
    inputs = target.inputs

    # The refresh run's gate (CAP-33, CAP-66): the Deck's stamp records its
    # inputs' hashes and the tools; when both still match, nothing is measured or
    # written.
    if not args.force and stamps.is_current(deck_path, repo_root=root, inputs=inputs, tools=tools):
        print(f"{args.slug}: unchanged {deck_path.relative_to(root).as_posix()} (inputs and tools unchanged)")
        return 0

    raw = poster.read_bytes()
    try:
        poster_text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        ap.error(f"{rel_poster} is not UTF-8: {exc}")

    parser = _PosterStructure(poster_text)
    parser.feed(poster_text)
    parser.close()
    if not parser.style_spans:
        ap.error(f"{rel_poster}: <head> has no <style> block")
    if parser.body_inner is None:
        ap.error(f"{rel_poster}: no <body> element found")

    helmet_content = _helmet_content(parser, poster_text)

    deck_parser = _DeckStructure(poster_text)
    deck_parser.feed(poster_text)
    deck_parser.close()
    if not deck_parser.acts:
        ap.error(f'{rel_poster}: no <div class="act"> bands found')
    if not deck_parser.sections:
        ap.error(f'{rel_poster}: no <section class="sec"> elements found')
    # "empty or missing": a band/section authored without any .lbl span
    # / <h2> at all (not merely an empty one) refuses with the same
    # message, so the wording must not send the author hunting for an
    # empty element that is not there.
    for i, act in enumerate(deck_parser.acts, start=1):
        if not act.lbl:
            ap.error(f"{rel_poster}: act band {i} has an empty or missing .lbl label")
    for i, section in enumerate(deck_parser.sections, start=1):
        if not section.children:
            ap.error(f"{rel_poster}: numbered section {i} has zero direct children")
        if not section.heading:
            ap.error(f"{rel_poster}: numbered section {i} has an empty or missing <h2> label")

    # The bundled fonts are served inline to the measuring page only; the Deck's
    # own <head> carries the standalone's links verbatim.
    font_css = refresh.bundled_font_css(root)
    measure_helmet = f"{helmet_content}\n<style>{font_css}</style>" if font_css else helmet_content
    try:
        measurements = measure_all_sections(deck_parser.sections, poster_text, measure_helmet)
    except NoChrome as exc:
        print(f"{args.slug}: derive-skipped: no chrome (deck): {exc}")
        return 0
    except RuntimeError as exc:
        ap.error(str(exc))
    if len(measurements) != len(deck_parser.sections):
        ap.error(
            f"{rel_poster}: measured {len(measurements)} section(s) but parsed "
            f"{len(deck_parser.sections)} section(s) -- refusing rather than "
            "guessing which measurement belongs to which section"
        )

    # Masthead/closing band: the body's leading/trailing spans outside
    # any act/section, bounded by document position rather than a class
    # match (Design Notes § Masthead and closing band). Reuses the
    # shared _PosterStructure's own body_inner rather than re-deriving body
    # bounds here.
    body_start, body_end = parser.body_inner  # type: ignore[misc]
    first_item = deck_parser.items[0][1]
    last_item = deck_parser.items[-1][1]
    first_start = first_item.span[0]  # type: ignore[attr-defined]
    last_end = last_item.span[1]  # type: ignore[attr-defined]

    # Ambient wrapper exclusion (Design Notes): the family's own
    # standard authoring template wraps the ENTIRE body -- masthead
    # through closing band -- in one page-frame div. A raw
    # body_start/body_end slice would cut straight through that div's
    # own tag pair (unclosed opening tag in the masthead, orphaned
    # closing tag in the closing band). When the same open-tag chain
    # (excluding <body>) is still open both at the first item's own
    # open and at the last item's own close, it is one unbroken
    # wrapper spanning both bookends -- slice from ITS OWN
    # inner-content bounds instead. Any other shape (no such wrapper,
    # or a different chain at each end) falls back to the unchanged
    # body_start/body_end slice.
    wrap_start, wrap_end = body_start, body_end
    first_chain = deck_parser.first_item_outer_chain or []
    last_chain = deck_parser.last_item_outer_chain or []
    if first_chain and last_chain and first_chain == last_chain:
        wrapper_tag, wrapper_start, wrapper_open_end = first_chain[0]
        wrapper_close_start = deck_parser.close_starts.get((wrapper_tag, wrapper_start))
        if wrapper_close_start is not None:
            wrap_start, wrap_end = wrapper_open_end, wrapper_close_start

    masthead_raw = poster_text[wrap_start:first_start]
    closing_raw = poster_text[last_end:wrap_end]
    masthead = masthead_raw if masthead_raw.strip() else None
    closing = closing_raw if closing_raw.strip() else None

    slides = _build_deck_slides(deck_parser, poster_text, measurements, masthead, closing)
    # Each reference is written only when its file is one of this derive's inputs
    # (refresh.trio_target lists it only when the folder ships it).
    support_js = (deck_path.parent / refresh.SUPPORT_JS) in inputs
    deck_stage = (deck_path.parent / refresh.DECK_STAGE_JS) in inputs
    deck_bytes = render_deck(helmet_content, slides, support_js=support_js, deck_stage=deck_stage).encode("utf-8")

    _write_if_changed(args.slug, root, deck_path, deck_bytes)
    stamps.write_stamp(deck_path, repo_root=root, slug=args.slug, inputs=inputs, tools=tools)
    return 0


if __name__ == "__main__":
    sys.exit(main())
