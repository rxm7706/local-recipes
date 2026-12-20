---
type: epic
title: "The estate's library and BMAD pins move on one policy-driven, measured, repeatable path (spec-pyforge-steward CAP-167)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-13, STEWRD-CAP-15, STEWRD-CAP-167, STEWRD-CAP-184]
sources: []
companions: []
after: []
status: done
risk: low
---

# The estate's library and BMAD pins move on one policy-driven, measured, repeatable path (spec-pyforge-steward STEWRD-CAP-167)

## Description

Minted 2026-10-13 from the station Dream's entry of that date (estate refresh) and its plan
`docs/intake/estate-refresh/PLAN-2026-10-13.md`, whose recommended answers Q1–Q9 are the capability's assumptions
until the operator overrides them. The operator's six-step hand sequence (`pixi upgrade --pinning-strategy latest-up`
with 28 `--exclude` flags copied from a `pixi.toml` comment, then `pixi update`, then `pixi install -a`) left a batch on
`main` that lost five caps, two channel tables and two floors, would red `llms-full-check` (81), `bmad-estate-check` and
the liquibase channel-policy test, left `environment.yaml` stale, and moved the `bmad-method` floor to 6.12.2 while the
installed core stayed 6.12.0. STEWRD-CAP-167 / FR-40. **HARD boundaries:**
- Steward's own code never writes `pixi.toml`: `pixi upgrade` and the repo mutator `scripts/pin_policy_restore.py` do,
  as subprocesses (AD-1; AD-5 as read since Story 72.1). Every derived surface regenerates through its own generator,
  never a regex over a derived file.
- `pixi update` runs only under `estate refresh --transitive`, operator-invoked; agents run `estate plan`, and
  `refresh` without it inside a worktree that lands through a PR. `--apply-bmad`, `suite advance` and `anaconda upload`
  stay the operator's.
- A lost cap, table or floor is restored from its policy clause, never from taste; an unsolvable restore is a refusal
  naming the row. PostgreSQL stays 17 and the libpq caps stay (fnd:CUTOVR-CAP-12).
- No daemon, workflow, cron, Dependabot or Renovate; `plan --due` is the only clock. Steward reaches `pixi`, `git`,
  `gh` and every generator by subprocess (AD-1) and owns its exit codes (AD-8). Doctor keeps its currency ledgers and
  drift warnings on its own chain; no story here writes a doctor surface.
- Installer-owned trees (`_bmad/**`, the bmad and skf skills, the caveman skill and hooks, `.claude/settings.json`) are
  re-applied only through their own installers under `estate realize --yes`, operator-invoked; a probe never writes
  (ruling Q10). No package-level station pin is rewritten: a locked version outside a station's range is refused and
  named, and the move is that station's story (ruling Q13).
- Every environment and every station: the verify tier is the Guild, core, testing-kit, the eight station envs,
  `platform-ci-test` and `pyforge-foundry-full`, `--all` adds the rest, and every row carries its platform; other
  platforms are lock-solved and said so (rulings Q12, Q14). A-side, ledger mode `rebuild`; no B surface.

Amended 2026-12-06: Story 100.8 added, from the station Dream's two entries of that date. It caps `bmad-method`
below 7 by a `cap` row in the pin policy and changes no part of the refresh path.
Story 100.9 added the same day, on the operator's ruling: the core moves to 6.12.4, the last 6.x release, through
the upgrade duty and the operator's apply. Story 100.10 added after that apply moved Skill Forge's skills to
12.0.0 on its own: the operator ruled that the module follows them.

## Outcome

Minted 2026-10-13 from the station Dream's entry of that date (estate refresh) and its plan `docs/intake/estate-refresh/PLAN-2026-10-13.md`, whose recommended answers Q1–Q9 are the capability's assumptions until the operator overrides them.

## Requirements

- STEWRD-CAP-13: Post-apply verification gate
- STEWRD-CAP-15: Custom-module awareness
- STEWRD-CAP-167: the estate's library and BMAD pins move on one policy-driven, measured, repeatable path
- STEWRD-CAP-184: one declaration names every exit-code domain, and each verdict module reads it

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-13, STEWRD-CAP-15, STEWRD-CAP-167, STEWRD-CAP-184 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 100` (ledger key `epic-100`: done).
