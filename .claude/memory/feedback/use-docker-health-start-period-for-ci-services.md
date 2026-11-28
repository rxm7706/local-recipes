---
name: "use-docker-health-start-period-for-ci-services"
description: "Give CI service containers --health-start-period 30s --health-start-interval 1s; never just lower --health-interval"
metadata:
  type: feedback
---

A service's start wait is Docker's health interval: probed every 10 s, PostgreSQL was first seen healthy 13 s after start. `--health-start-period 30s --health-start-interval 1s` (Docker 25+) probes every second while it starts, and failures in that window do not count against retries; lowering `--health-interval` alone lets a slow initdb spend the retries and mark the service unhealthy. Check an option without pulling an image: run any local image with a health command that turns true 3 s after start (pulling postgres or redis is a download and needs the operator's yes).

**Why:** PR #2429 (2026-11-27, steward Story 117.31): container start fell from 21-27 s to 10-15 s.

**How to apply:** Use the same options on any new service container.

**Source:** archive/.claude/memory/feedback/traps-met-cutting-platform-ci-s-service-wait-2026-11-27-pr-2.md item (2), item (3)
