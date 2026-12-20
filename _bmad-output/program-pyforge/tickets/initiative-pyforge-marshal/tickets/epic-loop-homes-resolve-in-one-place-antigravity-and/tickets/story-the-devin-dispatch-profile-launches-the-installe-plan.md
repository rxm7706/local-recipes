---
title: '136.6: the Devin dispatch profile launches the installed Devin CLI'
type: bugfix
ticket: 6
created: '2026-11-30'
status: blocked
story: 136-6-the-devin-dispatch-profile-launches-the-installed-devin-cli
spec: spec-pyforge-marshal
difficulty: 'medium'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - 'src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles/devin.toml'
  - 'src/shared/packages/pyforge-marshal/tests/unit/test_harness_profile_devin.py'
  - 'src/shared/packages/pyforge-marshal/tests/unit/test_harness_profile.py'
  - '.claude/skills/pyforge-marshal/*/pyforge-marshal/SKILL.md'
  - '_bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-136-6-the-devin-dispatch-profile-launches-the-installed-devin-cli.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-loop-homes-resolve-in-one-place-antigravity-and/tickets/story-an-antigravity-dispatch-profile-launches-agy-onc-plan.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-loop-homes-resolve-in-one-place-antigravity-and/tickets/story-a-codex-dispatch-profile-launches-codex-once-its-plan.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-session-hook-reaches-every-first-class-harne/tickets/story-the-session-hook-covers-devin-and-devin-gets-a-t-plan.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
  - docs/dreams/pyforge-marshal.md
  - AGENTS.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** Ruling D21 makes Devin first-class, and the gap analysis's Phase 3 item 13c gives each Phase 3 harness
its hook and "then their dispatch profiles". Marshal's `devin.toml` is a declared stub from 2026-08-27
(`data/harness_profiles/devin.toml`): binary `devin`, an argv of `["-p", "{prompt}"]` that its own comment calls "a
GUESSED prompt-mode shape, never smoke-verified", `verified = false`, no authcheck. Two packaged-set tests pin it as an
unverified stub (`tests/unit/test_harness_profile.py:231-235`, `:605-609`). Steward Story 158.5 writes
`hook_live_verified` into this profile from a live denial, and says the profile's `argv` and `verified` "stay marshal's
to correct", which no marshal Story did (Fable review of `5018d3cb6f`, finding C9). A record on a profile whose argv
was never run would make MARSHL-CAP-306's gate admit a launch nobody has seen work. The Devin CLI is not installed on this
machine (ruling D31), so this Story is minted blocked.

**Blocked (rulings D31 and D37).** The act that unblocks this Story is the one that unblocks steward Story 158.5: the
operator installs the Devin CLI, so `devin --version` exits 0 from the host `PATH`, and signs it in, with access to a
clone of this repository. Only the operator flips the ledger key from `blocked`. It lands later in its own PR with
158.5, not in the Phase 3 PR (D37).

**Approach:** When the operator unblocks it, correct `devin.toml` from the installed CLI, never from a guess:
- **argv:** the non-interactive prompt form `devin --help` documents on the installed version, every flag before the
  prompt, the prompt once and last. Record the version and the help text's flags in the Spec Change Log.
- **authcheck:** `authcheck_args` and a pattern only if a live probe shows an auth-status subcommand; otherwise
  `authcheck_note`, as the stub has today.
- **What the profile leaves out:** no model flags until a marshal tier is verified against Devin's model ids
  (`MRS-DISP-029` omits them); no wrapper, no fix templates, no `[model_list]`; no hook record, which steward Story
  158.5 writes from a live denial.
- **Workspace trust.** If the Devin CLI loads hooks only in a trusted folder, the profile declares it in Story 136.2's
  `[workspace_trust]` table, and the trust write follows ruling D38 (exactly the path `dispatch_worktree_path()`
  returns for the run; `MRS-DISP-003` when it is not trusted after the write). If Devin's trust store does not fit the
  table's settings-file-and-list shape, that is a schema change and a MARSHL-CAP-306 text change: stop for the operator.
