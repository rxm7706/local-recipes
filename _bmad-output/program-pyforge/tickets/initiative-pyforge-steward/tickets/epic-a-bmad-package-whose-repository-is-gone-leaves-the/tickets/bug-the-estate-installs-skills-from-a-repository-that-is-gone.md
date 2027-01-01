---
id: 1
type: bug
title: "the estate installs skills from a repository that is gone"
parent: epic-a-bmad-package-whose-repository-is-gone-leaves-the
covers: [STEWRD-CAP-40, STEWRD-CAP-191]
context: [docs/dreams/pyforge-steward.md, docs/governance/bmad-module-set.toml, recipes/bmad-suite/suite-members.yaml]
after: []
refined: true
hitl: false
risk: medium
severity: P2
surface: ["skills-lock.json", "docs/governance/bmad-module-set.toml", "_bmad/custom/config.toml", ".agents/skills/**", ".claude/skills/**", ".devin/skills/**", "recipes/bmad-*/**", "src/shared/packages/pyforge-steward/**", "src/shared/packages/pyforge-doctor/**", "src/shared/packages/pyforge-herald/**", "src/shared/packages/pyforge-warden/**", "src/shared/packages/pyforge-scribe/**", "src/shared/packages/pyforge-marshal/**", "docs/**", "scripts/v6_planning_path_baseline.toml"]
---

# the estate installs skills from a repository that is gone

## Description

`skills-lock.json` installs ten `bmad-os-*` skills from `bmad-code-org/bmad-utility-skills`, which answers 404. The suite's
list, steward's roster and five recipes also name packages whose repository is archived or gone. Nobody can install or build
them again, and the operator wants them out of the suite.

Six station personas route work to the ten skills, so a partial removal would send an agent to a skill that is not there.

## Reproduction

At `e53bac80e`, from the repository root:

- `git ls-remote https://github.com/bmad-code-org/bmad-utility-skills` prints `remote: Repository not found.` and exits 128.
- `grep -c 'bmad-code-org/bmad-utility-skills' skills-lock.json` prints 10.
- Expected: every source the lock names can be fetched.

## Cause Hypothesis

Upstream deleted the repository after the estate pinned a commit of it. The pin protects the content and not the source.

## Acceptance Criteria

- **BUG-01 — Sources:** The module set and `skills-lock.json` shall name no archived or missing repository.
- **BUG-02 — Folders:** The three skill folders shall hold none of the ten skills.
- **BUG-03 — Suite:** The suite's list shall name none of the seven packages.
- **BUG-04 — Roster:** Steward's roster, the adoption register and the suite's build order shall name none of the seven.
- **BUG-05 — Instructions:** No live persona, skill, configuration file or reference page shall send a reader to one of the ten
  skills.
- **BUG-06 — Recipes:** The repository shall hold no recipe for the five packages that hold only packaging files.
- **BUG-07 — Kept members:** The suite's six active members shall stay as they are.
- **BUG-08 — Regression tests:** WHEN the test suite runs, a test shall fail if the lock or the roster names one of the six
  repositories again.
- **BUG-09 — No-change proof:** IF the reproduction passes on current code, THEN the implementer shall record proof in
  `bug-the-estate-installs-skills-from-a-repository-that-is-gone-result.md` without editing this file (superseding `BUG-01` to `BUG-08`).

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-a-bmad-package-whose-repository-is-gone-leaves-the/epic-a-bmad-package-whose-repository-is-gone-leaves-the.md
- dream — docs/dreams/pyforge-steward.md, 2027-01-01
- register — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/adoption-register.md

## Notes

- Decision: 2027-01-01, operator: "we should stop using the repositories that have been archived or gone -- we dont need to install them anymore - we should remove them from the suite so that its no longer part of our suite".
- Dated history keeps the names: Dreams, memlogs, closed tickets, changelogs, dated snapshots and the warden test corpus.
