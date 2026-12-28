---
name: "operator-ruling-2026-12-28-on-the-epic-33-retrospective-atla"
description: "Epic 33 retro: reject ruff subprocess ban and no cheat-sheet rule; accept covers and spec-lint checks as Stories"
metadata:
  type: project
---

Operator ruling 2026-12-28 on the Epic 33 retrospective (atlas, accepted 2026-12-27). (1) Reject a ruff banned-api ban on subprocess in each station package: pyforge-core's tests/meta/test_process_sole_ownership.py already reds a raw subprocess launch fleet-wide, and a station Story's Suites row must run pyforge-core-test when the Story adds a process launch. (2) Accept a check that a Story's covers sit inside its epic's covers; do not edit _bmad/method/scripts/tickets.py by hand; ticket-trace's uncovered class only fires when no epic covers the id, which is why marshal Story 71.2 was caught and atlas Story 33.3 was not. (3) Accept that a mint runs spec-lint on the initiative ticket before the memlog decision; spec-lint-check already gates later. (4) Accept no new rule for a stale cheat sheet: docs-currency already reds it. Items 2 and 3 wait for their own Dream, Spec and Story. Nothing is built from this ruling alone.
**Why:** Epic 33 retrospective, Environment improvements 1 to 4; Story 33.3 result Review 1; atlas and marshal memlog decisions of 2026-12-27.
**How to apply:** do not add the ruff ban; when minting a Story, widen the epic's covers in the same change and run spec-lint before the memlog line; a Story that launches a process runs pyforge-core-test.

Enforcement: prose — operator ruling 2026-12-28
