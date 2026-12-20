---
title: 'pyforge-herald — Retrospective (2026-11-28: Epic 67, herald''s outputs state the present and stay current)'
project: pyforge-herald
created: '2026-11-28'
updated: '2026-11-28'
epic: 67
epics: [67]
date: '2026-11-28'
verdict: accepted-with-open-items   # rejected at the headless run; amended by the close-out addendum below once its blocking items cleared
criteria: declared
headless: true
scope: 'Epic 67 of the herald currency PR (branch herald-currency-2026-11-28): Stories 67.1 to 67.20, the Design-only files kept, five decks retired, the Design bridge retired, the currency check, the refresh run, the structural facts, the present-tense standard and its tests, the roadmap, herald''s docs pages and the ten station decks plus agentic-sdlc refreshed. Written by bmad-retrospective, headless. The herald package''s pyproject.toml and src moved on 2026-11-28 (the mcp dependency dropped, the bridge modules removed), so this is the code->retro retrospective the chain-currency sweep owes.'
evidence:
  - 'range 34cec70dd2..HEAD on herald-currency-2026-11-28 (HEAD 34c1da6b84 at the time of reading): 14 commits, 0 merges, no binary revision measured; scripts/git_evidence.py output kept in the session scratch folder (not tracked)'
  - 'the uncommitted working tree at the time of reading: 153 files changed, +943/-2,240 (git diff --stat HEAD), the verify-round-2 fixes the story specs'' Spec Change Logs name'
  - 'story commits: ecc5fbfc62 and 2c98ba60c1 (67.1), 500ec4c562 (67.2, 67.3, 67.4 script, 67.6), 7f7282a814 (67.4 wrapper, 67.5, 67.7, 67.8, 67.9), dae92ea079 and 7888b4e731 (integration, 67.5 flag and fonts), 7c52760c9b (67.10 to 67.20), 578609901e (67.17), 34c1da6b84 (review fixes); the chain 3f188dc7c1 and 26c3f14f22'
  - 'the six adversarial reviewers'' notes (r1 to r6) and the refresh-run logs of the integrating session, kept in its scratch folder (not tracked); every finding below that rests on them also has a tracked source'
  - 'runs by this retrospective on 2026-11-28: see § Behavior verification'
---

# pyforge-herald — Retrospective, Epic 67 (2026-11-28)

> **Squash note (2026-11-28, before landing).** Commits 7c52760c9b, 578609901e, 34c1da6b84 and 006d3afc42, named below as they stood when this retrospective was written, were squashed into a14e019905 before the branch was pushed (operator ruling "Squash before push", so only the final pptx bytes reach history); read each as that commit, whose tree is byte-identical to theirs combined.

## Epic summary

- **Epic:** 67, *Herald's outputs state the present and stay current*, minted 2026-11-28 in `26c3f14f22` from the station
  Dream's entry of that date (`docs/dreams/pyforge-herald.md`, the entry beginning line 1046) and the operator rulings
  it quotes. It binds spec-pyforge-herald:HERALD-CAP-65 and spec-pyforge-herald:HERALD-CAP-66 (minted), sixteen capabilities amended
  and nine retired with the Design bridge, and lands in one PR with steward Epic 152, doctor Epic 74, scribe Epic 40,
  marshal Epic 132 and marshal Epic 133.
- **Diff range:** `34cec70dd2..HEAD`; `34cec70dd2` is main at the Dream's read and the parent of the first chain
  commit `3f188dc7c1`, so no epic commit falls outside the range. 14 commits, no merges (`merge_count` 0,
  `merges_measured` 0). The working tree adds the uncommitted verify-round-2 fixes (Epic summary evidence list).
- **Stories:** all 20 are `done` in the tracked ledger (`planning-artifacts/sprint-status-ledger.yaml` lines 182-201)
  and in each story spec's frontmatter. `sprint_status.py detect-epic --epic 67` on the tracked ledger:
  `story_count` 20, `pending_stories` []. Each story spec's last Spec Change Log line records the branch review: six
  independent adversarial reviewers, findings fixed in two rounds, each round verified by a separate reviewer.
