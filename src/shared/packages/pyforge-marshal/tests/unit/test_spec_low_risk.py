"""Unit tests for ``pyforge.marshal.core.spec_low_risk`` (Story 33.5; marshal Story 139.9, MARSHL-CAP-310:
the review weight reads the plan's ``risk``, which a build before BMAD v7.3.0 wrote)."""

from __future__ import annotations

import pytest

from pyforge.marshal.core.spec_low_risk import RiskParseError, parse_plan_risk

_HEADER = "title: 'x'\ntype: 'feature'\n"


def _frontmatter(body: str) -> str:
    return f"---\n{body}---\n\n<intent-contract>\n"


@pytest.mark.parametrize(
    ("line", "risk"),
    [
        ("risk: low\n", "low"),
        ("risk: medium\n", "medium"),
        ("risk: high\n", "high"),
        ("risk: 'low'\n", "low"),
        ('risk: "high"\n', "high"),
        ("risk: Low\n", "low"),
        ("risk: low # set by step-02\n", "low"),
        ("risk: '' # low | medium | high — set by step-02\n", None),
        ("risk:   \n", None),
        ("risk: maybe\n", None),
        ("risk: true\n", None),
    ],
)
def test_the_plan_s_risk_is_one_of_v7_s_three_levels_or_none(line: str, risk: str | None) -> None:
    assert parse_plan_risk(_frontmatter(_HEADER + line)) == risk


def test_absent_key_is_none() -> None:
    assert parse_plan_risk(_frontmatter(_HEADER)) is None


def test_the_v6_declaration_is_not_read() -> None:
    """v7's plan has no ``declared_low_risk``; a plan that still carries the v6 key is read by its ``risk`` alone."""
    text = _frontmatter(_HEADER + "declared_low_risk: true\n")
    assert parse_plan_risk(text) is None
    assert parse_plan_risk(_frontmatter(_HEADER + "declared_low_risk: true\nrisk: high\n")) == "high"


def test_a_risk_line_in_the_body_is_not_frontmatter() -> None:
    assert parse_plan_risk(_frontmatter(_HEADER) + "risk: low\n") is None


def test_multiline_block_raises() -> None:
    text = _frontmatter(_HEADER + "risk:\n  - low\n")
    with pytest.raises(RiskParseError):
        parse_plan_risk(text)


def test_no_frontmatter_is_none() -> None:
    assert parse_plan_risk("no frontmatter\n") is None


def test_unclosed_frontmatter_is_none() -> None:
    assert parse_plan_risk("---\ntitle: 'x'\nrisk: low\n") is None


def test_non_str_input_raises_type_error() -> None:
    with pytest.raises(TypeError):
        parse_plan_risk(None)  # type: ignore[arg-type]


# --- leading banner (Story 51.8, DW-FU-50-5/CAP-256) ------------------------


def test_blank_line_before_banner_reads_the_risk() -> None:
    """A promoted, banner-topped plan's ``risk: low`` must not be misread as absent -- a leading blank line before the
    banner's opening marker must not fall through to "no frontmatter" either."""
    text = "\n<!-- Promoted ... -->\n" + _frontmatter(_HEADER + "risk: low\n")
    assert parse_plan_risk(text) == "low"


def test_spaces_before_banner_reads_the_risk() -> None:
    text = "  <!-- Promoted ... -->\n" + _frontmatter(_HEADER + "risk: low\n")
    assert parse_plan_risk(text) == "low"


def test_bom_before_banner_reads_the_risk() -> None:
    text = "﻿<!-- Promoted ... -->\n" + _frontmatter(_HEADER + "risk: low\n")
    assert parse_plan_risk(text) == "low"


def test_banner_below_frontmatter_unaffected() -> None:
    """The banner-BELOW-frontmatter shape never starts with ``<!--``, so the banner-skip leaves it as it is."""
    text = _frontmatter(_HEADER + "risk: low\n") + "<!-- Promoted ... -->\n"
    assert parse_plan_risk(text) == "low"


def test_unclosed_banner_above_frontmatter_is_none() -> None:
    """An unclosed ``<!--`` is not a banner: the text still does not start with ``---``."""
    text = "<!-- never closed\n" + _frontmatter(_HEADER + "risk: low\n")
    assert parse_plan_risk(text) is None


def test_blank_line_with_no_banner_still_is_none() -> None:
    """A leading blank line or BOM is tolerated only before a banner, never as frontmatter that does not start the
    text."""
    text = "\n" + _frontmatter(_HEADER + "risk: low\n")
    assert parse_plan_risk(text) is None
