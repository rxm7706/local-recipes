---
title: '136.3: a Codex dispatch profile launches codex once its hook is live-verified'
type: 'feature'
created: '2026-11-30'
status: 'blocked'
story: 136-3-a-codex-dispatch-profile-launches-codex-once-its-hook-is-live-verified
spec: spec-pyforge-marshal
difficulty: 'medium'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
flag-exempt: detector-or-gate   # the profile is input to CAP-306's gate, which refuses it until a live denial is recorded; a flag over it would be a second switch on one gate (spec-feature-flag-governance Q1; roster list)
surface:
  - 'src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles/codex.toml'
  - 'src/shared/packages/pyforge-marshal/tests/unit/test_harness_profile_codex.py'
  - 'src/shared/packages/pyforge-marshal/tests/unit/test_harness_profile.py'
  - '_bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-136-3-a-codex-dispatch-profile-launches-codex-once-its-hook-is-live-verified.md'
context:
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-pyforge-marshal/SPEC.md
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-135-1-an-unattended-dispatch-runs-only-on-a-harness-whose-deny-hook-is-live-verified.md
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-136-2-an-antigravity-dispatch-profile-launches-agy-once-its-hook-is-live-verified.md
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/epics.md
  - docs/dreams/pyforge-marshal.md
  - AGENTS.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** Ruling D17 makes Codex first-class, with its dispatch profile following D9. D21 puts it in the Phase 3
rollout. CAP-306 says "Codex gets a profile then". Marshal holds no Codex profile; the packaged set is `claude`,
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

  A prompt that needs a per-profile prefix is a CAP-306 text change. Stop for the operator rather than add a profile
  field here.
- **Workspace trust (ruling D34).** D34's rule for agy holds for Codex when this Story unblocks: marshal writes
  Codex's project trust only for a dispatch worktree it created under a loop home, by exact path, once, journaled, as
  Story 136.2 does for agy and `seed-claude-consent` does for Claude. The profile declares where Codex keeps that
  trust in Story 136.2's `[workspace_trust]` table, read from the installed CLI's documentation and config, never
  guessed. D34 covers workspace trust only. Codex's per-hook review ("Hooks need review: trust all") is not
  workspace trust, and bypassing it stays the operator's ruling.

Ledger key: `136-3-a-codex-dispatch-profile-launches-codex-once-its-hook-is-live-verified`, `blocked` (D31). Type /
Effort / Deps: feature / M / S-136.2 (the `[workspace_trust]` table and the trust write, D34); scribe Story 43.3 (ruling
D33: the curated `.agents/skills` set carries `bmad-build-auto`); the operator's install of the `codex` CLI unblocks
it; steward Story 158.3, blocked on the same install, then writes the record into this profile from a live denial;
same PR, hand order. Flag: `flag-exempt: detector-or-gate`.

### Living CAP citations