- **Evidence inventory.** Available: the Spec (`SPEC.md` lines 399-406 for HERALD-CAP-65 and HERALD-CAP-66, the `.memlog.md`
  close-out entries), `epics.md` § Epic 67 (lines 3154-3482), the twenty story specs and their Spec Change Logs, the
  commits above and their messages, the Dream entry, herald's how-to (`docs/how-to/presentation-deck.md`), and runs
  made for this retrospective. Session evidence that is not tracked: the review notes and the refresh-run logs of the
  integrating session; each is named below by file only, and every finding resting on one also cites a tracked source.
  Missing: the build lanes' session transcripts, so process lessons come from the Spec Change Logs, the commit messages
  and the review notes, nothing else.

## Findings

Each finding carries its source and two dispositions: this instance (fix now / defer / accept), and what prevents the
next one.

### What the review found that the stories had missed

1. **record-publish wrote any url, and any slug, into a tracked file of a public repository.** Source:
   `spec-67-5-…md` § Spec Change Log, review w4 rounds 1 and 2; `34c1da6b84` message ("record-publish refuses a url
   that is not https://claude.ai/ or carries a query, fragment, credentials or port"). Round 1 found a url written
   verbatim (a share token could be committed); round 2 found that `urlsplit` drops a tab or newline before it parses,
   and that a slug of `..` wrote `<root>/published.json`. *Instance:* fixed (`published.check_url`, `check_slug`,
   `check_artifact_name`); re-run today: a query-string url and the slug `../..` both exit 2 and write nothing
   (§ Behavior verification). *Prevention:* a story that adds a tracked file fed by operator input carries an acceptance
   criterion for what may enter it; Story 67.5's criteria named the file's shape only (`epics.md` Story 67.5).
2. **The stamps did not cover every input that shapes a derived file's bytes.** Source: spec-67-5 § Spec Change Log,
   rounds 1 and 2; the HERALD-CAP-33 close-out entry in herald's memlog. Round 1: the Infographic Deck's stamp hashed only
   the poster though the deck inlines the bundled fonts, and the tools recorded herald's constant package version
   (`0.1.0`) where the deriving modules changed. Round 2: the Marp pptx renders with the same fonts, and
   `deck-stage.js` shapes the Infographic Deck. *Instance:* fixed; HERALD-CAP-33 amended at close-out. *Prevention:* derive a
   stamp's inputs from what the deriving code reads, per target; round 2 found the pptx half of the gap round 1 fixed
   for the HTML half.
3. **The currency check could be told to look away, and judged flags against the wrong contract.** Source:
   spec-67-4 § Spec Change Log, review w4 round 1; the HERALD-CAP-66 close-out entry in herald's memlog. An ignore marker
   silenced `history-marker` and `retired-cap`; an unclosed `ignore-start` silenced the rest of a file; a cited flag was
   judged against the union of every station's `contract.md`; an unknown `--deck` read `current`; commands in prose
   (SVG `<text>`, cells, `<div>`) were not judged; `git` ran with the judged tree's `core.fsmonitor`. Story 67.4's own
   Verification clone was not blobless until the review gave the `file://` form (159354 blobs missing, verdict
   `current`). Two more defects were found by the deck lanes, not the review: a pixi environment name read as a
   station program, and a Markdown heading pattern that swallowed the text after it (`7c52760c9b` message).
   *Instance:* fixed; HERALD-CAP-66 amended. *Prevention:* none beyond the planted cases the fixes added.
4. **Two tests could not fail.** Source: `34c1da6b84` message ("two never-failing tests now can"); spec-67-7 § Spec
   Change Log, round 1 (`test_the_roadmap_is_exempt` now plants the roadmap and consults `EXEMPT`); the other looped
   over zero `published.json` files. *Instance:* fixed. *Prevention:* each oracle test plants the case it refuses.
5. **The decks carried false or stale claims after the currency check read them current.** Source: `7c52760c9b`
   message ("deck-currency reads current with 0 findings over the whole tree"), then the Spec Change Logs of specs
   67.10 to 67.20 and the `34c1da6b84` message. The review found, among others: genesis showing the Guildhall live
   where the charter keeps it an open referent; atlas showing spec-pyforge-atlas:ATLAS-CAP-68 built; Now / Next lists that
   disagreed with `docs/reference/roadmap.md` (atlas, marshal); doctor's poster telling the `JFROG_API_KEY` fix and an
   ownership audit as history; unifying-strategy saying the host never imports `pyforge.*` (it has one dated
   carve-out) and that stations arrive as published conda packages (they are pixi path dependencies); scribe stating
   "Supersede, never delete" with no capture flag for it; agentic-sdlc teaching retired BMAD workflow names. The
   check's rules are structural only (`scripts/deck_currency.py` lines 20-55), so none of these could move its verdict.
   *Instance:* fixed in every deck. *Prevention:* the Dream's ruling names "one review per refresh run"
   (`docs/dreams/pyforge-herald.md` line 1062), but neither HERALD-CAP-66's text nor the how-to's refresh run
   (`docs/how-to/presentation-deck.md` § The refresh run, steps 1-4, and § Verify) has a review step (action 4).
6. **One review fix was itself false, and the verify round caught it.** Source: spec-67-10 and spec-67-11 § Spec
   Change Log: round 1 rewrote "the only cross-package code edge" to "the one station-to-station code edge"; verify
   round 2 found Atlas → Warden (the `[gate]` extra) and Scribe → Atlas besides Doctor → Warden, and removed the claim.
   *Instance:* fixed. *Prevention:* keep a separate verifier reading each fix against its source; it worked here.
7. **"Canopy" left with the stories; "chrome" survived them.** Source: `7c52760c9b` message ("Canopy is Foundry
   Platform"); `git grep -i canopy -- 'presentations/pyforge-*'` finds nothing today, where `34cec70dd2` had 4 to 10
   per Infographic file; spec-67-17 and spec-67-18 § Spec Change Log, review round 5: the retired product name
   "chrome" was still on the steward and unifying-strategy heads. *Instance:* fixed. *Prevention:* the check's
   `retired-cap` rule knows capability ids only; a retired product or surface name has no list the check reads
   (action 4).
8. **Heads loaded files their folder does not ship, and one page rendered blank.** Source: spec-67-7 § Spec Change
   Log, round 2 (`deck-trio` wrote `deck-stage.js` into nine decks that do not ship it); spec-67-18 § Spec Change Log
   (the Story page "is static HTML that renders with no script"); spec-67-10, 67-11, 67-17 and 67-20 logs
   (`support.js`). *Instance:* fixed (`deck_trio` writes each tag only when the folder ships the file; heads edited).
   *Prevention:* the check's `missing-path` rule judges paths in code spans only (`scripts/deck_currency.py` lines
   38-39), so a local `src=` or `href=` in a head is never judged (action 4).
9. **Three Executive Summaries ran past their 1920×1080 frame.** Source: spec-67-14, 67-16 and 67-17 § Spec Change
   Log, verify round 2: marshal by 44 px, steward by 39 px, scribe by 27 px. *Instance:* fixed (spacing only, checked by
   a headless render at frame size). *Prevention:* the how-to's § Verify asks for the poster's full-page render and
   the deck's contact sheet, not the summary at its frame (action 4).
10. **Marshal's Spec said three policy layers; its code folds four.** Source: `docs/dreams/pyforge-marshal.md` line
    14082 (found while refreshing the marshal deck under this epic; ruled "Four layers (Recommended)", "Ride the herald
    PR"); `34c1da6b84` (marshal Story 133.1). *Instance:* fixed in marshal's chain, not herald's. *Prevention:* none
    needed: a deck refresh reads the code against the Spec, and routing a disagreement to the owning station as a
    ruling is the right path.
11. **Warden's deck now says what warden reads; warden's Spec still does not.** Source: spec-67-19 § Spec Change
    Log, review fixes (the deck no longer claims `requirements.txt` and the PyPI lockfiles are read natively);
    `spec-pyforge-warden/SPEC.md` line 73 (CAP-2 success: "PyPI inputs delegate to the engines' native parsers");
    `src/shared/packages/pyforge-warden/src/pyforge/warden/discovery.py` line 91 (`_DISCOVERED_KINDS` holds none of
    requirements.txt, poetry, pdm, uv, Pipfile or pylock). The nearest warden row,
    `DW-warden-review-2026-11-24-1`, covers the upload path, not CAP-2. *Instance:* defer to warden (action 8).

### The repeatable refresh in practice

12. **`herald deck sync-all` plus `deck-currency` worked as a repeatable run, and a second run wrote nothing.**
    Source: the integrating session's logs `fixes/sync-all.txt` (every deck derived and exported), `verify-r2/syncall.log`
    and `verify-r3/syncall.log` (every deck `unchanged`); today's `--dry-run` (every deck `unchanged`) and
    `deck-currency -- --json` (`current`, 0 findings over 13 surfaces), § Behavior verification. *Instance:* accept.
13. **One run timed out at the 300 s per-step cap, and exited 0.** Source: `fixes/sync-all-2.txt`: 11 of 12 decks
    `failed`, each `deck-export … exceeded 300.0s`, `rc=0`; the next run (`fixes/sync-all-3.txt`) exported all 11 and
    the check then read `current` (`fixes/dc-all3.json`). The integrating session reports the machine was under load.
    The cap is a constant (`sync_all.py` line 75, `_SUBPROCESS_TIMEOUT = 300.0`) with no flag (`contract.md` line 31),
    and exit 0 on per-deck failure is the documented advisory convention (`sync_all.py` lines 35-41). *Instance:*
    defer (action 5). *Prevention:* a caller reads the per-deck report, never the exit code alone.
14. **The check does not judge tool versions; the refresh run does.** Source: `scripts/deck_currency.py` reads no
    stamp `tools`; `refresh.py` lines 379-382 compare them. After a stamp-code change the check reported 2 findings
    (`fixes/dc-all2.json`) while the dry run said 11 decks would sync (`fixes/dry2.txt`). *Instance:* accept: the check
    runs from a blobless clone with no environment (AD-24), so it cannot read conda-meta. *Prevention:* the how-to says
    a `current` verdict is not "nothing to re-derive" (action 4).
15. **`--dry-run` reports `unchanged` while the facts step would write.** Source: today, `sync-all --dry-run` reads
    every deck `unchanged` while `deck-facts --check` reports 12 to 16 drifted facts on each of the ten station decks
    (§ Behavior verification); the dry run judges stamps only (`sync_all.py` lines 305-306) and never runs the facts
    comparison. *Instance:* defer (action 6).
16. **Every stamp-code edit re-exports all 22 pptx.** Source: pptx blobs written per commit (`git diff-tree` and
    `git cat-file -s`): `7c52760c9b` 22 blobs, 51.9 MB; `34c1da6b84` 22 blobs, 55.6 MB; the working tree 22 more,
    55.6 MB, with only 4 Marp sources moved (`git diff --name-only HEAD -- 'presentations/*/src/marp/*.md'`). The
    pptx stamp records `deck_export.py` and `pyforge.herald.refresh` by content hash (`refresh.py` lines 70-77, 187-188;
    the HERALD-CAP-33 close-out entry), so an edit to either, whatever it touches, stales every pptx. The rewrites in this
    epic were real input changes (fonts entered the pptx inputs); the coupling is what makes the next unrelated edit
    cost the same. *Instance:* defer (action 7). *Prevention:* land a PR's pptx re-exports once, after its last
    stamp-code change.
17. **The decks and the roadmap were derived before the close-out, so they lag the tree they land in.** Source:
    `deck-facts pyforge-herald --check` today: `caps_ready` 18 against 0 fresh, `caps_shipped` 36 against 54,
    `herald_stories_done_total` 176/196 against 196/196 (the close-out moved eighteen markers to shipped and promoted
    the 20 keys after the decks were derived); every station deck reads 12 to 16 drifted; `docs-roadmap -- --check`
    exits 1 (STALE) and `docs/reference/roadmap.md` line 4 stamps `7f7282a814…-dirty`; `docs-currency-check` exits 2
    on `roadmap.md` (and on two branch-generated pages outside herald, `docs/how-to/pixi-tasks.md` and
    `docs/reference/github-workflows.md`). Reviewer r3 named the dirty stamp ("regenerate from clean HEAD last"); no
    story spec carries it. *Instance:* fix now (action 1). *Prevention:* a refresh run's last step, after any ledger
    or Spec render in the same PR, is regenerate then re-derive, from a clean tree.

### Chain and bookkeeping

18. **`epics.md` still reads `backlog` for all twenty stories, and one flag date disagrees.** Source: `epics.md`
    lines 3178 to 3482 (twenty `**Status:** backlog` lines; Epics 50 to 52 and 60 to 66 read `done`); line 3235
    (`cleanup by 2027-03-01`) against `spec-67-5-…md` frontmatter and `src/platform/config/flags.json`
    (`cleanup_by` 2027-02-26, `on_everywhere` plus 90 days). `story-status-check` passed (it reads the ledger), so no
    detector saw either. *Instance:* fix now (action 2).
19. **The review closed five stale herald rows and missed two the epic also made moot.** Source: `34c1da6b84`
    message ("five stale herald deferred-work rows resolved"); `DW-herald-50-4-1` (open) names seven citation sites in
    `registry.py`, `transport/base.py`, `transport/mcp_transport.py`, `state.py` and `watch.py`: `transport/`,
    `state.py` and `watch.py` left in `500ec4c562` (Story 67.3), and `git grep spec-design-sync-loop` over herald's
    `src` finds nothing; `DW-herald-52-1-2` (open) names `test_cli_watch.py`, which also left in `500ec4c562`, and
    `test_cli_epic6.py`, still `live_tree` (line 22). *Instance:* fix now (action 3).
20. **The herald skill was rebuilt five times on one branch.** Source: `.claude/skills/pyforge-herald/` holds 0.1.5
    to 0.1.9 above main's 0.1.4 (`active` reads 0.1.9; 0.1.9 is uncommitted); each rebuild followed a code edit in its
    scope (`7c52760c9b`, `34c1da6b84` messages). *Instance:* accept. *Prevention:* rebuild a station skill once, after
    the PR's last code edit in its scope.

### Aggregate views

21. **The bridge left whole.** Source: `git diff --name-status 34cec70dd2 -- src/shared/packages/pyforge-herald/src`:
    `bridge.py`, `state.py`, `locking.py`, `watch.py` and four `transport/` modules deleted; `refresh.py` (384 lines),
    `published.py` (312) and `currency.py` (95) added; `cli.py` 1,975 to 1,738 lines; herald `src` net +4,159/-16,957
    (`git_evidence.py` `files`). The package's `mcp` dependency and four `[[tool.mypy.overrides]]` entries (for removed
    or now-clean modules) are gone (`pyproject.toml` diff). *Instance:* accept.
22. **No new cross-station edge; the check stays clone-pure.** Source: `git grep` finds no `pyforge.<other station>`
    import in herald's `src`; `scripts/deck_currency.py` imports the standard library and `yaml` only (AD-24). It is
    1,097 lines, the `scripts/deck_facts.py` pattern (1,349); AD-24 sets no size bound. *Instance:* accept.
23. **Five decks moved to the archive and three design-system trees landed.** Source: `git_evidence.py`:
    `archive/presentations` 195 paths (+26,945), the five `presentations/<slug>` trees removed; `presentations/_design-systems`
    137 paths (+11,605, Story 67.1 and its widened scope). *Instance:* accept.

## Behavior verification

Run by this retrospective on 2026-11-28, from the worktree root; exit codes read from `$?`, output written to files.

- `pixi run --frozen -e pyforge-guild deck-currency -- --json`: exit 0, verdict `current`, 0 findings, 13 surfaces
  (twelve decks and `herald-docs`).
- `pixi run --frozen -e pyforge-herald deck-sync-all -- --dry-run`: exit 0, every deck `unchanged`.
- `pixi run --frozen -e pyforge-guild deck-facts pyforge-<station> --check` for the ten station decks: exit 0 each;
  0 unmarked and 0 mismatch on every deck (the Stories 67.10-67.19 criterion); 12 to 16 drifted on every deck
  (finding 17).
- `herald deck record-publish` with `--url https://claude.ai/x?token=1`: exit 2, `DeckUsageError` naming the query
  string; with the slug `../..`: exit 2, "not a deck slug"; `herald deck currency --deck no-such-deck -j`: exit 2,
  "no such deck". `git status --porcelain presentations` unchanged across the three.
- `pixi run --frozen -e pyforge-herald pyforge-herald-test` (the package half): exit 0, 1114 passed, 3 skipped.
- `pytest` over `tests/unit/test_deck_history.py` and `tests/scripts/test_deck_currency.py`: exit 0, 90 passed;
  `NOT_YET_REFRESHED` is empty (`test_deck_history.py` line 54), so no deck carries an `xfail`.
- `pixi run --frozen -e pyforge-guild docs-roadmap -- --check`: exit 1, `roadmap.md` STALE.
- `pixi run --frozen -e pyforge-guild docs-currency-check`: exit 2, three generated pages stale (finding 17).
- Not exercised: `pyforge-herald-live-test`, `pages-check`, `deck-qa`, a real (non-dry) `sync-all`, the operator's
  publish and the weekly routine. The integrating session's log `verify-r3/herald-test.log` shows one package-half run
  ending in an xdist `INTERNALERROR` (`KeyError: <WorkerController gw8>`) after 1101 passed, and its re-run passing
  1109; recorded, not judged.

## Previous-retro follow-through

`implementation-artifacts/sprint-status.yaml` carries no `action_items` key (read 2026-11-28), so nothing is
addressable by id. The prior retro, `retro-pyforge-herald-2026-11-12.md`, listed six prose actions:

| Prior # | Action | Landed? | Evidence | Status it argues for |
|---|---|---|---|---|
| 1 | `deferred:` frontmatter rows on specs 50.2, 50.3, 50.4, 52.1, 52.2 | no | each spec's frontmatter reads `deferred: []` | none |
| 2 | Re-key `registry.py:437` (`DW-herald-50-4-1`) | moot | the heading and the other six sites left with Story 67.3 (`500ec4c562`; finding 19) | resolve the row (action 3) |
| 3 | A check for a station Spec missing Constraints, Non-goals or Assumptions | no evidence found | no doctor source or script names the three sections as a check | none |
| 4 | Mint a marker story's file set from an off-tree run | no evidence found | process lesson; no plan mint in this epic tested it | none |
| 5 | Return two modules to the package half (`DW-herald-52-1-2`) | half moot | `test_cli_watch.py` left in `500ec4c562`; `test_cli_epic6.py` still `live_tree` | narrow the row (action 3) |
| 6 | Recover the absorbed Specs' constraints (`DW-herald-50-2-2`) | no | row `status: open` | none |

No status is written: this run is headless.

## Action items

All proposed; none is applied by this retrospective.

| # | Action | Owner | Kind | Deferred-work row |
|---|---|---|---|---|
| 1 | After the close-out's Spec renders and ledger promotion, and from a clean tree: regenerate `docs/reference/roadmap.md` (`docs-roadmap`) and the two branch-generated pages `docs-currency-check` names, run `herald deck sync-all` so the facts and their marked literals match (then `deck-facts --check` reads 0 drifted, per the how-to's § Verify), and re-run `deck-currency` and `docs-currency-check` to exit 0 (finding 17). | integrating session | remediation | none needed: inside this PR |
| 2 | Set the twenty Story 67.x `**Status:**` lines in `epics.md` to `done` and Story 67.5's flag cleanup date to 2027-02-26 (finding 18). | integrating session | spec reconciliation | none needed: inside this PR |
| 3 | Resolve `DW-herald-50-4-1` citing Story 67.3 (`500ec4c562`), and narrow `DW-herald-52-1-2` to `test_cli_epic6.py` (finding 19). | herald (integrating session) | spec reconciliation | existing: `DW-herald-50-4-1`, `DW-herald-52-1-2` |
| 4 | Write the ruled "one review per refresh run" into HERALD-CAP-66 and the how-to's refresh run as a step before landing: each changed claim read against its source, retired product and surface names, local `src`/`href` targets a head loads, each Executive Summary rendered at its frame; and say that a `current` verdict does not mean nothing needs re-deriving (findings 5, 7, 8, 9, 14). A Story under spec-pyforge-herald carries it. | herald | spec reconciliation + process lesson | none exists; one is needed until the Story is minted |
| 5 | Make `sync-all`'s per-step cap configurable (or scaled to the step) and print a summary line counting `failed` decks, keeping the advisory exit 0 (finding 13). | herald | remediation | none exists; one is needed |
| 6 | Have `sync-all --dry-run` predict the facts step (run the `deck-facts --check` comparison) or say in its report and the how-to that it does not (finding 15). | herald | remediation | none exists; one is needed |
| 7 | Narrow the pptx stamp's tool hash to the code that shapes pptx bytes, so an unrelated edit to `refresh.py` or `deck_export.py` does not re-export all 22 pptx (finding 16). | herald | remediation | none exists; one is needed |
| 8 | Decide warden CAP-2: implement discovery of the PyPI inputs the success names, or amend the success to the manifests `_DISCOVERED_KINDS` holds (finding 11). | warden | spec reconciliation | none exists; one is needed in warden's ledger (`DW-warden-review-2026-11-24-1` is adjacent, not the same) |
| 9 | Rebuild a station skill once, after the PR's last code edit in its scope (finding 20). | herald (process) | process lesson | none needed |

