"""The plan's ``risk:`` frontmatter reader (Story 33.5, spec-risk-tiered-review-depth enablement; marshal Story 139.9,
MARSHL-CAP-310).

A plan that a build before BMAD v7.3.0 wrote carries ``risk: low | medium | high``; the review-weight classifier
(``core/gate.py::classify_review_tier``) reads it in place of v6's own low-risk declaration. v7.3.0 ships no plan
template, and the result file its ``bmad-agent-dev`` writes has no ``risk``: ``None`` here, and so the full review
(marshal Story 142.2, MARSHL-REQ-268). ``parse_plan_risk`` mirrors ``core/spec_difficulty.py`` and
``core/spec_surface.py``'s established frontmatter discipline: a minimal, dependency-free parser over the
``---``-delimited block every plan carries. No ``pyyaml``/``ruamel.yaml``.

``risk:`` is a string scalar, quoted or bare, compared without case. An absent key, an empty value (``''``, which the
plan template before v7.3.0 held) or a value that is none of the three levels returns ``None``: the classifier reads
that as not low.

A ``risk:`` key with no inline value whose next frontmatter line is indented (a multi-line YAML block) raises
``RiskParseError``, mirroring ``DifficultyParseError`` / AD-27: callers must report it, never swallow it into "not
low".

Story 51.8 (CAP-256, DW-FU-50-5): a leading HTML-comment provenance banner (``_skip_leading_banner``, mirroring
``core/promotion.py`` and ``core/spec_surface.py``'s identical helper) is skipped before the fence check, so a
promoted, banner-topped plan's ``risk: low`` is not misread as absent by the ``lines[0] == "---"`` check.

This module is pure data: no I/O (AD-4).
"""

from __future__ import annotations

from pyforge.core.errors import PyforgeError

_FRONTMATTER_DELIMITER = "---"
_RISK_KEY = "risk:"
#: The levels a plan written before BMAD v7.3.0 may name.
RISK_LEVELS = frozenset({"low", "medium", "high"})
LOW_RISK = "low"

_BANNER_PREFIX = "<!--"
_BANNER_SUFFIX = "-->"
_QUOTES = ("'", '"')


def _skip_leading_banner(text: str) -> str:
    """Skip a leading HTML-comment provenance banner (Story 50.5/51.8,
    CAP-248/CAP-256) -- see ``core.promotion``'s identical helper for the
    full rationale: a recovered or minted tracked spec may carry a
    ``<!-- ... -->`` banner ABOVE its frontmatter fence instead of below
    it, and this parser's ``lines[0] == "---"`` check must not read that
    as "no frontmatter at all". Tolerates a leading BOM, blank lines, or
    spaces before the banner's opening marker -- the banner need not sit
    at literal text offset 0. Returns ``text`` unchanged when no banner is
    found there, or when the marker is never closed."""
    stripped = text.lstrip("\ufeff \t\r\n")
    if not stripped.startswith(_BANNER_PREFIX):
        return text
    end = stripped.find(_BANNER_SUFFIX, len(_BANNER_PREFIX))
    if end == -1:
        return text
    return stripped[end + len(_BANNER_SUFFIX) :].lstrip()


def _strip_trailing_comment(raw: str) -> str:
    in_single = False
    in_double = False
    for index, char in enumerate(raw):
        if char == "'" and not in_double:
            in_single = not in_single
        elif char == '"' and not in_single:
            in_double = not in_double
        elif char == "#" and not in_single and not in_double:
            if index == 0 or raw[index - 1].isspace():
                return raw[:index].rstrip()
    return raw


class RiskParseError(PyforgeError, ValueError):
    """Raised when ``risk:`` carries no inline value and a multi-line YAML block follows it, a form this parser does
    not read."""


def parse_plan_risk(text: str) -> str | None:
    """The plan's ``risk`` level from ``text``'s frontmatter block: ``"low"``, ``"medium"`` or ``"high"``.

    Returns ``None`` when: no recognizable frontmatter; no ``risk:`` key; an empty value; or a value that is none of
    the three levels.

    Raises ``RiskParseError`` for the unsupported multi-line block form.
    Raises ``TypeError`` if ``text`` is not a ``str``."""
    if not isinstance(text, str):
        raise TypeError(f"text must be a str, got {text!r}")

    lines = _skip_leading_banner(text).splitlines()
    if not lines or lines[0].strip() != _FRONTMATTER_DELIMITER:
        return None

    frontmatter: list[str] = []
    closed = False
    for line in lines[1:]:
        if line.strip() == _FRONTMATTER_DELIMITER:
            closed = True
            break
        frontmatter.append(line)
    if not closed:
        return None

    for index, line in enumerate(frontmatter):
        if not line.startswith(_RISK_KEY):
            continue
        raw = _strip_trailing_comment(line[len(_RISK_KEY) :].strip()).strip()
        if raw == "":
            following = frontmatter[index + 1] if index + 1 < len(frontmatter) else ""
            if following[:1].isspace() and following.strip():
                raise RiskParseError(
                    "risk: is present but has no inline value -- only the one-line scalar form is read "
                    "(risk: low, risk: medium or risk: high); a multi-line YAML block is not parsed and must not "
                    "be silently treated as not low"
                )
            return None
        if len(raw) >= 2 and raw[0] in _QUOTES and raw[-1] == raw[0]:
            raw = raw[1:-1].strip()
        level = raw.lower()
        return level if level in RISK_LEVELS else None

    return None
