---
title: "1.13: Marshal admits bmad-loop 0.13 and caps the harness below 0.14"
type: bugfix
ticket: 13
created: '2026-12-06'
status: done
difficulty: 'easy'
story: 1-13-marshal-admits-bmad-loop-0-13-and-caps-the-harness-below-0-14
spec: spec-pyforge-marshal
surface:
  - src/shared/packages/pyforge-marshal/pyproject.toml
  - src/shared/packages/pyforge-marshal/pixi.toml
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/adapters/harness_bmadloop.py
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/ports/harness.py
  - src/shared/packages/pyforge-marshal/tests/unit/test_cli.py
  - src/shared/packages/pyforge-marshal/tests/unit/test_init.py
  - src/shared/packages/pyforge-marshal/tests/unit/test_harness_bmadloop_preflight.py
  - src/shared/packages/pyforge-marshal/tests/meta/test_probe_json_contract.py
  - pixi.toml
  - pixi.lock
  - docs/dreams/pyforge-marshal.md
  - docs/reference/bmad-estate-llms-full.md
  - _bmad-output/projects/pyforge-steward/planning-artifacts/deferred-work-ledger.md
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/deferred-work-ledger.md
  - docs-site/src/content/dossier/dossier.yml
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-pyforge-marshal/.memlog.md
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-pyforge-marshal/SPEC.md
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/prds/prd-pyforge-marshal-2026-07-25/prd.md
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/architecture/architecture-pyforge-marshal-2026-07-25/ARCHITECTURE-SPINE.md
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/test-design-architecture.md
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/epics.md
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/sprint-status-ledger.yaml
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/test-architecture.md
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-1-13-marshal-admits-bmad-loop-0-13-and-caps-the-harness-below-0-14.md
review_loop_iteration: 1
followup_review_recommended: false
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/deferred-work-ledger.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/deferred-work-ledger.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-estate-s-library-and-bmad-pins-move-on-one-p/tickets/story-the-suite-metapackage-carries-the-pin-policy-s-c-plan.md
warnings: []
deferred:
  - summary: >-
      Before loop homes run bmad-loop 0.13.x, marshal settles the behaviour 0.13.2 changes for an unattended claude
      run: an idle session pauses as a parked escalation instead of taking the stall nudge, the worktree hook relay
      becomes the environment's `bmad-loop relay` console script with a fifth event, `--session-id` joins every claude
      launch, and the new `merge-target-preserved` journal kind is outside `BMAD_LOOP_PRESERVE_EVENT_KINDS`.
    evidence: |-
      2026-12-06, marshal Story 1.13, read against the conda-forge 0.13.2 package; no live `bmad-loop run` was made.
      (1) `data/profiles/claude.toml` registers `Notification` and maps `idle_prompt` to `IdlePrompt`; its comment says
      a session that ends a turn without a result "PAUSES as parked at stall-grace expiry instead of receiving the stall
      wake nudge" and that copying the profile into `.bmad-loop/profiles/` without the `idle_prompt` line restores the
      nudge. `escalation.py` returns `Action.PAUSE` for `result.parked` and for `not result.produced_work`, ahead of
      the attempt budget, so marshal's `supervise.py` reads the run as an unresolved escalation where 0.12.0 nudged
      (`dev_stall_nudges = 2`), retried or deferred. (2) `worktree_flow.py` and `install.py` register
      `<env>/bin/bmad-loop relay <Event>` for five events in each worktree, where 0.12.0 copied a `python3` relay for
      four. (3) `claude.toml` adds `session_id_flag`, and marshal's wrapper argv in
      `src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles/claude.toml` ends in `--`; its
      pass-through under headroom is unverified. (4) `worktree_flow.py` journals `merge-target-preserved`, which
      `supervisor/engine_preserve.py:34` does not list. The estate locks 0.12.0 until bmad-suite 2026.12.6 moves the
      floor (`DW-steward-100-15-2`), so none of this runs today. Closes when marshal decides the idle-prompt behaviour
      (keep the pause, or ship a profile overlay without `idle_prompt`), lists the new preserve kind or records why
      not, and a live 0.13.x smoke run on one loop home shows the relay and the claude launch line work under headroom.
    location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/supervisor/engine_preserve.py:34
    severity: medium
