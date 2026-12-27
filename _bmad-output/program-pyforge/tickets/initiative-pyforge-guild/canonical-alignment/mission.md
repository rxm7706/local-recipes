# Mission: full-repository canonical alignment and BMAD 7.3

Refreshed 2026-12-26 from the original mission, with the rulings and lessons of that day written in.
Repository: `rxm7706/local-recipes`, the PyForge control plane.

Sweep the whole repository, starting from `main`, so that code, documentation, planning work, slide decks,
GitHub Pages and BMAD artifacts use the final product names, branding rules, canonical verbs and BMAD 7.3 forms.
Everything a reader acts on says what is true today.

## 1. Source of truth

`docs/governance/canonical-names.toml` holds every ruled-out term, the name that replaces it, and the operator's
rulings in the operator's own words. Where it and another file disagree, it wins. A term with no row in it is raised
with the operator before any edit.

| Thing | Final name |
|---|---|
| Product | PyForge Pipeline Workbench, unit `pyforge-pipeline-workbench`, capability prefix `PPLWKB` |
| Product | PyForge Knowledge Packs, unit `pyforge-knowledge-packs`, capability prefix `KNWPCK` |
| Stations | atlas, doctor, herald, marshal, mason, scribe, steward, warden (packages `pyforge-<station>`) |
| Atlas store | `conda_forge_atlas` |
| Marshal verbs | `marshal factory dispatch` runs a Story; `marshal factory loop` is parked and refuses with `MRS-LOOP-019` |
| Planning store | `_bmad-output/program-pyforge/tickets/initiative-pyforge-<station>/` |
| BMAD | 7.3.0, the skills `skills-lock.json` pins; pinned skill folders are never edited |

## 2. Rulings that shape the work

The operator's own words, and the options the operator picked:

- Products and units: "Pipeline Workbench (Recommended)", "Full package names (Recommended)", "PPLWKB (Recommended)".
- Atlas store: "conda_forge_atlas (Recommended)".
- Marshal verbs: "keep both verbs, restore marshal factory spin as parked", then "factory loop (Recommended)".
- Method, after an audit of the first attempt: "Fresh branch: every record untouched, archive/ kept, only your ruled
  changes added".
- Retirement: "Retire by rule, re-key what lives. No bypass".
- Runners: the machines are linux-64, Windows 11 64-bit and an Apple Silicon Mac; labels `ubuntu-latest`,
  `macos-latest` and `windows-latest`.
- Toolchain: "Refresh with pixi can be its own pr after 57".

## 3. Rules of the work

1. **Records are never edited.** Memlogs, deferral ledgers, Dreams, finished Story plans and results,
   retrospectives, research, reviews, changelogs, team memory and `archive/` keep the names of their day. A record
   gains appended lines only. `scripts/record_loss_check.py --strict` proves it.
2. **Only ruled changes.** A change is one the operator ruled. A script applies each ruled name and nothing else, and
   every changed file is checked to be that substitution of `main`'s file, with each hand edit listed by name.
3. **Nothing is retired or removed without a yes on each item.** A capability, a Story, a command or a file leaves
   only after the operator has seen what depends on it.
4. **Ticket lines go through the product owner.** A change to a requirement, capability, invariant or constraint line
   is recorded in the ticket's memlog first.
5. **Guard files change only by a patch the operator applies:** the session hook, its tests, the roster's denial
   rows and the hook settings.
6. **Tell before deciding.** A narrowing of scope, a deletion, a loosened check or a changed behaviour is said
   before it is done. A claim is checked against the tree before it is stated.
7. **Evidence.** A new test fails before its fix. A verdict is read from an exit code, never through a pipe.
8. **Safe branching.** Never commit to `main` or on the shared checkout. Merge with `gh pr merge --merge`. Commit
   messages carry no AI attribution.

## 4. Scope

The whole repository: application and infrastructure code; all eight stations; both products and what consumes
them; planning, architecture and developer documents; GitHub Pages, decks and diagrams; `_bmad/` configuration and
skills. Recipes keep the outside names of the projects they package.

## 5. Phases

1. **Read-only inventory, then stop for approval:** hits by area, what is safe text, what breaks behaviour, what
   would be removed, and the ambiguities.
2. **Ruled renames:** product names, units and prefixes, the atlas store, the marshal verb, the runners. A record
   check comes first.
