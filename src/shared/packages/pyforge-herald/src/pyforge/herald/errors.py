"""The Herald exception hierarchy and its exit-code projection.

Every error Herald raises descends from ``HeraldError``, so a caller can
catch the whole surface with one ``except``. ``exit_code_for`` is the sole
owner of the error-to-exit-code projection -- mirroring
``pyforge.warden.verdict.exit_code_for``'s shape: checked most-specific-first
via ``isinstance``, so a narrower subclass can be given its own entry above
a broader ancestor's without disturbing it.

The transport branch (``TransportError`` and the four classes under it), the
seed/pull/export conflict errors, ``ReadBackMismatchError`` and
``PaginationStalledError`` retired on 2026-11-28 with the Claude Design
bridge (HERALD-CAP-4, HERALD-CAP-34, HERALD-CAP-48; herald Story 67.3), and
with them exit codes ``3`` and ``4``. No error message in this package ever
carries token material.
"""

from __future__ import annotations

from pyforge.core.errors import PyforgeError
from pyforge.core.verdict import dispatch_exit_code


class HeraldError(PyforgeError):
    """Root of every error Herald raises deliberately.

    Story 14.3, SPEC-pyforge-core CAP-5: re-parented to the shared
    ``PyforgeError`` marker (no ``__init__`` override on either side, so
    this changes nothing observable) -- every existing subclass re-parents
    transitively, and ``except HeraldError`` sites are unaffected."""


class OperatorAuthorizationError(HeraldError):
    """A write subcommand (``herald success publish``, ``herald notice
    author``, ...) was attempted without a verified ``operator`` role, or
    with no auth context at all (AD-16, Story 6.3).

    An authorization refusal is this CLI's own gate, decided before any
    write. Falls through ``exit_code_for``'s map to the default exit code
    (``1``) --
    matching Story 6.3's AC ("no action taken, exit 1") without adding a
    map entry."""


class InvalidDateRangeError(HeraldError):
    """``--date-range`` did not parse as ``<start>..<end>`` (Story 6.2).

    Raised by the CLI's own post-parse validation, not by ``argparse``'s
    ``type=`` machinery -- the AC calls for exit code ``1`` (a data-format
    problem), which only the ``dispatch``/``exit_code_for`` path produces;
    an ``argparse`` ``type=`` failure always exits ``2`` instead. Falls
    through to the default exit code (``1``)."""


class EvidenceLinkError(HeraldError):
    """A publish-time evidence-link check failed (AD-15, Story 6.4): the
    link is unreachable, or answered outside the 200-299 range.

    Falls through to the default exit code (``1``) -- a broken evidence
    link is a usage problem for the operator to fix or remove."""


class ClaimNotFoundError(HeraldError):
    """A ``herald success`` subcommand (``review``, ``publish``, ``get``,
    ``validate``) named a claim id that does not exist in the claims store
    (Story 9.1/9.3; ``.herald/herald.db`` since Story 13.3). Falls through to the default exit code (``1``) -- a
    bad claim id is a usage problem for the operator to fix."""


class ClaimStateError(HeraldError):
    """``herald success publish`` was called on a claim that is not
    currently ``draft`` (Story 9.3) -- e.g. already ``published``. Falls
    through to the default exit code (``1``)."""


class DeckPublishError(HeraldError):
    """``herald deck publish`` / ``herald deck exports`` could not reach the store."""


class DeckUsageError(HeraldError):
    """``herald deck publish`` / ``herald deck exports`` usage problem (unknown slug, etc.)."""


class PptxTemplateError(HeraldError):
    """``herald deck pptx-spec``/``pptx-fill``'s ``--template`` path does
    not exist, or python-pptx could not open it as a ``.pptx``/``.potx``
    (Story 15.1, CAP-41). Falls through to the default exit code (``1``) --
    a bad template path is a usage problem for the operator to fix."""


class InvalidContentPlanError(HeraldError):
    """``herald deck pptx-fill``'s ``content_plan.json`` is malformed, or
    references a layout or placeholder idx absent from the resolved
    template, or a placeholder value that is neither a string nor a list of
    strings (Story 15.1, CAP-41). Also covers a slide entry's optional
    ``"shapes"`` list (Story 15.2, CAP-40): a
    ``"shapes"`` value that is not
    a JSON array, an individual shape entry that is not a JSON object, an
    unknown shape ``"type"``, a missing/malformed required field for that
    type, or non-positive shape geometry. Always raised before
    ``fill_template``'s ``Presentation`` is written to disk, so no output
    file exists on this error (the I/O matrix's "No file written" rows).
    Falls through to the default exit code (``1``)."""


_EXIT_BY_ERROR: tuple[tuple[type[HeraldError], int], ...] = ((DeckUsageError, 2),)
"""Fixed, most-specific-first exit-code map (AD-6). Checked via
``isinstance`` in order -- adding an entry later only ever *adds* an
isinstance entry, never renumbers an existing one. A bare ``HeraldError``
(or any subclass this map does not name) falls through to ``1``, the safety
net."""


def exit_code_for(error: HeraldError) -> int:
    """Project a ``HeraldError`` to its process exit code -- sole owner of
    the mapping. Story 14.3, SPEC-pyforge-core CAP-3: the most-specific
    -first ``isinstance`` dispatch itself now delegates to
    ``pyforge.core.verdict.dispatch_exit_code`` (the generalized form of
    this exact algorithm); ``_EXIT_BY_ERROR`` (station-specific data) stays
    here.

    Fixed values: ``2`` for ``DeckUsageError``; ``1`` for any other
    ``HeraldError`` (the safety net for a type this map does not name).
    Argparse's own usage-error exit (``2``) is untouched by this map -- it
    never reaches here."""
    return dispatch_exit_code(error, _EXIT_BY_ERROR, default=1)
