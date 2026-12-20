---
title: 'A verbatim fold is history: the realized check skips its paragraphs'
type: feature
ticket: 18
created: '2026-12-19'
status: done
review_loop_iteration: 0
followup_review_recommended: false
context: []
warnings: []
deferred: []
declared_low_risk: false
flag-exempt: detector-or-gate   # a check that judges; the rule changes, the product does not (spec-feature-flag-governance; roster list)
---

# Plan: a verbatim fold is history (Story 21.18, DOCTOR-CAP-109, DOCTOR-REQ-41)

## Intent

**Problem:** `status-body-consistency` reads every body line of a Dream under a terminal
`status:`. Dated `(folded from X)` sections in `docs/dreams/pyforge-doctor.md` and
`pyforge-herald.md` are copies of archived Dreams, kept verbatim by `fold-complete`. Their
stale progress phrases fire under `status: realized` and block the realized flip. No dated
note clears them, and rewording breaks the verbatim rule.

**Approach:** Operator ruling 2026-12-19, "Exempt folded text (Recommended)" (dated entry on
`docs/dreams/pyforge-doctor.md`). The progress and promissory gathers skip a body line only
when its paragraph sits under a dated `(folded from X)` heading, `archive/docs/dreams/X.md`
exists, and the paragraph equals one of that archive file's long paragraphs (the same
`long_paragraphs` reader `fold-complete` uses). Own text is never skipped.

## Boundaries & Constraints

**Always:**
- Reuse `one_chain.long_paragraphs` and the archive path `archive/docs/dreams/` so the
  exemption matches `fold-complete`'s boundary, not a second definition.
- Warn-only, read-only, fail-open: an unreadable archive file exempts nothing.

**Ask first:** a change to the fold banner format or to the `(folded from X)` heading form.

**Never:**
- Exempt a whole Dream, a dated entry after a fold, or any line whose paragraph is not verbatim.
- Edit an archive file or a folded paragraph to make the check pass.

## Red first

Unit tests in `tests/unit/test_sources_status_body_consistency.py` written and seen red before the code (2026-12-19):
the verbatim-fold test failed with the fold paragraph reported; the non-verbatim, later-own-entry and missing-archive
tests are the boundary guards. The red run was repeated at review (2026-12-19), from the repo root, with `origin/main`'s
`status_body_consistency.py` (`git show be640d0003:<path>`) loaded in place of the module, since the tests import it by
name:

- `pixi run --frozen -e pyforge-doctor python <scratch runner> src/shared/packages/pyforge-doctor/tests/unit/test_sources_status_body_consistency.py -q`
  exit 1: of the four fold tests, `test_gather_silent_on_progress_phrase_in_verbatim_fold_but_not_own_text` and
  `test_gather_fires_on_phrase_in_dated_own_entry_after_a_fold` failed, and the two boundary guards (non-verbatim
  paragraph, missing archive) passed.
- Review round 1 (MEDIUM-2) added the promissory gather's two cases,
  `test_gather_promissory_silent_on_phrase_in_verbatim_fold_but_not_own_text` and
  `test_gather_promissory_fires_on_fold_paragraph_that_is_not_verbatim_in_archive`. Run with `origin/main`'s source the
  silent case failed and the guard passed (3 failed, 15 passed over the file's 18 tests). Run with this branch's source
  and only the promissory hunk (`status_body_consistency.py:1495`, the `folded` filter) reverted on a scratch copy, the
  silent case failed (1 failed, 17 passed).
- With this branch's source: `pixi run --frozen -e pyforge-doctor python -m pytest src/shared/packages/pyforge-doctor/tests/unit/test_sources_status_body_consistency.py -q`
  exit 0, 18 passed.

## Code map

- `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/status_body_consistency.py`:
  an exemption helper beside `gather_progress_phrase` and `gather_promissory_language`.
- `src/shared/packages/pyforge-doctor/tests/unit/test_sources_status_body_consistency.py`.
- Live pin: `tests/unit/test_live_sources_status_body_consistency.py` (silent on the live tree).

## Acceptance

- The four red tests pass; the live pin passes on the tree with both Dreams `realized`.
- `pyforge-doctor-test` and `pyforge-doctor-live-test` pass in `-e pyforge-doctor`.
- `bmad-output-hygiene` reports no `stale-dream-status`.
