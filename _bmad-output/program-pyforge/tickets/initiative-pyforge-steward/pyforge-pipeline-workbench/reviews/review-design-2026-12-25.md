# Review of the design for release Run, 2026-12-25

A session that wrote none of it read the document at commit `27dd1fb4` and changed nothing. Its question: can release Run
(`E22`, `E16`, `E01`, `E19` and the trials epic) be built on it without being misled? The outcomes were read against the
change that carries rulings 110 to 113, which came after the review.

Result: no Blocker, 7 Major, 9 Minor. All sixteen are fixed in design 1.5.0. Seven of the fixes hold a choice that no ruling
gives. Each is marked *proposed* in the text, and four stand with who decides under *What someone must decide*.

## What was read

- `DESIGN.md`, `EXPERIENCE.md` and `ux-system-pyforge-pipeline-workbench.md`, all of them; the rendered page was searched.
- `docs/dreams/pyforge-pipeline-workbench.md`: rulings 1 to 109, constraints, open questions and log. The rules for planning a product.
- The PRD: the bar for the interface, `E22`, `E01`, `E16`, `E19`, `E02` and `E03`. The spine: `pyforge-pipeline-workbench:AD-4`,
  `pyforge-pipeline-workbench:AD-15`, `pyforge-pipeline-workbench:AD-18`, `pyforge-pipeline-workbench:AD-43`, `pyforge-pipeline-workbench:AD-44`, `pyforge-pipeline-workbench:AD-59` and *Before the
  first run*.
- Every Story of Epics 175 to 178, and those of the trials epic on signing in and registering by command.
- The text of the sketches of set-up, sign-in, projects, access, settings, health, the run form, the receipt and a dataset.
  The contrast ratios were worked out again from the tokens and match; every link, anchor and sketch state resolves.

Not read: `watch.html`, `compare.html`, `components.html` and the states not named above. No sketch was drawn in a browser, so no
look, layout or keyboard behaviour was checked.

## Findings

| Finding | Severity | What was wrong | Outcome |
|---|---|---|---|
| F-UX-01 | Major | The run form is one design for `E01` and `E03`, and nothing says what it holds while no value may be given. | Fixed: the form of release Run and its words, under *Fill in a typed form* (proposed). |
| F-UX-02 | Major | Datasets, Access and Settings are tabs of a page that comes with `E03`, and nothing says how a person gets there before. | Fixed: a small page of a project at `/p/churn/`, with the tabs that work, Runs first (proposed; the designer confirms it when the sketch is redrawn, ruling 46). Story 177.5 begins it, and the notes of 176.3 follow it. |
| F-UX-03 | Major | The list of datasets holds only what runs wrote, so an input that must be uploaded cannot be reached. | Fixed: the list holds every dataset that the catalog keeps as a file or outside the store, and the empty page offers "Import a file". |
| F-UX-04 | Major | Only a reported run has marks, while INV-24 and `pyforge-pipeline-workbench:AD-18` ask for them on every run. | Fixed: marks on every page of a run. The note on the conflict in Epic 176 is closed. |
| F-UX-05 | Major | Two rows of the receipt need `E07`, in release Repeat, and have no words until then. | Fixed: the words of both rows until `E07`. |
| F-UX-06 | Major | Sign-in has no rule to build from: no kind of second factor, no step that sets it up, no words. | Fixed: a paragraph on signing in until `E05` (proposed). The kind of second factor is a row for the architect with the operator, and stops no Story. |
| F-UX-07 | Major | The administration page of 176.16 has no words for the environments, and no way in. | Fixed in the row *Administration*. |
| F-UX-08 | Minor | No document says where a project's name comes from. | Fixed (proposed): the last part of its directory or address, with a number where that is taken. The designer, with the architect, confirms it. |
| F-UX-09 | Minor | Settings leave out hosts and folders, and limits stand in two places. | Fixed in both places. |
| F-UX-10 | Minor | Six states of release Run have no words. | Fixed: *Words that release Run also needs*. |
| F-UX-11 | Minor | What a reported run lacks differs from `E16`, line 7. | Fixed: no cancel, no log, no isolation. |
| F-UX-12 | Minor | "Pruned" speaks of rows and of a rule; release Run keeps files, and an owner orders each prune. | Fixed. |
| F-UX-13 | Minor | A run that could not start offers an act that no Story builds. | Fixed: "Change and run". |
| F-UX-14 | Minor | A sign-in about to end must warn, and no Story builds that. | Fixed: a sign-in lasts 24 hours in release Run (`pyforge-pipeline-workbench:AD-43`), and WCAG asks for a warning only below 20, so none is built (proposed; the architect confirms the length). |
| F-UX-15 | Minor | The set-up row promises a sample run that no Story builds. | Fixed: set-up ends at the empty list of projects. |
| F-UX-16 | Minor | The rendered page is older than ruling 109. | Fixed by one sentence in the page. The whole page was rendered again from version 1.5.0 on 2026-12-26. |

Added after the review: beside "Import a file" stands the warning of ruling 112, that no personal data may be put in. Its words
are proposed.

Not raised, and left as it is: the design has no words for the installer or the command line. The Stories carry them, each
with a reason and one next act.
