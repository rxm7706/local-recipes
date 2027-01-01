---
title: "the estate installs skills from a repository that is gone"
ticket: 1
status: built
baseline_revision: "e53bac80e"
---

# 249.1 result

STEWRD-CAP-40 and STEWRD-CAP-191. Minted 2027-01-01 on the operator's ask of that date (the steward Dream's entry).

`T` is `src/shared/packages/pyforge-steward/tests/unit/test_gone_upstreams_stay_out.py`.

## Fix

The locked Skills CLI removed the ten `bmad-os-*` skills. The suite's list, steward's roster and the suite's build order lose
seven packages, and five recipe folders go. Every persona, test and page that routed work to them says what is true now.

## Acceptance

| Criterion | Evidence |
|---|---|
| BUG-01 | `docs/governance/bmad-module-set.toml` and `skills-lock.json` name none of the six repositories: `T::test_no_source_the_estate_installs_from_is_gone`. `skill-lock-check` exits 0. |
| BUG-02 | `T::test_every_bmad_os_skill_on_disk_is_the_estates_own` reads `.agents/skills/`, `.claude/skills/` and `.devin/skills/`; only `bmad-os-docs-audit`, the estate's own, is left. |
| BUG-03 | `recipes/bmad-suite/suite-members.yaml`: `T::test_the_suite_lists_no_package_whose_repository_is_gone`. |
| BUG-04 | `suite.py` holds eight rows: `T::test_the_roster_probes_no_repository_that_is_gone`. `adoption-register.md` § 4 holds two rows, and `build_bmad_suite.py` builds none of the seven. |
| BUG-05 | The personas of doctor, herald, marshal, scribe, steward and warden, `bmad-os-docs-audit`, `docs/_STYLE_GUIDE.md` and warden's `contract.md`. Dated history keeps the names. |
| BUG-06 | `recipes/bmad-builder`, `bmad-method-wds-expansion`, `bmad-dashboard-extension`, `bmad-module-template` and `bmad-utility-skills` are deleted. |
| BUG-07 | `test_suite_roster_keeps_eight_rows_and_six_are_active` holds the six active members; `recipes/bmad-suite/recipe.yaml` is unchanged. |
| BUG-08 | On a copy of `e53bac80e`, five of the seven cases of `T` fail. The two that pass there are the suite recipe, which never named the seven, and the test of the name matcher. |
| BUG-09 | Not used: the reproduction failed on the baseline. |

## Left for the operator

- `recipes/bmad-dashboard` and `recipes/mybmad-dashboard` stay. They hold the estate's own launcher code.
- The host keeps its `mybmad` tile, its schema and its settings (`DW-steward-173-2-2`).
- STEWRD-CAP-118 and STEWRD-CAP-124 to STEWRD-CAP-126 still name the template, the dashboards or their skills. No capability
  line changed here.

## Not replaced

Nothing installed does what the changelog, social post, GitHub triage, translation review or web bundle skills did.
`bmad-code-review` and `debugging-and-error-recovery` cover most of the PR review and the root-cause skills.