## Acceptance verdict

**Machine verdict: rejected** (headless, criteria declared in `epics.md` § Epic 67 and the story specs). No story is
unfinished (`pending_stories` []). One declared criterion fails in the tree as read: Story 67.8's "doctor's
`docs-currency` passes on it" — `docs-currency-check` exits 2 with `docs/reference/roadmap.md` stale against its
generator, because the close-out moved the Specs and ledgers it reads after it was generated (finding 17). The
`docs-currency` red is also a merge-bar red, so it blocks.

Every other criterion checked holds on the evidence: the currency check reads `current` with 0 findings, the ten
station decks read 0 mismatch, `test_deck_history.py` passes with no `xfail` left, the package half passes, the
refusals hold, and a second `sync-all` reports every deck `unchanged`. Not checked here: `pages-check` (Story 67.8),
`pyforge-herald-live-test` (Story 67.3), agentic-sdlc's unchanged narrative and slide count (Story 67.20). Action 1
closes the failing criterion; a human may then override to **accepted-with-open-items**, the open items being actions
3 to 8. This run records no such decision.

## Open questions

- Should the close-out re-run `sync-all` (action 1) when it re-exports pptx again (finding 16), or should the decks
  land as derived and the next refresh run pick up the counts? The how-to's § Verify asks for 0 drifted; the
  `as of` stamp makes the lag true as stated. Either answer closes finding 17's deck half; the roadmap half needs the
  regeneration either way.
