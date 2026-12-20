---
title: '129.2: The 27 reviewed legacy twins are marked in the promote manifest'
type: chore
ticket: 2
created: '2026-11-28'
status: done
difficulty: 'small'
story: 129-2-the-27-reviewed-legacy-twins-are-marked-in-the-promote-manifest
spec: spec-pyforge-marshal
surface:
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/preserve-manifests/legacy-preserve-promote-2026-10-22.json
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-129-2-the-27-reviewed-legacy-twins-are-marked-in-the-promote-manifest.md
review_loop_iteration: 0
followup_review_recommended: false
context:
  - scripts/legacy_preserve_promote.py
  - docs/how-to/purge-preserved-refs.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/preserve-manifests/README.md
warnings: []
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** 29 `preserve/` and `archive/` tags exist in the primary clone and not on `origin`. The operator inbox's item
(12) asks to push them through the content gate after a row-by-row review
(`scripts/legacy_preserve_promote.py --push-reviewed`, which refuses a row that is not `reviewed`). All 27 `promote`
rows of `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/preserve-manifests/legacy-preserve-promote-2026-10-22.json` read `reviewed: false`.

**Approach:** For each of the 29 tags, list the commits it would publish (`git rev-list <tag> --not --remotes=origin`)
and scan every added line of them with steward's secret-shape table (`pyforge.steward.keys._SECRET_PATTERNS`). Match the
tags to the manifest: 27 are `promote` rows; the other 2 (`archive/recover-scribe-1-3`,
`archive/scribe-1-3-dangling-91d3571f`) are the legacy lightweight tags whose annotated twins
(`archive/tags/recover-scribe-1-3`, `archive/tags/scribe-1-3-dangling-91d3571f`) are among the 27, on the same commits.
Set `reviewed: true` on the 27 rows whose scan is clean, and change nothing else. The push stays the operator's.

Scan result, 2026-11-28: 0 secret-shape hits across all 29 tags; 4 tags would publish no commit (their content is on
`origin` already); the largest, `preserve/unbound/bmad-loop-1f8fcc01`, would publish 255 commits touching 1,411 files.

Ledger key: `129-2-the-27-reviewed-legacy-twins-are-marked-in-the-promote-manifest`. Type / Effort / Deps: chore / S /
none.

### Living CAP citations

- `spec-pyforge-marshal` MARSHL-CAP-287 (realized, no text change): preserved work is a tag, pushed only through the content
  gate.

## Boundaries & Constraints

**Never:** push a tag; mark a row whose scan found a hit; touch the `classify` or `operator_gate` rows.

</intent-contract>

## Acceptance Criteria

- **AC1 — Exactly the 27 promote rows are reviewed.** `python3 -c "import json;d=json.load(open('_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/preserve-manifests/legacy-preserve-promote-2026-10-22.json'));print(sum(r['reviewed'] for r in d['rows']), sum(r['reviewed'] for r in d['rows'] if r['kind']=='promote'))"` prints `27 27`.
- **AC2 — Nothing else moved.** `git diff origin/main -- _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/preserve-manifests/ | grep '^[-+] ' | grep -vc '"reviewed"'` prints 0.

## Binding

- Parent capability: `spec-pyforge-marshal` MARSHL-CAP-287 (realized, no text change).
- Dream: `docs/dreams/pyforge-marshal.md` § Realization log, the 2026-11-28 entry on the untriaged findings and the legacy twins.
- Epic: Epic 129. Ledger key `129-2-the-27-reviewed-legacy-twins-are-marked-in-the-promote-manifest`, minted `in-progress`.

## Spec Change Log

- 2026-11-28: minted and built in one PR on the operator's "Prepare, I run them".

## Review findings (round 1, 2026-11-28)

- AC1 and AC2 held; an independent scan of the 307 commits the tags would publish found no secret shape and no blob over 5 MiB.
- **Minor, the operator's run.** One `--push-reviewed` run pushes at most 20 tags and rewrites the manifest's `written_at`; the operator inbox now says to run it twice.

## Criteria from v6 epics.md (Story 129.2)

As the operator pushing the legacy preserve and archive twins,
I want each twin's row reviewed and marked before my `--push-reviewed` run,
So that the content gate pushes only rows someone has checked.

**Type:** chore • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-marshal MARSHL-CAP-287 (realized, no text change); no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/preserve-manifests/legacy-preserve-promote-2026-10-22.json`
**Spec:** `planning-artifacts/specs/spec-129-2-the-27-reviewed-legacy-twins-are-marked-in-the-promote-manifest.md`
**Given** 29 `preserve/` and `archive/` tags that exist locally and not on `origin`, 27 of them `promote` rows of the 2026-10-22 manifest with `reviewed: false`
**When** each tag's unpublished commits are scanned with steward's secret-shape table and the rows are checked against the local tags
**Then** the 27 rows read `reviewed: true` and nothing else in the manifest moves
**And** the 2 tags outside the manifest are named as the legacy lightweight tags whose annotated twins are among the 27, so they are not pushed
**Status:** done
