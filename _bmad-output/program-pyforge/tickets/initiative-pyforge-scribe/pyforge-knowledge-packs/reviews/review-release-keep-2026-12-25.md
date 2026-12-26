# Review of release Keep

One fresh session read release Keep on 2026-12-25 at commit `b1929b74`: the earlier review's fixes, the wording they
changed against the four design documents, every Story of the release, the press release and naming study, and the
shared page's rules. It wrote none of them and changed nothing. It had no tool run and no web. Its findings follow as
it wrote them; what became of each comes first. Line numbers are those of that commit.

The hand-over file, `ready-to-build-pyforge-knowledge-packs-2026-12-25.md`, had no review before this one.

## What became of each

| Finding | Outcome |
|---|---|
| B1 | Fixed: pyforge-knowledge-packs:AD-9 and 56.3 say what `links` does with a plain file, with a link folder that is the skills root and with a link at a pack's name in `copy` mode |
| B2 | Fixed: the entry of R-02 names the golden tests, and 70.3 checks the rehearsal's record |
| S1, S2 | Fixed in 56.3, 58.2 and 62.1 |
| S3 | Fixed in 56.4, 70.1 and 70.3 |
| S4 | Fixed: the test design states a record's fields and the invariants in scope; 70.1 judges them |
| S5 | Fixed: the design system has a sixth last line, and 60.2 compares each green run that judges nothing |
| S6 to S9 | Fixed in the Stories they name, with the design system's sentences |
| N1 to N5 | Fixed |
| N6 | Fixed: the hand-over file says the `E12` answer comes first |
| N7 | Fixed: the hand-over file points at the page's seven lines |
| N8 | Put to the operator with the budget question |
| N9 | Fixed |
| Later releases | Deferred to their revisit, in the hand-over file |
| Page, level 1 line 1 | Open: the next approval records its commit |
| Page, level 1 lines 4 and 7 | Fixed, but for the exceptions, which the hand-over file names |
| Page, level 1 line 5 | Open: the operator's answers |
| Page, level 1 line 6 | Open: every Story whose wording moved now reads `refined: false`, and waits for the operator |
| Page, requirement lines | An exception, named in the hand-over file |

"Fixed" rests on the next review's reading.

## Findings

### Short names

- `K` = `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs`
- `T` = `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets`
- Spine = `K/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md`
- PRD = `K/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md`
- Design = `K/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md`
- Test design = `K/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md`

Story files, with `E` = `T/epic-pyforge-knowledge-packs-`. A Story's verify is line 24 unless another line is given.

| Story | File |
|---|---|
| 56.1 | `E...install-and-prepare-a-repository/tickets/story-the-config-is-the-registry-and-it-refuses-what-it-cannot-rea*.md` |
| 56.3 | `E...install-and-prepare-a-repository/tickets/story-a-harness-s-link-folder-is-proposed-from-a-dated-table-and-a.md` |
| 56.4 | `E...install-and-prepare-a-repository/tickets/story-the-release-workflow-builds-and-publishes-from-the-folder.md` |
| 57.2 | `E...hold-every-pack-to-one-standard/tickets/story-a-card-is-refused-for-what-the-specification-refuses-and-for.md` |
| 58.2, 58.3 | `E...lay-a-new-pack-from-one-command/tickets/story-new-refuses-*.md`, `story-init-with-a-tool-*.md` |
| 59.2 | `E...say-where-the-repository-holds-each-version/tickets/story-the-python-manifest-and-lock-readers-of-the-first-release.md` |
| 60.1 | `E...fail-when-the-repository-has-moved-past-a-pack/tickets/story-check-runs-the-standard-and-the-currency-join-over-the-repos.md` |
| 60.2, 60.5, 60.6 | `E...fail-when-the-repository-has-moved-past-a-pack/tickets/story-a-moved-pin-*.md`, `story-no-way-to-green-*.md`, `story-the-check-runs-on-a-pull-request-*.md` |
| 61.2, 61.3 | `E...refresh-a-pack-by-one-procedure/tickets/story-refresh-prints-*.md`, `story-a-person-refreshes-*.md` |
| 62.1, 62.3 | `E...teach-a-harness-to-use-the-product/tickets/story-the-product-s-skill-*.md`, `story-a-pack-is-seen-*.md` |
| 69.4, 69.5 | `E...prove-the-thin-path/tickets/story-thin-path-key-readers-*.md`, `story-thin-path-the-join-*.md` |
| 70.1, 70.2, 70.3 | `E...release-keep-passes-its-gates/tickets/story-release-keep-s-gates-*.md`, `story-the-wheel-is-rehearsed-*.md`, `story-release-keep-is-published.md` |

