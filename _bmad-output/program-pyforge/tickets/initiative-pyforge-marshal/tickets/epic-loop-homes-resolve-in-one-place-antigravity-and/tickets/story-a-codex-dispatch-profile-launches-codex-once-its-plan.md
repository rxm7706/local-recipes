---
title: '136.3: a Codex dispatch profile launches codex once its hook is live-verified'
type: feature
ticket: 3
created: '2026-11-30'
status: blocked
story: 136-3-a-codex-dispatch-profile-launches-codex-once-its-hook-is-live-verified
spec: spec-pyforge-marshal
difficulty: 'medium'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
flag-exempt: detector-or-gate   # the profile is input to CAP-306's gate, which refuses it until a live denial is recorded; a flag over it would be a second switch on one gate (spec-feature-flag-governance Q1; roster list)
surface:
  - 'src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles/codex.toml'
  - 'src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/harness_profile.py'
  - 'src/shared/packages/pyforge-marshal/src/pyforge/marshal/adapters/workspace_trust.py'
  - 'src/shared/packages/pyforge-marshal/tests/unit/test_harness_profile_codex.py'
  - 'src/shared/packages/pyforge-marshal/tests/unit/test_harness_profile.py'
  - 'src/shared/packages/pyforge-marshal/tests/unit/test_workspace_trust.py'
  - '.claude/skills/pyforge-marshal/*/pyforge-marshal/SKILL.md'
  - '_bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-136-3-a-codex-dispatch-profile-launches-codex-once-its-hook-is-live-verified.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-an-unattended-dispatch-waits-for-a-live-verified/tickets/story-an-unattended-dispatch-runs-only-on-a-harness-wh-plan.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-loop-homes-resolve-in-one-place-antigravity-and/tickets/story-an-antigravity-dispatch-profile-launches-agy-onc-plan.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
  - docs/dreams/pyforge-marshal.md
  - AGENTS.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** Ruling D17 makes Codex first-class, with its dispatch profile following D9. D21 puts it in the Phase 3
rollout. MARSHL-CAP-306 says "Codex gets a profile then". Marshal holds no Codex profile; the packaged set is `claude`,
`cursor`, `copilot`, `gemini` and `devin` (`tests/unit/test_harness_profile.py:115-117`), plus `antigravity` after
Story 136.2. Facts read on 2026-11-30:

- **No `codex` binary is on `PATH`.** A `~/.codex/` directory exists, with sessions, rules, skills and sqlite stores
  from an earlier install. Ruling D31 mints this Story blocked until the operator installs the CLI.
- **bmad-loop ships a `codex` adapter profile** (`bmad_loop/data/profiles/codex.toml:1-22`, installed in the Guild
  environment). It records:
  - binary `codex`, Codex 0.139 or later;
  - `--dangerously-bypass-approvals-and-sandbox`, `--model`, and skills under `.agents/skills`;
  - hooks in `.codex/hooks.json`;
  - a slash command is not expanded in the initial prompt; a skill attaches by its `$name` mention;
  - on first run, the operator must accept workspace trust and then "Hooks need review: trust all". Untrusted hooks
    silently never fire.
- **Codex's documentation** (research note 01, section 6 d, lines 449-458) says:
  - `.codex/hooks.json` loads in trusted projects only, with a per-hook hash review;
  - `--dangerously-bypass-hook-trust` exists;
  - a `PreToolUse` deny has Claude's shape, and exit 2 blocks.
- **A dispatch runs in a fresh worktree** (`core/dispatch.py:77-78`, `:600-607`), which Codex has never trusted. The
  repo's hooks may not fire there. Whether they do is the first thing to verify.

**Approach:** When the operator unblocks it, add `data/harness_profiles/codex.toml`. The argv below comes from the
upstream documentation and bmad-loop's profile; nothing in it is verified yet:

```toml
name = "codex"
binary = "codex"
argv = ["exec", "--dangerously-bypass-approvals-and-sandbox", "--cd", "{worktree}", "{prompt}"]
authcheck_note = "..."   # or authcheck_args = ["login", "status"] with a pattern, only if the live probe shows it
verified = false         # true only after this Story's live smoke, with its date in notes
notes = "..."
```

