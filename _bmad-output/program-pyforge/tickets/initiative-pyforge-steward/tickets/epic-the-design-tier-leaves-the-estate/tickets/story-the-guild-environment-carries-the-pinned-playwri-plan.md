---
title: "152.3: The Guild environment carries the pinned Playwright headless shell herald's refresh run needs, and herald drops its unused mcp dependency"
type: chore
ticket: 3
created: '2026-11-28'
status: done
difficulty: 'small'
story: 152-3-the-guild-environment-carries-the-pinned-playwright-headless-shell-herald-s-refresh-run-needs-and-herald-drops-its-unused-mcp-dependency
spec: spec-pyforge-steward
surface:
  - pixi.toml
  - pixi.lock
  - docs/governance/pin-policy.yaml
  - src/shared/packages/pyforge-herald/pixi.toml
  - src/shared/packages/pyforge-herald/pyproject.toml
  - docs/how-to/pixi-tasks.md
  - docs/reference/environments.md
  - docs/map.yaml
  - docs/dreams/pyforge-unifying-strategy.md
  - .steward/estate-refresh/2026-10-14.json
  - _bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-152-3-the-guild-environment-carries-the-pinned-playwright-headless-shell-herald-s-refresh-run-needs-and-herald-drops-its-unused-mcp-dependency.md
review_loop_iteration: 0
followup_review_recommended: false
context:
  - docs/dreams/pyforge-herald.md
  - docs/dreams/pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/tickets/epic-herald-s-outputs-state-the-present-and-stay-curr/tickets/story-the-refresh-run-re-derives-every-deck-from-hashe-plan.md
warnings: []
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** herald Story 67.5 makes `deck-trio` and `deck-export` measure in the pinned Playwright headless shell they read from the Guild environment (`pyforge.herald.refresh.headless_shell` over `.pixi/envs/pyforge-guild`), never a system Chrome. The Guild feature does not carry `playwright-chromium-headless-shell` (only the platform-ci-test, atlas and herald features do, since steward Stories 131.1 and 117.32), so both verbs, which run under `-e pyforge-guild`, report `derive-skipped: no chrome` and derive nothing. Herald also still declares `mcp` in its feature and in both package manifests, the SDK of the Claude Design transport herald Story 67.3 retired; no module of the herald environment imports it. The `deck-trio` and `deck-export` task descriptions still name `--head` and a Chrome that "may be unavailable", and herald Story 67.8's generator has no `docs-roadmap` task.

**Approach:** one `pixi.toml` edit and one `pixi lock`, nothing more:

- **The shell.** `[feature.pyforge-guild.dependencies]` gains `playwright-chromium-headless-shell = ">=156.0.8078.4,<157"`, the pin the other three features hold, and `docs/governance/pin-policy.yaml`'s cap row for the shell names `pyforge-guild` among its features (`pin-policy-check` reds an undeclared hold).
- **The SDK.** `mcp` leaves `[feature.pyforge-herald.dependencies]`, `src/shared/packages/pyforge-herald/pixi.toml`'s run-dependencies and `pyproject.toml`'s dependencies; their comments say why. Every other environment that composes herald's feature (pyforge-container, pyforge-foundry-full, pyforge-foundry-full-stack) keeps `mcp` through the doctor or atlas feature. The doctor feature's comment in `pixi.toml` that said it mirrored herald's `mcp` pin is corrected. Doctor's own `pyproject.toml` carries the same stale comment; it is left for doctor's next change there, because any move of that file dates doctor's `code` stage and reopens its `code → retro` currency edge (`chain-currency-sweep-check`).
- **The tasks.** The Guild gains `docs-roadmap` (`python scripts/docs_roadmap.py`); the `deck-trio` description drops `--head` and names `--deck`, `--force`, the stamps' input hashes and the pinned shell; the `deck-export` description names `--force`, the input-hash gate and the pinned shell.
- **The lock and the derived pages.** `pixi lock` (never `pixi update`), then `pixi run -e pyforge-steward pyforge steward estate reconcile`, which regenerates `docs/how-to/pixi-tasks.md`, `docs/reference/environments.md`, their `docs/map.yaml` stamps and the measured environment matrix of `docs/dreams/pyforge-unifying-strategy.md`, and journals the run.

Ledger key: `152-3-the-guild-environment-carries-the-pinned-playwright-headless-shell-herald-s-refresh-run-needs-and-herald-drops-its-unused-mcp-dependency`. Type / Effort / Deps: chore / S / herald 67.3, herald 67.5.

### Living CAP citations

- `spec-pyforge-steward` STEWRD-CAP-5 (realized, no text change): the Guild environment carries what its station work runs; Story 131.1's pinned browser now reaches it.
- `spec-pyforge-herald:HERALD-CAP-66` (realized): the refresh run derives in the pinned shell.
- `spec-pyforge-unifying-strategy` (governs `pixi.toml`): a memlog decision of 2026-11-28 records the change; no capability text moves.
- No flag: under `spec-feature-flag-governance` Q1 a `chore` needs none.

