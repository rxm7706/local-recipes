---
name: "run-agent-commands-with-do-not-track-1-set-so-every-tool-tha"
description: "Run agent commands with DO_NOT_TRACK=1 so tools that honour it send no telemetry about the repo"
metadata:
  type: feedback
---

Run agent commands with DO_NOT_TRACK=1 set, so every tool that honours it (the Skills CLI among them, `.claude/docs/bmad-v7-knowledge-base.md`) sends no telemetry about the repository.

**Why:** telemetry sends repository and skill names to an outside service, which ruling (er) of 2026-12-19 bars without the operator's ask.

**How to apply:** export DO_NOT_TRACK=1 at the start of a session's shell work and in each brief; a tool with its own switch (--no-telemetry) gets that too.

Enforcement: prose — this record