- **What the profile leaves out:**
  - no model flags until a tier is verified against Codex's model ids (`MRS-DISP-029` omits them);
  - no wrapper, no fix templates, no `[model_list]`;
  - no hook record. The walk skips the profile with `MRS-DISP-068` until steward Story 158.3 writes the record from a
    live denial (`adapters/harness_bmadbuild.py:125-134`, `:358-365`).
- **Tests first, shown red.** They follow Story 136.2's (`-k codex`). The packaged-set tests name seven profiles.
- **Then, on the installed CLI, verify:**
  - the `exec` flags, from `codex exec --help`;
  - one attended live smoke in a fresh worktree;
  - whether trust or hook review blocks `exec` there;
  - whether the dispatch prompt's plain "Run bmad-build-auto" attaches the skill
    (`adapters/harness_bmadbuild.py:434-442`), or Codex needs `$bmad-build-auto`.

  A prompt that needs a per-profile prefix is a MARSHL-CAP-306 text change. Stop for the operator rather than add a profile
  field here.
- **Workspace trust (ruling D34, restated by D38).** The rule Story 136.2 builds for agy holds for Codex when this
  Story unblocks: marshal writes Codex's project trust only for exactly the path `dispatch_worktree_path()` returns for
  the run, once, journaled, as `seed-claude-consent` does for Claude, and the dispatch refuses with `MRS-DISP-003`,
  the reason named, when that path is not trusted after the write. The step is 136.2's: it runs after the run's
  intent is journaled and before the launch, holds `FsPort.acquire_advisory_lock` on the settings file across its
  read, write and read-back, re-reads the list right before the launch, and refuses a path-component ancestor, never
  a string prefix (the re-review of `ee376d331d`, R4, M5 and a low finding). D34 covers workspace trust only.
  Codex's per-hook review ("Hooks need review: trust all") is not workspace trust, and bypassing it stays the
  operator's ruling.
- **Codex's trust store may not fit 136.2's table** (Fable review of `5018d3cb6f`, finding C13). 136.2's
  `[workspace_trust]` names a JSON settings file and the key of a list of paths. The review reports that Codex keeps
  project trust in its user config, `~/.codex/config.toml`, as a TOML table keyed by path
  (`[projects."<path>"]` with `trust_level = "trusted"`). Read the shape from the installed CLI's documentation and
  config, never guess it. If it is a table, the profile's `[workspace_trust]` schema and `adapters/workspace_trust.py`
  change, and that is a MARSHL-CAP-306 text change: stop for the operator before writing either.

**Blocked (ruling D31).** The exact act that unblocks this Story is the one that unblocks steward Story 158.3: the
operator installs the `codex` CLI, 0.139 or later, so `codex --version` exits 0 from the host (dispatch) `PATH`, signs
it in, and trusts this repository as a Codex project, so `.codex/hooks.json` and `.codex/config.toml` load. Only the
operator flips the ledger key from `blocked`. It lands later in its own PR, with 158.3, not in the Phase 3 PR (ruling
D37).

Ledger key: `136-3-a-codex-dispatch-profile-launches-codex-once-its-hook-is-live-verified`, `blocked` (D31). Type /
Effort / Deps: feature / M / S-136.2 (the `[workspace_trust]` table and the trust write, D34 restated by D38); scribe
Story 43.3 (ruling D33: the curated `.agents/skills` set carries `bmad-build-auto`); the operator's unblock act above;
steward Story 158.3, blocked on the same act, then writes the record into this profile from a live denial; one PR,
hand order 136.3 then 158.3. Flag: `flag-exempt: detector-or-gate`.

### Living CAP citations

- spec-pyforge-marshal MARSHL-CAP-306, amended 2026-11-30: Codex gets a new profile, `codex.toml`, and its workspace trust
  follows D34 as restated by D38. MARSHL-CAP-306's Codex clauses and MARSHL-CAP-165's `codex` entry read
  `(unbuilt; Story 136.3, blocked)` until this Story lands (ruling D46). MARSHL-CAP-246 is realized with no text change.
  AD-11's write target (e) (amended 2026-11-30, restated for D38, with its lock for R4) covers the trust write; no
  other AD moves.

## Boundaries & Constraints

**Always:**
- Ship the profile with no `hook_live_verified` and no `hook_live_verified_evidence`.
- Keep `BMADLOOP_ADAPTER_BY_PROFILE` at `{claude, gemini, copilot}` and the default `harness_preference`
  (`core/policy.py:684`) unchanged.
