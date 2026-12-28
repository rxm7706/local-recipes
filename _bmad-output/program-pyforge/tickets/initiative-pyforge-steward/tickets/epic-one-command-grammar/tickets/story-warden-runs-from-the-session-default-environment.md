---
id: 2
type: story
title: "Warden runs from the session default environment"
parent: epic-one-command-grammar
covers: [STEWRD-REQ-13, UNIFY-CAP-5]
after: []
hitl: false
risk: medium
flag-exempt: no-new-user-surface   # an environment gains an installed station; no command, option or setting is added
surface: ["pixi.toml", "pixi.lock", "src/shared/packages/pyforge-steward/tests/meta/test_guild_environment_stations.py"]
---

# Warden runs from the session default environment

## Description

Warden's runtime joins `pyforge-guild`, so `pyforge warden …` and `warden` reach it from the session default as the other six stations do. Its reason to stay out, a 2026-09-16 clash of `osv-scanner` ranges with the old factory environment (`pixi.toml`, the guild feature's comment), no longer holds: warden and the guild share the `estate` solve group. Operator ruling of 2026-12-27 (the steward Dream's entry of that date).

## Requirements

Verify: `pixi run --frozen -e pyforge-guild pyforge warden --help` and `warden scan --help` exit 0 (2 and 127 before); the lock's `pyforge-guild` environment gains pyforge-warden and its run-dependencies and no locked package changes version in any environment; doctor's warden source evaluates in `pyforge-guild` instead of reporting warden absent; `environment.yaml` is regenerated in the same change

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-one-command-grammar/epic-one-command-grammar.md

## Notes

- from: operator rulings of 2026-12-27 (design approved; warden joins the guild in pull request 60)