### 1. The last review's "Fixed" rows

`K/reviews/review-planning-2026-12-25.md:12-27`.

| Finding | Does the fix answer it? | What I read |
|---|---|---|
| 1, gate cannot exit 0 (line 14) | **Partly.** The files are named, later releases are excluded and R-13 has its evidence. A second way to the same deadlock remains (B2) | 70.1 line 24: "it reads the risks of release Keep alone" and "the entry of R-13 names the three records of Story 62.3"; Test design:236 names `gates/lines.toml`, `risks.toml`, `waivers.toml`, `records/` |
| 2, exit codes before 60.1 (line 15) | Yes | The library-call sentence is on the named Stories, 69.5 keeps its script, `--help` is in 60.1 |
| 3, 57.2 before 56.3 (line 16) | Yes | 57.2 `after: [1, "56.3"]` |
| 4, crash-passing clauses (line 17) | Yes for the eight Keep clauses the finding listed. Other clauses of the same kind remain (S9) | 69.2 "prints both item lines and the design system's last line and exits 2"; 69.4 "is read as `3.10` and nothing is imported"; 56.3 "`links` prints `link-broken` for it and exits 2"; 57.3 "exits 0 with no `retired-mark`"; 58.2 "which the test first sees made"; 61.2 "prints no line and exits 0"; 60.4 "bytes are equal before and after"; 70.1 "ends as it does outside the sandbox" |
| 5, questions not on 70.1 and 70.3 (line 18) | Yes | 70.3 line 36 asks all four; 70.1 `Unknown:` asks the time budget |
| 6, 70.2 sources not named (line 19) | **Yes, checked against this repository.** All six resolve | See the table under section 2 |
| 10, harness names (line 21) | Yes | Design:81 lists seven names; 56.3 refuses another with exit 2 |
| 13 to 17 (line 22) | Yes | Test design:257; PRFAQ lines 112-113, 315-316, 356-357; naming study lines 314-315; PRD:1056-1057 |
| 18, later rehearsals (line 23) | Yes | Test design:90 and Spine:864 name Stories 64.4, 67.3, 68.4 |
| 21, workflow step (line 25) | Yes | PRD:714; 60.6 "the workflow step written in the folder's `README.md`" |

### 2. The changed wording against the documents

**Links.** What 56.3 asks for each kind of entry, against pyforge-knowledge-packs:AD-9 (Spine:537-543):

| Entry | 56.3 | Spine | Agree? |
|---|---|---|---|
| Missing | made | made (`symlink` mode names it) | yes |
| Plain file, from a checkout without links | "repaired" | left and reported: it is neither a link nor a missing entry | **no (B1)** |
| Link to outside the skills root, at a pack's name | replaced by the link to the pack | `symlink`: replaced. `copy`: left | **no in `copy` mode (B1)** |
| Link to outside, at another name | left, `link-broken`, exit 2 | same (pyforge-knowledge-packs:AD-15, Spine:622-624) | yes |
| Marked folder of the same pack, `copy` | replaced | replaced | yes |
| Unmarked folder at a pack's name | left, `link-broken`, exit 2 | left, reported | yes |
| Folder of another name | not touched | not touched | yes |
| Link folder that resolves to the skills root | no clause | none is written | **not tested (B1)** |