---

<intent-contract>

## Intent

**Problem:** steward Story 100.15 built bmad-suite 2026.12.6, whose floor is `bmad-loop >=0.13.2`. A dry-run solve of
the `estate` solve-group with that build on a local channel fails on marshal's own cap: "pyforge-marshal 0.1.0 would
require bmad-loop >=0.11.0,<0.13" (`DW-steward-100-15-2`). The row closes when marshal verifies bmad-loop 0.13.2 and
widens its cap below 0.14, as `DW-marshal-bmad-loop-0-12-cap-2026-09-26` did for 0.12, and the operator then uploads
the suite. The operator asked for marshal's half on 2026-12-06 ("Do this task here").

**Approach:** verify first, then move the range in one change.

1. Check every `bmad_loop` module, file and CLI flag marshal reaches against 0.13.2 (the lazily imported
   `adapters.multiplexer`, `adapters.profile`, `bmadconfig`, `sprintstatus`, `journal`, `resolve`; the `model` enums;
   the `policy.toml` marshal renders; the `plugins` API the marshal-recall plugin uses; the `bmad-loop` argv marshal
   builds; the `--version` text marshal parses).
2. Run marshal's full suite in an environment that carries 0.13.2.
3. Move the range to `>=0.11.0,<0.14` in `pyproject.toml`, the package `pixi.toml` and the FR-52 constants
   (`_HARNESS_MAX_MINOR_EXCLUSIVE`, `HARNESS_VERSION_RANGE_TEXT`); the boundary tests move from 0.13.2 to 0.14.0, and
   new tests hold 0.13.0 and 0.13.2 in range.
4. Truth up the chain: MARSHL-CAP-8's stated range (memlog line, then a script render of `SPEC.md`), the PRD, the spine,
   `test-design-architecture.md`, the generated `bmad-estate-llms-full.md`.

Ledger key: `1-13-marshal-admits-bmad-loop-0-13-and-caps-the-harness-below-0-14`. Type / Effort / Deps: fix / S / none.

### Living CAP citations

- `spec-pyforge-marshal` MARSHL-CAP-8 (shipped 2026-09-09; amended 2026-11-11, Story 114.2): its stated harness range moves
  to `bmad-loop >=0.11.0,<0.14`. No other capability text moves; no AD moves.
- `spec-feature-flag-governance` Q1: a `type: fix` story needs no flag.

## Boundaries & Constraints

- **The estate's floors stay `>=0.12.0`.** conda-forge's bmad-loop 0.13.2 drops `textual`, `pyte`, `rich`, `tomlkit`
  and `httpx` from its run requirements (`DW-steward-100-15-3`). In the `pyforge-marshal` and `pyforge-guild` locks,
  only bmad-loop brings `textual` and `pyte`, so a floor move now would take the TUI out of every loop home. The floor
  moves with bmad-suite 2026.12.6 once the operator uploads it, as `DW-steward-100-15-2` says. `pixi.lock` keeps
  bmad-loop 0.12.0 in every `estate` environment; only the path package's recorded run requirement moves.
- No estate code imports `textual` or `pyte`.
- The operator uploads the suite; this story uploads nothing, flips no ledger `blocked` key and moves no floor.

</intent-contract>

## Measured 2026-12-06

