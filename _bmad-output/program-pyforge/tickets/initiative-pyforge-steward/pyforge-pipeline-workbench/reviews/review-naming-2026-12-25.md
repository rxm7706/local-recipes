# Review of the naming study for release Run, 2026-12-25

A session that wrote none of it read the document at commit `27dd1fb4` and changed nothing. Its question: can release Run
(`E22`, `E16`, `E01`, `E19` and the trials epic) be built on it without being misled? The outcomes were read against the
change that carries rulings 110 to 113, which came after the review.

Result: 1 Blocker, 1 Major, 8 Minor. All ten are fixed. Two things stay to be done by the operator, and neither holds a build
Story.

## What was read

- `naming-pyforge-pipeline-workbench.md`, all of it.
- `docs/dreams/pyforge-pipeline-workbench.md`: the seed note, rulings 5, 65 to 71, 90, 100, 108 and 109, the constraints, open question 2 and
  the entries of the log on the name. The other rulings were searched for the name alone.
- The PRD's INV-21 and its row on the name; steward's Dream, the entry of 2026-12-25 on the prefix; the rules for planning a
  product, on the name and the trademark search.

Not read: the other planning documents. No registry, trademark register, domain or app store was looked at: the lookups are
taken as the Dream and the study record them.

## Findings

| Finding | Severity | What was wrong | Outcome |
|---|---|---|---|
| F-NM-01 | Blocker | The study said that the trademark search is due before the first code. Ruling 70 had moved it. | Fixed: it is due before release Run publishes anything (rulings 70 and 111), and no build Story waits for it. |
| F-NM-02 | Major | Two bold picks at the top of the two rounds are names that the operator turned down. | Fixed: both read as that round's pick, superseded and not chosen, with a link to the name that was ruled. |
| F-NM-03 | Minor | One sentence reads like a partial trademark check that nothing records. | Fixed: the sentence is gone, here and in the PRD's INV-21. |
| F-NM-04 | Minor | Three words are called free with no listing behind the claim. | Fixed: the claim is gone. |
| F-NM-05 | Minor | The study says that two options were offered; the Dream gives no count. | Fixed. |
| F-NM-06 | Minor | The operator's words are paraphrased as three requests. | Fixed: the two sentences are quoted as the Dream has them, and the study's reading is marked as its own. |
| F-NM-07 | Minor | The list of rulings on the name stops at 68. | Fixed: it has 70, 71, 90, 110 and 111, with the import names of both packages. |
| F-NM-08 | Minor | Folder, tag and command stand as labels of an option and are not written out. | Fixed: all three are written out. |
| F-NM-09 | Minor | The client package's name stands under what is still to check, though it is ruled. | Fixed: the name is ruled (71), and what is left is its lookup in the registries. That is due before a later release goes to a package index; release Run goes to none (110). |
| F-NM-10 | Minor | The name is not held against the constraint on marks of others. | Fixed: a point says that the name contains none of Kedro's marks and that the search looks at the whole name and at the word PyForge. |

## Still to do

- The trademark search, by the operator, before release Run publishes anything (rulings 70 and 111).
- The written name review of INV-21, by a person, before the first public package (ruling 100).

Story 178.16 asks for a signed record of each and publishes nothing without them.
