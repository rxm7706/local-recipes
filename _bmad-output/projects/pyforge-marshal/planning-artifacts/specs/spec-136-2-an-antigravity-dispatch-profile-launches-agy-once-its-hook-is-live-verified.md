---
title: '136.2: an Antigravity dispatch profile launches agy once its hook is live-verified'
type: 'feature'
created: '2026-11-30'
status: 'draft'
story: 136-2-an-antigravity-dispatch-profile-launches-agy-once-its-hook-is-live-verified
spec: spec-pyforge-marshal
difficulty: 'medium'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
flag-exempt: detector-or-gate   # the profile is input to CAP-306's gate, which refuses it until a live denial is recorded; a flag over it would be a second switch on one gate (spec-feature-flag-governance Q1; roster list)
surface:
  - 'src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles/antigravity.toml'
  - 'src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/harness_profile.py'
  - 'src/shared/packages/pyforge-marshal/src/pyforge/marshal/adapters/workspace_trust.py'
  - 'src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py'
  - 'src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch.py'
  - 'src/shared/packages/pyforge-marshal/tests/unit/test_harness_profile_antigravity.py'
  - 'src/shared/packages/pyforge-marshal/tests/unit/test_harness_profile.py'
  - 'src/shared/packages/pyforge-marshal/tests/unit/test_workspace_trust.py'
  - 'src/shared/packages/pyforge-marshal/tests/meta/test_ad11_write_boundary.py'
  - '_bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-136-2-an-antigravity-dispatch-profile-launches-agy-once-its-hook-is-live-verified.md'
context:
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-pyforge-marshal/SPEC.md
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-135-1-an-unattended-dispatch-runs-only-on-a-harness-whose-deny-hook-is-live-verified.md
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/epics.md
  - docs/dreams/pyforge-marshal.md
  - AGENTS.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** Ruling D21 makes Antigravity a first-class harness. Ruling D9 lets marshal dispatch to it only once its
deny hook is live-verified. CAP-306 names it "Antigravity (Gemini)", but no marshal profile launches the Antigravity
CLI, `agy`. Facts read on 2026-11-30:

- **The `gemini` profile is the Gemini CLI's.** It launches `gemini --skip-trust --yolo -m … -p …`
  (`data/harness_profiles/gemini.toml:17-25`), looks in `.pixi/envs/pyforge-guild/bin` (`:27`), and maps marshal's
  tiers to Gemini CLI model ids (`:40-43`). It is mapped to bmad-loop's `gemini` adapter
  (`core/harness_profile.py:264-270`). On this machine the `gemini` binary sits only in
  `.pixi/envs/local-recipes/bin`, as an npm global. The Gemini CLI was retired for unpaid and Google One users on
  2026-06-18, and `agy` replaces it (research note 01, lines 14-15). Its hook is `.gemini/settings.json` `BeforeTool`.
- **`agy` 1.1.19 is on the operator's `PATH`** (`~/.local/bin/agy`). `agy --help` lists:
  - `-p`/`--print`: run a single prompt non-interactively;
  - `--print-timeout` (default `5m0s`);
  - `--dangerously-skip-permissions`;
  - `--model`, `--output-format`, `--add-dir` and `--sandbox`;
  - the subcommands `agent(s)`, `changelog`, `help`, `install`, `mcp`, `models`, `plugin(s)` and `update`. None checks
    auth.

  Its usage header is Go's `flag` package ("Usage of agy:"), so every flag must come before the first positional.
  Its hook surface is `.agents/hooks.json` `PreToolUse` (research note 01, lines 310-315), steward Story 158.2's.
