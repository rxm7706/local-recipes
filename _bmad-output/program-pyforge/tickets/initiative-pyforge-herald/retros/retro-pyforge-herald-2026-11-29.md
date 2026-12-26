---
title: 'pyforge-herald — Retrospective (2026-11-29: Epics 68 and 69, the posters are published and every version of a deck stays reachable)'
project: pyforge-herald
created: '2026-11-29'
updated: '2026-11-29'
epic: 69   # the epic whose code moved herald's pyproject.toml (Story 69.1 dropped the cli module's arg-type override); Epic 68 is reviewed with it
epics: [68, 69]
date: '2026-11-29'
verdict: accepted-with-open-items   # rejected at the headless run (Story 68.1's second criterion had no tracked evidence); amended by the close-out addendum below once actions 1 and 2 cleared
criteria: declared
headless: true
scope: 'Epics 68 and 69 of the herald follow-up branch (herald-followups-2026-11-29): Story 68.1 (the ten posters published as private Claude Artifacts and recorded in presentations/<slug>/published.json, and the weekly deck-currency routine on the operator''s account), Story 69.1 (herald deck history) and Story 69.2 (the Pages History pages), with CAP-67 shipped. The same commit carries warden Story 36.1 and doctor Story 75.1; they are out of scope except where they touch herald. Written by bmad-retrospective, headless, as a reviewer of work it did not do. Herald''s pyproject.toml changed on 2026-11-29 after retro-pyforge-herald-2026-11-28.md, so this is the code->retro retrospective the chain-currency sweep owes.'
evidence:
  - 'range 6591bea0c0..HEAD on herald-followups-2026-11-29 (HEAD db453087ec): 1 commit, 0 merges (git_evidence.py: commit_count 1, merge_count 0); db453087ec is on no remote ref at the time of reading'
  - 'the uncommitted working tree at the time of reading: deck files under presentations/ being re-derived by another process (20 pptx among them); read as in-flight, never judged as the epic''s state'
  - 'tickets.toml § Epic 68 (lines 3493-3514) and § Epic 69 (lines 3516-3554); the three story specs spec-68-1-…, spec-69-1-…, spec-69-2-… and their Spec Change Logs, which record the independent adversarial review of the branch and its fixes'
  - 'spec-pyforge-herald the initiative ticket CAP-66 (line 403-405) and CAP-67 (line 407-409); the .memlog.md entries of 2026-11-29; contract.md (the history verb, flag and PYFORGE_DECK_HISTORY rows); PRD FR-16.7; the architecture spine''s 2026-11-29 currency reconciliation'
  - 'docs/dreams/pyforge-herald.md, the two entries of 2026-11-29; docs/how-to/presentation-deck.md; presentations/*/published.json at HEAD'
  - 'runs by this retrospective on 2026-11-29, including a planted repository in the session scratch folder (not tracked): see § Behavior verification'
---

# pyforge-herald — Retrospective, Epics 68 and 69 (2026-11-29)