| Fact | Result | How measured |
|---|---|---|
| Upstream diff 0.12.0 → 0.13.2 | about 28,600 diff lines; 5 new modules (`childrun`, `codex_trust`, `mountpaths`, `unitreplay`, `workspace_trust`) | `diff -r` of the installed 0.12.0 package and the conda-forge 0.13.2 package |
| Surface marshal reaches | no symbol, CLI subcommand or flag, `Phase` value, `status --json` or `state.json` key, or required policy key removed or renamed; the rendered `policy.toml` loads with no warning | read per touch point, with read-only probes against both packages (an independent audit, then checked here where it named a break) |
| `probe-adapter --json` shape | `SCHEMA_VERSION` stays 2; 0.13 adds `hook_trust` and `workspace_trust` | `tests/meta/test_probe_json_contract.py` failed on 0.13.2 before this story |
| `adapter_probe` argv | sent `--cli <name>`; `probe-adapter` takes the CLI as a positional in 0.12.0 and 0.13.2, so every probe exited 2 (`unrecognized arguments: --cli`) since Story 6.4 (the machine record `~/.local/state/pyforge-marshal/adapter-probes.json` shows it for claude, gemini and antigravity); with no `--project` a working probe would have scanned the caller's cwd, not the loop home | `bmad-loop probe-adapter --cli claude --json`; the new argv test, red on the old argv |
| Estate solve with `bmad-loop >=0.13.2` | `pixi lock` exit 0 (5 min 39 s) with the `pyforge-marshal` floor raised to `>=0.13.2`; every `estate` environment then locks 0.13.2 and drops `textual`, `pyte`, `linkify-it-py`, `mdit-py-plugins` and `uc-micro-py` | pixi 0.85.0 (the workspace pin); per-environment lock diff against `HEAD` |
| Final lock | `pixi lock` exit 0; no package version moves in any environment; only pyforge-marshal's source hashes, its `bmad-loop >=0.11.0,<0.14` requirement (3 sites) and 40 lines moving between its three `host_packages` blocks | per-environment lock diff against `HEAD` |
| marshal on 0.13.2 | package half exit 0: 14091 passed, 17 skipped, then 27 passed, 4 skipped; live-tree half exit 0: 530 passed | `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` and `pyforge-marshal-live-test`, `TMPDIR` on disk |
| marshal on 0.12.0 (final lock) | package half exit 0: 14091 passed, 17 skipped, then 27 passed, 4 skipped; live-tree half exit 0: 530 passed | the same two tasks after `pixi install -e pyforge-marshal --frozen` from the final lock |
| Red before green | five of the six moved or new boundary tests fail with the constants at `<0.13` (the 0.14.0 out-of-range test holds under both); the argv test fails with `SystemExit: 2` on the old argv and on `'project': '.'` without `--project` | targeted `pytest` runs before each fix |

**Behaviour 0.13.2 changes that this story does not run** (the estate stays on 0.12.0): an idle claude session
pauses as a parked escalation instead of taking the stall nudge, the worktree hook relay becomes the environment's
`bmad-loop relay` console script, `--session-id` joins every claude launch, and the new `merge-target-preserved`
journal kind is outside `BMAD_LOOP_PRESERVE_EVENT_KINDS`. Recorded as `DW-marshal-1-13`, to settle before the floor
moves.

## Acceptance Criteria

- **AC1.** `pyproject.toml`, the package `pixi.toml` and `HARNESS_VERSION_RANGE_TEXT` read `>=0.11.0,<0.14`, and
  `tests/meta/test_manifest_sync.py` passes.
- **AC2.** `harness_version_in_range` is true for 0.13.0 and 0.13.2 and false for 0.14.0; `marshal --version` prints
  no warning for 0.13.2 and a warning naming `>=0.11.0,<0.14` for 0.14.0; preflight reports `MRS-PREFLIGHT-011` at
  warn for 0.14.0. Every new or moved test that asserts the new boundary fails with the constants at `<0.13`.