- Does the weekly operator routine read the check's verdict alone? Finding 14 says `current` can coexist with
  tool-version staleness only `sync-all` sees.

## Assumptions

- The epic was taken from the invocation (67), not auto-detected. `detect-epic --epic 67` on the Tier-3 feed
  (`implementation-artifacts/sprint-status.yaml`, which is backlinked to the primary checkout and was last updated
  2026-11-10) returned `story_count` 0: the feed carries no Epic 67 key. The tracked ledger in this worktree carries
  all twenty, so `detect-epic --epic 67` was run on it: `story_count` 20, `pending_stories` [], retro key
  `epic-67-retrospective` at `optional`.
- The machine verdict is **rejected** on one failing declared criterion; no human decision was available.
- `bmad-review` was not invoked: six independent adversarial reviewers read the full branch and two verify rounds
  checked their fixes (every story spec's last Spec Change Log line; `34c1da6b84`), and this run separates review from
  implementation by reading their records instead of re-reviewing. The diff-scope analysis ran inline over the review
  records, the refresh-run logs and the code those findings cite; the code lenses were not re-run hunk by hunk.
- The EGM drift stage of the skill's append steps applies to `pyforge-marshal` epics only, so it was skipped.
- Phase 5's `sprint_status.py update` was not run: this retrospective writes no ledger or feed, so
  `epic-67-retrospective` stays `optional` and the action items above are recorded here only.
- The document lives at `planning-artifacts/retros/retro-pyforge-herald-2026-11-28.md`, the station's tracked retro
  home that the chain-currency sweep reads, not the skill's default Tier-3 path.
- The working tree's uncommitted changes (the verify-round-2 fixes) were read as part of the epic's state.

## Close-out addendum (2026-11-28, integrator)

Action items 1 and 2 were done before landing: the generated pages (roadmap, pixi tasks, GitHub workflows, station cheat sheet) were regenerated from a clean tree, the decks were re-derived after the facts refresh (`deck-currency` current with 0 findings; `sync-all --dry-run` unchanged for every deck), the twenty Epic 67 `**Status:**` lines read done and Story 67.5's flag cleanup date reads 2027-02-26. Items 3 (DW-herald-50-4-1 resolved, DW-herald-52-1-2 narrowed), 4 (HERALD-CAP-66 and the how-to name the one human review per run) and 9 (one final skill build after the last code edit) are done; items 5 to 8 are rows DW-herald-67-5-1, DW-herald-67-5-2, DW-herald-67-5-3, DW-herald-67-4-1 and DW-warden-cap2-2026-11-28-1. With the blocking criterion cleared, the decision reads accepted with open items.