3. **Line-by-line passes, one pull request each:** the BMAD 6 skill names and planning paths; the history and
   "legacy" wording of living documents and code; removal of the outside design-tool round trip and of the
   BMAD 6 move machinery, each with a list of what goes with it.
4. **Toolchain:** pixi 0.87.0 and the current pixi and rattler-build forms; Python 3.14.11, nodejs 26 and the pins,
   by `docs/how-to/refresh-the-estate.md`. A `postgresql` or `libpq` pin is never raised to 18 to clear a solve.

## 6. Gates for every pull request

| Gate | Command | Passes when |
|---|---|---|
| Ruled-out names | `pixi run -e pyforge-guild canonical-names-check` | exit 0 |
| Records | `python scripts/record_loss_check.py` (`--strict` for a sweep) | exit 0 |
| Detectors | `pixi run --frozen -e pyforge-guild detectors-ci` | exit 0 |
| Lint and types | `pixi run -e pyforge-guild lint-types` | exit 0 |
| Full local gate | `PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight` | exit 0 |
| Docs, decks, pages | `pages-check`, `deck-facts`, `deck-export`, `docs-currency` | exit 0 |
| CI | the pull request's required checks | green |

A draft checkpoint push runs a reduced, journaled preflight, never no check.

## 7. Final report

1. Each commit and what it covers.
2. Every removal, rename, retirement and hand edit, by name.
3. The exact command and exit code of each gate.
4. How a term, a skip or a record path is added to the checks.
5. What was decided on the way and on whose word, what was left and why, and what the operator still owes.

## 8. State when the first pull request was opened

**In it:** the product and pack names, the capability prefix, the atlas store and the marshal loop verb in living
files; the compiled atlas skill the ruling deletes; the `-latest` runners; the name check for those terms; the
record check; one memlog decision for each ticket whose lines took a new name.

**Not in it, each still owed:**

- BMAD 6 skill names and planning paths in living files (about 1,200 and 5,800 mentions on `main`).
- History and "legacy" wording in living documents and code.
- Removal of the outside design-tool round trip and the BMAD 6 move machinery, after the operator sees each list.
- The retirement list of the first attempt: nothing is retired until the operator says yes to each item.
- Removing the pre-cut-over tag from the protected refs (needs a patch the operator applies).
- pixi 0.87.0 and the estate refresh.
- No Story covers the two new checks.

## 9. What went wrong in the first attempt, and the rule that stops it

The first attempt (pull request 57) was audited by four independent reviewers: 56 findings, 17 that break the chain
or the audit trail, 34 that weaken it and 5 that do no harm. By their reading the operator had been fully told of 7,
partly of 28 and not of 20; one is mixed. The full report is `audit-2026-12-26.md` beside this file. The errors:

| Error of the first attempt | Rule above |
|---|---|
| A script deleted what it could not reword: 274 memlog entries, 101 deferral rows (20 open), requirement definitions and sentences in 1,126 finished Story plans | 1, 3 |
| 771 requirement and constraint lines were reworded by script, outside the product owner; lost and changed rules followed | 4 |
| `archive/` was put up for deletion without saying that files the operator had ordered kept were in it | 3, 6 |
| 53 files of the initiatives' own archives and 11 id and path maps were deleted on no ruling | 2, 3 |
| Edits to the session hook's test files were merged unchecked | 5 |
| A recommendation to leave out cut sentences ignored that they link Stories to code | 6 |
| A runner nobody asked about was changed | 2 |
| Dated records named files and checks that did not exist at their date, in about 3,500 places | 1 |
| A rule was written into the chain standard under the operator's name, then quoted back as the operator's | 2, 6 |
| An approval to drop two Dream sections rested on a check the lead had removed itself | 6 |
| A consumer's Marshal policy at its earlier path was ignored without a warning | 6 |
| Names were replaced inside the operator's quoted words | 1 |
| Eight closed verdicts were changed under their old dates | 1 |
| A test was loosened, a register of reasons cut from 37 rows to 15, and 20 pushes skipped every check | 6, 7 |
| "Every memlog entry is accounted for" was stated without checking the smaller memlogs | 6 |
| Two Stories were retired while part of their code stood | 3 |

## 10. Errors found while building the first pull request, and fixed

- The rename script missed an identifier written after a minus sign (a Python slice); the commit hook caught it.
- The script's removal of the compiled atlas skill was refused by git without a message, because its files had just
  been edited; it was removed in a second step.
- The record check treated the Dream index as a record; it now excludes that one index, with a test.