## Boundaries & Constraints

**Always:** move the lock through `pixi lock` and read its exit code; hold the shell at the same pin as the other features; regenerate the derived pages through `estate reconcile` and `docs-pixi-tasks`, never by hand.

**Never:** run `pixi add` or `pixi update`; add the full `playwright-chromium` to the Guild (every launch there is headless); drop `mcp` from an environment where a module still imports it; touch herald's code.

</intent-contract>

## Acceptance Criteria

- **AC1 — the shell is found.** `pixi run -e pyforge-guild deck-trio <slug> --deck` and `pixi run -e pyforge-guild deck-export <slug> deck-pptx` print no `derive-skipped: no chrome`; `pyforge.herald.refresh.headless_shell(guild_prefix(root))` names `.pixi/envs/pyforge-guild/share/ms-playwright/chromium_headless_shell-1248/…/chrome-headless-shell`.
- **AC2 — the SDK is gone from herald.** `grep -rnE "^\s*(import mcp|from mcp[ .])" src/shared/packages/pyforge-herald src/shared/packages/pyforge-core src/shared/packages/pyforge-testing-kit` finds nothing; neither herald manifest nor herald's feature names `mcp`; `pixi.lock`'s pyforge-herald environment holds no `mcp`.
- **AC3 — the estate agrees.** `pixi lock`, `pixi run -e pyforge-guild pin-policy-check` and `pixi run -e pyforge-steward pyforge steward estate reconcile` exit 0; `python scripts/docs_pixi_tasks.py --check` exits 0.
- **AC4 — the suites pass.** herald's and steward's package and live-tree suites and `lint-types` exit 0.

## Residual risk

- **The Guild grows by the shell, past STEWRD-CAP-5's size bound.** The shell is 273 MiB on linux-64 (`du -sm` of `.pixi/envs/pyforge-guild/share/ms-playwright`, 2026-11-28). The whole installed Guild environment measured 2,410 MiB with it (`du -sm .pixi/envs/pyforge-guild`, 314 conda records, an installed rather than a cold environment), so about 2,137 MiB without it: STEWRD-CAP-5's 2 GB bound was already passed before this Story, and the shell widens the gap. Whether the bound moves or the Guild sheds weight is an operator decision on STEWRD-CAP-5; this Story does not restate the bound.
- **An installed `pyforge-herald` env keeps `mcp` until reinstalled.** `pixi install -e pyforge-herald` drops it; nothing imports it meanwhile.

## Binding

- Dream: `docs/dreams/pyforge-herald.md`, the 2026-11-28 entry "herald's outputs state the present and stay current" (a refresh run re-derives "every derived file from hashed inputs with a pinned browser and bundled fonts"; "no `pixi add` or `pixi update`"), and `docs/dreams/pyforge-steward.md`, the 2026-11-28 entry "the Design tier leaves the estate, and decks travel as tracked sources".
- Epic: Epic 152. Ledger key minted `backlog`.
- Deps: herald 67.3 (the Design transport `mcp` served is gone) and herald 67.5 (the refresh run reads the shell from the Guild).
- Spec: `../../../.memlog.md` records the decision (rendered into its frontmatter); on landing, a `Surface reconcile` line names every moved governed path on each Spec the detector names, and those Specs are stamped scoped.

## Verification

**Commands:**
- `pixi lock` — expected: exit 0, only the Guild-composing environments gain the shell and pyforge-herald loses `mcp` and what only it pulled.
- `pixi run -e pyforge-guild pin-policy-check` — expected: exit 0.
- `pixi run -e pyforge-steward pyforge steward estate reconcile` — expected: exit 0.
- `pixi run -e pyforge-herald pyforge-herald-test` and `pixi run -e pyforge-herald pyforge-herald-live-test` — expected: pass.
- `pixi run -e pyforge-steward pyforge-steward-test` and `pixi run -e pyforge-steward pyforge-steward-live-test` — expected: pass.

**Manual checks (not a dispatch gate):**
- `pixi run -e pyforge-guild deck-trio <slug> --deck` on a scratch copy — expected: no `derive-skipped: no chrome`.

## Spec Change Log

