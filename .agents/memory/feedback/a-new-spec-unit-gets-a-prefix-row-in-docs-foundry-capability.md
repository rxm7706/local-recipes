---
name: "a-new-spec-unit-gets-a-prefix-row-in-docs-foundry-capability"
description: "After adding a prefix row to the capability id map, add the pair to steward's pinned prefix-table test"
metadata:
  type: feedback
---

A new Spec unit gets a prefix row in docs/foundry/capability-id-map.yaml. Steward's test test_the_tracked_prefix_table_names_each_spec_once_within_v7s_six_characters pins the whole table, so it fails until the (spec, space) to prefix pair is added there. detectors-ci does not run it; the steward live lane of a full pr-preflight does. Seen 2026-12-24 with the pyforge-pipeline-workbench unit and its PPLWKB prefix. The unit's frontmatter rows and requirement lines, not the prefix row, shift every later line of the initiative ticket, so move the file:line of each row of scripts/.cap-citation-baseline.json that names that ticket (tests/scripts/test_ad_citation_check.py reads the line).

Enforcement: detector — src/shared/packages/pyforge-steward/tests/unit/test_capability_id_map.py
