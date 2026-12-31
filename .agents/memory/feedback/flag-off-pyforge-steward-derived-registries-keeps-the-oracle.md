---
name: "flag-off-pyforge-steward-derived-registries-keeps-the-oracle"
description: "Flag OFF write_oracle_decision updates the shared oracle-map.md and does not create per-capability files"
metadata:
  type: feedback
---

Flag OFF pyforge.steward.derived_registries keeps the oracle map as one shared file. write_oracle_decision then updates oracle-map.md with the new decision and does not create oracle-map/<capability>.yaml, matching the CI and budget OFF writers that update their shared files. The flag-state OFF test asserts the shared map holds the new decision and that the split file was not created.

Enforcement: prose — test_an_oracle_write_follows_the_derived_registries_flag