> **Squash note (2026-11-29, before landing).** Commit `db453087ec`, named below as it stood when this retrospective was written, was squashed with the close-out into `f60dbfa348` before the branch was pushed (the retrospective's action 8, so one set of pptx bytes reaches history); read each mention of it as the first state of that commit's content.

## Epic summary

- **Epic 68**, *The posters are published and a weekly check keeps watch*, minted 2026-11-29 from the station Dream's
  entry of that date and the operator's rulings "complete remaining in one pr", "Posters only" and "Sun 20:00
  Chicago". It realizes spec-pyforge-herald:HERALD-CAP-66 with no text change (`tickets.toml` line 3493). One story, 68.1
  (chore, no flag): the ten posters published as private Claude Artifacts by the session on the operator's explicit
  instruction and recorded with `herald deck record-publish`; one private status artifact and a weekly cloud routine
  (cron `0 2 * * 1` UTC) that runs `scripts/deck_currency.py --root . --json` on the default branch.
- **Epic 69**, *Every version of a deck's outputs stays reachable*, minted the same day on the rulings "add to this
  pr itself", "Both" and "Approve the render". It mints and ships HERALD-CAP-67 (FR-16.7 ← HERALD-CAP-67; no AD moves). Story 69.1:
  `herald deck history <slug> [--kind] [--json]` and `--at <commit> --out <dir>`, behind
  `pyforge.herald.deck_history`. Story 69.2: the Pages build writes `herald/infographics/history/<slug>/` for each
  gallery infographic, every committed poster version rendered from git and downloadable, under the same flag.
- **Diff range:** `6591bea0c0..HEAD`, one commit (`db453087ec`), no merges. Herald's share: `history.py` (+342),
  `cli.py` (+73), `pages_env.py` (+5), `pyproject.toml` (one mypy override narrowed), four test modules (+907),
  `docs-site/src/lib/poster-history.ts` (+277) with two Astro routes and the build-script changes, two workflow
  checkouts, the how-to's § Older versions, the ten `published.json` records, and the skill rebuilt once (0.1.8 to
  0.1.9).
- **Stories:** all three are `done` in the tracked ledger (lines 202-204, `epic-68` and `epic-69` `done` at lines 344
  and 346) and in each story spec's frontmatter. `sprint_status.py detect-epic` on the tracked ledger: Epic 68
  `story_count` 1, Epic 69 `story_count` 2, `pending_stories` [] for both; retro keys `epic-68-retrospective` and
  `epic-69-retrospective` read `optional`.
- **Evidence inventory.** Available: the chain listed in the frontmatter, the commit, and runs made for this
  retrospective. Missing: the build sessions' transcripts and the review's own notes (the Spec Change Logs summarise
  them), and anything on the operator's claude.ai account (the published artifacts, the status artifact, the routine
  and its runs). Process findings rest on the Spec Change Logs, the tracked files and the runs below, nothing else.

## Findings

Each finding carries its source and two dispositions: this instance (fix now / defer / accept), and what prevents the
next one.

### Epic 68: the publish and the routine