- 2026-11-28: minted in the PR's integration after wave 3, on herald's Dream entry of the same date and the operator ruling "Everything in one PR"; implemented the same day: `pixi lock` exit 0 (pyforge-guild and default gain `playwright-chromium-headless-shell` 156.0.8078.4 and `playwright-browsers-base`; pyforge-herald drops `mcp`, `mcp-types`, `jsonschema`, `pyjwt`, `sse-starlette` and what only they pulled), `pin-policy-check` exit 0 after the cap row named `pyforge-guild`, `estate reconcile` exit 0; `deck-trio pyforge-herald --deck` and `deck-export pyforge-herald deck-pptx`, run on a scratch copy of the deck against the worktree's Guild environment, derived with the shell and printed no `derive-skipped`.
- 2026-11-28: in review. `pyforge-herald-test` and `pyforge-herald-live-test` exit 0; `pyforge-steward-test` exits 0 and `pyforge-steward-live-test` fails only the capability-ledger rows other stories carry; `lint-types` exits 0.
- 2026-11-28: review follow-up (adversarial review). (1) The STEWRD-CAP-5 bound the operator raised the same day reaches the code: `estate_verify.py`'s `GUILD_SIZE_BOUND_MB = 2048` becomes `GUILD_SIZE_BOUND_MIB = 2560` (2.5 GiB as `du -sm` counts it), and `tests/unit/test_estate_verify.py` pins 2,560 and holds a Guild at 2,414 MiB and at the bound to `ok`; the Residual risk's "this Story does not restate the bound" is superseded by the ruling. (2) The tracked journal `.steward/estate-refresh/2026-10-14.json` recorded 22 home-directory paths (argv words and red rows' output tails) in a public repository: every estate verb now writes its journal through one writer, `estate.py` `_write_journal`, which records each `argv` word relative to the root (an interpreter in any pixi environment from `.pixi/envs/<env>/` on, any other absolute path as its basename) and cuts the root and the home directory out of `output_tail`, while the runners still get absolute paths (`estate.py`, `estate_reconcile.py`, `estate_verify.py`, `estate_realize.py`; tests in `test_estate_verify.py`, `test_estate.py`, `test_estate_reconcile.py`); a one-off script rewrote the tracked journal's existing entries the same way (`/home/` occurrences 22 before, 0 after).
- 2026-11-28: done. The branch was read by six independent adversarial reviewers; their findings were fixed in two rounds, each round verified by a separate reviewer, and every deck re-derived after the fixes.

## Criteria from v6 epics.md (Story 152.3)

As the operator running herald's refresh run on the laptop,
I want the Guild environment to carry the headless shell `deck-trio` and `deck-export` measure in, and herald to stop declaring the MCP SDK it no longer imports,
So that a refresh derives every deck and pptx without `derive-skipped: no chrome`, and herald's environment carries nothing of the retired Design transport.

**Type:** chore • **Effort:** S • **Deps:** herald 67.3, herald 67.5 • **FR/AD:** spec-pyforge-steward STEWRD-CAP-5 (realized, no text change: Story 131.1's pinned browser reaches the Guild environment); spec-pyforge-herald:HERALD-CAP-66 (the refresh run's pinned shell, realized); spec-pyforge-unifying-strategy governs `pixi.toml` (memlog decision 2026-11-28, no capability text moves); no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `pixi.toml` (the Guild feature's `playwright-chromium-headless-shell`, herald's feature without `mcp`, the `docs-roadmap` task, the `deck-trio` and `deck-export` descriptions), `pixi.lock` (through `pixi lock`), `docs/governance/pin-policy.yaml` (the shell's cap row names `pyforge-guild`), `src/shared/packages/pyforge-herald/pixi.toml`, `src/shared/packages/pyforge-herald/pyproject.toml`, `docs/how-to/pixi-tasks.md`, `docs/reference/environments.md` and `docs/map.yaml` (generated by `estate reconcile`), `docs/dreams/pyforge-unifying-strategy.md` (the measured environment matrix), `.steward/estate-refresh/2026-10-14.json` (the reconcile journal).
**Spec:** `planning-artifacts/specs/spec-152-3-the-guild-environment-carries-the-pinned-playwright-headless-shell-herald-s-refresh-run-needs-and-herald-drops-its-unused-mcp-dependency.md`
**Given** herald's refresh run measures in the pinned `playwright-chromium-headless-shell` it reads from the Guild environment, which only the platform-ci-test, atlas and herald features carry, so `deck-trio` and `deck-export` under `-e pyforge-guild` report `derive-skipped: no chrome`; and herald's feature, package `pixi.toml` and `pyproject.toml` still declare `mcp`, the SDK of the Design transport herald Story 67.3 retired
**When** the Guild feature gains the headless shell at the pin the other features hold, `mcp` leaves herald's feature and both of herald's package manifests, the Guild gains the `docs-roadmap` task and the `deck-trio` and `deck-export` descriptions say what the verbs do now, the lock moves through `pixi lock` only, and `estate reconcile` regenerates the derived pages
**Then** `deck-trio <slug> --deck` and `deck-export <slug>` under `-e pyforge-guild` find the shell and print no `derive-skipped: no chrome`
**And** `pin-policy-check` and `estate reconcile` exit 0, and no module of the pyforge-herald environment imports `mcp`
**And** herald's and steward's package and live-tree suites pass
**Status:** done
