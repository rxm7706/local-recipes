---
title: '123.1: The citation detector holds station source to the tag rule'
type: feature
ticket: 1
created: '2026-11-26'
status: done
story: 123-1-the-citation-detector-holds-station-source-to-the-tag-rule
spec: spec-pyforge-marshal
difficulty: 'easy'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
flag-exempt: detector-or-gate   # a citation detector in detectors-ci; a gated detector is a silent green (roster list)
surface:
  - 'scripts/ad_citation_check.py'
  - 'tests/scripts/test_ad_citation_check.py'
  - '_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
  - docs/dreams/pyforge-marshal.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** `ad-citation-check` holds planning prose to the tag rule and never reads station source. Doctor, steward and warden cite decisions of other spines as bare `AD-n`; some of those numbers also exist in the citing station's own spine, so the reader is sent to the wrong decision.

**Approach:** Scan each package's `src` against its home project's defined decisions (the project of the package's name; marshal's for the two kernel packages) and report an undefined bare tag through the existing ratchet. Treat `canopy AD-n` (a fixed list of spine prefixes followed by a space) as qualified. Do not scan tests. Record where a bare tag may stand in the chain standard's id table.

Ledger key: `123-1-the-citation-detector-holds-station-source-to-the-tag-rule`.

### Living CAP citations

- spec-one-chain-per-station:CHNSTN-CAP-9 (the chain standard is one page, and that page holds the id grammar; realized, no text change).
- No AD moves.

## Boundaries & Constraints

**Always:**
- Read every verdict from its exit code, never through a pipe.

**Never:**
- Never add a baseline entry for a source finding.
- Never treat an arbitrary word before `AD-n` as a qualifier.

## Acceptance Criteria

**Given** the detector reads planning prose only
**When** it also scans station source against each package's home project
**Then** an undefined bare tag in source is a finding; a qualified one is not; a kernel package is held to marshal's spine
**And** the tree is green with no source baseline

- **AC1 — The detector's tests pass.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild pytest tests/scripts/test_ad_citation_check.py -q
  ```

- **AC2 — The detector is green on the tree.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild ad-citation-check
  ```

</intent-contract>

## Review (2026-11-26)

Independent review by a fresh reviewer running `bmad-review`, given the diff and the stated intent only. Applied from the review: source findings are kept out of the baseline (a test holds that the committed baseline has no source row); a qualified tag is resolved too (an unknown prefix or an id its spine lacks is a finding); `canopy` is the one space qualifier (the only one the tree uses), so a sentence in which the word suite happens to precede a tag reads as bare; a package with no home project is a finding; the real `_SOURCE_HOME` is pinned. Not done here: `django-*` portals and non-Python files are not scanned (`django-pyforge` cites 43 bare tags, marshal's JSON data files 76), and `_bmad/custom/bmad-review.toml` still names a bare roster tag. A bare number two spines both define stays invisible to the check.

## Criteria from v6 epics.md (Story 123.1)

As a reader who meets `AD-n` in a station's source,
I want a bare tag to mean that station's own spine, and a tag of any other spine to be written qualified,
So that I can find the decision without knowing which spine the author had in mind.

**Type:** feature • **Effort:** S • **Deps:** — • **FR/AD:** spec-one-chain-per-station:CHNSTN-CAP-9 (the chain standard is one page, and that page holds the id grammar; realized, no text change); no AD moves
**Flag:** none (`spec-feature-flag-governance` Q1, flag-exempt detector-or-gate: a gated detector is a silent green)
**Surface:** `scripts/ad_citation_check.py`, `tests/scripts/test_ad_citation_check.py`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md`
**Spec:** `planning-artifacts/specs/spec-123-1-the-citation-detector-holds-station-source-to-the-tag-rule.md`
**Given** `ad-citation-check` reads planning prose only, and three packages cite decisions of other spines as bare `AD-n`
**When** the detector also scans `src/shared/packages/pyforge-*/src` against each package's home project
**Then** a bare tag the home project does not define is reported through the existing ratchet, `spine:AD-n` and `canopy AD-n` are not, a kernel package is held to marshal's spine, and tests fail by name on each of those
**And** the detector exits 0 on the tree with no baseline entry for source, and the chain standard's id table says where a bare tag may stand
**Status:** done