1. **Nine of the ten publish records name poster bytes the tree no longer holds.** Source: `spec-68-1-…md` § Spec
   Change Log (line 72: the nine posters "were derived again after their first publish (their facts carry the fleet
   story count and the tree's commit date)"); this run's comparison of each record's `sha256` with
   `git show HEAD:<source>`: 9 differ, warden's matches (§ Behavior verification). The live tracked-record check
   (`test_published_record_live.py`, `record_problems`) reads a url, a version id and whether the source exists, never
   the hash; `scripts/deck_currency.py` reads no `published.json`; the routine runs the check alone. So nothing but a
   hand comparison sees a published artifact fall behind its source, and the review found it that way. A second edge:
   `published.changes_since` (lines 300-306) diffs an edited fetched copy against the *current* source, so after a
   re-derive the diff mixes the tree's own changes into the operator's edits. *Instance:* fix now, already in flight:
   the nine are republished to the same urls from the PR's final derive and recorded again (action 1). *Prevention:*
   publish after the last derive (the how-to says after the merge, finding 2), and make a stale record visible
   (action 4).
2. **The publish and the routine as built differ from what HERALD-CAP-66 and the how-to say, under a "no text change"
   claim.** Source: `docs/how-to/presentation-deck.md` lines 299-300 ("the operator's act, never a command's and never
   an agent's", "from the sources a merged refresh run left"); the initiative ticket line 404 (HERALD-CAP-66: "an operator act (HERALD-CAP-47's
   rule), never the run's"; the status artifact "republished only when the verdict changes"); `tickets.toml` line 3497
   (the publish "carried out by the session on the operator's explicit instruction") and Story 68.1's When clause and
   `spec-68-1-…md` line 45 (republished "when the verdict or the drifted decks change"); the operator inbox (20)
   (`.claude/memory/project/operator-inbox-as-of-2026-09-19-…md` line 44) repeats the verdict-only trigger. Epic 68's
   heading says HERALD-CAP-66 is "realized with no text change". The session-on-instruction form is the operator's ruling
   and is recorded in the memlog's 2026-11-29 decision; the pre-merge publish is what made finding 1 possible.
   *Instance:* spec reconciliation (action 3). *Prevention:* a "realized, no text change" claim is read against the
   how-to that teaches the same act before the story is minted.
3. **Story 68.1's second criterion has no evidence, and the story was marked done before it could.** Source:
   `tickets.toml` line 3513 and `spec-68-1-…md` line 61 ("the routine's first run ends `unchanged` or `published` with
   the verdict"); the Spec Change Log records the routine "created", no run; cron `0 2 * * 1` UTC puts the first
   scheduled run at 2026-11-30 02:00 UTC, after `db453087ec` (2026-11-29 03:33 -0600) marked the story done. Nothing
   tracked names the routine or the status artifact's url (`git grep claude.ai/artifact` outside `presentations/`
   finds neither), so no later session can check it either. The cron's one-hour drift under daylight time is recorded
   in the story spec (line 45). *Instance:* fix now, operator: record the first run's outcome and where the routine
   and the status artifact live (action 2); the drift is accepted as recorded. *Prevention:* a criterion that is an
   event after the pull request (a scheduled run) either waits for its evidence or is phrased as what the PR can show
   (the routine created, a manual first run's output).
4. **The routine reads the check's verdict alone, and the how-to does not say what that misses.** Source:
   `spec-68-1-…md` line 45 (the routine runs `deck_currency.py` and republishes on the verdict or the drifted decks);
   retro-pyforge-herald-2026-11-28.md finding 14 and its open question ("Does the weekly operator routine read the
   check's verdict alone?"): it does. A weekly `current` therefore coexists with tool-version staleness only `sync-all`
   sees, with `DW-herald-67-4-1` (open) and with finding 1's stale records. The how-to's § The check (lines 259-296)
   does not carry the sentence the prior retro's action 4 asked for (a `current` verdict does not mean nothing needs
   re-deriving). *Instance:* fix now in the how-to (action 10). *Prevention:* none beyond it.

### Epic 69: the history verb and the History pages

5. **Both faces miss a version that only a merge commit holds.** Source: a planted repository (session scratch,
   `mergerepo`): a poster changed on two branches and resolved in merge `9a66cb4`, whose poster differs from both
   parents. `git log -- <poster>` names the merge; `git log --follow` — the command both faces run
   (`history.py` line 271, `poster-history.ts` line 224) — omits it; history.py's second pass (line 278) sees the
   merge with no status entry and yields nothing (`_log`, lines 233-249). `herald deck history pyforge-demo --kind
   poster --repo-root <planted>` exits 0 listing three versions, and its newest is not HEAD's poster. HERALD-CAP-67's success
   ("fails by name when `herald deck history` misses a commit that changed a tracked output") is held by planted
   histories that are linear (`test_history.py` module docstring). No instance today: `git log --min-parents=2` over
   every deck's `project/`, `src/marp/` and `src/pptx/` finds 0 merges, and each poster's newest listed version equals
   HEAD's blob (10 of 10). The repository merges main into branches and lands with `--merge`, so a poster conflict
   resolved in a merge commit is a plausible event. *Instance:* defer (action 5). *Prevention:* a planted merge in
   both faces' tests, and a ruling on which merges count as versions.
6. **The rename rule is written twice, in Python and TypeScript, kept equal by comments.** Source: `history.py`
   lines 145-188 (`kind_of`, `series_key`, `same_output`) and `poster-history.ts` lines 84-152 (`outputKind`,
   `seriesKey`, `sameOutput`), each citing the other; the review's finding (2) on Story 69.2 was the TypeScript face
   following a rename into another deck that the Python face already refused (`spec-69-2-…md` and `spec-69-1-…md`
   § Spec Change Log). Each face's tests plant their own cases (`test_history.py` line 168,
   `test_poster_history.py` line 209); no case table feeds both. They agree today, read side by side. *Instance:*
   accept. *Prevention:* one shared table of `(candidate, path) → same output` cases both suites read (action 6).
7. **One orphan string in `history.py`.** Source: `history.py` lines 54-55, the flag's on/off description placed after
   `deck_history_enabled`, attached to nothing. *Instance:* fix now (action 9). *Prevention:* none.
8. **What the review caught on 69.2, it fixed with tests.** Source: `spec-69-2-…md` § Spec Change Log: a shallow CI
   checkout under the History build (both jobs now `fetch-depth: 0`, `filter: blob:none`, `pages.yml` and
   `pyforge-station-tests.yml`), a follow into another deck, paths read without `-z`, a stale workflow comment; each
   has a test in `test_poster_history.py` or `test_one_generator.py` (lines 928-1018). *Instance:* accept.
   *Prevention:* keep the separate reviewer; it worked here.

### Across the stories

9. **Facts that move with every merge make every derive rewrite every deck: pptx, publish records and History.**
   Source: `db453087ec` writes 20 pptx blobs, 41.1 MB (`git diff-tree` and `git cat-file -s`); the facts diffs move
   counts and `tree_commit_date` only (e.g. `presentations/pyforge-genesis/facts.yaml`: 73/73 → 74/74, 582/600 →
   584/604); the working tree holds 20 more modified pptx from the in-flight re-derive. The same coupling staled the
   nine records (finding 1) and adds one poster version per refresh to every History page: the ten posters have 94
   committed versions, those readable at today's paths hold 15.1 MB, and the ten current posters are 2.64 MB, about
   what each fleet refresh adds again to the Pages artifact. `DW-herald-67-5-3` (open) covers stamp-code edits, not fact moves. *Instance:* squash
   before push so one set of bytes reaches history (action 8); the History growth is accepted. *Prevention:* decide
   whether a fact-only move re-exports pptx (action 8).
10. **The generated flag inventory is stale on HERALD-CAP-67 and lists gitignored files.** Source:
    `docs/governance/flag-inventory/pyforge-herald.md` line 5 ("Read at SHA: `6591bea0c0`") and line 85 (HERALD-CAP-67
    "unresolved", "2 citing stories not done"); `__pycache__` paths at HEAD: herald 4, atlas 4, steward 20, none at
    `6591bea0c0` (e.g. `tests/__pycache__/conftest.cpython-314-pytest-9.1.1.pyc`, ignored by the package's
    `.gitignore` line 9), against the task's claim "a second run on the same tree is byte-identical" (`pixi.toml`
    line 1564). The generator is `scripts/flag_inventory.py` (doctor Story 34.4, spec-feature-flag-governance FTFLAG-CAP-7),
    not herald's. *Instance:* fix now: regenerate from a clean tree after the close-out (action 7). *Prevention:* the
    generator reads tracked files only; a row in the generator owner's ledger.