- **AC3.** marshal's package half and live-tree half pass in an environment that carries bmad-loop 0.13.2.
- **AC4.** A solve of the `estate` solve-group that requires `bmad-loop >=0.13.2` (bmad-suite 2026.12.6's floor)
  succeeds, where it failed on marshal's cap before.
- **AC5.** MARSHL-CAP-8, the PRD, the spine, `test-design-architecture.md` and `bmad-estate-llms-full.md` state
  `>=0.11.0,<0.14`.
- **AC6.** `adapter_probe` launches `bmad-loop probe-adapter <adapter> --project <loop home> --json`, and a test
  feeds that argv to the installed bmad-loop's own parser and reads back the adapter as the positional, the loop home
  as `--project`, and no `--probe` (a scan that starts no coding session).
- **AC7.** `test_probe_json_contract.py` pins the `probe-adapter --json` key set per bmad-loop minor and passes on
  0.12.0 and 0.13.2.

## Verification

**Commands:**
- `pixi run -e pyforge-marshal pyforge-marshal-test` -- expected: exit 0.
- `pixi run -e pyforge-guild detectors-ci` -- expected: exit 0.

## Spec Change Log

- 2026-12-06: minted from the station Dream's entry of the same date.
- 2026-12-06: independent review of `1f218694be`: nothing blocking. Fixed: the probe gains `--project <loop home>`
  (its test asserts it, red without it); the dossier's range sentence and the pyproject/package pixi.toml history
  comments follow `<0.14`; the `local-recipes` floor's "keep in step" note says the divergence is deliberate; AC2,
  the lock count and the scan wording are corrected; the 0.13 key set is marked verified on 0.13.2 only and the
  unused `(0, 9)` entry dropped. Left as dated records: `.claude/docs/bmad-v7-knowledge-base.md`, the done story
  spec 114.2, the steward fixture text.
- 2026-12-06: done. marshal's retro `retro-pyforge-marshal-2026-12-06.md` (headless, a separate agent) reviewed
  this story as branch work; its one blocker, the missing ledger key, lands here through the Tier-3 feed and
  `sprint-ledger-sync`.

## Criteria from v6 epics.md (Story 1.13)

Minted 2026-12-06 from the station Dream's entry of the same date ("marshal admits bmad-loop 0.13 and caps the harness below 0.14"), a fix-forward of Story 1.9's harness range that closes marshal's half of `DW-steward-100-15-2`.

As the operator,
I want marshal's declared harness range to admit the bmad-loop 0.13 line once it is verified,
So that the `estate` solve-group can take bmad-suite 2026.12.6 when it is uploaded.

**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** FR-52, FR-57; spec-pyforge-marshal MARSHL-CAP-8 (its stated harness range moves to `>=0.11.0,<0.14`; no other capability text moves); no AD moves
**Flag:** none (`type: fix`, `spec-feature-flag-governance` Q1)
**Surface:** `src/shared/packages/pyforge-marshal/pyproject.toml`, `src/shared/packages/pyforge-marshal/pixi.toml`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/adapters/harness_bmadloop.py`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/ports/harness.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_cli.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_init.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_harness_bmadloop_preflight.py`, `src/shared/packages/pyforge-marshal/tests/meta/test_probe_json_contract.py`, root `pixi.toml` (comments only), `pixi.lock`, `docs-site/src/content/dossier/dossier.yml`
**Spec:** `planning-artifacts/specs/spec-1-13-marshal-admits-bmad-loop-0-13-and-caps-the-harness-below-0-14.md`
**Given** marshal's pin `bmad-loop >=0.11.0,<0.13`, which keeps the `estate` solve-group from taking bmad-suite 2026.12.6 (floor `bmad-loop >=0.13.2`)
**When** every `bmad_loop` module, file and CLI flag marshal reaches is checked against 0.13.2, marshal's full suite runs in an environment that carries 0.13.2, and the pin, the package `pixi.toml` and the FR-52 range constants move to `<0.14` together
**Then** `marshal --version` and preflight treat 0.13.2 as in range and 0.14.0 as same-major out of range, the `probe-adapter --json` contract guard pins its key set per minor (0.13 adds `hook_trust` and `workspace_trust`), `adapter_probe` passes the CLI as the positional the installed parser takes and the loop home as `--project` (it sent `--cli`, so every probe exited 2), `tests/meta/test_manifest_sync.py` holds the three spellings equal, and a solve of the `estate` group that requires `bmad-loop >=0.13.2`, bmad-suite 2026.12.6's floor, succeeds
**And** the estate's `bmad-loop` floors stay `>=0.12.0`, because conda-forge's 0.13.2 build drops the TUI run requirements (`DW-steward-100-15-3`); the floor moves with the suite
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-REQ-81` (FR-52) and `MARSHL-REQ-86` (FR-57). Restored: `MARSHL-REQ-81` from `archive-v6/epics.md` line 462 (Story 1.13's `**FR/AD:**` line: `FR-52`); `MARSHL-REQ-86` from `archive-v6/epics.md` line 462 (Story 1.13's `**FR/AD:**` line: `FR-57`).
