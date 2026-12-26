# Review of release Keep's new wording

One fresh session read commit `abc1d140` against `b1929b74` on 2026-12-25: the wording that answered the review of
release Keep. It wrote none of it and changed nothing. It ran no test and had no web. Its findings follow as it wrote
them; what became of each comes first. `K`, `T`, Spine, Design and Test design are its short names for the product's
folder, scribe's ticket tree and the three documents. Line numbers are those of commit `abc1d140`.

## What became of each

| Finding | Outcome |
|---|---|
| B1 | Fixed: pyforge-knowledge-packs:AD-18 gives `level` its two values and `result` its two |
| B2 | Fixed: 60.2 keeps the forms that need no known gap, and 60.4 compares the line of an accepted gap |
| S1 | Fixed in 57.2 |
| S2 | Fixed in 62.1, in 58.1 and in pyforge-knowledge-packs:AD-13 |
| S3 | Fixed in 69.5 |
| N1 to N6 | Fixed in the design system, the test design, 58.2 and 60.1 |
| N7 | Answered: ruling 36 names the address, and 69.1 states it |
| N8 | Fixed: 70.1 adds `pixi run gate-release`, which fails without the rehearsal's record; 70.3 runs it |
| N9 | Deferred to the later releases' revisit, in the hand-over file |

"Fixed" rests on the next check's reading.

## Findings

### Blockers

#### B1. pyforge-knowledge-packs:AD-18 now says a record's `result` is `seen` or `measured`

- Where: Spine:682-683. Against Test design:240-241, Story 70.1 (`T/epic-pyforge-knowledge-packs-release-keep-passes-its-gates/tickets/tickets.toml:8`) and Story 62.3.
- Cause: `commit` and `result` were inserted between `level` and its bracket. The bracket "(`seen` or `measured`)" now describes `result`, and `level` has no values.
- Case: the developer of Story 62.3 follows pyforge-knowledge-packs:AD-18 and writes `result: seen`. The gate of Story 70.1 fails any record "with a `result` other than `pass`", so the three harness records fail and release Keep cannot pass its gate. The developer of Story 67.1 reads the same sentence for the evidence file's form.
- Change: "holds `harness`, `version`, `date`, `by`, `level` (`seen` or `measured`), `commit` and `result` (`pass` or `fail`)". Add: a file whose `result` is not `pass` raises no level.

#### B2. Story 60.2 needs known gaps, which Story 60.4 builds two Stories later

- Where: `T/epic-pyforge-knowledge-packs-fail-when-the-repository-has-moved-past-a-pack/tickets/tickets.toml:23` (60.2), `:53` (60.4), `:57` (60.4 is after 60.3, which is after 60.2).
- What: 60.2 now asks for all six last lines, one fixture for each row of the green-run table (row 5 is an accepted gap, Test design:146) "and one with an accepted gap". No Story before 60.4 matches a gap: the join of 69.5 has the six steps of pyforge-knowledge-packs:AD-8, which hold no gap, and 56.1 only reads the block.
- Case: at 60.2 a fixture with a gap still prints `pin-moved` and exits 1, so the sixth line cannot be produced. The developer either leaves 60.2 unfinished or builds 60.4's matching inside 60.2, after which 60.4's "a matched gap turns that sighting's finding into a note" passes before its change and its own red-first sentence rejects it.
- Change: in 60.2 ask for the five forms that need no gap and for rows 1 to 4. Move the sixth form and the accepted-gap fixture, compared as a whole line, to 60.4, which names no last line today.

### Should-fix

#### S1. Story 57.2's marker clause is passed by a crash

- Where: `T/epic-pyforge-knowledge-packs-hold-every-pack-to-one-standard/tickets/tickets.toml:23`.
- Case: "a fixture pack holding a file that would write a marker file if it were run or imported leaves no marker". A standard that raises on this fixture, or never reads it, leaves no marker and passes. No exit is named. This is the second half of the last review's S9.
- Change: "a fixture pack with such a file at its root exits 0 and leaves no marker". Keep the file out of `references/`, where Story 57.3 makes a file with no record exit 2.

#### S2. Story 62.1: the new `skill` clauses pass a `skill` that does nothing on a second run or destroys a person's folder

