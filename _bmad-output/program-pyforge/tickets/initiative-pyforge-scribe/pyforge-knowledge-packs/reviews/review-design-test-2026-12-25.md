# Review of the design system and the test design, version 1.0.0 of each

One fresh session read both on 2026-12-25 as committed at `35a6566a`. It changed no file, ran no test and used no web
tool. Its findings follow as it wrote them: 4 blockers, 19 should-fix and 8 notes. `UX` is the design system, `TD` the
test design, `SPINE` the spine.

Version 1.1.0 of each document, with spine 1.3.0, answers them. The last section says how. No session has read those
versions.

UX = `ux-system-pyforge-knowledge-packs.md`, TD = `test-design-pyforge-knowledge-packs.md`, SPINE = the spine, PRD = the PRD. SPINE and PRD line numbers are those of commit `35a6566a` (spine 1.2.1, PRD 1.4.2).

## Findings: Blockers

1. One misspelt value in a list of places passes in silence. `TD:31,97`, `SPINE:405-408,423-424`.
   pyforge-knowledge-packs:AD-7 matches "one of the listed strings"; pyforge-knowledge-packs:AD-6 refuses only zero sightings. So `environments = ["cfe", "pyforge-atlsa"]` judges `cfe`, never the other, and can exit 0.
   Fix: every listed place value must match a sighting, else cannot-judge; add that fixture to the false-green set.
2. The second half of pyforge-knowledge-packs:E02 line 4 is in no document. `PRD:614-615`, `SPINE:348`, `UX:167`.
   PRD: "at least one of its pins shall be one that the repository holds". With every pin `held = false`, the run prints `pin-not-held` notes and exits 0 with "the versions judged agree".
   Fix: a code and sentence in SPINE and UX, and a false-green row in TD.
3. The ruled harness sightings are no release gate. `TD:169`, `PRD:738-740`.
   TD: "Before release Keep: the built-package lane, the matrix and the rehearsal by hand have run." pyforge-knowledge-packs:E07 and rulings 18 and 24 also need Claude Code, Cursor and Antigravity seen. TD names "a watched session" only as a risk mitigation (`TD:69`), and `TD:152` puts a real sighting under Prove.
   Fix: add the three watched sessions, each on a person's ask, as a Keep gate.
4. The repository's own refresh page is lost. `UX:133-134`, `PRD:362-366`, `SPINE:283,566`.
   UX gives Next as `page refresh` always, and neither UX nor TD mentions `refresh-page`. pyforge-knowledge-packs:INV-8: the product's page "unless the repository's settings name another". `UX:24` tells a builder to follow UX.
   Fix: Next is the configured path when `refresh-page` is set; add a fixture.

## Findings: Should-fix

### Test design