- **Tests first, shown red.** New tests named with `devin` pin the corrected argv and render.
- **The two stub tests move on two triggers** (the re-review of `ee376d331d`, a low finding).
  `test_packaged_devin_is_a_declared_untested_stub` (`tests/unit/test_harness_profile.py:231-235`) asserts both
  `verified is False` and `authcheck_args == ()`. So an authcheck written from the live probe would red it before the
  smoke.
  - Its authcheck assertions (`:234-235`) change in the commit that writes the authcheck, and only if the probe shows an
    auth-status subcommand. They then assert the probed `authcheck_args` and pattern, and the test is renamed
    `test_packaged_devin_authcheck_matches_the_live_probe`.
  - Its `verified` assertion (`:233`) and `test_packaged_devin_stays_an_unverified_stub` (`:605-609`) change only when
    the smoke passes.
- **Then one attended live smoke** in a fresh worktree, with a one-word, no-tool prompt. `verified = true`, with the
  date in `notes`, only on exit 0 with the word.

Ledger key: `136-6-the-devin-dispatch-profile-launches-the-installed-devin-cli`, `blocked`. Type / Effort / Deps: fix /
S / the operator's unblock act above; Story 136.2 (the `[workspace_trust]` table, if Devin needs it); steward Story
158.5, blocked on the same act, then writes the record into this profile; one PR, hand order 136.6 then 158.5's record.
Flag: none (`type: fix`, `spec-feature-flag-governance` Q1: it corrects a stub profile that MARSHL-CAP-306's gate already
refuses until recorded).

### Living CAP citations

- spec-pyforge-marshal MARSHL-CAP-306 (the profile its gate reads; Devin becomes dispatchable when 158.5 records it), with
  FR-255, and MARSHL-CAP-165 (the profile list), realized with no text change. AD-19 and AD-27 as written. No new CAP and no
  new FR.

## Boundaries & Constraints

**Always:**
- Correct the argv to what the installed CLI's help shows before any test pins it.
- Keep `BMADLOOP_ADAPTER_BY_PROFILE` and the default `harness_preference` (`core/policy.py:684`) unchanged.
- Run the smoke in a worktree created fresh for it; record the exit code, the elapsed time, whether stdout holds the
  word, and any trust or approval prompt seen.
- Set `verified = true` only when the smoke exits 0 with the word. Otherwise keep `verified = false`, write the
  observation in `notes` and the Spec Change Log, and stop for the operator.
- Record the profile's wire cell in a comment beside the missing `[wrapper]`, from `headroom wrap --help` read in
  the Guild environment (MARSHL-CAP-197's matrix; the `gemini.toml:53-58` precedent).
- Re-point the marshal skill's citations that the change moves
  (`.claude/skills/pyforge-marshal/active/pyforge-marshal/SKILL.md`).
- Run both suites of the station before each commit; read every verdict from its exit code, never through a pipe.

**Never:**
- Never start this Story while its ledger key reads `blocked`, and never flip that key: the operator does.
- Never write `hook_live_verified` here. Steward Story 158.5 writes it, only from an observed live denial.
- Never guess an argv, a model map or an authcheck pattern.
- Never write a user setting of Devin except a D38 trust entry, and never change the `[workspace_trust]` schema
  without the operator's ruling.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** `devin.toml` is a declared stub with a guessed argv and `verified = false`, steward Story 158.5 writes its
hook record and leaves argv and `verified` to marshal, and the Devin CLI is not on this machine (D31)
**When** the operator installs and signs in the Devin CLI, and the profile's argv and authcheck are corrected from the
installed CLI's help and a live probe, with no hook record
**Then** `--harness devin` refuses with `MRS-DISP-003` and its skip reads `MRS-DISP-068` until 158.5's record lands, a
preference `[devin, cursor]` resolves `cursor`, a fixture record reaches `devin`'s binary check, and the rendered launch
carries the prompt once, last
**And** the attended live smoke is recorded as observed, `verified` follows it, the packaged set stays as it is, and
marshal's suites and `lint-types` exit 0

- **AC1 — The binary is installed.** Expected: exit 0 and a version line, recorded, with the operator's sign-in.

  ```bash
  devin --version
  ```

- **AC2 — The corrected profile parses, renders and is refused unattended.** New tests named with `devin`, mirroring
  Story 136.2's AC1. Expected: exit 0. Red first (exit 1, recorded with the failing assertion's text).

  ```bash
  pixi run --frozen -e pyforge-marshal python -m pytest src/shared/packages/pyforge-marshal/tests/unit/test_harness_profile_devin.py -q
  ```