- Correct the argv to what `codex exec --help` shows on the installed version before any test pins it. Record the
  version and the help text's flags in the Spec Change Log.
- Run the smoke in a worktree created fresh for it, with a one-word, no-tool prompt. Record the exit code, the
  elapsed time, whether stdout holds the word, and any trust or hook-review prompt seen.
- Set `verified = true` only when the smoke exits 0 with the word. Otherwise keep `verified = false`, write the
  observation in `notes` and the Spec Change Log, and stop for the operator.
- Record the profile's wire cell in a comment beside the missing `[wrapper]`, from `headroom wrap --help` read in
  the Guild environment (MARSHL-CAP-197's matrix; the `gemini.toml:53-58` precedent).
- Re-point the marshal skill's citations that the change moves
  (`.claude/skills/pyforge-marshal/active/pyforge-marshal/SKILL.md`).
- At landing, append one memlog `decision` to `spec-pyforge-marshal` that drops the `(unbuilt; Story 136.3, blocked)`
  tags from MARSHL-CAP-306 and MARSHL-CAP-165, with each CAP's full new text, for the render (ruling D46).
- Run both suites of the station before each commit; read every verdict from its exit code, never through a pipe.
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on the branch.

**Never:**
- Never start this Story while its ledger key reads `blocked`. Only the operator flips it.
- Never write `hook_live_verified` here. Steward Story 158.3 writes it, only from an observed live denial.
- Never write Codex's trust for any path but the one `dispatch_worktree_path()` returns for the run (D38): never `~`,
  a loop-home root, the primary checkout or a prefix. Never change or remove an existing trust entry, and never write
  a hook-trust bypass or any other user setting of Codex.
- Never change the `[workspace_trust]` schema or the trust adapter for Codex's store without the operator's ruling.
- Never pass `--dangerously-bypass-hook-trust` without the operator's ruling.
- Never guess a model map or an authcheck pattern.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** Codex is first-class (D17, D21), marshal has no Codex profile, and no `codex` binary is on this machine
(D31)
**When** the operator installs the `codex` CLI (0.139 or later), signs it in and trusts this repository as a Codex
project, and a packaged `codex` profile launches `codex exec` with the flags its installed help confirms, with no hook
record
**Then** `--harness codex` refuses with `MRS-DISP-003` and its skip reads `MRS-DISP-068`. A preference
`[codex, cursor]` resolves `cursor`. With a fixture record, the walk reaches `codex`'s binary check. The rendered
launch carries the prompt once, last. Codex's trust is written only for the path `dispatch_worktree_path()` returns
for the run, and a run whose path is not trusted after the write refuses with `MRS-DISP-003`
**And** the packaged set is seven, the bmad-loop adapter map is unchanged, the attended live smoke is recorded as
observed, and marshal's suites pass

- **AC1 — The binary is installed.** Expected: exit 0 and a version of 0.139 or later, recorded, with the operator's
  sign-in and project trust (the unblock act above) recorded beside it.

  ```bash
  codex --version
  ```

- **AC2 — The profile parses, renders and is refused unattended, and its trust follows D38.** New tests named with
  `codex`, mirroring Story 136.2's AC1 and AC3: the Codex trust entry is written once, journaled, only for the path
  `dispatch_worktree_path()` returns for the run; `~`, the primary checkout, a loop-home root and a prefix are refused
  with no write; and a run whose path is not trusted after the write refuses with `MRS-DISP-003`. Expected: exit 0.
  Red first (exit 1, recorded with the failing assertion's text).

  ```bash
  pixi run --frozen -e pyforge-marshal python -m pytest src/shared/packages/pyforge-marshal/tests/unit -q -k codex
  ```

- **AC3 — The packaged set is seven profiles, and no profile but those recorded carries a record.** Expected: exit 0
  for each.

  ```bash
  pixi run --frozen -e pyforge-marshal python -m pytest src/shared/packages/pyforge-marshal/tests/unit/test_harness_profile.py -q
  pixi run --frozen -e pyforge-marshal python -m pytest src/shared/packages/pyforge-marshal/tests/meta/test_harness_profiles_live_verified.py -q
  ```

- **AC4 — Live smoke of the launch shape, attended, recorded only as observed.**
  1. Make a fresh worktree:

     ```bash
     pixi run --frozen -e pyforge-steward pyforge steward workspace start codex-smoke-136-3
     ```

  2. From that worktree's root, run:

     ```bash
     codex exec --dangerously-bypass-approvals-and-sandbox "Reply with the single word HARNESS-OK and do nothing else."
     ```

     Use the flags AC2's tests pin.
  3. Clean the worktree with `pyforge steward workspace clean`.

  Expected: exit 0 with `HARNESS-OK` on stdout. Otherwise record what was seen and stop for the operator.

- **AC5 — Marshal's suites pass.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-marshal pyforge-marshal-test
  ```

- **AC6 — Marshal's suites pass.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-marshal pyforge-marshal-live-test
  ```

- **AC7 — Lint and types pass.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild lint-types
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-marshal MARSHL-CAP-306 (amended 2026-11-30; FR-255 amended with it; its Codex clauses read
  `(unbuilt; Story 136.3, blocked)`, ruling D46); MARSHL-CAP-165 (its `codex` entry tagged the same way) and MARSHL-CAP-246
  (realized); AD-11's write target (e) as Story 136.2 leaves it; no AD moves in this Story.
- Dream: `docs/dreams/pyforge-marshal.md`, the 2026-11-30 entry on Phase 3 of the harness parity effort.
- Rulings: D8, D9, D17, D21, D30 (as amended by D37), D31, D33, D34 and D38, recorded in section 1 of the Tier-3 gap
  analysis
  `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md`
  (section 6, Phase 3 item 13c).
- Epic: Epic 136.
- Ledger key: `136-3-a-codex-dispatch-profile-launches-codex-once-its-hook-is-live-verified`, `blocked` (D31). It
  unblocks on the act steward Story 158.3 names: the operator installs the `codex` CLI (0.139 or later, so
  `codex --version` exits 0 from the host `PATH`), signs it in, and trusts this repository as a Codex project. Only
  the operator flips the key.
- Cross-station: steward Story 158.3 (`.codex/hooks.json` and `.codex/config.toml`, blocked on the same install)
  writes this profile's record from a live denial. It observes that denial under this profile's flags, in a fresh
  worktree like the one a dispatch creates, and adds `codex` to the recorded set of
  `tests/meta/test_harness_profiles_live_verified.py`. The dispatch prompt names `bmad-build-auto`. Codex finds skills
  under `.agents/skills`, and ruling D33 adds `bmad-build-auto` to the curated set scribe Story 43.3 tracks there, so
  this Story relies on 43.3 for the skill.
- Within marshal: Story 136.2 adds the `[workspace_trust]` table and the trust write this Story reuses for Codex
  (D34 restated by D38). Hand order: 136.2, then this Story.
- Landing: not in the Phase 3 PR (ruling D37, which amends D30). The key stays `blocked` on `main`; once the operator
  unblocks it, this Story lands in its own PR with steward Story 158.3, from a branch off `origin/main`.
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a
  scoped stamp. That includes `spec-pyforge-core` as co-governor of `pyforge-marshal/src/**`.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code; AC1 is the operator's unblock, and AC4 is
the one attended step.

## Spec Change Log

- 2026-11-30: minted in the planning commit of branch `harness-parity-phase3` from the station Dream's entry of that
  date and the operator's rulings it names. Status `blocked` (ruling D31: no `codex` binary on this machine; a
  `~/.codex/` directory exists). It unblocks on the operator's install. The argv is read from upstream documentation
  and bmad-loop's `codex` profile, not verified. Ruling D34 extends 136.2's trust rule to Codex, and ruling D33 makes
  scribe Story 43.3 its skill dependency. Nothing is implemented.
- 2026-11-30, after the Fable planning review of `5018d3cb6f` and the operator's rulings D37 and D38 of that day:
  landing is its own PR with steward 158.3 once unblocked, never the Phase 3 PR (A1, D37); the trust rule targets
  exactly the path `dispatch_worktree_path()` returns and fails closed with `MRS-DISP-003` (A2, D38); the unblock act
  matches 158.3's, with the 0.139 floor (a low finding); C13: AC2's trust tests need `core/harness_profile.py`,
  `adapters/workspace_trust.py`, `tests/unit/test_workspace_trust.py` and the marshal skill in the surface, and a TOML
  trust table would be a schema change to stop on. Nothing is implemented.
- 2026-11-30, after the re-review of the fix commit `ee376d331d` and the operator's rulings D46 and D47 of that day:
  the Codex trust write reuses 136.2's step as the re-review fixed it (its slot after the intent journal, the advisory
  lock across read, write and read-back, the re-check right before the launch, and a prefix read as a path-component
  ancestor). D46: MARSHL-CAP-306's Codex clauses and MARSHL-CAP-165's `codex` entry read `(unbuilt; Story 136.3, blocked)` until this
  Story lands. Nothing is implemented.
