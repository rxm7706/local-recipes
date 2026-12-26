---
type: epic
title: "The reset BMAD marketplace is a skill store on the catalog engine (spec-pyforge-steward CAP-169..CAP-173)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-169, STEWRD-REQ-44, STEWRD-REQ-46, STEWRD-REQ-43, STEWRD-REQ-45]
sources: []
companions: []
after: []
status: in-progress
risk: low
---

# The reset BMAD marketplace is a skill store on the catalog engine (spec-pyforge-steward STEWRD-CAP-169..STEWRD-CAP-173)

## Description

Minted 2026-10-21 from the station Dream's realization-log entry of the same date. The 2026-10-20
design-thinking session re-decided the product the archived seed of the self-hosted BMAD marketplace started. That seed stays archived
(`folded-into-station-dream`). Steward remains the owner because `CatalogEngine`, `registry/estate.yaml`, Epic 60, and
the conda/Artifactory backend already live here. `bmp` is a face on that engine, not a new station. Mason and warden
own the commands the seed skills describe. Scribe owns memory. The verbatim session is
`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/design-thinking-bmad-marketplace-2026-10-20/`.
Concepts A–F were all selected. The pilot audience is a teammate on Claude Code, Cursor, GitHub Copilot in VS Code,
Google Gemini, Devin (Cognition AI), or with no AI tool yet. Claude Code's documented skill path is `.claude/skills/`.
Devin's is `.agents/skills/`. The success signal is a teammate other than rxm7706 contributing a skill that a
different teammate installs and uses. The product brief is `briefs/brief-bmad-marketplace-reset-2026-10-21/brief.md`.
Q1–Q7 of 2026-09-15 are reviewed there: the first artifact is a skill folder (Frames stay STEWRD-CAP-123); Pages adds
cards to the thin browse; git stays the edit store and Artifactory stays a ship backend; this monorepo hosts the
marketplace (decision 2026-10-21; no separate repository; `edit_store.mirrors` names an internal mirror of
local-recipes and starts empty); trust-tier names stay; no billing; no Layer 3. Re-checked 2026-10-25 against
`origin/main` `81f66ee411` (merge `1d01035fc3`). No renumber: steward STEWRD-CAP-169–173, FR-42–46, and Epic 109 were
free. Marshal's own STEWRD-CAP-169–173 are a different station. No new story. Atlas's Pages dependency boards and
marshal-mcp do not replace the three pilot skills. The analysis and the Round 0 / Round 1 runbooks are
`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/design-thinking-bmad-marketplace-2026-10-20/analysis-against-main-2026-10-25.md`.
Do not run `bmad-agent-analyst` again unless Round 1 notes contradict the 2026-10-21 brief. Re-checked 2026-10-27
against `origin/main` `b306864227` (merge `aeebbcc293`). Still no renumber. Main reserved Epic 109,
STEWRD-CAP-169–173, and FR-42–FR-47 for this draft, then took STEWRD-CAP-174, STEWRD-CAP-175, FR-48, FR-49, and Epics
110–117. FR-47 stays unused. STEWRD-CAP-175 changes the CI a later skill pull request hits. It does not replace the
three pilots. The current runbooks are
`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/design-thinking-bmad-marketplace-2026-10-20/analysis-against-main-2026-10-27.md`.
The mirror host, the `maintenance` label, and the ready-for-dev versus backlog split on 109.4 and 109.5 stay pending
(the label and the split closed on 2026-10-28; see the next paragraph). Reviewed 2026-10-28 (independent, five lenses)
on PR #2274 head `40d02b7da9`. Stories 109.2 and 109.3 failed and return to `in-progress`; every finding is recorded
in their story specs (§ Review, review loop iteration 1). 109.1 stays `in-review`. The `maintenance` label is on the
PR, and 109.4 and 109.5 say `backlog` in their story specs, in the status lines below and in the ledger (commit
`40d02b7da9`), so of the 2026-10-27 pending items only the mirror host remains. The 26 review rows (7 on 109.2, 19 on
109.3) landed on PR #2274 on 2026-10-28, each recorded under § Fixes in its story spec; both stories moved to
`in-review` for the follow-up review the loop recommends. Loop 2 (2026-10-28, independent: five lenses as fresh
subagents plus a row verifier, over `0135f82e20..aa964e0ceb`) failed both again: 109.2 on one runbook defect (the
environment steps name two manifests `conda-lock` cannot parse) and one test gap; 109.3 on three partly closed rows
(6, 12, 17) and verified new holes (a non-skill `path` reads any file into a card, symlinks escape the mount and the
zip, an unbounded `rmtree`, the Codex pointer resolves to an empty manifest, the zip and mount allowlists disagree,
the markdown renderer inverts on an attributed fence). Both are `in-progress` at review loop iteration 2; the rows are
§ Review (loop 2) in each story spec. The loop-2 rows landed on PR #2274 later on 2026-10-28 (109.2 rows 8–13; 109.3
rows 20–34 and 36–41; row 35 stays the operator's), each recorded under § Fixes (loop 2); both stories moved to
`in-review`. Loop 3 (2026-10-28, independent, over `d2702f1f8f..80d46a5f31`) passed 109.2 (every loop-2 row closed;
three editorial rows non-blocking, carried by the 109.3 pass; `followup_review_recommended: false`, still `in-review`
for the ledger flip) and failed 109.3 again: 20 of 22 loop-2 rows closed, row 24 partly (the prune arm deletes any
`*.zip`; `pages-site.zip` uploads before the skill zips exist), row 35 the operator's, and 16 new rows (42–57: a
symlinked scope directory passes the validator, a FIFO passes the folder walk, the generated-site marker is one file,
fence info strings still invert the card, relative card links point beside the folder, the sparse checkout lacks
`.agents`, five verification gaps). 109.3 is `in-progress` at review loop iteration 3. The loop-3 rows landed on PR
#2274 later on 2026-10-28 (109.3 rows 42–57 and the rest of row 24, each under § Fixes (loop 3); 109.2 rows 14–16 the
same way; row 35 stays the operator's): containment moved into the validator (a symlinked parent, a FIFO), the
previous `listings.json` is the inventory `write_site` may replace, the fence and link grammar is CommonMark-shaped
with relative card links pointing into the mounted folder, the suffix set and caps reach the mount and the zip step,
the prune deletes only `<scope>-<slug>` names and the site zip goes up with the skill set, the sparse checkout carries
`.agents`, Round 0 has a Codex row. 109.3 moved to `in-review` (loop iteration 3, a follow-up review recommended).
Loop 4 (2026-10-29, independent, over `c05521b877..636258ec79`) confirmed 109.2's three editorial rows closed and
failed 109.3 again: every loop-3 row closed, but 23 new rows (58–80: a module with `docs.steps` crashes the renderer
on `row['slug']`, the deploy step's suffix refusal is case-sensitive while the validator and mount fold case,
`pages-site` is not a reserved plugin name, encoded dots pass the card-link rule, the generated-site inventory trusts
the marker's rows, `--flag-env` prints 0 on a declared but malformed entry, the folder scan and the manifest writes
have no containment, `kind`/`trust_tier` validated stripped, two rules survive mutation, the TS check admits prototype
kinds and doubled rows, the Pages link gate reddened the README's example link, fixed in `5db4ba3406`); 109.3 is
`in-progress` at review loop iteration 4. The loop-4 rows landed later on 2026-10-29 (rows 59–80 under § Fixes (loop
4); row 35 stays the operator's): a non-skill card renders with literal relative links, the deploy refusals fold case
and hold the folder cap, `pages-site` is a refused plugin name everywhere, encoded dots and `./` are handled in card
links, the inventory marker's rows are held to the slug grammar and stray directories are foreign, `--flag-env`
refuses a malformed entry and a reader error, the folder scan and the manifest writes are contained, every enumerated
field is compared raw, the renderer handles tabs, mixed nested runs and fence items, the TS check uses `Object.hasOwn`
and reports doubled rows, the cards link the README, Round 0, the tool matrix and the sibling cards; 109.3 moved to
`in-review` (loop iteration 4, a follow-up review recommended). Loop 5 (2026-10-29, independent: five lenses as fresh
subagents plus a row verifier, over `46e9179b56..40758c33bf`) confirmed 109.2 again (two editorial residues carried by
109.3) and failed 109.3 on 15 new rows (81–95: a `./javascript:` href under the renderer's default base, tabs expanded
inside fenced code, a `related` entry that names a module and links a card no render produces with `related` never
shape-validated, manifest containment skipped for a relative root or an absent parent, a non-UTF-8 listing as a raw
`UnicodeDecodeError`, an overlay-selected non-bool variant and a missing overlay file printed as off, the card rewrite
moving every public-repository link and pinning `/blob/main`, strays between skill folders, three rules and the
prune's stdin redirect surviving mutation, a vacuous assertion and a dead statement in two loop-4 tests, editorial
residue, TEA advisory `Request Changes` at gating score 79); 109.3 is `in-progress` at review loop iteration 5. The
loop-5 rows landed later on 2026-10-29 (row 35 stays the operator's) and 109.3 is `in-review` at iteration 5. Loop 6
(2026-10-29, independent, over `4e1ac45dbc..eb18c9fba9`) confirmed 109.2 (the loop-5 note's test count corrected to
14) and failed 109.3 again: every loop-5 row closed (nine as asked, 35 the operator's) but 17 new rows (96–112: the
loop-5 lexical containment writes both manifests outside the tree through `linkdir/..`, a shape loop 4 refused; a FIFO
index hangs the render; a manifest parent that is a file raises raw; a tab between a list marker and a fence opener is
one column and the tab rules survive mutation; an overlay file with no value for the flag prints off; `GITHUB_SHA`
spliced unvalidated into every card link and the clone match without a boundary; half-bracketed destinations become
paths; `related` and the between-folder directories keep whole-value gaps; the blob form's two literals never compared
over the committed tree; the `OSError` half of row 86 unobserved; two documentation sentences the code does not match;
the flag-on build outside § Verification; TEA advisory `Request Changes` at gating score 79); 109.3 is `in-progress`
at review loop iteration 6. By operator ruling the same day the loop-6 fix pass landed the rows that can write outside
the tree, inject into a page, turn the deploy off silently or regress (96, 98, 99, 101, 106, 107) with the cheap rows
beside them (97, 100, 102, 103, 108, 109, 111), deferred rows 104, 105, 110 and 112 as `DW-steward-109-3-1` to `-4`,
and wrote a loop-7 review contract into the story spec: loop 7 fails 109.3 only on an outside write or injection, a
silent-off deploy, or a regression against the parent commit, and records every other finding as a deferred-work row.
109.3 is `in-review` at iteration 6. Loop 7 (2026-10-29, independent, over `080ce9f012..8d47df4f50`, under that
contract) confirmed 109.2 and every loop-6 row, but failed 109.3 on five verified findings in the failing classes: one
silent-off (the flag-env step prints off with exit 0 when flagd's file provider refuses the tree, pre-existing), one
outside write (a manifest through an alias of an in-tree directory and an in-tree symlink, pre-existing), and three
regressions where loop 6 went past its rows (the clone-URL boundary, the deploy-shape checks, an interior `<` or `>`
in a link destination); five deferred findings are `DW-steward-109-3-5` to `-9`. 109.3 is `in-progress` at review loop
iteration 7. The loop-7 rows 113-117 landed later on 2026-10-29 and 109.3 is `in-review` for loop 8, a verification
pass (a row verifier and a differential regression probe, no full lens review) after which no further loop runs. Loop
8 found rows 113-117 closed and one fail-closed regression (an overlay value that is not a variant name raised a raw
error instead of a named refusal), fixed and re-probed in the same pass; 109.3 is `in-review` with no further loop
recommended, and what remains is the operator's: row 35, the ledger flip and the merge. The operator closed row 35 the
same day (the dev-on deploy is fine for the pilot; a merge may publish `/marketplace/`), and 109.2 and 109.3 moved to
`done` for the PR #2274 landing; 109.1 stays `in-review`, 109.4 and 109.5 `backlog`. Round 0's Claude Code leg ran on
2026-10-29 (driveable; reads `.claude/skills/` and not `.agents/skills/`; the plugin install exposes the skill; step 1
stops on the unpublished `pyforge-warden`), recorded in
`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/design-thinking-bmad-marketplace-2026-10-20/round0-desk-test-2026-10-29.md`;
109.5 is `in-progress` while the other tools' legs and the Wizard-of-Oz pilot wait. Story 109.6 (2026-10-29, a fix
under STEWRD-CAP-171) carries that leg's result into the generated card Install text and the `steward catalog
pointers` note, which still said what the docs said before Round 0. Story 109.1's brief had its first independent
review on 2026-10-29 (loop 1 failed on two rows, loop 2 on four rows in the fix text, all fixed; the review rows are
in its story spec): the brief now carries a dated Currency reconciliation section and `status: ready`, and 109.1 is
`done`. Story 109.7 (2026-10-29, a fix under STEWRD-CAP-170 and STEWRD-CAP-171) fixes four things Round 0 and 109.6's
review found a teammate would hit: the cards' Sources block contradicting the `pages-site` pre-release, warden's
unpinned engine versions, local-recipes wording in the pilot `SKILL.md` files, and an unchecked `SKILL.md` `name`.
Story 109.8 (2026-10-30, a fix under STEWRD-CAP-170 and STEWRD-CAP-171) closes the ten deferred-work rows Story
109.3's review recorded (`DW-steward-109-3-1` to `-10`): the listing, folder and manifest-destination edge forms, two
renderer forms, six surviving mutants and the test file's split, the two refusals the operator kept, the loop-7
contract readings the operator confirmed, and the documents' editorial placement. **HARD boundaries:**
- Do not edit `CatalogEngine.render` or `registry/estate.yaml`. `catalog.yaml` `edit_store.mirrors` replaces `dedicated_repo`.
- Do not edit the estate procedures under `.claude/skills/mason-environment/`, `.claude/skills/mason-package/`, or `.claude/skills/pyforge-warden/`.
- Do not add a steward CLI duty. Duty-count tests stay as they are.
- Do not create a separate marketplace repository.
- `DW-FU-60-1`, `DW-FU-60-1-4`, and `DW-FRR-60-1` stay open. A `carried:` line points at this epic. Folder-copy is not a closure of `DW-FU-60-1-4`.

## Outcome

Minted 2026-10-21 from the station Dream's realization-log entry of the same date.

## Requirements

- STEWRD-CAP-169: The reset marketplace shall be a contract on this station: skills, modules and agents with four jobs, find, install, create and publish.
- STEWRD-REQ-44 (FR-44): `docs/foundry/marketplace/index.yaml` shall use schema `pyforge.bmad-marketplace/v1` and stay compatible with `registry/estate.yaml`, each skill folder holding a `listing.yaml`. ← STEWRD-CAP-171
- STEWRD-REQ-46 (FR-46): Contribution shall have two lanes: instructions-only, a skill with no package, and code-backed, which names a package. ← STEWRD-CAP-173
- STEWRD-REQ-43 (FR-43): Steward shall give `@mason/environment`, `@mason/package` and `@warden/scan` portable folders under `docs/foundry/marketplace/skills/`, each with `steps.md` and no `pixi run -e`. ← STEWRD-CAP-170
- STEWRD-REQ-45 (FR-45): `bmp`, which is no steward duty, shall find and install skills through the shared catalog engine, copying each into `.agents/skills/` and `.claude/skills/`. ← STEWRD-CAP-172

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-169 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

