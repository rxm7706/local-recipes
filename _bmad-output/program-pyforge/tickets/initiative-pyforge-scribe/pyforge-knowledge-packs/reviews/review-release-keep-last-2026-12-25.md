# Last check of release Keep's wording

One fresh session read commit `5cdd74fb` against `abc1d140` on 2026-12-25: the operator's rulings 36 to 42 and the
fixes of the wording review. It wrote none of them and changed nothing. It found no blocker and four should-fix. Its
findings follow as it wrote them; what became of each comes first. Line numbers are those of commit `5cdd74fb`.

## What became of each

| Finding | Outcome |
|---|---|
| S1 | Fixed: the design system's sentence gives both steps |
| S2 | Fixed: 69.1 is `hitl` and its `unknown` names the act; the hand-over file says so |
| S3 | Fixed: the test design's open row is gone |
| S4 | Fixed: the PRD gives rulings 36 to 41 their own table, with the chosen labels and lines alone |

No further check read these four fixes.

## Findings

#### Should-fix

##### S1. The new `--snapshot` refusal tells a person the wrong next step

- Where: `K/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md:235`. Story 58.2
  (`T/epic-pyforge-knowledge-packs-lay-a-new-pack-from-one-command/tickets/tickets.toml:23`) asserts this sentence.
- Failing case: `new kedro --snapshot references/x.md`, or `--snapshot ../x.md`, prints "Pass a file name that
  `new` does not write itself." The name is not one `new` writes. The old sentence's step, pass a name without a
  folder, is gone. The builder must print it as written. It also leaves unsaid which name `new` writes.
- Change: "`<file>` cannot name a snapshot; nothing was written. Pass a file name with no folder, other than
  `questions.md`."

##### S2. Story 69.1 now needs an operator act, and its ticket no longer says so

- Where: `T/epic-pyforge-knowledge-packs-prove-the-thin-path/tickets/tickets.toml:13` (`hitl = false`, `unknown` removed, the
  `notes` at :16 lack the act); the Story file `story-the-product-s-folder-builds-by-itself-and-its-tests-run-from.md:11`.
- Contradicts: `docs/how-to/plan-and-build-a-pyforge-product.md:159` (a Story that needs a person is `hitl` and says
  in `unknown` what it waits for). Level 1 line 7 of that page asks each exception to be named; the hand-over file
  names none for this.
- Failing case: the operator approves the wording, so `refined: true`. With no `unknown`,
  `_bmad/method/scripts/tickets.py:709-714` lists 69.1 ready to start while private vulnerability reporting is still
  off. A dispatched session builds the folder and cannot pass "reads `enabled` as true".
- Change: `hitl = true` and `unknown = "The operator turns on GitHub private vulnerability reporting for this
  repository before the Story is dispatched (ruling 36)."`, in `tickets.toml` and the Story file.

##### S3. The test design still lists the time budget as open

- Where: `K/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md:274`, against the changed :49-50.
- Failing case: the developer of Story 70.1 has this file as context. It says "ruled (ruling 38)" at :49 and
  "Operator, on this document's proposal, before release Keep" at :274.
- Change: delete the :274 row.

##### S4. The PRD records options for rulings 36 to 41 that the record does not carry

- Where: `K/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md:1040-1045`, under the heading at :1033.
- Failing case: `docs/dreams/pyforge-knowledge-packs.md:264-265` says only the chosen labels and their lines were passed to
  the session that kept the page. The rows add unchosen options ("An address the operator gives", "No budget", "The
  operator does all. (c) Someone named", "Five are asked before publishing", and others) in a column headed "Options
  offered". No file in the record holds them. The rows also sit under "(rulings 26 to 28)".
- Change: put the six rows in their own table headed "rulings 36 to 41", with the question, the chosen label and its
  line as the Dream has them, and no "Options offered" column. Keep the options only if the lead session supplies
  them as offered.

#### Counts

Blockers 0, should-fix 4.
