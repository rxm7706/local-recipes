---
id: 1
type: story
title: "the estate's list names the packs, and a lane starts when a pack can go stale"
parent: epic-the-estate-knows-the-knowledge-packs
covers: [STEWRD-CAP-216, STEWRD-REQ-89]
after: []
refined: true
hitl: false
risk: medium
flag-exempt: no-new-user-surface   # a group in a governance list, workflow path filters and one file removed
---

# the estate's list names the packs, and a lane starts when a pack can go stale

## Description

The estate's skill list gains a group for knowledge packs, so `skill-lock-check` admits them with their links. The lanes that run the currency check start on each path that can make it red. The empty lock file under `.claude/` leaves the tree.

## Requirements

- **STEWRD-CAP-216 — group:** `docs/governance/estate-skills.toml` shall hold a group for knowledge packs.
- **STEWRD-CAP-216 — empty at first:** The group shall name no pack until a pack lands; the Story that lands a pack adds its name.
- **STEWRD-CAP-216 — admitted:** WHEN a pack folder is named in the group and linked in both link folders, `skill-lock-check` shall exit 0.
- **STEWRD-CAP-216 — refused:** IF a pack folder sits under `.agents/skills/` and the list lacks it, THEN `skill-lock-check` shall exit 1 and name the folder.
- **STEWRD-CAP-216 — lanes:** Each lane that runs `knowledge-currency-check` or the pack-standard test shall start on a change to a pack, the registry, `pixi.lock`, `pixi.toml`, `conda_build_config.yaml`, `skills-lock.json` and `.claude/settings.json`.
- **STEWRD-CAP-216 — trigger map:** IF such a lane omits one of those paths, THEN steward's trigger-map test shall fail and name the lane and the path.
- **STEWRD-CAP-216 — lock file:** `.claude/.headroom_wrap_settings.lock` shall leave the tree.
- **STEWRD-CAP-216 — ignored:** `.gitignore` shall ignore `.claude/.headroom_wrap_settings.lock`.

## Invariants & Boundaries

- Must not change: what `skill-lock-check` judges of a locked skill; a lane's commands.
- First of the whole knowledge-pack effort: scribe Story 50.1 builds after it.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| admitted | a fixture pack named in the group, with both links | `skill-lock-check` exits 0 | `tests/scripts/test_skill_lock_check.py` |
| refused | the same fixture with its name taken off the list | exit 1; the folder is named | the same file |
| a lane omits a path | a copy of the workflow with one of the paths removed | the trigger-map test fails and names the lane and the path | `src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py` |
| lock file | `git ls-files .claude/.headroom_wrap_settings.lock` | prints nothing | the Story's proof |

Verify: `skill-lock-check` exits 0 with a pack folder present and 1 with one the list lacks; steward's trigger-map test fails when a lane that runs the check omits one of the paths; `git ls-files .claude/.headroom_wrap_settings.lock` prints nothing

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-estate-knows-the-knowledge-packs/epic-the-estate-knows-the-knowledge-packs.md
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md, STEWRD-CAP-216
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/architecture-pyforge-scribe-2026-07-25/architecture-pyforge-scribe-2026-07-25.md, scribe:AD-10
- dream — docs/dreams/pyforge-steward.md, 2026-12-25
