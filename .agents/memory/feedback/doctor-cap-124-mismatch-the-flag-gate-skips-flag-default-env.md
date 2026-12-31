---
name: "doctor-cap-124-mismatch-the-flag-gate-skips-flag-default-env"
description: "Skip env-mismatch only for a permanent tree flag; a Story cleanup starting with permanent does not exempt"
metadata:
  type: feedback
---

DOCTOR-CAP-124 mismatch: the flag gate skips flag-default-env-mismatch only when pyforge.doctor.permanent_flags is ON in every environment and the tree flag's metadata.cleanup_by is permanent (is_permanent_tree_flag). A Story flag.cleanup is permanent only for the documented value 'permanent, no cleanup clock (decision 1 of 2026-12-29)', or when its first token is exactly permanent followed by a comma or the end of the string. A cleanup that merely starts with permanent, such as permanently-later, is not the permanent class, and an ordinary tree flag with a date cleanup_by still gets flag-default-env-mismatch even if the Story cleanup starts with permanent.

Enforcement: detector — flag-gate-check
