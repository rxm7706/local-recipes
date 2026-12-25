---
name: "on-2026-12-24-a-review-subagent-for-atlas-story-2-4-copied-a"
description: "Set DO_NOT_TRACK=1 and KEDRO_DISABLE_TELEMETRY=1 before running Kedro from a copy of a project"
metadata:
  type: feedback
---

On 2026-12-24 a review subagent for atlas Story 2.4 copied atlas's src tree to its scratch folder, built a KedroSession there from a probe script, and kedro-telemetry logged twice that it was sending anonymous usage data. kedro-telemetry treats a project with no .telemetry file as consenting. Atlas's own project path is safe: its tracked .telemetry file says consent: false, and atlas's tests set KEDRO_DISABLE_TELEMETRY and DO_NOT_TRACK in tests/conftest.py. A copy of the source tree alone carries neither. The event holds a random user id, a hashed project id, version numbers and counts of datasets, nodes and pipelines; whether the send succeeded was not known. It still breaks the rule that nothing about the repository goes to an outside service. So a brief that lets an agent run Kedro outside pytest and outside the project's own path says: export DO_NOT_TRACK=1 and KEDRO_DISABLE_TELEMETRY=1 before any run, and a lead's own probe scripts do the same.

Enforcement: prose — this record
