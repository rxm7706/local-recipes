---
id: 10
type: story
title: "Windows can check out every tracked name"
parent: epic-one-checkout-works-on-windows-macos-and-linux
covers: [STEWRD-CAP-217, STEWRD-REQ-90]
after: []
refined: true
hitl: false
risk: high
flag:
  key: pyforge.steward.gate.checkout_portability_check
  provider: openfeature-file
  default: {production: on, staging: on, dev: on}
  scope: global
  fallback: "the Windows-names check does not run; the eighteen colon names stay as they were before this Story"
  cleanup: permanent, no cleanup clock (decision 1 of 2026-12-29)
context: ["docs/dreams/pyforge-steward.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-one-checkout-works-on-windows-macos-and-linux/epic-one-checkout-works-on-windows-macos-and-linux.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md", "docs/reference/story-spec-flag-block.md", "scripts/gate_flags.toml"]
surface: ["_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/oracle-map/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/oracle-map.md", "src/shared/packages/pyforge-steward/src/pyforge/steward/**", "src/shared/packages/pyforge-steward/tests/**", "scripts/**", "tests/scripts/**", "tests/**", "pixi.toml", "pixi.lock", "environment.yaml", "docs/how-to/pixi-tasks.md", "docs/reference/**", ".pre-commit-config.yaml", "scripts/precommit_config_check.py", ".github/workflows/test-windows.yml", ".github/workflows/bmad-recipes.yml", "src/platform/config/flags.json", "src/platform/config/flag-overlays.json", "src/platform/tests/test_openfeature_file_flags.py", "src/shared/packages/pyforge-core/tests/unit/test_flags.py", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/contract.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/contract/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/marshal-policy.toml"]
---

# Windows can check out every tracked name

## Description

Eighteen tracked files under the steward oracle map hold a colon in the file name. Windows cannot check those names out. Git on Windows then needs `core.protectNTFS false` before a sparse checkout can proceed.

This Story renames those eighteen files so a Windows checkout can write them. The capability id inside each file stays `spec-…:CAP-n`. The path helper that writes those files uses the same names. A Windows-names check refuses the next tracked name that holds a colon.

Stories 211.1 to 211.9 stay unbuilt. Story 211.2 later extends the same check with its other rules.

## Requirements

- **STEWRD-REQ-90 — rename:** WHEN this Story finishes, each of the eighteen tracked oracle-map files whose name holds a colon shall use a name Windows can hold.
- **STEWRD-REQ-90 — ids stay:** WHEN those files are renamed, the capability id inside each file shall stay the colon form.
- **STEWRD-REQ-90 — helper:** WHEN the oracle path helper writes a per-capability file, the file name shall hold no colon.
- **STEWRD-REQ-90 — Windows names:** IF a part of a tracked path holds a colon, THEN `checkout-portability-check` shall exit 1 and name that path.
- **STEWRD-REQ-90 — clean tree:** WHEN the eighteen names are gone, `checkout-portability-check` shall exit 0 on this Story's Windows-names rule.
- **STEWRD-REQ-90 — cannot judge:** IF git's index cannot be read, THEN `checkout-portability-check` shall exit 2.
- **STEWRD-REQ-90 — Windows checkout:** WHEN a full checkout of this Story's branch runs on Windows, git shall write every tracked path.
- **STEWRD-REQ-90 — flag on:** WHILE `pyforge.steward.gate.checkout_portability_check` is on, the Windows-names check shall run.
- **STEWRD-REQ-90 — flag off:** WHILE that switch is off, the Windows-names check shall skip, record the skip and exit 0.

## Invariants & Boundaries

- The eighteen names live under `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/oracle-map/`.
- A colon in a file name becomes `__`. The id inside the file keeps its colon.
- Contract files already replace a colon with a hyphen. This Story does not rename those files.
- `core.longpaths` stays unless a later Story proves it unused.
- After the rename, `core.protectNTFS false` leaves the Windows workflows that needed it for colon names.
- This Story does not build Stories 211.1 to 211.9.
- This Story does not ship STEWRD-CAP-217.
- Standard library only for the check, so a Windows runner can run it with no extra environment.
- A high-risk extra check: the pull request links one full Windows checkout of the branch.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| old names | the check on the tree before the rename | exit 1; all eighteen paths named | `tests/scripts/test_checkout_portability_check.py` |
| rename | the eighteen files after `git mv` | no tracked oracle-map name holds a colon; each file's `id` still holds a colon | the same test file |
| helper | `oracle_decision_path` for `spec-pyforge-unifying-strategy:UNIFY-CAP-15` | the path's file name holds no colon | `src/shared/packages/pyforge-steward/tests/unit/test_shared_registries.py` |
| clean tree | the repository after the rename | exit 0 | `pixi run -e pyforge-guild checkout-portability-check` |
| cannot judge | no repository | exit 2 | `tests/scripts/test_checkout_portability_check.py` |
| flag on | the switch on; a planted colon name | exit 1 and the path named | `tests/scripts/test_checkout_portability_check.py` |
| flag off | the switch off; the same planted name | skip recorded; exit 0 | `tests/scripts/test_checkout_portability_check.py` |
| Windows checkout | a full checkout of the branch on `windows-latest` | every tracked path written | the linked workflow run |
| flag keys | the new gate key in the registry and the flag tree | both states named | `src/shared/packages/pyforge-core/tests/unit/test_flags.py` and `src/platform/tests/test_openfeature_file_flags.py` |

Verify: the Windows-names check exits 1 on the old names and names all eighteen; after the rename it exits 0; a full Windows checkout of the branch succeeds

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-one-checkout-works-on-windows-macos-and-linux/epic-one-checkout-works-on-windows-macos-and-linux.md, Requirements
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md, STEWRD-CAP-217
- dream — docs/dreams/pyforge-steward.md, 2027-01-01 and 2027-01-02
- later guard — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-one-checkout-works-on-windows-macos-and-linux/tickets/story-a-guard-refuses-what-one-of-the-three-systems-cannot-hold.md

## Notes

- Decision: 2027-01-02 — operator: 'ok then lets go with that order -- first lets Pull 211.10 before four-at-once. Windows still cannot check out the 18 names.'
- Decision: 2027-01-02 — operator approved the Story 211.10 wording: 'approved go ahead'.
- Assumption: renaming `:` to `__` keeps each capability id unique. Confirm at build if two ids would collide after the change.
