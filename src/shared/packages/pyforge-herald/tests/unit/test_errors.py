"""``errors.exit_code_for``'s fixed map (Story 1.4, AD-6).

One test per mapped family plus the unmapped fallback -- the I/O matrix's
dispatch rows exercise the same map through ``cli.dispatch``
(``test_cli_dispatch.py``); this file asserts the projection in isolation.
The transport branch and the seed/pull/export conflict errors (exit codes 4
and 3) retired with the Claude Design bridge (spec-pyforge-herald CAP-4;
herald Story 67.3).
"""

from __future__ import annotations

import pytest

from pyforge.herald import errors
from pyforge.herald.errors import (
    ClaimNotFoundError,
    ClaimStateError,
    DeckPublishError,
    DeckUsageError,
    EvidenceLinkError,
    HeraldError,
    InvalidContentPlanError,
    InvalidDateRangeError,
    OperatorAuthorizationError,
    PptxTemplateError,
    exit_code_for,
)


def test_deck_usage_error_maps_to_2():
    assert exit_code_for(DeckUsageError("unknown slug")) == 2


def test_a_bare_herald_error_falls_back_to_1():
    assert exit_code_for(HeraldError("unmapped")) == 1


def test_a_future_unmapped_subclass_also_falls_back_to_1():
    class SomeFutureHeraldError(HeraldError):
        pass

    assert exit_code_for(SomeFutureHeraldError("x")) == 1


@pytest.mark.parametrize(
    "error",
    [
        OperatorAuthorizationError("unauthorized: operator role required"),
        InvalidDateRangeError("Invalid date format"),
        EvidenceLinkError("Evidence link broken: https://example.invalid"),
        ClaimNotFoundError("no such claim"),
        ClaimStateError("not draft"),
        DeckPublishError("store unreachable"),
        PptxTemplateError("no template"),
        InvalidContentPlanError("bad plan"),
    ],
)
def test_every_other_error_type_falls_back_to_1(error: HeraldError):
    """Each AC calls for exit code 1, which is exactly what the safety-net
    fallback already gives them without a map entry."""
    assert exit_code_for(error) == 1


@pytest.mark.parametrize(
    "name",
    [
        "TransportError",
        "AuthError",
        "TransportUnreachableError",
        "TransportCallError",
        "UnconditionalWriteError",
        "SeedConflictError",
        "PullConflictError",
        "ExportConflictError",
        "ReadBackMismatchError",
        "PaginationStalledError",
    ],
)
def test_the_design_bridge_errors_are_gone(name: str):
    """spec-pyforge-herald CAP-4, CAP-34 and CAP-48 retired 2026-11-28."""
    assert not hasattr(errors, name)
