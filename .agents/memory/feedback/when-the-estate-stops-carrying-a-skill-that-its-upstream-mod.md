---
name: "when-the-estate-stops-carrying-a-skill-that-its-upstream-mod"
description: "Removing an installed skill: sweep its readers; the module's own record keeps naming it"
metadata:
  type: feedback
---

When the estate stops carrying a skill that its upstream module still ships, the module's installer-owned record (.agents/skills/bmod-<module>/bmod.toml) keeps listing it, because the lock holds that file byte for byte. The module set (docs/governance/bmad-module-set.toml) is the estate's choice of a module's skills, and steward reads it that way: a skill the record lists and the row leaves out is not a missing skill.

**Why:** on 2026-12-23 steward Story 170.5 removed bmad-build and bmad-build-auto. The removal itself was one commit; its readers took a second session and two review rounds: marshal's flag-mandate tests and policy globs, doctor's Tier-3 writer map and its scripts twin, docs/governance/bmad-override-dispositions.toml, the review eval's prompt path, steward's trigger map, two mason procedures, the agent card, the knowledge snapshot, team-memory records, and steward provision --list-modules, which read the module as partial.

**How to apply:** before the removal, grep the tracked tree for the skill's name with a pattern that excludes look-alike names, and sort each hit as a reader (move it), dated history (leave it, or fence it) or installer-owned text (leave it). Run steward provision --list-modules, bmad_override_check.py, doctor's bmad-drift and the station suites of every package that had a hit.

Enforcement: detector — src/shared/packages/pyforge-steward/tests/unit/test_provision_list_modules.py