**Gate files and record order.** 61.3 and 62.3 write under `gates/records/` and run before 70.1 (70.1 waits on both).
70.2 writes there after 70.1; see B2 and S4. `git check-ignore --no-index` does not ignore `gates/` files.

**The six sources of 70.2,** read in the real files:

| Reader and key | What the tree holds |
|---|---|
| `pixi-lock`, `conda-forge-pinning` | one version, `2026.09.25.23.22.04`; lock format 7 |
| `toml-key`, `feature.cfe-tasks.activation.env.CFE_CONDA_SMITHY_SPEC` | `conda-smithy==2026.12.22` (`pixi.toml:1124`); one `==` clause, so `equal` judges it (pyforge-knowledge-packs:AD-7) |
| `json-key`, `skills.bmad.ref` | `v7.3.0` |
| `toml-key`, `source[name=skf].ref` | `v14.2.0`, one row |
| `json-key`, `extraKnownMarketplaces.egm.source.ref` | a commit hash, compared as an exact string |
| `yaml-key`, `python_min[0]` | `'3.11'` |

The other document changes of commit `39809a82` that I read in its diff agree with each other.

### Blockers

#### B1. Story 56.3 contradicts pyforge-knowledge-packs:AD-9, and its remedy for a checkout without links fails

- Where: 56.3 line 24; Spine:537-549; PRD `E01` line 5 (the remedy is the `copy` setting); Design:191.
- What is wrong: 56.3 requires that "a checkout where links arrive as plain files is repaired". pyforge-knowledge-packs:AD-9 lets `symlink`
  mode replace "only a symbolic link or a missing entry" and `copy` mode "only a folder whose card names the same
  pack and carries the pack mark"; "Anything else it leaves, reports as `link-broken`". A plain file is neither. No
  rule says what makes a plain file safe to replace.
- Case 1: a Windows clone with `core.symlinks=false`. `.claude/skills/kedro-knowledge` is a small file holding
  `../../.agents/skills/kedro-knowledge`. A builder who follows pyforge-knowledge-packs:AD-9 fails the verify. A builder who follows the
  verify replaces any plain file, so a person's own note at that name is destroyed (R-04, INV-10).
- Case 2: the person then sets `links = "copy"`, as the product tells them. By pyforge-knowledge-packs:AD-9 `copy` mode leaves plain files
  and symbolic links, so every entry stays `link-broken` and the remedy never works.
- Case 3: `.claude/skills` is itself a link to `../.agents/skills`, with `copy`. The "entry" is the pack's own
  folder: it has the same name and the mark. 56.3 says such a folder is replaced. A builder who removes and then
  copies loses the pack. In `symlink` mode the same layout reads as "a folder of the repository's own" and exits 2.
  pyforge-knowledge-packs:AD-9 says nothing is written there, but no verify of 56.3 or 60.1 asserts it.
- Change: in pyforge-knowledge-packs:AD-9 and in 56.3 say: (a) a link folder that resolves to the skills root is skipped, `links` exits 0,
  `check` reports nothing for it, and every pack folder is byte-equal afterwards, in both modes; (b) in both modes a
  plain file whose whole text is a relative path that resolves to the pack's folder is replaced; any other plain file
  is left, `link-broken`, exit 2; (c) `copy` mode also replaces a symbolic link at a pack's name, unlinking it and
  never following it. Add one clause for each. Add the clause of (a) for `check` to 60.1.

#### B2. Story 70.1's gate waits on a record that Story 70.2 writes afterwards

- Where: 70.1 lines 18 and 24; Test design:59 (R-02) and :234-235; 70.2 `after: [1]` (that is, after 70.1).
- What is wrong: 70.1 copies "the test design's risk register" into `gates/risks.toml`, and "a risk is open while a
  test or a record that its entry names is missing or fails". The register's R-02 (score 6) names two things: golden
  answers on fixtures, and "rehearsal on this repository's own lock". The second is 70.2's record. The test design
  says "its test or its signed record"; the verify requires each that is named.
