---
name: "when-story-246-1-folded-the-eight-bmad-v6-skill-names-into-d"
description: "Fold BMAD v6 skill names into canonical-names.toml without writing Claude or Devin harness skill-folder prefixes"
metadata:
  type: feedback
---

When Story 246.1 folded the eight BMAD v6 skill names into docs/governance/canonical-names.toml, the term's exempt list copied older_skill_name_check.py PARKED_LOOP_PREFIXES, including the Claude and Devin harness skill-folder prefixes for the parked bmad-loop skills. v6_planning_path_check treats those as harness skill paths and reds detectors-ci unless the file is on its baseline. Keep the parked-loop exemption as .agents/skills/bmad-loop-; .claude/ is already a prefix exempt, and do not write the harness skill folders into the names file.

Enforcement: detector — v6_planning_path_check
