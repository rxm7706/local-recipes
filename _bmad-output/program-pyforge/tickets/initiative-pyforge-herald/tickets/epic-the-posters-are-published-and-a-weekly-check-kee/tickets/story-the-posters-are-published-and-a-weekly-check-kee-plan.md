---
title: "68.1: The posters are published and a weekly check keeps watch"
type: chore
ticket: 1
created: '2026-11-29'
status: done
difficulty: 'easy'
story: 68-1-the-posters-are-published-and-a-weekly-check-keeps-watch
spec: spec-pyforge-herald
surface:
  - presentations/pyforge-atlas/published.json
  - presentations/pyforge-doctor/published.json
  - presentations/pyforge-genesis/published.json
  - presentations/pyforge-herald/published.json
  - presentations/pyforge-marshal/published.json
  - presentations/pyforge-mason/published.json
  - presentations/pyforge-scribe/published.json
  - presentations/pyforge-steward/published.json
  - presentations/pyforge-unifying-strategy/published.json
  - presentations/pyforge-warden/published.json
  - docs/dreams/pyforge-herald.md
  - _bmad-output/projects/pyforge-herald/planning-artifacts/specs/spec-pyforge-herald/.memlog.md
  - _bmad-output/projects/pyforge-herald/planning-artifacts/epics.md
  - _bmad-output/projects/pyforge-herald/planning-artifacts/sprint-status-ledger.yaml
  - _bmad-output/projects/pyforge-herald/planning-artifacts/specs/spec-68-1-the-posters-are-published-and-a-weekly-check-keeps-watch.md
review_loop_iteration: 0
followup_review_recommended: false
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md
  - docs/how-to/presentation-deck.md
  - src/shared/packages/pyforge-herald/src/pyforge/herald/published.py
warnings: []
deferred: []
declared_low_risk: true
---

<intent-contract>

## Intent

**Problem:** Epic 67 made every station deck state the present and gave the operator `herald deck record-publish` and `herald deck hand-merge`, but no deck was published and nothing checked the decks between refreshes.

**Approach:** on the operator's rulings of 2026-11-29 ("complete remaining in one pr", "Posters only", "Sun 20:00 Chicago"):

- Publish each of the ten station posters (`presentations/<slug>/project/<Name> Infographic standalone.html`, unedited) as a private Claude Artifact on the operator's account, the session carrying out the operator's act on that instruction, and record each with `herald deck record-publish <slug> --artifact poster --source <poster> --url <url> --version <id>`.
- Publish one private status page (the deck-currency verdict, its finding count and the drifted decks, from one JSON block) and create a weekly cloud routine on the operator's account (cron `0 2 * * 1` UTC: Sunday 20:00 Chicago in winter, 21:00 under daylight time, since a routine's cron is UTC only) that runs `scripts/deck_currency.py --root . --json` on the default branch, read-only, and republishes the status page only when the verdict or the drifted decks change.

Ledger key: `68-1-the-posters-are-published-and-a-weekly-check-keeps-watch`. Type / Effort / Deps: chore / S / none.

## Boundaries & Constraints

**Always:** publish the poster files as they are; record only plain `https://claude.ai/` links (record-publish refuses anything else); keep every artifact private.

**Never:** commit a routine definition or a schedule to the repository; edit a deck to publish it; publish a deck's Executive Summary or slides (the operator ruled posters only).

</intent-contract>

## Tasks & Acceptance

**Acceptance Criteria:**
- Given the ten station posters, when each is published and recorded, then each deck's `published.json` names its poster's url and version id, and `test_published_record_live.py`'s tracked-record check passes.
- Given the routine, when it runs, then it ends `unchanged` or `published` with the verdict and changes nothing in the repository.

## Verification

**Commands:**
- `pixi run -e pyforge-herald python -m pytest src/shared/packages/pyforge-herald/tests/unit/test_published_record_live.py -q` -- expected: exit 0.
- `pixi run -e pyforge-herald pyforge herald deck hand-merge pyforge-herald` -- expected: exit 0, the poster listed as not fetched.

## Spec Change Log

- 2026-11-29: minted from the station Dream's entry "the posters are published and a weekly check keeps watch" and the operator's rulings of the same date. Nine posters published and recorded (atlas, doctor, genesis, herald, marshal, mason, scribe, steward, unifying-strategy); the warden poster waits on warden Story 36.1's deck update. Status page and weekly routine created on the operator's account.
- 2026-11-29: the warden poster published and recorded after warden Story 36.1 (EHqpqW2X7bGVZ9oTksYHyN). An independent adversarial review of the follow-up branch found that nine posters were derived again after their first publish (their facts carry the fleet story count and the tree's commit date), so each record's sha256 names bytes the tree no longer holds; those nine are republished to the same artifact urls from the final derive of this branch and recorded again. It also found the routine's cron drifts an hour under daylight time (noted above), and the trigger map found the tracked-record check reading the tree from the package half: it moves to `test_published_record_live.py`, marked live_tree. Done.
- 2026-11-29: the ten posters, derived again from the branch's committed tree, republished to their same artifact urls (each now at version 2) and recorded with `herald deck record-publish`; every `published.json` sha256 matches its poster, and a second `herald deck sync-all --dry-run` reports every deck unchanged.
- 2026-11-29: the routine's first run, recorded (the herald retrospective of 2026-11-29, finding 3). The routine is "Herald deck currency (weekly)" on the operator's account (claude.ai/code/routines, id `trig_01RCW1FVke9hfvKYVgN8UUpD`); its status page is https://claude.ai/artifact/LDkNjMKqXotKADjhvUz2DC (private). Its first run (session `cse_01DKfnw2KcVTgzYXRKu7Tz7k`) was started by hand on 2026-11-29 at 07:23 UTC, right after it was created, against the default branch at 6591bea0c0; it ran `python scripts/deck_currency.py --root . --json`, read verdict `current` with 0 findings, matched the status page's recorded verdict and ended `unchanged`, changing nothing in the repository. The first scheduled run is 2026-11-30 02:00 UTC.

## Criteria from v6 epics.md (Story 68.1)

As the operator,
I want the ten station posters published where people can view and comment on them, and a weekly check that says when a deck drifts,
So that the refreshed decks are seen, and the next refresh starts from a named drift instead of a reread.

**Type:** chore • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-herald HERALD-CAP-66 (realized, no text change); no FR or AD moves
**Flag:** none (`spec-feature-flag-governance` Q1, a chore)
**Surface:** `presentations/<slug>/published.json` for the ten station decks, the station Dream, the Spec's `.memlog.md`, `epics.md`, the ledger (through the feed), the story spec
**Spec:** `planning-artifacts/specs/spec-68-1-the-posters-are-published-and-a-weekly-check-keeps-watch.md`
**Given** the ten station posters state the present and no deck carries a `published.json`
**When** each poster is published as a private Claude Artifact and recorded with `herald deck record-publish <slug> --artifact poster`, and a weekly cloud routine runs `scripts/deck_currency.py --root . --json` and republishes one private status artifact only when the verdict or the drifted decks change
**Then** every station deck's `published.json` names its poster's url and version id and passes `test_published_record_live.py`'s tracked-record check, and `herald deck hand-merge <slug>` lists the poster
**And** the routine's first run ends `unchanged` or `published` with the verdict
**Status:** done