5. A wrong expected result. `TD:96`: "Name misspelt in the registry | 2, `pin-not-found`".
   A misspelt pin `name` gives 1, `pin-not-in-registry` and `pin-not-in-record` (pyforge-knowledge-packs:AD-8 step 4; the spine review's pin walk (ix) agrees). A misspelt key path gives `path-not-found`.
   Fix: say which field is misspelt, and give one row for each.
6. A wrong expected result. `TD:107`: known gap, second version appears, "1, the second is judged".
   For a pin with no place, two versions are `pin-ambiguous`, exit 2, and the gap is "neither matched nor closed" (`SPINE:425,484-491`).
   Fix: name places in that fixture; add the no-place row with exit 2.
7. The false-green set is not every way, though `TD:31` says each needs a test. `TD:92-109`.
   Missing, among others: `pin-unmapped`, `value-not-text`, `rule-not-for-kind`, `no-lower-bound`, `version-not-compared`, `value-not-read`, `path-not-found`, unknown config key, `path-leaves-root`, and a no-place pin with one versioned and one versionless sighting (SPINE does not say what happens to the second).
   Fix: add the rows.
8. No test of the JSON output; TD never says "JSON". `PRD:702-703`, `SPINE:503-504`.
   "the text and the JSON of one run hold the same items". The other rules of `UX:295-304` (`--help`, `NO_COLOR`, ASCII, last line) are absent too.
   Fix: add rows for them.
9. Decisions and checks with no test. `TD:113-145`.
   pyforge-knowledge-packs:AD-4 root and config search order (`--root`, `--config`, the environment variable, `.agents/`); pyforge-knowledge-packs:AD-2 "exactly those two requirements" (`SPINE:239`); pyforge-knowledge-packs:AD-10 name refusals; pyforge-knowledge-packs:E01 lines 3 and 4; pyforge-knowledge-packs:E06 "Done when" (red to green with the page alone, `PRD:717-718`) and its page contents.
   Fix: add them.
10. Two supply gates are missing. `TD:161-170,177`.
    The spine's gates list "the sdist's contents listed and read, the attestations made". TD has neither and says only "the supply checks".
    Fix: name each gate.
11. A test that cannot pass. `TD:67`: "Both run on every fixture; a difference fails".
    The standard is stricter by design (`allowed-tools`, 400 characters, 150 lines), so the validator accepts fixtures the standard refuses.
    Fix: one direction only, as pyforge-knowledge-packs:AD-5 has it.
12. "no clock" is false. `TD:35,159-160`.
    `new` writes `captured`, the day of the run (`SPINE:714`), yet fixture output "is the whole text, compared exactly".
    Fix: name a clock seam or mask the field.
13. Counts and priorities disagree. `TD:116,144`.
    pyforge-knowledge-packs:E02 has 15 P0 scenarios; the 15 pack-form codes' failing fixtures alone fill them, before any passing fixture, pyforge-knowledge-packs:INV-16 or pyforge-knowledge-packs:INV-17. pyforge-knowledge-packs:INV-17 is in that P0 set and is P1 in the invariant table.
    Fix: recount; give pyforge-knowledge-packs:INV-17 one priority.

### Design system

14. `init TOOL` can refuse with a flag it does not take. `UX:79-80,214`.
    "`<tool>` gives no usable name; pass `--name`." Only `new` has `--name`.
    Fix: give `init` the flags of `new`, or point to `new`.
15. Many sentences cannot be filled from a finding. `UX:131-192`, `SPINE:465-466`.
    A finding holds code, level, pack, snapshot, pin, recorded, held, where, next. Sentences need `<lookup>`, `<places found>`, several versions, `<rule>`, `<specifier>`, `<n>`, `<why>`, `<reason>`, `<since>` and more; the JSON has no keys for them.
    Fix: name a detail field per code in the spine's finding, or drop the values.
16. The line format fits only pack items. `UX:93,120,297`.
    `config-missing`, `too-many-packs`, `limits-in-force`, `no-packs`, `skill-older` have no pack; notes have no `Next:`. `<why>` and `<reason>` can hold line breaks (YAML errors do), against "one item to a line".
    Fix: give the repository-wide form and say that line breaks are flattened.
17. A false sentence for the card limits. `UX:163`, `SPINE:332-335`, `PRD:628-629`.
    "the card breaks the Agent Skills specification" would report the product's own 400-character and 150-line limits.
    Fix: a second sentence for the product's limits.
18. The green last line can claim what was not done. `UX:103`.
    "the versions judged agree" also prints with `--only standard`, with drafts only, and with no packs.
    Fix: print the count judged, and a form for none.
19. `--version` is not designed. `UX:72-73`, `PRD:595`, `SPINE:231-232`.
    "`--version` stands alone" against "Every command shall answer `--version` with the release and the contract versions"; the spine adds the config schema.
    Fix: give the output.
20. Two exit rules are wrong or open. `UX:64,208,216`, `SPINE:525-527`.
    "A refusal writes nothing" lists "cannot link", but `new` has by then written the folder and the block. `links` exits "0, 2" while it reports `link-broken`, a finding.
    Fix: take "cannot link" out of refusals; say what `links` exits when it leaves a broken entry.
21. `prove --grade` would be refused. `UX:82,215` against `PRD:344-347`, `SPINE:249`.
    The flag table and refusal require `--ask` for `prove`; grading "needs no ask".
    Fix: say "`prove` with a pack".
22. Outputs, flags and refusals are missing. `UX:63-70,206-216`.
    No `refresh` line (pin, both versions, changes page, `PRD:722-723`). No code for a `pages --check` mismatch, though exit 1 needs a finding. No `pages-folder` refusal (`SPINE:282`). No `--origin` for `adopt` (`SPINE:669`, `PRD:878`). No "not used here" or group (`PRD:784`). No `publish-snapshots`.
    Fix: add them.
23. Not every known gap is listed. `UX:200`, `PRD:701`, `SPINE:490-491`.
    The `known-gap` sentence has no place for a statement gap's statement, and a gap of a pin that cannot be judged prints no line. Ruling 27 now says the list is printed on every run.
    Fix: a sentence for each case, with `reason` and `since` in the JSON.
24. The page rules contradict each other. `UX:248-255`.
    "no date" against a record table with `captured`. A comment line followed by "the card, as written" moves its frontmatter off the top, and its `references/` links do not resolve in the pages folder.
    Fix: say "no date of generation"; say how the card's head and links are written.

## Findings: Notes

- The Dream, PRD (1.5.0) and spine (1.2.2) changed on disk, uncommitted, during this review. Ruling 26 asks Stories for all thirteen epics now; `TD:23` plans pyforge-knowledge-packs:E08 to pyforge-knowledge-packs:E13 in outline only.
- `TD:131,136`: a sandbox run that "ends as it does outside" passes a dependency that tries the network and swallows the error.
- `TD:177`: "No lane ... uses the network", but a clean-environment install must fetch PyYAML and `packaging`.
- `TD:128-145`: invariants at P1 or P2 can be waived or shipped failing; pyforge-knowledge-packs:INV-3 at Isolation level does not show "starts no process".
- `UX:220-240`: the JSON level string for `CANNOT` is not given; only `check` has a JSON document.
- `UX:96-98`: two items of one pin have no tie-break; text trims places to three, so say the JSON holds all.
- `UX:134`: `(<places>)` is empty for key and pattern readers; say what prints.
- `SPINE:482`: a misspelt `skills-root` with no `[[pack]]` block is `no-packs`, exit 0; TD has no row.

## Findings: Checked and found true

- The 52 codes of SPINE and UX are the same set, and the finding, cannot and note levels match (script).
- TD epic columns are 69, 77, 33, 11, total 190; every risk score is P times I; all 18 invariants have a row.
- Relative links, anchors and source paths resolve; no capability id, prefix, epic ticket or Story is minted; no bare AD, FR or NFR; both files are ASCII.
- `pixi.lock` is 4.1 MB; "seven format versions" matches T2; `--operator-ask` is the live probe's flag; SPINE and PRD state no time budget.
- `pin-moved`, `floor-passed` and the example carry the seven parts of pyforge-knowledge-packs:INV-8, for the product's own page only (blocker 4).

## Findings: Not read or not run

- No pixi, uv, test or web command. The parse times (`TD:46`) were not measured.
- PRD lines 1-170, 231-269 and 896-1021, T1, T3 to T5, the press release and the naming study were not read in full.

## What became of each finding

| Finding | Answer |
|---|---|
| 1 | Fixed. Every value a pin lists must match a sighting, else the pin cannot be judged (spine, places) |
| 2 | Fixed. New code `no-held-pin`, a finding, in the spine, the design system and the false-green set |
| 3 | Fixed. The three watched sessions are a level and a Keep gate |
| 4 | Fixed. "Next" names the repository's `refresh-page` where set |
| 5 to 7 | Fixed. The false-green set is rewritten, one row for each way |
| 8, 9 | Fixed. Tests added for the JSON, the output rules, the config search order, the two dependencies, the names, `E01` lines 3 and 4 and `E06` |
| 10 | Fixed. Each supply gate is named |
| 11 | Fixed. The validator must accept what the standard accepts, one direction |
| 12 | Fixed. `captured` is masked |
| 13 | Fixed. Counts redone; INV-17 is P0 in both places |
| 14 | Fixed. `init` with a tool takes the flags of `new` |
| 15 | Fixed. A finding carries `detail`, and the JSON with it |
| 16 | Fixed. A second line form for repository items; line breaks flattened |
| 17 | Fixed. New code `card-over-limit` |
| 18 | Fixed. Five forms of the last line |
| 19 | Fixed. `--version` prints one line, given |
| 20 | Fixed. "Cannot link" is no refusal; `links` exits 0 or 2 |
| 21 | Fixed. Only `prove` with a pack needs `--ask` |
| 22 | Fixed. The `refresh` line, `page-stale`, the `pages` refusal, `--origin`, "not used here", groups, `publish-snapshots` |
| 23 | Fixed. Every gap row is printed by every run (ruling 27) |
| 24 | Fixed. "No date of generation"; how the card's head and links are written |
| Notes | Fixed: later releases by epic; a sandbox attempt fails the gate; the install step may fetch; recorded calls for INV-3; the JSON level names; ordering and places; a set `skills-root` that is missing |