- Case: the builder copies R-02 as written. `pixi run gate` sees no rehearsal record, R-02 is open at score 6, the
  gate exits non-zero, and the pull request's check fails. 70.2 cannot start until 70.1 is done. Only an operator
  waiver breaks the circle. The handover file states the rule that this breaks: "A Story that writes a record a gate
  reads is ordered before the gate's Story."
- Change: in 70.1 say that the entry of R-02 names the golden tests alone, and check 70.2's record at 70.3. Or say
  that the gate has a second run before publication that adds the rehearsal record, and name it in 70.3.

### Should-fix

#### S1. No Story stops a writing command from writing outside the repository

- Where: Spine:620-624 (pyforge-knowledge-packs:AD-15); the verify lines of 56.1, 56.3, 58.2, 62.1; 60.5 tests `check`
  only, through the false-green row "Config path that leaves the repository".
- Case: `link-folders = ["../shared/skills"]`, or `skills-root = "../elsewhere"`. `links`, `new` and `skill` write
  outside the root. Every verify that names them passes. R-09 (score 6) is unmet on the write side.
- Change: add to 56.1 or 56.3: a `skills-root`, `link-folders` or `template` value that leaves the root, by `..` or
  through a link, exits 2 with `path-leaves-root` for `links`, `new` and `skill`, and a file-system watch shows no
  write. Add the sentence to the design's refusal table.

#### S2. `new --name` and `new --snapshot` are not held to a folder