- **Workspace trust.** bmad-loop ships an `antigravity` adapter profile, verified against agy 1.1.3. Its comment
  records three things (`bmad_loop/data/profiles/antigravity.toml:27-34`, installed in the Guild environment):
  - agy gates every workspace on `trustedWorkspaces`, matched by exact path;
  - it blocks on an interactive trust dialog;
  - `--dangerously-skip-permissions` does not bypass it.

  The changelog (`agy changelog`, read 2026-11-30) says hooks in `<workspace>/.agents/hooks.json` load once the
  folder is trusted. agy 1.1.19 keeps that list in `~/.gemini/antigravity-cli/settings.json`, key
  `trustedWorkspaces` (read 2026-11-30). A dispatch runs in a fresh worktree, `<repo>/.worktrees/dispatch-<slug>-<key>`
  (`core/dispatch.py:77-78`, `:600-607`). That path is untrusted the first time, so without a trust entry the hook
  that steward Story 158.2 verifies would never load there.
- **Ruling D34 (operator, 2026-11-30, "Yes, dispatch worktrees only").** Marshal writes agy trust only for worktrees
  under loop homes it creates, journaled, as `seed-claude-consent` does for Claude (`scripts/seed_claude_consent.py`,
  the operator decision of 2026-07-31: exact paths only, each a git worktree under the loop root; never `~`, never the
  main checkout, never a prefix; the previous file kept). The same rule holds for Codex when Story 136.3 unblocks.
