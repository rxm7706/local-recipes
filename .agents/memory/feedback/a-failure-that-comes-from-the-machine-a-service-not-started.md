---
name: "a-failure-that-comes-from-the-machine-a-service-not-started"
description: "A failure from the machine is not a code fix: start the missing service the sanctioned way and re-run"
metadata:
  type: feedback
---

A failure that comes from the machine (a service not started, a tool missing, a port taken) is not a code fix: start the service the sanctioned way and re-run before touching code.

**Why:** scribe's live tests fail on a refused connection when its Postgres is down (127.0.0.1:5433, after any reboot), and the platform tests need their local services; read as code failures, these send a session into editing code that is fine.

**How to apply:** scribe: pixi run --frozen -e pyforge-scribe-pg scribe-pg-up. The platform suite: its platform-ci-local task, which starts its own services. Then re-run the failing test alone.

Enforcement: prose — this record
