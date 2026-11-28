---
name: "measure-a-jobs-anatomy-on-the-runner-first"
description: "Split a CI job's time into setup, start-up and tests on the runner before sharding or trimming it"
metadata:
  type: feedback
---

Read the job's own log (`gh api repos/<repo>/actions/jobs/<id>/logs`) for each step's time: setup-pixi is a cache restore that scales with the environment's size (`du` over `.pixi/envs/<env>`, share/ included), pytest start-up and collection repeat in every shard and xdist worker, and only the test step splits. Measure before choosing a lever: atlas's live half spent most of its time starting three pytest runs, Platform CI's container start was Docker's health interval, and splitting pyforge-guild out of pyforge-foundry-full saves nothing because they are hardlinked. Prove a workflow-only change on the PR's own CI run; laptop numbers hid the imbalance only a runner probe showed. Before dropping full Chromium, grep for `headless=False`, `channel=` and `executable_path`.

**Why:** Six changes on 2026-11-27 (PRs #2412, #2419, #2429, #2431, #2438, #2446).

**How to apply:** Write down setup, start-up and test time per job from the runner log first; pick the lever from those numbers.

**Source:** archive/.claude/memory/feedback/traps-met-rebalancing-the-live-halves-ci-shards-and-cutting.md item (8), archive/.claude/memory/feedback/traps-met-sharding-atlas-s-live-half-2026-11-27-pr-2419-stew.md item (3), archive/.claude/memory/feedback/traps-met-cutting-platform-ci-s-service-wait-2026-11-27-pr-2.md item (4), item (1), archive/.claude/memory/feedback/traps-met-building-the-remaining-test-and-ci-levers-in-one-c.md item (10), archive/.claude/memory/feedback/traps-met-cutting-ci-s-checkout-and-pixi-setup-and-a-herald.md item (2), archive/.claude/memory/feedback/traps-met-rebalancing-herald-s-live-shards-and-fixing-its-pa.md item (1)