- Where: `T/epic-pyforge-knowledge-packs-teach-a-harness-to-use-the-product/tickets/tickets.toml:8`.
- Case 1: a second run that does nothing and exits 0 passes "a second run lays it again from the installed release", because the folder already equals the release.
- Case 2: `.claude/skills/pyforge-knowledge-packs/` is a person's own folder and the skills root holds none. "lays the folder under the skills root with an entry in each link folder" allows it to be replaced. The refusal clause speaks of "a folder of that name" without saying that link folders count, and no fixture puts one there (risk R-04; pyforge-knowledge-packs:AD-9 "No other file is overwritten").
- Case 3: `.claude/skills` is a link to `../.agents/skills`, with `links = "copy"`. "an entry in each link folder" contradicts pyforge-knowledge-packs:AD-9 "none is written". A builder who removes the entry and copies it anew removes the laid skill. Only 56.3 and 60.1 test this layout; `new` and `skill` also write entries and do not.
- Change: "a second run after the laid `SKILL.md` was changed restores the package's bytes; a folder of that name with no release, in the skills root or in a link folder, is left, `skill` exits 2 with the sentence and writes nothing anywhere; a link folder that resolves to the skills root gets no entry and the skill's folder is byte-equal to the package's". Add the last clause's counterpart for `new` to 58.1 or 58.2.

#### S3. Story 69.5's pass criterion lost an "and"

- Where: `T/epic-pyforge-knowledge-packs-prove-the-thin-path/tickets/tickets.toml:71`; the same sentence in the Story file, line 24.
- Case: "The trial passes when the join is green on the five pins as they stand red after each is moved in a copy and `pin-ambiguous` for that pin". As written it reads as green on pins that "stand red". The sentence decides whether the thin path goes to the operator.
- Change: "green on the five pins as they stand, red after each is moved in a copy, and `pin-ambiguous` for that pin".

### Notes

- N1. Design:120-123. "A run that judges versions and finds no pin to judge takes the third form" does not say "and exits 0". With every pin block without a reader (`pin-unmapped`, exit 1) a builder can print "no pin was judged". "A run that exits 0 while a known gap holds takes the second form" also covers `--only standard` with a gap row, which the fourth form and Test design's table give to "form only". One draft plus one pack with every pin `held = false` has two reasons and no rule. Change: scope both sentences to "a run that judges versions and exits 0", and say which reason wins.
- N2. Test design:137 says the runs in the table "judge no pin"; the new row at :146 judges pins. Change the heading sentence or move the row.
- N3. Design:234. The refusal for `--name` says "at most 64 lower-case letters, digits and hyphens". `--name a--b` or `--name -x` meets that and is still refused (the rule in `K/research/t4-harness-loading.md:19` also bars a leading, trailing or double hyphen). Name those in the sentence.
- N4. Story 58.2: `--snapshot questions.md` has no separator and no `..`, so it passes the new rule. `new` then writes the snapshot and the questions file to one path. Refuse the names `new` itself lays in `references/`.
- N5. Design:195. `links` now leaves a person's plain file as `link-broken`, but the next step says "if it is a folder of your own, move it". Say "a file or folder of your own".
- N6. Story 60.1: "a link folder that resolves to the skills root gives no item" names no exit; a crash gives no item. Add "and `check` exits 0".
- N7. Story 69.1 "`SECURITY.md` names the report address that the operator gave": once the `unknown` is answered and removed, no file a developer reads holds the address. Say that the answer is written into the Story. The ticket lists its other blocking operator questions as "Open question" lines and not this one.
- N8. Story 70.3: the record of 70.2 is checked for presence by a person only. The release workflow's `pixi run gate` judges a record it finds and requires only those of 61.3 and 62.3, so a tag pushed early publishes. This is what the last review asked (its S3); a release-only step that fails without the record would close it.
- N9. The rehearsal records of the later releases (Stories 64.4, 67.3, 68.4) name neither `by` nor `result`. The gate of 70.1 fails such a record once it stands in `gates/records/`. Add a row to the hand-over file's "Waits for a later release".

### What I checked and found sound

- pyforge-knowledge-packs:AD-9's link rules agree with Story 56.3, Story 60.1 and the design system's `link-broken` row, but for S2 and N5.
- No place still counts five last lines.
- The record fields agree across the test design and Stories 61.3, 62.3, 70.1, 70.2 and 70.3, but for B1.
- Story 70.1's gate waits on nothing written after it; 59.2's new wait on 56.2 and 56.4's workflow clause make no cycle.
- `tickets.toml` and the Story files agree in description, verify and `after` for every Story of the product. No Story whose wording changed since `46ff6e62` reads `refined: true`.
- The outcome table: every "Fixed" row is fixed, but for S4 (the fields clash in pyforge-knowledge-packs:AD-18, B1), S5 (the gap fixture cannot run at 60.2, B2) and S9 (57.2, S1).

### What I did not check

- Nothing was run: no test, detector, `tickets.py` or board. The product does not exist.
- No web: not that `skills-ref` 0.1.1 is on PyPI or accepts what a card rule allows, nor GitHub's private-reporting setting.
- The operator's option lines added to the Dream were not compared with the session transcript.
- The unchanged parts of the PRD, spine, design system and test design beyond what the changed lines depend on.
- Whether `marshal factory dispatch` runs a Story that carries an `unknown`.

### Counts

Blockers 2, should-fix 3, notes 9.