- **The skill.** The dispatch prompt names `bmad-build-auto` (`adapters/harness_bmadbuild.py:434-442`), and agy reads
  skills from `.agents/skills` (bmad-loop's `antigravity` profile, `skill_tree`). A dispatch worktree is a fresh
  checkout, so it holds only the tracked links. Ruling D33 adds `bmad-build-auto` to the curated set scribe Story 43.3
  tracks there, so this Story relies on 43.3 for the skill.

**Approach:** A new packaged profile, `data/harness_profiles/antigravity.toml`. The `gemini` profile is not repointed,
for three reasons:

- a hook record proves one hook surface, and the two CLIs read different files;
- `gemini` maps to bmad-loop's `gemini` adapter, so a repoint would make dispatch launch `agy` and spin launch
  `gemini` under one name;
- bmad-loop already names this harness `antigravity`.

The profile:

```toml
name = "antigravity"
binary = "agy"
argv = ["--dangerously-skip-permissions", "--print-timeout", "24h", "-p", "{prompt}"]
authcheck_note = "agy 1.1.19 has no auth-status subcommand; a failed sign-in surfaces in session.log."
verified = false   # true only after this Story's live smoke, with its date in notes
notes = "..."

[workspace_trust]   # D34; the key names are the implementer's, the two values are agy 1.1.19's
settings_file = "~/.gemini/antigravity-cli/settings.json"
list_key = "trustedWorkspaces"
```

- **Flag order.** Every flag precedes `-p {prompt}`. That holds whether `-p` takes the prompt as its value or as the
  first positional.
- **`--print-timeout 24h`.** It matches marshal's default per-story ceiling, `max_wall_clock_minutes_per_story` 1,440
  (`core/policy.py:596`). agy's 5-minute default would end every story session early. The supervisor, not the CLI,
  owns the stop condition (the Spec's Constraint "The supervisor observes from outside").
- **What the profile leaves out:**
  - no `model_args` and no `model_map`: no marshal tier is a verified agy model id, so the walk omits the model with
    `MRS-DISP-029`, as `copilot` does;
  - no `[wrapper]`;
  - no `resume_argv` or `fix_only_argv`: a verify fix turn refuses naming the profile (CAP-286's existing refusal);
  - no `[model_list]`;
  - no `fallback_bin_dirs`;
  - no hook record. The walk skips the profile with `MRS-DISP-068` until steward Story 158.2 writes the record from a
    live denial (`adapters/harness_bmadbuild.py:125-134`, `:358-365`).
- **The profile loads with no loader change.** The loader reads every `*.toml` in the directory
  (`core/harness_profile.py:788-800`), and the wheel force-includes it (`pyforge-marshal/pyproject.toml:68-69`).
- **Workspace trust (D34).** The profile declares where its harness keeps workspace trust, in a `[workspace_trust]`
  table: the settings file and its list key (`~/.gemini/antigravity-cli/settings.json` and `trustedWorkspaces` for
  agy 1.1.19). `core/harness_profile.py` parses it, so no code branches on a harness name (AD-19). A repo overlay may
  clear the table, never set or change it (AD-27). When dispatch creates its worktree for a profile that declares the
  table, and that worktree lies under a loop home marshal created (the root `cli/init.py`'s `_loop_home_root`
  resolves, which Story 136.1 moves to `pyforge.core.loop_home.loop_home_root`), a new adapter,
  `adapters/workspace_trust.py`, adds the worktree's exact resolved path to the list:
  - once, and never when it is already there;
  - atomically, keeping the previous file beside it, as `seed_claude_consent.py` does;
  - never changing or removing an entry already there;
  - leaving a missing or malformed settings file untouched, and saying so in the journal.

  The write is journaled in that dispatch run's journal (the worktree path, the settings file, and whether it was
  added or already present), under a new journal kind in `core/dispatch.py`. Any other path is refused with no write:
  a worktree outside the loop-home root, a loop-home root or `~` itself, the primary checkout, or a prefix of other
  paths. This is AD-11's write target (e), as amended 2026-11-30.
- **Tests first, shown red.** The packaged-set tests (`tests/unit/test_harness_profile.py:115-117`, `:312-315`) name
  six profiles, and the trust tests name `workspace_trust`.
- **Then one attended live smoke** of the launch shape, in a fresh worktree agy has never trusted, recorded only as
  observed. The end-to-end proof of D34's trust write in a dispatch worktree is steward Story 158.2's live denial,
  since dispatch refuses this profile until that record exists.

Ledger key: `136-2-an-antigravity-dispatch-profile-launches-agy-once-its-hook-is-live-verified`. Type / Effort / Deps:
feature / M / scribe Story 43.3 (ruling D33: the curated `.agents/skills` set carries `bmad-build-auto`, the skill the
dispatch prompt names); steward Story 158.2 then writes the record into this profile from a live denial; same PR,
hand order. Flag: `flag-exempt: detector-or-gate` (the gate's input, refused by the gate until recorded).

### Living CAP citations

- spec-pyforge-marshal CAP-306, amended 2026-11-30: Antigravity gets its own profile, marshal writes its workspace
  trust only for a dispatch worktree under a loop home it created (D34), and the success test names the recorded
  profiles by rule. CAP-165 and CAP-246 are realized with no text change. AD-11 gains write target (e), amended
  2026-11-30 for D34.

## Boundaries & Constraints

**Always:**
- Ship the profile with no `hook_live_verified` and no `hook_live_verified_evidence`.
- Keep `gemini.toml` byte-identical.
- Keep `BMADLOOP_ADAPTER_BY_PROFILE` at `{claude, gemini, copilot}` (`tests/unit/test_harness_profile.py:1049`).
- Keep the default `harness_preference` (`core/policy.py:684`) unchanged.
- Run the smoke in a worktree created fresh for it, with a prompt that asks for one word and no tool use. Record:
  - `agy --version`;
  - the exit code and the elapsed time;
  - whether stdout holds the word;
  - whether stdout or stderr shows a trust prompt.
- Set `verified = true`, with the smoke's date in `notes`, only when the smoke exits 0 with the word. Otherwise keep
  `verified = false`, write the observation in `notes` and the Spec Change Log, and stop for the operator.
- Write agy's trust only as D34 says: the exact resolved path of a dispatch worktree marshal created under a loop
  home, once, atomically, with the previous file kept, and journaled in that run's journal. Show by test that every
  other path is refused with no write.
- Record the profile's wire cell in a comment beside the missing `[wrapper]`, from `headroom wrap --help` read in
  the Guild environment (CAP-197's matrix; the `gemini.toml:53-58` precedent).
- Run both suites of the station before each commit; read every verdict from its exit code, never through a pipe.
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never write `hook_live_verified` in this Story. Steward Story 158.2 writes it, only from an observed live denial.
- Never write agy's trust for any path but a dispatch worktree marshal created under a loop home (D34): never `~`,
  a loop-home root, the primary checkout or a prefix. Never change or remove an entry already in
  `trustedWorkspaces`, and never write any other user setting of the harness.
- Never let a repo overlay set or change `[workspace_trust]` (AD-27).
- Never guess a model map or an authcheck pattern.
- Never run a governed action in the smoke.
- Never gate an interactive session.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** marshal's `gemini` profile launches the Gemini CLI, `agy` 1.1.19 is on the operator's `PATH`, and CAP-306
refuses an unattended dispatch to any profile without a live-verified hook record
**When** a packaged `antigravity` profile launches `agy` with `--dangerously-skip-permissions`,
`--print-timeout 24h` and `-p {prompt}`, with no model flags, no wrapper, no fix templates and no hook record, and
declares agy's workspace-trust file and key, which marshal writes only for a dispatch worktree under a loop home it
created (D34)
**Then** `--harness antigravity` refuses with `MRS-DISP-003` and its skip reads `MRS-DISP-068`. A preference
`[antigravity, cursor]` resolves `cursor`. With a fixture record, the walk reaches `agy`'s binary check. The rendered
launch ends with `-p` and the prompt, and every flag comes before them. A dispatch worktree under a loop home gets
its exact path trusted once, journaled, and every other path is refused with no write
**And** `gemini.toml` and the bmad-loop adapter map are unchanged, the packaged set is six, the attended live smoke is
recorded as observed, and marshal's suites pass

- **AC1 — The profile parses, renders and is refused unattended.** New tests, all named with `antigravity`:
  - the profile parses, with binary `agy` and no fallback dir;
  - `render_dispatch_argv` ends with `-p` and the prompt;
  - a tier yields the `MRS-DISP-029` omission reason;
  - no hook record and no `hook_record_error`;
  - `[antigravity]` refuses `MRS-DISP-003` with skip code `MRS-DISP-068`;
  - `[antigravity, cursor]` resolves `cursor`;
  - a fixture record reaches the binary check;
  - a fix turn raises `HarnessProfileError` naming `antigravity`;
  - `antigravity` is not in `BMADLOOP_ADAPTER_BY_PROFILE`;
  - the `gemini` profile's binary and argv are pinned.

  Expected: exit 0. Red first (exit 1, recorded).

  ```bash
  pixi run -e pyforge-marshal python -m pytest src/shared/packages/pyforge-marshal/tests/unit -q -k antigravity
  ```

- **AC2 — The packaged set is six profiles.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-marshal python -m pytest src/shared/packages/pyforge-marshal/tests/unit/test_harness_profile.py -q
  ```

- **AC3 — Marshal writes agy's trust only as D34 says.** New tests, all named with `workspace_trust`, on a fixture
  settings file and a fixture loop-home root:
  - a dispatch worktree under a loop home gets its exact resolved path added to `trustedWorkspaces` once, and a
    second dispatch to it writes nothing;
  - the write is atomic, the previous file is kept beside it, and every existing entry is unchanged;
  - the run's journal names the worktree path, the settings file and whether the path was added or already present;
  - a worktree outside the loop-home root, a loop-home root or `~` itself, the primary checkout and a prefix are each
    refused with no write;
  - a missing or malformed settings file is left untouched, and the journal says so;
  - a profile without `[workspace_trust]` writes nothing;
  - a repo overlay that sets or changes `[workspace_trust]` is rejected, and one that clears it is honoured;
  - AD-11's write-boundary meta-test admits target (e) and nothing wider.

  Expected: exit 0 for each command. Red first (exit 1, recorded).

  ```bash
  pixi run -e pyforge-marshal python -m pytest src/shared/packages/pyforge-marshal/tests/unit -q -k workspace_trust
  pixi run -e pyforge-marshal python -m pytest src/shared/packages/pyforge-marshal/tests/meta/test_ad11_write_boundary.py -q
  ```

- **AC4 — No profile but Claude and Cursor carries a record yet** (`tests/meta/test_harness_profiles_live_verified.py:39-46`,
  unchanged). Expected: exit 0.

  ```bash
  pixi run -e pyforge-marshal python -m pytest src/shared/packages/pyforge-marshal/tests/meta/test_harness_profiles_live_verified.py -q
  ```

- **AC5 — The binary is there.** Expected: exit 0 and a version line, recorded.

  ```bash
  agy --version
  ```

- **AC6 — Live smoke of the launch shape, attended, recorded only as observed.**
  1. Make a fresh worktree:

     ```bash
     pixi run -e pyforge-steward pyforge steward workspace start agy-smoke-136-2
     ```

  2. From that worktree's root, run:

     ```bash
     agy --dangerously-skip-permissions --print-timeout 10m -p "Reply with the single word HARNESS-OK and do nothing else."
     ```

  3. Clean the worktree with `pyforge steward workspace clean`.

  This worktree is not under a loop home, so marshal writes no trust for it (D34). A trust prompt is the expected
  first observation: record it as seen. The operator may answer it in that terminal, which is the operator's own act,
  and the command is then run once more. Record the trust entry that answer leaves in the Spec Change Log.

  Expected: exit 0 with `HARNESS-OK` on stdout. Otherwise record the exit code and what was seen, and stop for the
  operator.

- **AC7 — Marshal's suites pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-marshal pyforge-marshal-test
  ```

- **AC8 — Marshal's suites pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-marshal pyforge-marshal-live-test
  ```

- **AC9 — Lint and types pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild lint-types
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-marshal CAP-306 (amended 2026-11-30; FR-255 amended with it); CAP-165 and CAP-246
  (realized); AD-11 amended 2026-11-30 (write target (e), D34); AD-19 and AD-27 as written.
- Dream: `docs/dreams/pyforge-marshal.md`, the 2026-11-30 entry on Phase 3 of the harness parity effort.
- Rulings: D8, D9, D16, D21, D30, D31, D33 and D34, recorded in section 1 of the Tier-3 gap analysis
  `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md`
  (section 6, Phase 3 item 13c).
- Epic: Epic 136.
- Ledger key: `136-2-an-antigravity-dispatch-profile-launches-agy-once-its-hook-is-live-verified`.
- Cross-station: steward Story 158.2 writes this profile's `hook_live_verified` and evidence from a live denial, and
  adds `antigravity` to the recorded set of `tests/meta/test_harness_profiles_live_verified.py` (`:19`). Hand order:
  136.2, then 158.2's record. For the record to mean an unattended dispatch is guarded, 158.2's denial is observed under
  this profile's flags (`-p`, `--dangerously-skip-permissions`) in a fresh worktree like the one a dispatch creates,
  trusted only as D34 allows.
- Cross-station: scribe Story 43.3 tracks the curated `.agents/skills` set, which carries `bmad-build-auto` by ruling
  D33, so a dispatch worktree holds the skill the prompt names. Hand order: 43.3 lands before any live Antigravity
  dispatch.
- Landing: branch `harness-parity-phase3`, one PR for all of Phase 3 (ruling D30); one writer at a time.
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a
  scoped stamp. That includes `spec-pyforge-core` as co-governor of `pyforge-marshal/src/**` (AGENTS.md pre-PR
  checklist item 5).

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code; AC6 is the one attended step.

## Spec Change Log

- 2026-11-30: minted in the planning commit of branch `harness-parity-phase3` from the station Dream's entry of that
  date and the operator's rulings it names. Decision: a new `antigravity` profile, and `gemini.toml` stays the Gemini
  CLI's (reasons under Approach). Ruling D34 puts the workspace-trust write here, and ruling D33 makes scribe Story
  43.3 its skill dependency. Status `draft` until the Fable planning review (ruling D30) passes it, then
  `ready-for-dev` (ruling D31: `agy` is on this machine). Nothing is implemented.
