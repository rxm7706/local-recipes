"""Doctor Story 58.1 (spec-pyforge-doctor:CAP-97) -- the live-tree half of
``test_sources_chain_deferred_work.py``.

These tests read this repository's own deferred-work ledgers (the
tracked ``deferred-work-ledger.md`` files and marshal's Tier-3
``deferred-work.md``), so they run in the station's live-tree half. Every
other ``gather_deferred_work`` test builds its own tree and stays in
``test_sources_chain_deferred_work.py`` (the package half).
"""

from __future__ import annotations

from pathlib import Path

import pytest
from test_sources_chain_deferred_work import _res_post, _resolution_uncited, _uncited

from pyforge.doctor.sources import chain

# Story 117.4 (spec-pyforge-steward:CAP-175): this module reads the live tree outside its package, so it runs in the
# station's live-tree half (pyforge-<station>-live-test) and fires on what it reads, not on every edit of the package.
pytestmark = pytest.mark.live_tree


def _repo_root() -> Path:
    """This repository's root, resolved when a test runs (never at import time)."""
    root = Path(__file__).resolve().parents[6]
    assert (root / ".claude").is_dir(), f"{root} is not the local-recipes checkout root (no .claude/)"
    return root


def test_continuation_join_does_not_split_on_a_bare_indented_word_colon_real_excerpts() -> None:
    """Story 8.1 review pass (2026-08-15), HIGH finding 1: the pre-fix
    ``_CONT_KEY_RE`` treated ANY indented ``word:``-shaped line as a new
    field start, not just a real known field key -- silently truncating
    ``summary``/``evidence`` and misattributing the remainder to a spurious
    key. Reproduced live in 5 real tracked-ledger entries across 3 projects
    -- read directly from the real files (not hand-transcribed, per the
    review's own instruction) so this stays byte-accurate as those ledgers
    grow:

    - atlas ``DW-AD23-2``: ``summary`` wraps through "Not fixed\\n    here:
      the `run_result` signature is E2-owned..." -- the pre-fix code split
      there, leaving ``summary`` truncated and a spurious ``here`` key
      holding the rest through ``resolution:``'s own real key line.
    - herald ``DW-13-6-1``: ``evidence`` wraps through "Not pursued in this
      story: making `deploy perimeter`..." -- same corruption, spurious
      ``story`` key.
    - herald ``DW-14-3-1``: ``evidence`` wraps through "against the real
      extractor: `extract-slides.mjs`'s `slugify..." -- same corruption,
      spurious ``extractor`` key.

    All three must now read back with the false split-text INSIDE the real
    field (not truncated, not a spurious key), and doctor's own
    ``DW-CHAIN-COMPLETENESS-1`` / atlas's ``DW-AD23-3`` (both cited by the
    review as confirmation cases, though neither happens to contain a false
    split) must still read back their real fields intact -- proving the fix
    is not a regression for the common (single-physical-line) case either.
    """
    repo_root = _repo_root()

    def _entry(project: str, id_needle: str) -> chain.LegacyEntry:
        path = repo_root / "_bmad-output" / "projects" / project / "planning-artifacts" / "deferred-work-ledger.md"
        assert path.is_file(), f"{project}'s tracked deferred-work-ledger.md is missing"
        for e in chain.classify_tier3_entries(path):
            if e.id and id_needle in e.id:
                return e
        pytest.fail(f"{id_needle} not found in {path}")
        raise AssertionError("unreachable")  # for the type checker

    ad23_2 = _entry("pyforge-atlas", "AD23-2")
    assert ad23_2.shape is chain.Tier3Shape.IDENTIFIED_BULLETED
    assert "here" not in ad23_2.fields
    assert ("here: the `run_result` signature is E2-owned and touches 10 positional call sites") in ad23_2.fields[
        "summary"
    ]
    assert ad23_2.fields["summary"].endswith("kedro fires `on_pipeline_error` in-process there.")
    assert ad23_2.fields["resolution"].endswith(
        "replacing two undeclared process-lifetime couplings with one explicit lifetime."
    )

    herald_13_6_1 = _entry("pyforge-herald", "13-6-1")
    assert herald_13_6_1.shape is chain.Tier3Shape.IDENTIFIED_BULLETED
    assert "story" not in herald_13_6_1.fields
    assert ("story: making `deploy perimeter` support an arbitrary ASGI target") in herald_13_6_1.fields["evidence"]
    assert herald_13_6_1.fields["evidence"].endswith("before Herald's webhook is ever pointed at it for real.")

    herald_14_3_1 = _entry("pyforge-herald", "14-3-1")
    assert herald_14_3_1.shape is chain.Tier3Shape.IDENTIFIED_BULLETED
    assert "extractor" not in herald_14_3_1.fields
    assert ("extractor: `extract-slides.mjs`'s `slugify(label, i)`") in herald_14_3_1.fields["evidence"]

    chain_completeness = _entry("pyforge-doctor", "CHAIN-COMPLETENESS-1")
    assert chain_completeness.shape is chain.Tier3Shape.IDENTIFIED_BULLETED
    assert chain_completeness.fields["evidence"].endswith("the detector's blind spot easy to keep not noticing.")
    assert "raised" in chain_completeness.fields

    ad23_3 = _entry("pyforge-atlas", "AD23-3")
    assert ad23_3.shape is chain.Tier3Shape.IDENTIFIED_BULLETED
    assert ad23_3.fields["summary"].endswith("this one is the sole CORRECTNESS exposure among them.")