11. **The operator inbox still lists the work Epic 68 did.** Source: inbox (20), line 44 of the inbox record, unchanged
    in the range (last commit `e4ba687a24`). *Instance:* fix now (action 2). *Prevention:* an epic that closes an inbox
    item closes it in the same pull request.

### Aggregate views

12. **The seams held.** Source: every git call in `history.py` goes through `pyforge.core.process`
    (`PosixProcess.run_bytes`, lines 41 and 194-198), held by `test_history_reads_git_only_through_the_process_seam`
    (`test_history.py` line 186); `git grep` finds no `pyforge.<other station>` import in herald's `src`; the site reads
    git at build time with `execFileSync` and no shell; `--end-of-options` guards `--at` (line 310); `--out` inside
    `presentations/` is refused (lines 296-305). The architecture spine records no AD moving. *Instance:* accept.
13. **Prior-retro discipline held where it was asked.** Source: one herald skill rebuild in the range (0.1.8 to 0.1.9,
    `AGENTS.md` diff), against five on the last branch; warden Story 36.1 resolved `DW-warden-cap2-2026-11-28-1`
    (warden's `deferred-work-ledger.md`), the prior retro's action 8. *Instance:* accept.

## Behavior verification

Run by this retrospective on 2026-11-29 from the worktree root; exit codes read from `$?`, output written to files in
the session scratch folder.

- `pixi run -e pyforge-herald pyforge-herald-test` (the package half): exit 0, 1136 passed, 3 skipped.
- `pixi run -e pyforge-herald pyforge herald deck history pyforge-genesis --json`: exit 0, 13 outputs; the poster lists
  12 versions, the same 12 commits `git log --follow` names for it.
- `herald deck history pyforge-genesis --kind poster --at 8e195633fd --out <scratch>/at`: exit 0, wrote 17,407 bytes;
  `cmp` against `git show 8e195633fd:<poster>`: exit 0.
- Refusals, each exit 2 with `DeckUsageError`: `--at HEAD --out presentations/x` ("inside presentations/"; nothing was
  created), `no-such-deck`, `--at deadbeefdead`, `--at HEAD` without `--out`.
- The planted merge (finding 5): `herald deck history pyforge-demo --kind poster --repo-root <planted>`: exit 0, three
  versions, the merge's version absent.
- Each poster's newest `git log --follow` version against `HEAD:<poster>`: 10 of 10 equal.
- Each `published.json` at HEAD read by hand: ten records, each a `poster` row with an `https://claude.ai/artifact/…`
  url, a version id, a sha256 and a source that exists; recorded sha256 against `git show HEAD:<source> | sha256sum`:
  warden equal, the other nine differ (finding 1).
- `sprint_status.py detect-epic --epic 68` and `--epic 69` on the tracked ledger: exit 0 each (above).
- `git_evidence.py --range 6591bea0c0..HEAD`: exit 0, 1 commit, 0 merges.
- Not exercised: `pyforge-herald-live-test` and any deck sync or derive (excluded by the brief: another process is
  re-deriving decks); `test_published_record_live.py` alone, `herald deck hand-merge pyforge-herald` and
  `flag-gate-check` (the commands that carried them were refused by this session's permission check); `pages-check`
  and the Pages build with the history flag on (Story 69.2's Spec Change Log records them at exit 0; not re-run);
  `lint-types`; the published artifacts, the status artifact and the routine, which live on the operator's account.

## Previous-retro follow-through

The Tier-3 feed carries no `action_items` key (read 2026-11-29), so nothing is
addressable by id. The prior retro, `retro-pyforge-herald-2026-11-28.md`, listed nine prose actions:

| Prior # | Action | Landed? | Evidence | Status it argues for |
|---|---|---|---|---|
| 1 | Regenerate the roadmap and re-derive after the close-out | yes | its close-out addendum; merged in `6591bea0c0` | done |
| 2 | Epic 67 `**Status:**` lines and Story 67.5's cleanup date | yes | `tickets.toml` Epic 67: 20 `done` lines; line 3235 | done |
| 3 | Resolve `DW-herald-50-4-1`, narrow `DW-herald-52-1-2` | yes | its close-out addendum | done |
| 4 | One review per refresh run; a `current` verdict is not "nothing to re-derive" | half | HERALD-CAP-66 names the one human review (the initiative ticket line 404) and the how-to's § 4 Land the change; the second clause is absent from § The check (finding 4) | in-progress |
| 5 | `sync-all`'s per-step cap | no | `DW-herald-67-5-1` open | none |
| 6 | `sync-all --dry-run` predicts the facts step | no | `DW-herald-67-5-2` open | none |
| 7 | Narrow the pptx stamp's tool hash | no | `DW-herald-67-5-3` open; the cost recurred from a different cause (finding 9) | none |
| 8 | Decide warden HERALD-CAP-2 | yes | warden Story 36.1 resolved `DW-warden-cap2-2026-11-28-1` | done |
| 9 | Rebuild a station skill once per PR | yes | one rebuild, 0.1.8 to 0.1.9 (finding 13) | done |

No status is written: this run is headless.

## Action items

All proposed; none is applied by this retrospective.

| # | Action | Owner | Kind | Deferred-work row |
|---|---|---|---|---|
| 1 | Republish the nine posters from the PR's final derive to their recorded urls, record each again, then check every record's sha256 equals `git show HEAD:<source>` at the PR's head before it lands (finding 1). | operator, carried out by the integrating session | remediation | none needed: inside this PR |
| 2 | After the routine's first run (2026-11-30 02:00 UTC), record its outcome (`unchanged` or `published`, with the verdict) and where the routine and the status artifact live; close inbox (20) citing Story 68.1 (findings 3, 11). | operator | evidence + bookkeeping | none needed if done in this PR; else a `scribe capture --type project` |
| 3 | Reconcile HERALD-CAP-66 and the how-to's § The operator's publish with Epic 68: the publish may be carried out by a session on the operator's explicit instruction, after the run's last derive; the status artifact republishes when the verdict or the drifted decks change; update inbox (20)'s wording to match (finding 2). Rendered through `bmad-agent-po`. | herald | spec reconciliation | none exists; one is needed until a Story carries it |
| 4 | Make a stale publish record visible: the tracked-record check (or the check's non-verdict report) names a record whose sha256 differs from its source; `hand-merge` diffs an edited copy against the published bytes, not the current source (finding 1). | herald | remediation | none exists; one is needed |
| 5 | Rule which merge commits count as versions, then make `herald deck history` and the History pages list a version only a merge holds, with a planted merge in both suites (finding 5). | herald | remediation | none exists; one is needed |
| 6 | One shared case table for the output kinds and the same-output rule, read by both `test_history.py` and `test_poster_history.py` (finding 6). | herald | remediation | fold into action 5's row |
| 7 | Regenerate the flag inventory from a clean tree after the close-out (in this PR); have `scripts/flag_inventory.py` read tracked files only (finding 10). | integrating session; the generator's owner (doctor Story 34.4) | remediation | the generator half needs a row in its owner's ledger |
| 8 | Squash the branch before push so one set of pptx bytes reaches history; widen `DW-herald-67-5-3` to fact-only moves, or rule that a fact-only move does not re-export pptx (finding 9). | integrating session; herald | remediation + process lesson | existing: `DW-herald-67-5-3` (to widen) |
| 9 | Move `history.py` lines 54-55 under `DECK_HISTORY_FLAG` as its attribute docstring (finding 7). | herald | remediation | none needed: next touch of the module |
| 10 | Add to the how-to's § The check that a `current` verdict, which is all the weekly routine reads, does not mean nothing needs re-deriving (finding 4; the open half of the prior retro's action 4). | herald | spec reconciliation | none needed: docs-only |

## Acceptance verdict

**Machine verdict: rejected** (headless, criteria declared in `tickets.toml` § Epic 68 and § Epic 69 and the three story
specs). No story is unfinished (`pending_stories` [] for both epics).

- **Epic 69: accepted-with-open-items on the evidence.** The verb lists every commit `git log --follow` names, writes
  a version equal to `git show` byte for byte, and refuses an unknown slug or commit, `--out` inside `presentations/`
  and a lone `--at` with exit 2; the package half passes, including the flag-off refusal tests. The Pages criterion
  rests on Story 69.2's Spec Change Log (`pages-check` with the flag on, the live suite) and was not re-run here. Open:
  actions 5, 6 and 9.
- **Epic 68: not accepted.** Its first criterion holds as written: every station deck's `published.json` names its
  poster's url and version id (read by hand; the live check itself was not run). Its second criterion, the routine's
  first run, has no evidence: the run falls after the story was marked done and leaves no tracked trace (finding 3).
  The nine stale records (finding 1) do not fail the criterion as written, but they defeat the epic's purpose until
  action 1 lands.

Actions 1 and 2 clear Epic 68; a human may then override the document to **accepted-with-open-items**, the open
items being actions 3 to 10. This run records no such decision.

## Open questions

- Does this pull request count as a refresh run under HERALD-CAP-66 ("one review per run", by a human)? Every deck was
  re-derived, and warden's poster and slides changed claims after Story 36.1. The Spec Change Logs record an
  independent agent review; the human review is the pull request's.
- Which merges should count as versions (finding 5): every merge whose output differs from its first parent, which
  lists each PR's merge into main beside the branch commit that wrote the same bytes, or only merges whose bytes no
  parent holds?

## Assumptions

- The epics were taken from the invocation (68 and 69), not auto-detected.
The Tier-3 feed
  (backlinked to the primary checkout) carries no `epic-68` or
  `epic-69` key: the branch's keys stay out of the shared feed until merge (operator inbox (19)). `detect-epic` ran on
  the tracked ledger instead: `story_count` 1 and 2, `pending_stories` [] for both.
- The machine verdict is **rejected** on one unevidenced declared criterion; no human decision was available.
- `bmad-review` was not invoked: the branch had an independent adversarial review whose findings and fixes the three
  Spec Change Logs record, and this run separates review from implementation by reading the code and its tests
  directly. The lenses ran inline over herald's share of the diff (`history.py`, the `cli.py` hunk,
  `poster-history.ts`, the build scripts, the workflows and the tests), with one planted repository for the merge
  case; warden's and doctor's code was not reviewed.
- The EGM drift stage of the skill's append steps applies to `pyforge-marshal` epics only, so it was skipped.
- Phase 5's `sprint_status.py update` was not run: this retrospective writes no ledger or feed, so both retro keys stay
  `optional`, and the action items are recorded here only. Deferred items are named in the action table, not written
  to any ledger.
- The document lives at `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/retros/retro-pyforge-herald-2026-11-29.md`, the station's tracked retro
  home the chain-currency sweep reads, not the skill's default Tier-3 path.
- The uncommitted working tree (an in-flight re-derive by another process) was not judged as the epics' state; the
  hash comparison and the history runs read `HEAD`.

## Close-out addendum (2026-11-29, integrator)

Actions 1 and 2, the two that held Epic 68, were done before landing. Action 1: the ten posters, derived again from
the branch's committed tree, were republished to their recorded urls (each at version 2) and recorded with
`herald deck record-publish`; every record's sha256 equals its poster at the branch head, and a second
`herald deck sync-all --dry-run` reports every deck unchanged. Action 2: the routine's first run already existed, started
by hand on 2026-11-29 at 07:23 UTC right after the routine was created; its log reads `deck_currency.py` exit 0,
verdict `current` with 0 findings at 6591bea0c0, and `unchanged`. Story 68.1's Spec Change Log now records that run,
the routine's name and id and the status page's url, and the operator inbox closes (19), (20) and (21).

Action 3 is done on the operator's approval of the render (2026-11-29): HERALD-CAP-66 says the operator publishes, or a
session does on the operator's explicit instruction, from the bytes the run's last derive left, and that the status
page republishes on the verdict or its drifted decks; the how-to's § The check and § The operator's publish say the
same, and Epic 68's heading names HERALD-CAP-66 as amended. Actions 9 (the flag's on/off description joins `deck_history_enabled`'s docstring, which keeps every line the herald skill's anchors name in place) and 10
(the `current` caveat in § The check) are done. Action 7's half in this PR is done: the flag inventory is regenerated
from a clean clone of the branch's commit, with no `__pycache__` path; the generator's half is DW-doctor-34-4-1.
Action 8's half in this PR is done: the branch is squashed before push, so one set of pptx bytes reaches history; the
fact-only re-export is DW-herald-68-1-2. Actions 4, 5 and 6 are rows DW-herald-68-1-1 and DW-herald-69-1-1.

The open questions: this pull request is a refresh run under HERALD-CAP-66, and its one human review is the operator's
review of the pull request (the agent review is recorded in the story specs); which merges count as versions is
DW-herald-69-1-1's ruling. With the blocking criterion cleared, the decision reads accepted with open items.