- 2026-11-30, after the third look at `61b3b08a40` and the operator's ruling D50 of that day: the trust write's lock
  is Story 136.7's corrected primitive, reached through Story 136.2, which depends on 136.7, so this Story's Deps do
  not move. The surface names the tracked skill version directory, not the `active` link, which marshal's surface
  gate (`MRS-GATE-007`) cannot match, and every command carries `--frozen`. Nothing is implemented.

## Criteria from v6 epics.md (Story 136.3)

As an operator who dispatches stories unattended,
I want a dispatch profile for the Codex CLI that stays refused until its deny hook is live-verified,
So that Codex, a first-class harness, becomes dispatchable the day steward records its hook.

**Type:** feature • **Effort:** M • **Deps:** S-136.2 (the `[workspace_trust]` table and the trust write, D34 restated by D38, with its lock and re-check); scribe Story 43.3 (ruling D33: the curated `.agents/skills` set carries `bmad-build-auto`); the operator's unblock act (below) unblocks it; steward Story 158.3, blocked on the same act, then writes the record into this profile; their own PR, not the Phase 3 PR (D37), hand order 136.3 then 158.3 • **FR/AD:** spec-pyforge-marshal:MARSHL-CAP-306 (amended 2026-11-30, and for D38; its Codex clauses tagged `(unbuilt; Story 136.3, blocked)`, D46); FR-255 (amended with it); MARSHL-CAP-165 (its `codex` entry tagged the same way) and MARSHL-CAP-246 (realized); AD-11's write target (e) (amended 2026-11-30, restated for D38, with its lock); no other AD moves
**Flag:** `flag-exempt: detector-or-gate` (the gate's input, refused by the gate until recorded)
**Surface:** `src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles/codex.toml` (new), `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/harness_profile.py`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/adapters/workspace_trust.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_harness_profile_codex.py` (new), `src/shared/packages/pyforge-marshal/tests/unit/test_harness_profile.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_workspace_trust.py`, `.claude/skills/pyforge-marshal/*/pyforge-marshal/SKILL.md` (the tracked version directory `active` names)
**Spec:** `planning-artifacts/specs/spec-136-3-a-codex-dispatch-profile-launches-codex-once-its-hook-is-live-verified.md`
**Given** Codex is first-class (D17, D21) and marshal has no Codex profile. No `codex` binary is on this machine (D31).
**When** the operator installs the `codex` CLI (0.139 or later), signs it in and trusts this repository as a Codex
project. A packaged `codex` profile then launches `codex exec` with the flags its installed help confirms, with no
hook record. Marshal writes Codex's project trust only for exactly the path `dispatch_worktree_path()` returns for the
run, once, journaled, as Story 136.2 does for agy, and refuses the run with `MRS-DISP-003` when that path is not
trusted after the write (D34 restated by D38). If Codex keeps trust in a TOML table keyed by path rather than a JSON
list, that schema change stops for the operator.
**Then** `--harness codex` refuses with `MRS-DISP-003`, its skip reading `MRS-DISP-068`. A preference
`[codex, cursor]` resolves `cursor`. With a fixture record, the walk reaches `codex`'s binary check. The packaged set
is seven.
**And** an attended live smoke in a fresh worktree is recorded only as observed, `verified` follows it, and marshal's
suites and `lint-types` exit 0.
**Status:** blocked (D31: no `codex` CLI on this machine; unblocks when the operator installs it, 0.139 or later, so `codex --version` exits 0 from the host `PATH`, signs it in, and trusts this repository as a Codex project, the act steward 158.3 names; lands later in its own PR, D37)

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-REQ-255` (FR-255). Restored: `MARSHL-REQ-255` from `archive-v6/epics.md` line 12660 (Story 136.3's `**FR/AD:**` line: `FR-255`).