def test_identified_header_field_search_skips_interposed_html_comment_real_marshal_excerpts() -> None:
    """Story 8.1 review pass (2026-08-15), HIGH finding 2: the pre-fix
    ``_consume_identified_entry`` gave up after the first non-blank line
    beneath a ``### DW-<id>:`` header, so a header separated from its own
    ``- source_spec:`` bullet by an interposed ``<!-- id assigned ... -->``
    HTML comment (a real, live convention from the 2026-07-30 verification
    campaign) read as an EMPTY header plus a spurious, unrelated
    ``LEGACY_FLAT`` orphan for its own real content. Reproduced live in
    marshal's tracked ledger at ``## DW-1-2-1`` and ``## DW-1-10-7`` -- read
    directly from the real file (not hand-transcribed)."""
    path = (
        _repo_root()
        / "_bmad-output"
        / "projects"
        / "pyforge-marshal"
        / "planning-artifacts"
        / "deferred-work-ledger.md"
    )
    assert path.is_file(), "pyforge-marshal's tracked deferred-work-ledger.md is missing"

    entries = sorted(chain.classify_tier3_entries(path), key=lambda e: e.start_line)
    by_id = {e.id: e for e in entries if e.id}

    for entry_id, summary_needle in (
        ("DW-1-2-1", "AD-23 rule text still literally says the canonical story key"),
        ("DW-1-10-7", "No project-policy source anywhere in the repo currently supplies"),
    ):
        assert entry_id in by_id, f"{entry_id} missing entirely from {path}"
        entry = by_id[entry_id]
        assert entry.shape is chain.Tier3Shape.IDENTIFIED_BULLETED, (
            f"{entry_id} misclassified as {entry.shape} -- the interposed HTML "
            "comment defeated the header's own field search"
        )
        assert summary_needle in entry.fields.get("summary", ""), (
            f"{entry_id}'s real content was not captured: {entry.fields}"
        )
        assert "evidence" in entry.fields

        duplicate_orphans = [
            other
            for other in entries
            if other.shape is chain.Tier3Shape.LEGACY_FLAT
            and other.fields.get("source_spec") == entry.fields.get("source_spec")
        ]
        assert not duplicate_orphans, (
            f"{entry_id}'s own real content also leaked out as a spurious orphan entry: {duplicate_orphans}"
        )


def test_the_live_tracked_ledgers_carry_no_uncited_post_cutoff_verified_line() -> None:
    """The AC "given ``main``, ``deferred-work-check`` exits 0", for this
    check: the cutoff is chosen so no committed ledger line is rewritten."""
    repo_root = _repo_root()
    assert (repo_root / "_bmad-output" / "projects").is_dir(), "the _bmad-output/projects tree is missing"

    uncited = _uncited(chain.gather_deferred_work(repo_root))

    assert not uncited, [(f.evidence["project"], f.evidence["id"]) for f in uncited]


# --- Story 77.1: the live-tree half of the `resolution:` citation rule ----------------------------
#
# The synthetic fixture cases build their own tree and live in test_sources_chain_deferred_work.py (the
# package half names every check code: tests/meta/test_package_half_is_the_oracle.py). These two read this
# repository: the audit commit's own lines, and main's ledgers.

_RESOLUTION_FIXTURE = Path(__file__).resolve().parents[1] / "fixtures" / "chain" / "resolution-lines-7782858300.txt"


def test_the_evidence_carrying_resolution_lines_of_7782858300_pass() -> None:
    """The 80 lines the burn-down audit (commit 7782858300) rewrote to carry evidence, re-dated to the
    cutoff and judged against this repository's own tracked rows (their ``duplicate of`` targets
    must exist), carry their verdicts' evidence: each names the tree it checked by its SHA."""
    lines = [
        line
        for line in _RESOLUTION_FIXTURE.read_text(encoding="utf-8").splitlines()
        if line.startswith("resolution: 2026-11-29 — ")
    ]
    assert len(lines) == 80
    known = chain.tracked_ledger_entry_ids(_repo_root())

    gaps = {}
    for line in lines:
        value = line.removeprefix("resolution: ").replace("2026-11-29", _res_post(), 1)
        gap = chain.resolution_line_gap(value, known)
        if gap is not None:
            gaps[value.split(":", 1)[0]] = gap
    # One of the 80 is a real catch, not a miss: steward's DW-FU-7-2-2 is closed as a duplicate of
    # DW-FU-10-2-3, an id no tracked row heads (it was the Tier-3 id of steward's DW-10-2-3, a different
    # finding, before promotion). Dated 2026-11-29, it is grandfathered on ``main``.
    assert gaps == {
        f"{_res_post()} — duplicate of DW-FU-10-2-3": ("duplicate of DW-FU-10-2-3", "an existing target row"),
    }


def test_the_live_tracked_ledgers_carry_no_uncited_post_cutoff_resolution_line() -> None:
    """``deferred-work-check`` exits 0 on ``main`` for this check: the cutoff rewrites no committed line."""
    uncited = _resolution_uncited(chain.gather_deferred_work(_repo_root()))

    assert not uncited, [(f.evidence["project"], f.evidence["id"]) for f in uncited]