- spec-pyforge-marshal CAP-306, amended 2026-11-30: Codex gets a new profile, `codex.toml`, and its workspace trust
  follows D34. CAP-165 and CAP-246 are realized with no text change. AD-11's write target (e) (amended 2026-11-30)
  covers the trust write; no other AD moves.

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
  the Guild environment (CAP-197's matrix; the `gemini.toml:53-58` precedent).
- Run both suites of the station before each commit; read every verdict from its exit code, never through a pipe.
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never start this Story while its ledger key reads `blocked`. Only the operator flips it.
- Never write `hook_live_verified` here. Steward Story 158.3 writes it, only from an observed live denial.
- Never write Codex's trust for any path but a dispatch worktree marshal created under a loop home (D34): never `~`,
  a loop-home root, the primary checkout or a prefix. Never change or remove an existing trust entry, and never write
  a hook-trust bypass or any other user setting of Codex.
- Never pass `--dangerously-bypass-hook-trust` without the operator's ruling.
- Never guess a model map or an authcheck pattern.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** Codex is first-class (D17, D21), marshal has no Codex profile, and no `codex` binary is on this machine
(D31)
**When** the operator installs the `codex` CLI (0.139 or later) and signs it in, and a packaged `codex` profile
launches `codex exec` with the flags its installed help confirms, with no hook record
**Then** `--harness codex` refuses with `MRS-DISP-003` and its skip reads `MRS-DISP-068`. A preference
`[codex, cursor]` resolves `cursor`. With a fixture record, the walk reaches `codex`'s binary check. The rendered
launch carries the prompt once, last
**And** the packaged set is seven, the bmad-loop adapter map is unchanged, the attended live smoke is recorded as
observed, and marshal's suites pass

- **AC1 — The binary is installed.** Expected: exit 0 and a version of 0.139 or later, recorded. This step unblocks
  the Story.

  ```bash
  codex --version
  ```

- **AC2 — The profile parses, renders and is refused unattended, and its trust follows D34.** New tests named with
  `codex`, mirroring Story 136.2's AC1 and AC3: the Codex trust entry is written once, journaled, only for a dispatch
  worktree under a loop home, and every other path is refused with no write. Expected: exit 0. Red first (exit 1,
  recorded).

  ```bash
  pixi run -e pyforge-marshal python -m pytest src/shared/packages/pyforge-marshal/tests/unit -q -k codex
  ```

- **AC3 — The packaged set is seven profiles, and no profile but those recorded carries a record.** Expected: exit 0
  for each.

  ```bash
  pixi run -e pyforge-marshal python -m pytest src/shared/packages/pyforge-marshal/tests/unit/test_harness_profile.py -q
  pixi run -e pyforge-marshal python -m pytest src/shared/packages/pyforge-marshal/tests/meta/test_harness_profiles_live_verified.py -q
  ```

- **AC4 — Live smoke of the launch shape, attended, recorded only as observed.**
  1. Make a fresh worktree:

     ```bash
     pixi run -e pyforge-steward pyforge steward workspace start codex-smoke-136-3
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
  pixi run -e pyforge-marshal pyforge-marshal-test
  ```

- **AC6 — Marshal's suites pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-marshal pyforge-marshal-live-test
  ```

- **AC7 — Lint and types pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild lint-types
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-marshal CAP-306 (amended 2026-11-30; FR-255 amended with it); CAP-165 and CAP-246
  (realized); no AD moves.
- Dream: `docs/dreams/pyforge-marshal.md`, the 2026-11-30 entry on Phase 3 of the harness parity effort.
- Rulings: D8, D9, D17, D21, D30, D31, D33 and D34, recorded in section 1 of the Tier-3 gap analysis
  `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md`
  (section 6, Phase 3 item 13c).
- Epic: Epic 136.
- Ledger key: `136-3-a-codex-dispatch-profile-launches-codex-once-its-hook-is-live-verified`, `blocked` (D31). It
  unblocks when the operator installs the `codex` CLI (0.139 or later, on the dispatch `PATH`) and signs it in. Only
  the operator flips the key.
- Cross-station: steward Story 158.3 (`.codex/hooks.json` and `.codex/config.toml`, blocked on the same install)
  writes this profile's record from a live denial. It observes that denial under this profile's flags, in a fresh
  worktree like the one a dispatch creates, and adds `codex` to the recorded set of
  `tests/meta/test_harness_profiles_live_verified.py`. The dispatch prompt names `bmad-build-auto`. Codex finds skills
  under `.agents/skills`, and ruling D33 adds `bmad-build-auto` to the curated set scribe Story 43.3 tracks there, so
  this Story relies on 43.3 for the skill.
- Within marshal: Story 136.2 adds the `[workspace_trust]` table and the trust write this Story reuses for Codex
  (D34). Hand order: 136.2, then this Story.
- Landing: branch `harness-parity-phase3`, one PR for all of Phase 3 (ruling D30), if it unblocks before the PR lands.
  Otherwise the key stays `blocked` on `main`.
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
