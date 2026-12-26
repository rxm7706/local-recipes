"""Unit tests for ``pyforge.doctor.hygiene_definitions`` (Story 9.1): each
predicate's positive and negative cases. The one row that reads a live
artifact, this repository's own station README, runs in
``test_live_hygiene_definitions.py`` (Doctor Story 58.1).
"""

from __future__ import annotations

from pathlib import Path

from pyforge.doctor import hygiene_definitions as hd

# Doctor Story 58.1 (DOCTOR-CAP-97): no test here reads this repository, so the module runs in the
# package half; the tests that do run in test_live_hygiene_definitions.py.

_THIS_PACKAGE_TESTS = Path(__file__).resolve().parents[1]


# --- HygieneFindingKind: the closed set of five -----------------------------


def test_hygiene_finding_kind_has_exactly_five_members():
    assert len(hd.HygieneFindingKind) == 5


# --- is_dead_test_scaffolding ------------------------------------------------


def test_is_dead_test_scaffolding_true_for_scaffold_with_no_test_file():
    """Positive: a ``conftest.py`` and ``__init__.py``-only subpackages with
    zero ``test_*.py`` files."""
    assert hd.is_dead_test_scaffolding(["conftest.py", "__init__.py", "unit/__init__.py", "e2e/__init__.py"]) is True


def test_is_dead_test_scaffolding_false_for_this_packages_real_tests():
    """Negative: this repo's own ``src/shared/packages/pyforge-doctor/
    tests/`` tree holds real ``test_*.py`` files."""
    relpaths = [str(p.relative_to(_THIS_PACKAGE_TESTS)) for p in sorted(_THIS_PACKAGE_TESTS.rglob("*.py"))]
    assert hd.is_dead_test_scaffolding(relpaths) is False


# --- is_readme_placeholder ----------------------------------------------------


def test_is_readme_placeholder_true_for_the_pre_fix_literal_stub():
    """Positive: the station README template's literal stub (CAP-4)."""
    content = "doctor is a [role] station in the PyForge factory, responsible for [responsibilities]."
    assert hd.is_readme_placeholder(content) is True


# --- is_stale_dream_status -----------------------------------------------------


def test_is_stale_dream_status_true_when_specified_and_all_done():
    """Positive: every story done, status still ``specified``."""
    assert hd.is_stale_dream_status("specified", True) is True


def test_is_stale_dream_status_false_when_already_realized():
    """Negative: already ``realized``, never flagged regardless of
    completion."""
    assert hd.is_stale_dream_status("realized", True) is False


def test_is_stale_dream_status_false_when_genuinely_mid_flight():
    """Negative (synthetic, the logical negation of the positive case, not a
    separate shape): ``specified`` but not every story is done yet."""
    assert hd.is_stale_dream_status("specified", False) is False


# --- is_orphan_file --------------------------------------------------------------


def test_is_orphan_file_false_for_a_conventional_name_even_unreferenced():
    """Negative: ``deferred-work-ledger.md`` is found by convention, not
    inbound reference — absence of a reference alone is never sufficient."""
    assert hd.is_orphan_file("deferred-work-ledger.md", has_inbound_references=False) is False


def test_is_orphan_file_false_for_a_non_conventional_but_referenced_file():
    """Negative (synthetic): a non-conventional name is still not orphaned
    once something else in the repo references it."""
    assert hd.is_orphan_file("NOTES-random.md", has_inbound_references=True) is False


def test_is_orphan_file_false_for_a_conventional_directory():
    """Negative: the `_CONVENTIONAL_DIRECTORIES` branch, uncovered by any
    other test -- a file under `specs/` is conventional regardless of its
    own filename."""
    assert hd.is_orphan_file("specs/spec-9-1-foo.md", has_inbound_references=False) is False


def test_is_orphan_file_false_for_tea_test_design_artifacts():
    """Negative (Story 31.1, 2026-09-07): TEA's `bmad-tea-test-design`
    output -- the fixed filenames, the `test-design/` handoff subdirectory,
    and the `reviews/` report directory -- are all conventional regardless
    of inbound reference, same shape as `test-architecture.md` above."""
    assert hd.is_orphan_file("test-design-architecture.md", has_inbound_references=False) is False
    assert hd.is_orphan_file("test-design-qa.md", has_inbound_references=False) is False
    assert hd.is_orphan_file("test-design-progress-system.md", has_inbound_references=False) is False
    assert (
        hd.is_orphan_file(
            "test-design/pyforge-marshal-handoff.md",
            has_inbound_references=False,
        )
        is False
    )
    assert (
        hd.is_orphan_file(
            "reviews/tea-equivalence-2026-09-07.md",
            has_inbound_references=False,
        )
        is False
    )


def test_is_orphan_file_false_for_a_conventional_filename_glob():
    """Negative: the `_CONVENTIONAL_FILENAME_GLOBS` branch, uncovered by any
    other test -- a dated readiness-report filename is conventional."""
    assert (
        hd.is_orphan_file(
            "implementation-readiness-report-2026-08-15.md",
            has_inbound_references=False,
        )
        is False
    )


# --- doctor Story 83.8: the ticket tree's forms ------------------------------


def test_is_hollow_plan_status_true_for_a_plan_with_no_readable_status():
    """Positive: a plan whose frontmatter has no ``status``, an empty one, or
    one that is not a string says nothing about progress."""
    for frontmatter in (None, {}, {"title": "x"}, {"status": ""}, {"status": "  "}, {"status": 3}):
        assert hd.is_hollow_plan_status(frontmatter) is True, frontmatter


def test_is_hollow_plan_status_false_for_a_plan_with_a_status():
    for status in ("ready-for-dev", "in-progress", "done"):
        assert hd.is_hollow_plan_status({"status": status}) is False


def test_is_orphan_file_false_for_the_ticket_tree_s_own_names():
    """Negative: the ticket tree's names are found by convention: an
    initiative ticket, a breakdown, a story file or plan under ``tickets/``,
    the initiative memlog and a companion run folder's document named for
    its folder."""
    for relpath in (
        "initiative-pyforge-mason.md",
        "tickets/tickets.toml",
        "tickets/epic-x/tickets/story-y-plan.md",
        ".memlog.md",
        "deferred-work.md",
        "rekey-2026-09-16.md",
        "retired-2026-12-26.md",
        "prd-mason-2026-07-25/prd-mason-2026-07-25.md",
    ):
        assert hd.is_orphan_file(relpath, has_inbound_references=False) is False, relpath


def test_is_orphan_file_true_for_a_file_of_no_convention():
    """Positive: a file of no convention beside a ticket is a candidate,
    with no closure banner asked of it."""
    for relpath in ("loose-notes.md", "RESUME-EPIC-10.md", "intake-video-scripts-2026-07-31.md", "prd-x/addendum.md"):
        assert hd.is_orphan_file(relpath, has_inbound_references=False) is True, relpath
