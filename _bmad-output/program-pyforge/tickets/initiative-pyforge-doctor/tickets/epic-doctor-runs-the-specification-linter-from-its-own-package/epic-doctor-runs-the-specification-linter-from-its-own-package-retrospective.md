---
epic: epic-doctor-runs-the-specification-linter-from-its-own-package
date: '2026-12-24'
created: '2026-12-23'
updated: '2026-12-24'
verdict: accepted-with-open-items
criteria: declared
headless: true
---

# Retrospective: doctor Epic 87, Doctor runs the specification linter from its own package

This replaces the retrospective of 2026-12-23, written while Story 87.1 read `in-review`.

## Epic summary

- Tickets: one Story, 87.1, `done` (`tickets.py status` on the epic folder: total 1, done 1). No `built` row and no pending ticket.
- Criteria: declared, the epic file's `## Requirements` (DOCTOR-CAP-114, DOCTOR-REQ-43) and `## Done when`.
- Commits: `6b1a9241` (the Story), merged by `506a2822` (pull request 12); `fca047e5` marks it `done`.
- Review: the plan's `## Review` records an independent session's pass on 2026-12-23.
- Read against the tree: `sources/spec_lint.py:85` takes the packaged linter; `bmad_spec_lint/` holds `spec_lint.py`, `frontmatter.py` and upstream's `LICENSE`; `tests/unit/test_sources_store.py` holds both files to their v7.2.1 digests; `_bmad/method/scripts/spec_lint.py` is absent; no ticket's `context:` names the old path (the archived copies were not read).
- Sources checked: the epic file; the Story file and plan; the companion's DOCTOR-CAP-114 section; the Dream entry of 2026-12-22; the initiative memlog lines; the files above. No suite and no detector was run.

## Environment improvements

Ranked. Each is proposed; none is applied in this run.

1. **Automated check: a gate that cannot measure fails the merge bar.** The blocking CI steps run `spec-lint` and `ticket-trace` with `--fail-unevaluable`; in the `detectors-ci` row the same missing report stays a warning (`docs/how-to/run-and-understand-detectors.md:45` and `:46`). `AGENTS.md` makes the local `detectors-ci` the merge bar and says a CI tick is not evidence, so a linter that disappears passes the bar that counts. Proposed: the gate sources' `detectors-ci` rows carry `--fail-unevaluable` too.
2. **Automated check: an upgrade lists what the estate's checks read from the folder it replaces.** That v7.3.0 ships no linter and deletes the installed copy was found in steward's rehearsal of the apply (the Dream entry of 2026-12-22), after the gates had been wired to that path. Proposed: the upgrade duty's plan step names each path under `_bmad/` that a Doctor source or a ticket's `context:` reads and is missing from the target version.
3. **Automated check: a capability's marker follows its Story to `done`.** DOCTOR-CAP-114's marker in `docs/foundry/capability-id-map.yaml` still reads `(ready 2026-12-22)`; Story 87.1 is `done` and the ledger's note says so.
4. **Brief: a Story's plan records each check its verify line names.** Story 87.1's verify asks that `ticket-trace` exit 0 and its plan lists `detectors-ci` to run. The Result records the two doctor suites and neither of these. DOCTOR-CAP-114 also says the linter's findings are those given before the move; no before and after is recorded, though the byte-for-byte digest holds the rules.

No line of `AGENTS.md` was found stale by this epic's work, and none is proposed for it.

## Optional code follow-ups

- The packaged linter reads a ticket's status from a plan only, so a Story that is `done` only in a result file is still linted (the plan's Result and Review). Doctor Epic 88 (Story 88.2, `backlog`) carries it.

## Verdict

`accepted-with-open-items`. Story 87.1 is `done` and reviewed, DOCTOR-CAP-114's module, source and context clauses hold in the tree, and both requirement copies in the epic file match the initiative ticket's lines.

A closure check has to weigh:

- **`Done when` rests on DOCTOR-CAP-114's success text**, whose last clause, the same findings as before the move, is not borne out by a recorded count (item 4). It does not name DOCTOR-REQ-43, which reads true at `sources/spec_lint.py:85`.
- **`ticket-trace` and `spec-lint` were not run here.** The check should run both and read the exit codes.
- **DOCTOR-CAP-106** (doctor Epics 83 and 84) still says the source runs upstream's `spec_lint.py`. This epic made it a held copy, and no ticket rewrites that line.
- **Result files.** The open follow-up above is Epic 88's and not a condition of this epic, whose boundary leaves the linter's rules unchanged.
- **The epic file has no `status` key.**

## Assumptions

- The scope is the epic alone; Epic 88 was read only for what it carries.
- "Byte for byte v7.2.1" rests on the digest test; upstream's files were not read, as no network was used.
- The EGM drift stage of the skill applies to `pyforge-marshal` only and was skipped.