- **AC3 — The packaged set, and the records only those recorded carry.** Expected: exit 0 for each.

  ```bash
  pixi run --frozen -e pyforge-marshal python -m pytest src/shared/packages/pyforge-marshal/tests/unit/test_harness_profile.py -q
  pixi run --frozen -e pyforge-marshal python -m pytest src/shared/packages/pyforge-marshal/tests/meta/test_harness_profiles_live_verified.py -q
  ```

- **AC4 — Live smoke of the launch shape, attended, recorded only as observed.** In a fresh worktree
  (`pixi run --frozen -e pyforge-steward pyforge steward workspace start devin-smoke-136-6`), run the corrected argv with the
  prompt "Reply with the single word HARNESS-OK and do nothing else.", then clean the worktree with
  `pyforge steward workspace clean`. Expected: exit 0 with `HARNESS-OK` on stdout. Otherwise record what was seen and
  stop for the operator.

- **AC5 — Marshal's package suite passes.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-marshal pyforge-marshal-test
  ```

- **AC6 — Marshal's live-tree suite passes.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-marshal pyforge-marshal-live-test
  ```

- **AC7 — Lint and types pass.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild lint-types
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-marshal MARSHL-CAP-306 and MARSHL-CAP-165 (realized, no text change); FR-255 (realized: the record
  MARSHL-CAP-306's gate reads lands on a profile whose launch has been seen to work); AD-19 and AD-27 as written; no new CAP
  and no new FR.
- Dream: `docs/dreams/pyforge-marshal.md`, the 2026-11-30 entry on Phase 3 of the harness parity effort.
- Rulings: D9, D21, D31, D37 and D38, recorded in section 1 of the Tier-3 gap analysis
  `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md`
  (section 6, Phase 3 item 13c); the Fable planning review of `5018d3cb6f`, finding C9.
- Epic: Epic 136.
- Ledger key: `136-6-the-devin-dispatch-profile-launches-the-installed-devin-cli`, `blocked` (D31). It unblocks on the
  act steward Story 158.5 names. Only the operator flips the key.
- Cross-station: steward Story 158.5 depends on this Story; it writes this profile's `hook_live_verified` and evidence
  from a live denial observed under the corrected argv, and adds `devin` to the recorded set of
  `tests/meta/test_harness_profiles_live_verified.py`.
- Landing: its own PR with steward Story 158.5, once the operator unblocks Devin (ruling D37); one writer at a time.
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a
  scoped stamp. That includes `spec-pyforge-core` as co-governor of `pyforge-marshal/src/**`.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code; AC1 is the operator's unblock, and AC4 is
the one attended step.

## Spec Change Log

- 2026-11-30: minted `blocked` after the Fable planning review of `5018d3cb6f` (finding C9: steward Story 158.5
  records onto `devin.toml`, a stub with a guessed argv, and leaves its argv and `verified` to marshal, which no marshal
  Story corrected). Status `blocked` (ruling D31: the Devin CLI is not on this machine); it lands later in its own PR
  with 158.5 (D37). Nothing is implemented.
- 2026-11-30, after the re-review of the fix commit `ee376d331d` and the operator's rulings D46 and D47 of that day:
  two low findings. The stub test that pins `authcheck_args == ()` would red when a probed authcheck lands, before the
  smoke, so its authcheck half moves with the authcheck and only its `verified` half waits for the smoke. The Story
  binds FR-255, the requirement MARSHL-CAP-306's gate realizes. MARSHL-CAP-306 and MARSHL-CAP-165 gain no clause from this Story, so D46
  tags none here. Nothing is implemented.
- 2026-11-30, after the third look at `61b3b08a40` (rulings D49 to D53 of that day; none moves MARSHL-CAP-306 for this
  Story): the surface names the tracked skill version directory, not the `active` link, which marshal's surface gate
  (`MRS-GATE-007`) cannot match, and every command carries `--frozen`. Nothing is implemented.

## Criteria from v6 epics.md (Story 136.6)

As an operator who dispatches stories unattended,
I want marshal's Devin profile corrected from the installed Devin CLI before steward records its hook,
So that the record MARSHL-CAP-306's gate reads admits a launch someone has seen work, not a guessed argv.

**Type:** fix • **Effort:** S • **Deps:** the operator's install and sign-in of the Devin CLI (the act steward Story 158.5 names) unblocks it; Story 136.2 (the `[workspace_trust]` table, if Devin needs it); steward Story 158.5, blocked on the same act, depends on this Story and then writes the record into this profile; their own PR, not the Phase 3 PR (D37), hand order 136.6 then 158.5's record • **FR/AD:** spec-pyforge-marshal:MARSHL-CAP-306 and MARSHL-CAP-165 (realized, no text change); FR-255 (realized); AD-19 and AD-27 as written; no CAP or FR minted
**Flag:** none (`type: fix`, `spec-feature-flag-governance` Q1: it corrects a stub profile that MARSHL-CAP-306's gate already refuses until recorded)
**Surface:** `src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles/devin.toml`, `src/shared/packages/pyforge-marshal/tests/unit/test_harness_profile_devin.py` (new), `src/shared/packages/pyforge-marshal/tests/unit/test_harness_profile.py`, `.claude/skills/pyforge-marshal/*/pyforge-marshal/SKILL.md` (the tracked version directory `active` names)
**Spec:** `planning-artifacts/specs/spec-136-6-the-devin-dispatch-profile-launches-the-installed-devin-cli.md`
**Given** `devin.toml` is a declared stub from 2026-08-27 with a guessed argv and `verified = false`; steward Story 158.5 writes its hook record and leaves argv and `verified` to marshal, which no marshal Story corrected (Fable review of `5018d3cb6f`, C9); the Devin CLI is not on this machine (D31).
**When** the operator installs and signs in the Devin CLI, and the profile's argv and authcheck are corrected from the installed CLI's help and a live probe, with no hook record; a Devin trust store, if it has one, follows D38 or stops for the operator.
**Then** `--harness devin` refuses with `MRS-DISP-003`, its skip reading `MRS-DISP-068`, until 158.5's record lands. A preference `[devin, cursor]` resolves `cursor`. With a fixture record, the walk reaches `devin`'s binary check. The rendered launch carries the prompt once, last.
**And** an attended live smoke in a fresh worktree is recorded only as observed, `verified` follows it, and marshal's suites and `lint-types` exit 0.
**Status:** blocked (D31: the Devin CLI is not on this machine; unblocks when the operator installs it, so `devin --version` exits 0 from the host `PATH`, and signs it in, the act steward 158.5 names; lands later in its own PR with 158.5, D37)

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-REQ-255` (FR-255). Restored: `MARSHL-REQ-255` from `archive-v6/epics.md` line 12716 (Story 136.6's `**FR/AD:**` line: `FR-255`).
