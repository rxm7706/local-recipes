---
name: "a-claim-about-what-the-lock-holds-is-true-of-the-environment"
description: "Scope every claim about a locked version to the environment and platform pairs it was read on"
metadata:
  type: feedback
---

A claim about what the lock holds is true of the environment and platform it was read on, and of no other until it is read there. pixi solves each platform of a solve group by itself, so one environment can hold a library at different versions on linux-64, osx-arm64-min and win-64, and an environment outside the solve group holds its own.
**Why:** 2026-12-24, steward Epic 180 and its closure. Three records said the estate locks typer 0.27.2; osx-arm64-min locks 0.29.2. The closure said nine libraries atlas floors are below conda-forge's newest; that was read in pyforge-atlas on linux-64, and on osx-arm64-min pydantic was already the newest, and on win-64 opentelemetry-api and opentelemetry-sdk were. The upstream item for dagster named four held environments and missed local-recipes, which is outside the solve group and locks typer 0.27.3. A reviewer found each one; no check did.
**How to apply:** before writing "the lock holds X", read every environment and platform pair the sentence covers from the environments block of pixi.lock, and name the pairs in the sentence. When a claim was read on one pair only, say which. A knowledge base under .claude/docs follows the narrower rule of verify-a-knowledge-base-under-claude-docs-that-describes-a-l.

Enforcement: prose — this record