- Where: 58.2 line 24; Spine:558-564 (the name is formed from the tool's name; a given `--name` has no rule);
  Design flag table (`--name`, `--snapshot FILE`).
- Case: `new kedro --name ../../docs/x` or `--snapshot ../../../AGENTS.md`. The pack or snapshot lands outside its
  folder. All of 58.2's clauses pass.
- Change: add: a `--name` that the specification's name rule does not accept, and a `--snapshot` that holds a path
  separator or `..`, exit 2 with the design's sentence, and nothing is written.

#### S3. The publication does not require a green gate on the released commit

- Where: 70.3 line 24; 70.2 line 24; 56.4 line 24. Compare the verify of the release Show and release Prove
  publication Stories, which require "the gate over lines and invariants passes" and "the lanes of Epic 70 are green
  on the release's commit".
- Case: 70.2 changes a fixture or a record, or a later merge moves `main`; the tag is made; the workflow runs
  whatever "the lanes" are and publishes. `--version` can answer with any version. No command ever reads 70.2's
  record. 56.4's verify also never checks that the workflow runs the lanes, uses the product's own environment or
  marks the release not latest (all three are in its description or pyforge-knowledge-packs:AD-14).
- Change: 70.3: "`pixi run gate` exits 0 and the lanes are green on the tagged commit, with the record of 70.2
  present; `--version` of the installed package prints the tag's version". 56.4: "the workflow file names the
  product's own environment, runs `pixi run gate` before the publish job and sets the release not latest".

#### S4. "A signed record a command checks" has no format and, for two records, no command

- Where: Test design:228-233 and :242; 70.1 lines 18 and 24; 61.3 line 24; 62.3 line 24; 70.2 line 24;
  Spine:674-685 (pyforge-knowledge-packs:AD-18).
- What is wrong:
  - No file says what a record's fields are called, or what "signed" means. Three Stories write records before the
    Story that reads them.
  - 70.1's description names "the check of signed records and the supply checks". Its verify has no clause for
    either: nothing fails a record with no commit or result, and nothing checks the sdist's contents or attestations.
  - 61.3 covers no numbered line, only `KNWPCK-CAP-6`, so no gate reads its record. 70.2's record is read by
    nothing, unless through R-02 (B2).
  - 62.3 asks for an pyforge-knowledge-packs:AD-18 evidence file but lists neither `harness`, `by` nor `level`, three of pyforge-knowledge-packs:AD-18's five keys.
  - "Every invariant in scope" is not defined. 70.1 writes `gates/lines.toml` itself, so it can leave out an
    invariant and pass. INV-3 and INV-11 belong to later releases, and the second half of INV-2 ("the estate's own
    use is an entry in its lock") cannot hold before a release exists.
- Change: define one frontmatter in the test design (`commit`, `date`, `by`, `result`, and the steps in the body; a
  harness record adds pyforge-knowledge-packs:AD-18's keys). Say in 70.1: a record with a field missing or `result` not `pass` fails the
  gate, shown with a fixture; the records of 61.3 and 62.3 must exist; one supply clause. List the invariants in
  scope: 1, 2 (first half), 4 to 10, 12 to 18.

#### S5. Green runs that judged nothing are untested, and one line says more than was checked

- Where: Test design:135-144; Design:109-116; 60.2 line 24; 60.5 line 24; Spine:494-505.
- What is wrong:
  - "Green that judges nothing, by design" requires a test that compares the last line whole. 60.5 builds only the
    false-green set and 60.2 only the design's five forms. No verify names this table.
  - For no packs and no skills root the test design expects `check: no pin was judged`. That is none of the five
    forms.
  - `--only currency` on a pack whose pins are all `held = false` judges nothing, and `no-held-pin` belongs to the
    standard half, so it exits 0.
  - With an accepted known gap the run exits 0 and prints "all versions agree" while one version differs.
- Case: a builder prints `check: 0 pins judged, all versions agree. 1 note. Exit 0.` Every verify passes.
- Change: in the design, the form "no pin was judged" for every run with a zero count, and a form for a green run
  with gaps (for example "5 pins judged, 1 difference accepted"). In 60.2: one fixture for each green-by-design row
  and each of these two, comparing the whole last line.

#### S6. `refresh` of a name that is no pack can read as "nothing moved"

- Where: 61.2 line 24; Spine pyforge-knowledge-packs:AD-12 (Spine:576-586); Design:221-243 (no row).
- Case: `refresh kedro-knowlege` prints nothing and exits 0. A person concludes nothing moved. The same for a pin
  whose package is not found in the lock. The line's format is never compared.
- Change: a refusal sentence and exit 2 for an unknown pack; a clause for a pin that cannot be read
  (`pin-not-found`, exit 2); compare each printed line whole with the design's form; `config-missing`, exit 2.

#### S7. Story 62.1's verify misses most of what `skill` does

- Where: 62.1 line 24; Spine:588-595 (pyforge-knowledge-packs:AD-13); PRD:746-747 (`E07`, Delivers).
- What is wrong: no clause says that `skill` lays the skill into the skills root with an entry in each link folder,
  that a second run lays it again, or what happens to a folder of that name that the product did not lay. The four
  things the skill must tell (when to lay a pack, how to fill one, how to read a red check, how to refresh) are not
  numbered lines, so 70.1 cannot catch their absence.
- Case: a `SKILL.md` that names no command passes "every command it names is one the installed product has".
- Change: add those clauses; assert that the skill names at least `new`, `check`, `refresh` and `page refresh`;
  refuse a folder of that name whose `metadata` holds no release.

#### S8. Nothing requires the `text-pattern` reader

- Where: 69.4 lines 18 and 24; PRD `E04` line 6.
- What is wrong: the description includes `text-pattern`. The verify asks golden answers "for each of the five kinds
  of source", and none of the estate's five is a text file. 59.2 does not cover it either. 70.1 accepts any test
  that names `E04-L06`.
- Change: in 69.4: golden answers for each of `toml-key`, `json-key`, `yaml-key` and `text-pattern`, and a pattern
  on a file over the bound.

#### S9. Clauses that a crash or a stub passes, or that name no result

| Story | Clause | Change |
|---|---|---|
| 58.3 | "The files of `init kedro` and of `init` then `new kedro` are the same." Two runs that both crash after writing the config give the same files | both exit 0, and the pack's four files exist |
| 60.6 | "a local hook runs `check`". A hook whose `check` crashes has run it | the hook exits 0 on the right fixture and 1 after the version moves |
| 56.1 | the refusals are `config-invalid` with no exit; a named missing file "tries nothing else" with no code | exit 2 and the code |
| 69.5 | "a pin in a record and not in the rows, and the other way round, is a finding" | `pin-not-in-registry`, `pin-not-in-record`, exit 1 |
| 57.2 | "nothing found in a pack is executed or imported" | name the fixture and what shows nothing ran |
| 59.2 | "each reader runs in the sandbox with no network and no process" | each ends as it does outside (70.1's words) |

### Notes

- N1. 69.5's trial runs the first Join question of Spine:868-878 and not the second (a pin with no environment on the
  real lock is `pin-ambiguous`); fixtures cover it only. "Red after each is moved" must also say that a floor pin is
  moved above its record: `requires-pixi` is `>=0.85.0` and the record `0.87.0`.
- N2. 59.2 uses the sandbox that 56.2 first builds, and does not wait on 56.2. Serial order hides it. Add
  `"56.2"` to `after`.
- N3. 57.2 needs "the specification's reference validator". Spine:823 says "Not pinned yet". Name the package and
  version in the Story. It is a test-only dependency; ruling 32 speaks of what the product depends on.
- N4. No Story asserts design lines 410-419 "`--help` of each command names every flag it takes and its exit codes";
  60.1 asserts the command list of the top level only. `config-missing` has one fixture, though pyforge-knowledge-packs:AD-4
  (Spine:270-273) requires it of five commands.
- N5. The design has no sentence for an unknown page name (57.1), an unknown pack (61.2) or a foreign folder at the
  skill's name (62.1). The `link-broken` sentence says "not this pack's link or copy" also for an entry that belongs
  to no pack.
- N6. 70.3's question about `E12` lines 1 and 3 can add Stories after the gate. The handover file has all open
  questions answered before building; the ticket (lines 192-195) and 70.3 say they block publication. Answer it
  before 69.1.
- N7. `K/ready-to-build-pyforge-knowledge-packs-2026-12-25.md:18` says "Building starts when the operator has approved the
  wording of the 34 Stories and the open questions below that stop a Story are answered." That is two of the shared
  page's seven lines. Point at the page's seven instead. No review has read this file.
- N8. 70.1's 5-second budget: on this machine PyYAML took about 2.5 s for this repository's `pixi.lock` with the
  pure loader and about 0.35 s with the C loader. A runner without the C loader is at risk.
- N9. PRFAQ: I found nothing that contradicts a later ruling. Naming study, lines 316-317: "Before any name is used,
  someone must search trademark registers". Ruling 34 moved the search to before first release and lets building
  start. Change "used" to "published".

### Findings that touch only later releases

- Show: Design:231, `pages` with no `pages-folder` says the next step only, not what happened or why.
- Prove: Design:233, `prove` with no `proofs-file` says the next step only.

### The shared page's rules

`docs/how-to/plan-and-build-a-pyforge-product.md`. Its lines 54-55 say that the wording of the Level 1 lines is the
lead session's reading and awaits the operator's word.

#### When building may start, Level 1

| Rule (page line) | Verdict | Evidence, and the change |
|---|---|---|
| 1. Scope frozen (63) | **Not met** | Each Keep epic names the release, and no Keep Story was added after ruling 30. But ruling 30 (`docs/dreams/pyforge-knowledge-packs.md:217-222`) names no commit. Change: record the commit with the next approval |
| 2. Documents cover the release and have reviews (64) | Met once this review is saved | Seven review files with outcomes. The wording changed by `39809a82` had no review before this one. Save these findings in `K/reviews/` with what became of each |
| 3. Gates, rehearsal, publication Stories (65) | Met | 70.1, 70.2, 70.3 |
| 4. Check, failing test, waits (66) | **Not met** | 70.2's record is checked by no command and 61.3's is read by none (S4); 59.2 does not wait on 56.2 (N2). Exception to name: 61.3, 62.3, 70.2 and 70.3 are a person's acts and show no failing test |
| 5. Nothing blocked, no open question, unknowns name who answers (67) | **Not met** | No blocked Story or result, and each `Unknown:` names who answers. Open questions at `initiative-pyforge-scribe.md:191-195` stop 70.1 and 70.3. Change: get the answers, above all the budget and `E12`, and take them out of the tickets |
| 6. Approved, and again when wording changes (68) | **Not met** | 21 of 34 Stories read `refined: false` (56.2, 56.3, 56.4, 57.2, 57.3, 57.4, 57.5, 58.2, 59.1, 60.1, 60.2, 60.4, 60.6, 61.2, 62.3, 69.1, 69.2, 69.4, 69.5, 70.1, 70.2). **61.3 and 70.3 were reworded since `46ff6e62` and still read `refined: true`.** Change: set both to `false`, then approve all 23 with the fixes above, and record the commit |
| 7. Page and pattern followed, exceptions named (69) | **Not met** | The rows below. No exception is named anywhere I read |

#### Review rules

| Rule (page line) | Verdict | Evidence, and the change |
|---|---|---|
| Review before approval, by a session that wrote none (110) | Met for this round | Approval must come after the fixes |
| Concrete cases (111) | Met | |
| Save findings with what became of each; second round (112-113) | Not yet for this round | Save this file's findings in `K/reviews/` |
| Say what no review has read (114) | Met in the older files; not for the handover file | Say in the next review file that `ready-to-build-pyforge-knowledge-packs-2026-12-25.md` had no review before this one |

#### Design rules

| Rule (page line) | Verdict | Evidence, and the change |
|---|---|---|
| A refusal says what, why, next (118) | **Not met** | No sentence for S1, S2, S6, N5 |
| Claim nothing unchecked (119) | **Not met** | S5: "all versions agree" with a gap, and the zero-judged run |
| No colour alone; WCAG 2.2 AA (120) | Met | Text output, `NO_COLOR` in 69.2; Keep ships no web page |
| A number carries its unit (121) | Met | `card-over-limit` and `limits-in-force` carry units |
| Testing with people is a table (122) | Met | Design:397-408. No Story runs it; the rule does not require one |

#### Test rules

| Rule (page line) | Verdict | Evidence, and the change |
|---|---|---|
| Lanes from installed packages (126-127) | Met | 69.1: a lane fails when a module was loaded from the source folder |
| Tests name line or invariant; gate finds each (128-129) | Met with a gap | 70.1; "in scope" undefined (S4) |
| Gate is a command or a record a command checks (130-131) | **Not met** | S3, S4 |
| Waivers; no open risk 9 (132) | Met | 70.1 |
| Every way to green without judging has a failing test (133) | **Not met** | S5, S6 |
| Every refusal before the first write (134) | **Not met for new cases** | Met for `init`, `new` and `--harness`. S1, S2, and `skill` over a foreign folder (S7) |
| No fixed-time sleep (135) | Met as written | No Story asks for one; no gate clause would catch one |
| A new test is shown failing (135) | Met, with one exception to name | 30 Stories carry the "Red first" sentence; 61.3, 62.3, 70.2, 70.3 do not |

#### Ticket rules

| Rule (page line) | Verdict | Evidence, and the change |
|---|---|---|
| Requirement line points "as the PRD states it" (141) | **Not met** | `initiative-pyforge-scribe.md:122-134` restate. Change through `bmad-agent-po`, or name the exception (the ledger's `heading` fields repeat the same words). Epic invariant lines meet it |
| No prediction of which test fails first (142) | Met | One fixed sentence |
| A Story owes all that governs its line (143-144) | **Not met** | 69.4 (S8), 62.1 (S7), 56.3 (B1) |
| Product ids not `<PREFIX>-REQ-<n>` (145) | Met | `E04-L06` form |
| Detector suite run after tickets (146) | Not checked | I ran no detector |
| Memlog decision wording final (147) | Met | I found no removed line in the pyforge-knowledge-packs memlogs |
| Sinking trial is the first epic; all wait on it (151-152) | Met | Epic 69 is listed first; every other Keep Story reaches 69.5 through `after` |
| Order by what each Story uses (153-154) | **Not met** | B2; N2 |
| Gates, rehearsal, publication on the board (155) | Met | |
| First Story of each later release asks about the revisit (156) | Met | 63.1, 65.1, 68.1 |
| Exact exit and code; a crash proves nothing (157-158) | **Not met** | S9 |
| A person, account or session means `hitl` and `unknown` (159) | Met but for 70.1 | 70.1 is `hitl: false` and its `Unknown:` waits on the operator. Change: answer it first and delete it |
| Host trials by hand; no test reads outside the folder (160) | Met | 69.3 to 69.5, 70.2 |
| Host adoption takes the checks' names, no logic (161-162) | Does not apply to Keep | |

#### Release rules

| Rule (page line) | Verdict | Evidence, and the change |
|---|---|---|
| One ordinary workflow per product (169) | Met | pyforge-knowledge-packs:AD-14, 56.4 |
| Own publisher environment (170-171) | Met in the decision, unverified | Add the clause of S3 to 56.4 |
| Exact tag patterns; fail on mismatch (172) | Met | 56.4 line 24 |
| Release not marked latest (173) | Met | 70.3 line 24 |
| conda-forge recipe from PyPI, on ask (174-175) | Met | pyforge-knowledge-packs:AD-14; not part of Keep |
| No pre-commit hook served from the folder (176) | Met | 60.6 uses a local hook |

#### The pattern for products (`docs/dreams/pyforge-steward.md`, from line 13425)

| Rule | Verdict | Evidence |
|---|---|---|
| Own folder under `src/domains/`, own manifest, lock, tests, licence | Met in plan | pyforge-knowledge-packs:AD-1; 69.1 |
| Imports and reads nothing outside | Met in plan | 69.1's wheel scan; INV-1 |
| Six-capital prefix registered first | Met | `KNWPCK`, `docs/foundry/capability-id-map.yaml:129-135` |
| Release builds the folder; others install the package | Met | 56.4; INV-2 |
| Spec unit under a station | Met | scribe's ticket |
| Tag `<package>-YYYY.M.D` | Met | pyforge-knowledge-packs:AD-14; 56.4 |
| Public source here until cutover; folder moves as it is | Met | Nothing contrary |
| The Dream cites the pattern | Met | `docs/dreams/pyforge-knowledge-packs.md` ruling 11 and line 287 |
| Stories carry `flag-exempt: standalone-product` | Met | All 34 |
| Ledger rows have their mode-rule paragraph | Met | `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/foundry-capability-ledger/modes.md:246-252` |
| `pyforge-` prefix on package, folder, tag | Met | |
| Import name outside `pyforge`; command no sub-command (agreed, not ruled) | Met | `pyforge_knowledge_packs`, `pyforge-knowledge-packs` |

### What I did not check

- I ran no test, detector, `tickets.py`, board, `pr-preflight` or build. Nothing of the product exists.
- No web: not the PyPI name, the validator's availability, the vendors' skill folders or any harness.
- I read the parts of the PRD, spine, design and test design that the findings cite or that `39809a82` changed, not
  each document end to end.
- The research digests: searched only.
- The older review files: their outcome sections and headers, not every finding again.
- Later-release Stories: only the publication verify lines and the first Story of each release.
- Whether an estate detector objects to the new folder or its workflows.
- How `marshal factory dispatch` treats a verify clause that needs the pull request's own checks (69.1, 70.1).

### Count

- Blockers: 2 (B1, B2). Separately, Level 1 line 6 is unmet, so by the page building may not start yet.
- Should-fix: 9 (S1 to S9).
- Notes: 9 (N1 to N9).
- Later releases only: 2.
- Shared page: Level 1 lines 1, 4, 5, 6 and 7 are not met; 3 is met; 2 is met once this review is saved.
- "Fixed" rows of the last review: 10 rows read; 9 answer their findings and the row for finding 1 answers it in
  part.
