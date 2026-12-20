---
name: "after-a-station-skill-is-updated-or-rebuilt-set-the-version"
description: "After a station skill update, set its brief's version to the active version and keep target_version out"
metadata:
  type: feedback
---

After a station skill is updated or rebuilt, set the `version:` line of `.agents/skills/pyforge-<station>/skill-brief.yaml` to the version of the skill's active package (`active/<skill>/metadata.json`) and keep no `target_version:` line. Skill Forge's brief validator requires `target_version` to equal `version`, and `skf-create-skill` validates the brief when it loads it, so a stale pair halts the next rebuild. **Why:** on 2026-12-06 all eight station briefs read `target_version: 0.1.0` beside a later version and failed the validator under Skill Forge 2.x, 3.0.0 and 12.0.0 alike; six also lagged their active version (steward Story 100.11). **How to apply:** `skf-update-skill` does not move the brief, so edit the one line by hand in the same change; steward's meta-test `test_every_station_brief_passes_the_brief_validator_and_names_its_active_version` reds otherwise and names the station.
