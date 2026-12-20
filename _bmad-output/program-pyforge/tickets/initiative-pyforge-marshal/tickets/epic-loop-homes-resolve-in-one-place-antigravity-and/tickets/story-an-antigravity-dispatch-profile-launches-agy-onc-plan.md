---
title: '136.2: an Antigravity dispatch profile launches agy once its hook is live-verified'
type: feature
ticket: 2
created: '2026-11-30'
status: done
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
  - 'src/shared/packages/pyforge-marshal/src/pyforge/marshal/adapters/harness_bmadbuild.py'
  - 'src/shared/packages/pyforge-marshal/src/pyforge/marshal/ports/build_harness.py'
  - 'src/shared/packages/pyforge-marshal/tests/unit/test_harness_profile_antigravity.py'
  - 'src/shared/packages/pyforge-marshal/tests/unit/test_hook_listing.py'
  - 'src/shared/packages/pyforge-marshal/tests/unit/test_harness_profile.py'
  - 'src/shared/packages/pyforge-marshal/tests/unit/test_workspace_trust.py'
  - 'src/shared/packages/pyforge-marshal/tests/unit/test_dispatch.py'
  - 'src/shared/packages/pyforge-marshal/tests/meta/test_ad11_write_boundary.py'
  - '.claude/skills/pyforge-marshal/*/pyforge-marshal/SKILL.md'
  - '_bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-136-2-an-antigravity-dispatch-profile-launches-agy-once-its-hook-is-live-verified.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-an-unattended-dispatch-waits-for-a-live-verified/tickets/story-an-unattended-dispatch-runs-only-on-a-harness-wh-plan.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-loop-homes-resolve-in-one-place-antigravity-and/tickets/story-the-advisory-lock-holds-against-every-contender-plan.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
  - docs/dreams/pyforge-marshal.md
  - AGENTS.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** Ruling D21 makes Antigravity a first-class harness. Ruling D9 lets marshal dispatch to it only once its
deny hook is live-verified. MARSHL-CAP-306 names it "Antigravity (Gemini)", but no marshal profile launches the Antigravity
CLI, `agy`. Facts read on 2026-11-30:

- **The `gemini` profile is the Gemini CLI's.** It launches `gemini --skip-trust --yolo -m … -p …`
  (`data/harness_profiles/gemini.toml:17-25`), looks in `.pixi/envs/pyforge-guild/bin` (`:27`), and maps marshal's
  tiers to Gemini CLI model ids (`:40-43`). It is mapped to bmad-loop's `gemini` adapter
  (`core/harness_profile.py:264-270`). On this machine the `gemini` binary sits only in
  `.pixi/envs/local-recipes/bin`, as an npm global. The Gemini CLI was retired for unpaid and Google One users on
  2026-06-18, and `agy` replaces it (research note 01, lines 14-15). Its hook is `.gemini/settings.json` `BeforeTool`.
- **`agy` 1.5.22 is on the operator's `PATH`** (`~/.local/bin/agy`). It replaced 1.1.19, the version this Story was
  minted against, on 2026-12-02, most likely by agy's own auto-update (ruling D79's premise correction). `agy --help`
  (read 2026-12-02) lists:
  - `-p`/`--print`: run a single prompt non-interactively;
  - `--print-timeout` (default `0s`: wait until the turn completes);
  - `--dangerously-skip-permissions`;
  - `--model`, `--output-format`, `--add-dir`, `--sandbox` and `--settings` (settings for one session, never saved);
  - the subcommands `acp`, `agent(s)`, `changelog`, `conversations`, `help`, `install`, `mcp`, `mic-serve`, `models`,
    `plugin(s)`, `remote-control`, `update` and `usage` (account quota). None reports sign-in status.

  Its usage header is Go's `flag` package ("Usage of agy:"), so every flag must come before the first positional.
  Its hook surface is `.agents/hooks.json` `PreToolUse` (research note 01, lines 310-315), steward Story 158.2's.
- **Workspace trust.** bmad-loop ships an `antigravity` adapter profile, verified against agy 1.1.3. Its comment
  records three things (`bmad_loop/data/profiles/antigravity.toml:27-34`, installed in the Guild environment):
  - agy gates every workspace on `trustedWorkspaces`, matched by exact path;
  - it blocks on an interactive trust dialog;
  - `--dangerously-skip-permissions` does not bypass it.

  agy 1.5.22 keeps that list in `~/.gemini/antigravity-cli/settings.json`, key `trustedWorkspaces`, beside `model`
  and `permissions` (read 2026-12-02). A dispatch runs in a fresh worktree, `<repo>/.worktrees/dispatch-<slug>-<key>`
  (`core/dispatch.py:77-78`, `:600-607`), untrusted the first time. This Story was minted on the 1.1.19 premise that
  agy loads `.agents/hooks.json` only once the folder is trusted, so that without a trust entry the hook steward Story
  158.2 verifies would never load there. That premise does not hold for agy 1.5.22 in print mode (next bullet).
- **agy 1.5.22 in print mode loads hooks in an untrusted folder (ruling D79, 2026-12-02).** The operator's attended
  smoke and hook probe of that day (`pyforge-marshal` `implementation-artifacts/agy-smoke-136-2-2026-12-02.md`) saw
  `agy -p` run in a folder it had never trusted with no trust prompt, no refusal and no trust write, and saw it load
  and fire that folder's `.agents/hooks.json` there. `agy -p "/hooks"` in that folder took no agent turn, exited 0
  and listed the probe's hook as `probe  enabled  Stop  -  command  <log.sh …>`: its name, then its state. So the
  trust write is not what makes the guardrail hook load, and agy does not refuse an untrusted worktree either. Asked
  whether to replace the trust write with a pre-launch `/hooks` check, the operator answered "Keep trust write too"
  (D79): the trust write stays, and a pre-launch listing in the dispatch worktree must show the guardrail hook
  enabled. Not covered by the probe: interactive `-i`, a `PreToolUse` deny in an untrusted folder (steward Story
  158.2's live denial), and any agy version but 1.5.22.
- **Ruling D34 (operator, 2026-11-30, "Yes, dispatch worktrees only"), restated by ruling D38.** D34 said marshal
  writes agy trust only for worktrees under loop homes it creates, journaled, as `seed-claude-consent` does for Claude
  (`scripts/seed_claude_consent.py`, the operator decision of 2026-07-31: exact paths only; never `~`, never the main
  checkout, never a prefix; the previous file kept). The Fable review of `5018d3cb6f` (finding A2) showed that rule can
  never fire: every loop home is a linked worktree of the primary checkout, `cli/dispatch.py:3181` takes the root from
  `vcs.repo_common_root(Path.cwd())`, and `dispatch_worktree_path()` (`core/dispatch.py:600-607`) puts the worktree at
  `<primary>/.worktrees/dispatch-<slug>-<key>`, so no dispatch worktree is under a loop home. D38 (operator,
  2026-11-30): marshal trusts exactly the path `dispatch_worktree_path()` returns for this run, never `~`, the primary
  checkout, a loop-home root or a prefix. When the profile declares `[workspace_trust]` and that path is not in the
  list after the write, the dispatch fails closed with `MRS-DISP-003`, the reason named. The same rule holds for Codex
  when Story 136.3 unblocks.
- **The skill.** The dispatch prompt names `bmad-build-auto` (`adapters/harness_bmadbuild.py:434-442`), and agy reads
  skills from `.agents/skills` (bmad-loop's `antigravity` profile, `skill_tree`). A dispatch worktree is a fresh
  checkout, so it holds only the tracked links. Ruling D33 adds `bmad-build-auto` to the curated set scribe Story 43.3
  tracks there, so a live Antigravity dispatch relies on 43.3 for the skill. This Story's code and tests do not, and
  steward Story 158.2's live probe is not a dispatch, so 43.3 need only land before the first live Antigravity
  dispatch (the re-review of `ee376d331d`, finding R1).
- **Two writers share agy's settings file** (the re-review of `ee376d331d`, finding R4). Parallel dispatches
  (`max_parallel`, MARSHL-CAP-166's drains) and agy itself rewrite `~/.gemini/antigravity-cli/settings.json` by
  read-modify-rename. If dispatch A writes and reads back its entry, and dispatch B, which read the file before A's
  write, then renames over it, A's entry is gone. A's read-back passed before B's rename, so A would launch with its
  worktree missing from the list ruling D38 requires (on agy 1.1.19, the version minted against, `agy -p` then blocked
  on the trust dialog until `--print-timeout`).
- **The lock this Story takes can be held twice** (the third look at `61b3b08a40`, finding T3). Story 4.9's
  primitive (`LocalFs.release_advisory_lock` in `adapters/fs_local.py`) unlocks and closes before it unlinks its
  sidecar, so a waiter on the old file and a caller that opens a fresh one can both hold it when three contend
  (`DW-marshal-phase3-review-2026-11-30-1`). Ruling D50 (operator, 2026-11-30): Story 136.7 fixes the primitive in the
  Phase 3 PR, and this Story depends on it.
- **The packaged path starts with `~`.** Nothing expands it today, and `LocalFs.acquire_advisory_lock`
  (`adapters/fs_local.py`) creates the sidecar's parent directory (`mkdir(parents=True)`). An unexpanded path would
  create a literal `./~/.gemini/antigravity-cli/` in the working directory, and an expanded one would create `~/.gemini/…` on a machine
  where agy never wrote it (the third look, a low finding).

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
authcheck_note = "agy 1.5.22 has no sign-in status subcommand (...); a failed sign-in surfaces in session.log."
verified = true    # set from AC6's smoke of 2026-12-02, its date in notes
notes = "..."

[workspace_trust]   # D34, D38; the key names are the implementer's, the two values are agy 1.5.22's
settings_file = "~/.gemini/antigravity-cli/settings.json"
list_key = "trustedWorkspaces"

[hook_listing]      # D79; the key names are the implementer's, the values agy 1.5.22's and steward Story 158.2's
argv = ["-p", "/hooks"]
hook = "pyforge-session-guardrails"
state = "enabled"
```

- **Flag order.** Every flag precedes `-p {prompt}`. That holds whether `-p` takes the prompt as its value or as the
  first positional.
- **`--print-timeout 24h`.** It matches marshal's default per-story ceiling, `max_wall_clock_minutes_per_story` 1,440
  (`core/policy.py:596`). agy 1.5.22's default, `0s`, sets no bound (1.1.19's was 5 minutes, which would have ended
  every story session early). The supervisor, not the CLI, owns the stop condition (the Spec's Constraint "The
  supervisor observes from outside").
- **What the profile leaves out:**
  - no `model_args` and no `model_map`: no marshal tier is a verified agy model id, so the walk omits the model with
    `MRS-DISP-029`, as `copilot` does;
  - no `[wrapper]`;
  - no `resume_argv` or `fix_only_argv`: a verify fix turn refuses naming the profile (MARSHL-CAP-286's existing refusal);
  - no `[model_list]`;
  - no `fallback_bin_dirs`;
  - no hook record. The walk skips the profile with `MRS-DISP-068` until steward Story 158.2 writes the record from a
    live denial (`adapters/harness_bmadbuild.py:125-134`, `:358-365`).
- **The profile loads with no loader change.** The loader reads every `*.toml` in the directory
  (`core/harness_profile.py:788-800`), and the wheel force-includes it (`pyforge-marshal/pyproject.toml:68-69`).
- **Workspace trust (D34, D38; the re-review of `ee376d331d`, findings R4 and M5).** The profile declares where its
  harness keeps workspace trust, in a `[workspace_trust]` table: the settings file and its list key
  (`~/.gemini/antigravity-cli/settings.json` and `trustedWorkspaces` for agy 1.5.22). `core/harness_profile.py` parses
  it, so no code branches on a harness name (AD-19). A repo overlay may clear the table, never set or change it
  (AD-27). That rule covers `[workspace_trust]` only. Marshal Story 137.1 (on `main`, in its own PR, ruling D60) and
  steward Story 158.7 handle the tracked Cursor overlay `_bmad-output/harness-profiles/cursor.toml` and its hook
  record. 137.1 leaves the overlay check `_overlay_hook_record_error` in `core/harness_profile.py` unchanged: since
  Story 135.1 it accepts a record identical to the packaged one and refuses any other (MARSHL-CAP-306 as ruling D60
  restates it). This Story also edits `core/harness_profile.py`, and never that overlay or that check's hook-record
  rule. For a profile that declares the table, a new adapter, `adapters/workspace_trust.py`, runs
  the trust step:
  - **Where it runs.** In `cli/dispatch.py`, after the run's intent entry is journaled (`_append_entry(fs, run_dir,
    intent_entry, fsync=True)`, `:3892`) and before `build_harness.dispatch` (`:3909`). It cannot run inside
    `_ensure_dispatch_worktree` (`:1774-1801`, called at `:3492`): the run directory and its journal exist only from
    `:3807-3811`.
  - **What it trusts.** Exactly the resolved path `dispatch_worktree_path(repo_root, slug, story_key)` returns for
    this run. When `provisioned.worktree` (`:3528`) resolves to another path (`_ensure_dispatch_worktree` returns an
    existing worktree for the branch, `:1795-1797`), the step refuses before any write.
  - **What it refuses with no write.** `~`; the primary checkout; the loop-home root that
    `pyforge.core.loop_home.loop_home_root()` returns (Story 136.1; the step holds neither the directory name nor the
    variable name); and a prefix, meaning any path-component ancestor of the run's worktree (an element of
    `Path.parents`), never a string prefix. So `…/dispatch-pyforge-marshal-136-2` neither is a prefix of
    `…/dispatch-pyforge-marshal-136-20` nor matches it. Every membership test compares resolved paths for equality.
  - **The settings path.** The step expands a leading `~` in `settings_file` against `HOME` (`Path.expanduser()`) and
    refuses a path that is still relative after that. Before it takes the lock it checks that the settings file is an
    existing regular file, so the lock's `mkdir(parents=True)` never creates a directory; a missing file refuses as
    below, with nothing created.
  - **The write, under a lock.** The step takes `FsPort.acquire_advisory_lock(settings_file, timeout_s=…)`
    (`ports/fs.py:304`; its sidecar, `settings.json.lock`, sits beside the file and is removed on release) and holds it
    across the read, the write and the read-back, releasing it in `finally`. Under the lock it adds the path once, and
    never when it is already there. It writes atomically, keeping the previous file beside it, as
    `seed_claude_consent.py` does. It never changes or removes an entry already there. It leaves a missing or
    malformed settings file untouched. Then it reads the list back. Once Story 136.7 makes the primitive admit one
    holder at a time (ruling D50), every marshal writer reads the file only after the last one's rename, so marshal's
    writers cannot lose each other's entry through read-modify-rename. Before 136.7 the primitive could admit two
    holders when three contend, which is why this Story depends on it.
  - **The journal.** A new journal kind in `core/dispatch.py` records, in the run's journal, the worktree path, the
    settings file, and whether the path was added or already present, or why the step refused.
  - **The re-check.** As the last step before `build_harness.dispatch`, with no write in between, the step reads the
    list once more through the dispatch's `FsPort`, without the lock. That `FsPort` is `run_dispatch`'s `fs` argument
    (`cli/dispatch.py:2998`), the seam AC3's re-check test injects the dropped entry through.
  - **It fails closed.** The dispatch refuses with `MRS-DISP-003`, the reason named, and launches nothing, when:
    - the provisioned worktree is at another path;
    - the lock is not acquired within its timeout;
    - the settings file is missing or malformed;
    - the path is not in the list after the write;
    - or the re-check no longer finds it.

    It journals a launch outcome `{"ok": false, "error": <reason>}` after the intent, as the `BuildHarnessError` path
    does (`:3925-3946`), so the run reads closed. An untrusted folder would load no hook, so the trust step fails
    closed as MARSHL-CAP-306's gate does.
  - **Residual risk.** The lock serializes only writers that take it: marshal's own, once Story 136.7 lands. Any
    writer that takes no lock can still drop the entry: agy, which rewrites its own settings file by
    read-modify-rename, another tool, or a hand edit. The re-check turns a loss before it into a refusal. A loss after
    it remains: such a writer can rename a copy without the entry between the re-check and the new session's own read,
    and that session then runs in a worktree missing from the list (agy 1.5.22 `-p` neither prompts nor refuses; on
    1.1.19 the session blocked on the trust dialog). AD-11's target (e) names this risk; its trust-dialog wording is
    the 1.1.19 premise ruling D79 corrects at the lead's render.

- **The hook listing (ruling D79, 2026-12-02).** The profile declares how its harness lists its hooks, in a
  `[hook_listing]` table: `argv` (the arguments after the binary), `hook` (the guardrail hook's name) and `state` (the
  word that means it is on). `core/harness_profile.py` parses it, and `listed_hook_state` reads the second
  whitespace-separated column of the first row whose first column is exactly the hook's name, so a name inside a
  command path or a longer hook name never matches. No code branches on a harness name (AD-19). A repo overlay may
  never set, change or clear the table (AD-27): clearing it would drop the check.
  - **Where it runs.** `BuildHarnessPort.list_hooks`, implemented in `adapters/harness_bmadbuild.py`, the one module
    that invokes a session-harness CLI (its own docstring; FR-52's single seam). It runs the binary the walk resolved
    (`resolution.binary_path`) with the declared argv, in the run's dispatch worktree, through an injected
    `ProcessPort`, bounded by a 60-second timeout. `cli/dispatch.py` calls it after the trust step and before the trust
    re-check and the launch, so the re-check stays the last step before the launch and also catches an entry the
    listing's own run of the harness drops.
  - **What it journals.** A new journal kind in `core/dispatch.py`, an observation after the trust entry: the argv,
    the worktree path, the hook, the exit code, and the hook's row, or why the step refused.
  - **It fails closed.** The dispatch refuses with `MRS-DISP-003`, the reason named, and launches nothing, when the
    listing cannot run or times out, exits non-zero, does not list the hook, or lists it in any other state. It
    journals a launch outcome `{"ok": false, "error": <reason>}`, as the trust step does.
  - **What it does not prove.** A row reading `enabled` shows agy loaded the hook file; it does not show agy honours a
    `PreToolUse` deny. That is steward Story 158.2's live denial and its record, without which the walk still refuses
    this profile (`MRS-DISP-068`).

  This is AD-11's write target (e), as amended 2026-11-30, restated for D38, given its lock for R4, and with its
  no-loss sentence conditional on Story 136.7 for D50. Today's walk
  refuses this profile with `MRS-DISP-068` before the worktree is provisioned (`cli/dispatch.py:3332` precedes
  `:3492`), so the first live trust write follows steward Story 158.2's record.
- **Tests first, shown red.** The packaged-set tests (`tests/unit/test_harness_profile.py:115-117`, `:312-315`) name
  six profiles, the trust tests name `workspace_trust`, and the hook-listing tests (ruling D79) name `hook_listing`.
- **Then one attended live smoke** of the launch shape, in a fresh worktree agy has never trusted, recorded only as
  observed (run by the operator on 2026-12-02, agy 1.5.22). The proof of the trust write in a real dispatch worktree is AC3's real-git test. Dispatch refuses this
  profile until steward Story 158.2's record exists, so marshal's first live trust write follows that record, and
  158.2's denial is observed in a worktree the operator trusts by hand.

Ledger key: `136-2-an-antigravity-dispatch-profile-launches-agy-once-its-hook-is-live-verified`. Type / Effort / Deps:
feature / M / Story 136.1 (the trust step refuses the loop-home root through `loop_home_root()`); Story 136.7 (the
trust write holds the advisory lock, which admits one holder at a time only once 136.7 lands, ruling D50); scribe
Story 43.3 before any live Antigravity dispatch, not before this Story (ruling D33: the curated `.agents/skills` set
carries `bmad-build-auto`, the skill the dispatch prompt names; the re-review of `ee376d331d`, finding R1); steward
Story 158.2 then writes the record into this profile from a live denial; same PR, hand order doctor 78.3 with its
independent review and its follow-ups (ruling D66), 136.1, 136.7 with its independent review and its follow-ups
(D66), 136.4, 136.2, then 158.2. Flag:
`flag-exempt: detector-or-gate` (the gate's input, refused by the gate until recorded).

### Living CAP citations

- spec-pyforge-marshal MARSHL-CAP-306, amended 2026-11-30: Antigravity gets its own profile, marshal writes its workspace
  trust only for exactly the path `dispatch_worktree_path()` returns for the run, under an advisory lock held across
  the read, the write and the read-back, and refuses with `MRS-DISP-003` when that path is not trusted after the
  write or at a re-read right before the launch (D34 restated by D38; R4), and the success test names the recorded
  profiles by rule. MARSHL-CAP-306 keeps `shipped` for Story 135.1's part, and each clause this Story builds reads
  `(unbuilt; Story 136.2)` until it lands (ruling D46). MARSHL-CAP-165's profile list reads `antigravity` the same way.
  MARSHL-CAP-246 is realized with no text change. AD-11 gains write target (e), amended 2026-11-30 for D34, restated for D38,
  given its lock and residual risk for R4, and with its no-loss sentence conditional on Story 136.7 for D50. AD-42's
  primitive is used as Story 136.7 amends it. MARSHL-CAP-306's text does not move for D50: its success clause "two writers
  taking the settings file's lock at once keep both entries" holds once 136.7 lands.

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
- Write agy's trust only as D38 says: exactly the resolved path `dispatch_worktree_path()` returns for this run,
  once, atomically, with the previous file kept, and journaled in that run's journal. Show by test that `~`, the
  primary checkout, the loop-home root and a path-component ancestor are refused with no write, and that a run whose
  worktree is not in the list after the write refuses with `MRS-DISP-003`, the reason named.
- Run the trust step after the intent entry is journaled and before `build_harness.dispatch`, hold
  `FsPort.acquire_advisory_lock` on the settings file across its read, write and read-back, and re-read the list as
  the last step before the launch (R4, M5).
- Start only once Story 136.7 has landed on the branch, so the lock admits one holder at a time (D50).
- Expand a leading `~` in `settings_file` against `HOME`, and check the settings file exists before taking the lock,
  so no directory is ever created.
- Read the loop-home root only through `pyforge.core.loop_home.loop_home_root()` (Story 136.1's guard reds a literal).
- Run the profile's `[hook_listing]` (ruling D79) through `BuildHarnessPort.list_hooks` only, with the binary the walk
  resolved, in the run's dispatch worktree, after the trust step and before the trust re-check and the launch; journal
  it; refuse with `MRS-DISP-003`, the reason named, unless the guardrail hook's row reads the declared state.
- At landing, append one memlog `decision` to `spec-pyforge-marshal` that drops the `(unbuilt; Story 136.2)` tags from
  MARSHL-CAP-306 and MARSHL-CAP-165, with each CAP's full new text, for the lead's render (ruling D46).
- Re-point the marshal skill's citations of `cli/dispatch.py`, `core/dispatch.py`, `core/harness_profile.py`,
  `adapters/harness_bmadbuild.py` and `ports/build_harness.py` that the inserted lines move (`.claude/skills/pyforge-marshal/active/pyforge-marshal/SKILL.md`, which git tracks under
  the version directory `active` names, so the surface lists `.claude/skills/pyforge-marshal/*/pyforge-marshal/SKILL.md`
  and marshal's surface gate, `MRS-GATE-007`, matches git's path; its `test_ast_anchors_land_on_a_def_or_class` reds
  a stale anchor).
- Record the profile's wire cell in a comment beside the missing `[wrapper]`, from `headroom wrap --help` read in
  the Guild environment (MARSHL-CAP-197's matrix; the `gemini.toml:53-58` precedent).
- Run both suites of the station before each commit; read every verdict from its exit code, never through a pipe.
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never write `hook_live_verified` in this Story. Steward Story 158.2 writes it, only from an observed live denial.
- Never write agy's trust for any path but the one `dispatch_worktree_path()` returns for this run (D38): never `~`,
  a loop-home root, the primary checkout or a prefix. Never change or remove an entry already in
  `trustedWorkspaces`, and never write any other user setting of the harness.
- Never launch a session for a profile that declares `[workspace_trust]` when the run's worktree is not in the list
  after the write, or no longer in it at the re-check right before the launch.
- Never launch a session for a profile that declares `[hook_listing]` unless its listing, run in the run's dispatch
  worktree before the launch, shows the guardrail hook in the declared state (D79); never run the listing outside
  `adapters/harness_bmadbuild.py`, and never let a repo overlay set, change or clear the table.
- Never write agy's settings file without the advisory lock, and never compare paths as strings.
- Never let a repo overlay set or change `[workspace_trust]` (AD-27).
- Never guess a model map or an authcheck pattern.
- Never run a governed action in the smoke.
- Never gate an interactive session.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** marshal's `gemini` profile launches the Gemini CLI, `agy` 1.5.22 is on the operator's `PATH` and in print mode
loads a workspace's hooks whether or not it trusts the folder (D79), and MARSHL-CAP-306 refuses an unattended dispatch to any
profile without a live-verified hook record
**When** a packaged `antigravity` profile launches `agy` with `--dangerously-skip-permissions`,
`--print-timeout 24h` and `-p {prompt}`, with no model flags, no wrapper, no fix templates and no hook record of its
own (steward Story 158.2 writes it), and
declares agy's workspace-trust file and key, which marshal writes only for exactly the path
`dispatch_worktree_path()` returns for the run (D34 restated by D38), after the run's intent is journaled and before
the launch, under the settings file's advisory lock as Story 136.7 corrects it (D50), with a re-read right before the
launch (R4, M5), and declares how agy lists its hooks, which marshal runs in the run's dispatch worktree after the
trust step and before the re-check and the launch (D79)
**Then** without a hook record `--harness antigravity` refuses with `MRS-DISP-003` and its skip reads `MRS-DISP-068`,
and a preference `[antigravity, cursor]` resolves `cursor`; once steward Story 158.2's record is in the packaged
profile, that preference resolves `antigravity` with no skip. With a fixture record, the walk reaches `agy`'s binary
check. The rendered
launch ends with `-p` and the prompt, and every flag comes before them. The run's dispatch worktree gets its exact
path trusted once, journaled; `~`, the primary checkout, the loop-home root and a path-component ancestor are refused
with no write, and `…-136-2` is not taken for a prefix of `…-136-20`; the profile's `~` is expanded and a missing
settings file creates no directory; two and three writers that meet at a barrier before the lock keep every entry,
each later writer's read holding the earlier ones', and with the lock stubbed out one entry is lost; and a run whose
worktree is elsewhere, not in the list after the write, or gone at the re-check refuses with `MRS-DISP-003` and
launches nothing, on a real git fixture too; and a run whose hook listing cannot run, exits non-zero, or does not show
`pyforge-session-guardrails` as `enabled` refuses with `MRS-DISP-003` and launches nothing, the listing journaled
between the trust entry and the launch outcome
**And** `gemini.toml` and the bmad-loop adapter map are unchanged, the packaged set is six, the attended live smoke is
recorded as observed, and marshal's suites pass

- **AC1 — The profile parses, renders and is refused unattended without a record.** Eleven tests in the new
  `tests/unit/test_harness_profile_antigravity.py`, run by file, never selected with `-k` (the third look, a low
  finding: a keyword can deselect a test whose name drifts):
  - `test_antigravity_profile_parses_with_binary_agy_and_no_fallback_dir`;
  - `test_antigravity_render_dispatch_argv_ends_with_p_and_the_prompt`;
  - `test_antigravity_tier_yields_the_mrs_disp_029_omission`;
  - `test_antigravity_carries_steward_158_2_hook_record_and_no_hook_record_error`;
  - `test_antigravity_without_a_hook_record_alone_refuses_mrs_disp_003_with_skip_mrs_disp_068`;
  - `test_antigravity_with_its_hook_record_then_cursor_resolves_antigravity_with_no_skip`;
  - `test_antigravity_without_a_hook_record_then_cursor_resolves_cursor`;
  - `test_antigravity_fixture_record_reaches_the_binary_check`;
  - `test_antigravity_fix_turn_raises_naming_antigravity`;
  - `test_antigravity_is_not_in_bmadloop_adapter_by_profile`;
  - `test_antigravity_leaves_the_gemini_binary_and_argv_pinned`.

  The no-record cases read the packaged profile with its record cleared (`dataclasses.replace`), since steward
  Story 158.2's record ships in `antigravity.toml`. Expected: exit 0, 11 passed. Red first (exit 1, recorded).

  ```bash
  pixi run --frozen -e pyforge-marshal python -m pytest src/shared/packages/pyforge-marshal/tests/unit/test_harness_profile_antigravity.py -q
  ```

- **AC2 — The packaged set is six profiles.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-marshal python -m pytest src/shared/packages/pyforge-marshal/tests/unit/test_harness_profile.py -q
  ```

- **AC3 — Marshal writes agy's trust only as D38 says, under a lock, and fails closed.** New tests in
  `tests/unit/test_workspace_trust.py`, on a fixture settings file:
  - `test_workspace_trust_adds_exactly_the_dispatch_worktree_path_once`: the resolved path
    `dispatch_worktree_path()` returns is added to `trustedWorkspaces` once, and a second dispatch to it writes
    nothing;
  - `test_workspace_trust_write_is_atomic_and_keeps_existing_entries`: the previous file is kept beside it, and every
    existing entry is unchanged;
  - `test_workspace_trust_is_journaled_in_the_run_journal`: the journal names the worktree path, the settings file and
    whether the path was added or already present;
  - `test_workspace_trust_refuses_home_primary_checkout_loop_home_root_and_prefix`: `~`, the primary checkout, the
    root `loop_home_root()` returns (with `BMAD_LOOP_HOME_ROOT` set to a temporary directory, and unset) and a
    path-component ancestor of the run's worktree are each refused with no write;
  - `test_workspace_trust_prefix_is_a_path_component_ancestor_not_a_string_prefix`: with `…-136-20` already listed,
    the run at `…-136-2` is not found by the read-back and is added beside it, and neither path is refused as a prefix
    of the other;
  - `test_workspace_trust_missing_or_malformed_settings_refuses_dispatch`: the file is left untouched, the journal
    says so, and the dispatch refuses with `MRS-DISP-003`, the reason named;
  - `test_workspace_trust_run_worktree_elsewhere_refuses_dispatch`: when `_ensure_dispatch_worktree` returns an
    existing worktree at another path, the step refuses with `MRS-DISP-003`, the reason named, before any write;
  - `test_workspace_trust_expands_home_and_creates_no_directory`: with the packaged
    `settings_file = "~/.gemini/antigravity-cli/settings.json"`, `HOME` a temporary directory with no `.gemini`, and
    the working directory another temporary directory, the step refuses with `MRS-DISP-003`, the reason naming the
    missing file, and neither `<HOME>/.gemini` nor `<cwd>/~` exists afterwards; with the file present under `HOME`,
    the entry lands in it;
  - `test_workspace_trust_two_writers_keep_both_entries`: two processes, each with the real `FsPort` (Story 136.7's
    primitive), add different dispatch worktree paths to one settings file. They meet at a barrier before either
    calls `acquire_advisory_lock`, since a barrier inside the lock would deadlock. Each process's `FsPort` wrapper
    records the list it read under the lock. Oracle: the file holds both new entries and every earlier one, and
    exactly one of the two recorded reads holds the other process's entry (the second writer read after the first
    one's rename);
  - `test_workspace_trust_two_writers_without_the_lock_lose_an_entry`: the control that shows the oracle above can
    see the race. With `acquire_advisory_lock` and `release_advisory_lock` stubbed to no-ops and a barrier after each
    process's read (in the same `FsPort` wrapper), both read before either writes. Oracle: neither recorded read holds
    the other's entry, and the file ends with only one of the two new entries;
  - `test_workspace_trust_three_writers_keep_every_entry`: three processes, as in the two-writer test, meet at a
    barrier before the lock. Oracle: the file holds all three new entries and every earlier one, and the three
    recorded reads hold zero, one and two of the others' entries, one each. This test checks that the trust write
    serializes its three readers under the lock. It is not the proof of the old primitive's race, and it is not shown
    red against it. That race needs a waiter on the old file and a caller that opens the path after the unlink, a
    window three writers at a barrier rarely meet. Story 136.7's deterministic
    `test_three_contenders_never_hold_the_lock_at_once` is that proof;
  - `test_workspace_trust_lock_not_acquired_refuses_dispatch`: a lock another holder keeps past the timeout refuses
    with `MRS-DISP-003`, the reason named, and nothing is written;
  - `test_workspace_trust_profile_without_table_writes_nothing`;
  - `test_workspace_trust_overlay_may_clear_never_set_or_change`.

  And three tests in `tests/unit/test_dispatch.py`:
  - `test_workspace_trust_on_real_git_trusts_the_provisioned_worktree_and_no_other`: it drives
    `_ensure_dispatch_worktree` on a real git fixture (a repository with an `origin/main`, as the file already builds),
    then the trust step against a fixture settings file under a temporary `HOME`. The list then holds
    `dispatch_worktree_path(repo_root, slug, key).resolve()`, the worktree exists at that path, and no other entry is
    added.
  - `test_workspace_trust_runs_after_the_intent_journal_and_a_refusal_launches_nothing`: with the launch spy
    `FakeBuildHarness` (`:182`), a refusal leaves `harness.calls` empty and the run's journal holding the intent, the
    trust entry and a launch outcome `{"ok": false}` naming the reason, in that order. On success the trust entry sits
    after the intent and before the launch outcome.
  - `test_workspace_trust_recheck_right_before_launch_refuses_a_dropped_entry`: the test passes `run_dispatch` its
    `fs` argument (`cli/dispatch.py:2998`): a wrapper around the real `FsPort` whose `release_advisory_lock`, for the
    settings file's lock, first releases and then replaces the settings file with a copy without the entry by a plain
    `os.replace` that takes no lock, as agy's own read-modify-rename would. So the drop lands after the trust step's
    read-back and before the re-check. The re-check refuses with `MRS-DISP-003`, the reason named, and
    `harness.calls` stays empty.

  AD-11's write-boundary meta-test admits target (e), the settings file's sidecar lock file and nothing wider.

  Expected: exit 0 for each command, 17 passed for the first. Red first (exit 1, recorded with the failing assertion's
  text), since the trust step and its module do not exist yet; the three-writer test's red says nothing about the
  old primitive's race.

  ```bash
  pixi run --frozen -e pyforge-marshal python -m pytest -q \
    src/shared/packages/pyforge-marshal/tests/unit/test_workspace_trust.py \
    "src/shared/packages/pyforge-marshal/tests/unit/test_dispatch.py::test_workspace_trust_on_real_git_trusts_the_provisioned_worktree_and_no_other" \
    "src/shared/packages/pyforge-marshal/tests/unit/test_dispatch.py::test_workspace_trust_runs_after_the_intent_journal_and_a_refusal_launches_nothing" \
    "src/shared/packages/pyforge-marshal/tests/unit/test_dispatch.py::test_workspace_trust_recheck_right_before_launch_refuses_a_dropped_entry"
  pixi run --frozen -e pyforge-marshal python -m pytest src/shared/packages/pyforge-marshal/tests/meta/test_ad11_write_boundary.py -q
  ```

- **AC4 — No profile but Claude, Cursor and, from steward Story 158.2, Antigravity carries a record**
  (`tests/meta/test_harness_profiles_live_verified.py`,
  its test `test_harness_profiles_live_verified_no_other_profile_carries_a_record`, unchanged by this Story). Steward
  Story 158.1 edits the same file: Claude's evidence assertion moves to `spec-158-1` (the fourth look's F1), while
  Cursor's record in `cursor.toml`, and its assertion, stay on `spec-156-5` until steward Story 158.7 writes a new
  one (ruling D57). So this AC names the test, not its line numbers. Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-marshal python -m pytest src/shared/packages/pyforge-marshal/tests/meta/test_harness_profiles_live_verified.py -q
  ```

- **AC5 — The binary is there.** Expected: exit 0 and a version line, recorded (`1.5.22` on 2026-12-02).

  ```bash
  agy --version
  ```

- **AC6 — Live smoke of the launch shape, attended, recorded only as observed.**
  1. Make a fresh worktree:

     ```bash
     pixi run --frozen -e pyforge-steward pyforge steward workspace start agy-smoke-136-2
     ```

  2. From that worktree's root, run:

     ```bash
     agy --dangerously-skip-permissions --print-timeout 10m -p "Reply with the single word HARNESS-OK and do nothing else."
     ```

  3. Clean the worktree with `pyforge steward workspace clean`.

  This worktree is not a dispatch worktree (`dispatch_worktree_path()` names no run for it), so marshal writes no
  trust for it (D38). On agy 1.1.19 a trust prompt was the expected first observation; agy 1.5.22 shows none in print
  mode (D79). Record whether one is seen. If one appears, the operator may answer it in that terminal, which is the
  operator's own act, and the command is then run once more; record the trust entry that answer leaves in the Spec
  Change Log.

  Expected: exit 0 with `HARNESS-OK` on stdout. Otherwise record the exit code and what was seen, and stop for the
  operator.

- **AC7 — Marshal's suites pass.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-marshal pyforge-marshal-test
  ```

- **AC8 — Marshal's suites pass.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-marshal pyforge-marshal-live-test
  ```

- **AC9 — Lint and types pass.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild lint-types
  ```

- **AC10 — The guardrail hook is listed enabled before the launch, or nothing launches (ruling D79).** New tests in
  `tests/unit/test_hook_listing.py`, run by file, with a fake process standing in for `agy` (no live `agy` runs):
  - `test_hook_listing_antigravity_declares_p_slash_hooks_for_the_guardrail_hook`: the packaged `antigravity`
    profile declares argv `-p /hooks`, hook `pyforge-session-guardrails` and state `enabled`, and no other packaged
    profile declares a listing;
  - `test_hook_listing_table_refuses_a_malformed_table` (six cases): not a table, an unknown key, an empty argv, an
    empty hook, a missing state, a hook of two words;
  - `test_hook_listing_reads_the_state_only_from_the_row_whose_first_column_is_the_hook`: a header row, a row naming
    the hook inside a command path and a row with a longer hook name are not read as the hook's row;
  - `test_hook_listing_runs_the_resolved_binary_in_the_worktree_and_reads_enabled`: the fake sees
    `[<resolved binary>, "-p", "/hooks"]` with the worktree as its working directory and a timeout, and the result
    journals the hook's row;
  - `test_hook_listing_refuses_unless_the_hook_is_listed_enabled` (four cases): not listed, listed `disabled`, a
    non-zero exit and a listing that cannot run each refuse, the reason naming the command;
  - `test_hook_listing_overlay_may_never_set_change_or_clear`: a verbatim repeat loads; clearing or changing the table
    on `antigravity`, or setting one on `cursor`, is a recorded load error and the packaged profile stands.

  And three tests in `tests/unit/test_dispatch.py`:
  - `test_hook_listing_runs_in_the_dispatch_worktree_after_the_trust_step_and_before_the_launch`: the listing runs in
    the worktree the trust entry names, and the journal reads the trust entry, the listing, then the launch outcome;
  - `test_hook_listing_not_enabled_refuses_mrs_disp_003_and_launches_nothing`: the launch spy's `calls` stays empty,
    the finding names the reason, and the launch outcome is `{"ok": false, "error": <reason>}`;
  - `test_hook_listing_a_trust_entry_dropped_during_the_listing_is_refused_by_the_recheck`: a listing whose run drops
    the trust entry, as the harness rewriting its own settings file would, is caught by the re-check, which stays the
    last step before the launch.

  AC3's ordering test, `test_workspace_trust_runs_after_the_intent_journal_and_a_refusal_launches_nothing`, reads the
  listing between the trust entry and the launch outcome when trust is added, and no listing when the trust step
  refuses; AC3's overlay test repeats the packaged `[hook_listing]` in its `antigravity` overlays.

  Expected: exit 0, 17 passed. Red first, against the code before D79 (exit 1, recorded).

  ```bash
  pixi run --frozen -e pyforge-marshal python -m pytest -q \
    src/shared/packages/pyforge-marshal/tests/unit/test_hook_listing.py \
    "src/shared/packages/pyforge-marshal/tests/unit/test_dispatch.py::test_hook_listing_runs_in_the_dispatch_worktree_after_the_trust_step_and_before_the_launch" \
    "src/shared/packages/pyforge-marshal/tests/unit/test_dispatch.py::test_hook_listing_not_enabled_refuses_mrs_disp_003_and_launches_nothing" \
    "src/shared/packages/pyforge-marshal/tests/unit/test_dispatch.py::test_hook_listing_a_trust_entry_dropped_during_the_listing_is_refused_by_the_recheck"
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-marshal MARSHL-CAP-306 (amended 2026-11-30, again for D38, and for R4's lock; FR-255 amended
  with it; its clauses this Story builds read `(unbuilt; Story 136.2)`, ruling D46); MARSHL-CAP-165 (its profile list's
  `antigravity`, tagged the same way) and MARSHL-CAP-246 (realized); spec-pyforge-core:CORE-CAP-15 (realized: the trust step reads
  the loop-home root through it); AD-11 amended 2026-11-30 (write target (e), D34 restated by D38, with its lock and
  residual risk for R4, and its no-loss sentence conditional on Story 136.7 for D50); AD-42 as Story 136.7 amends it
  (D50); AD-19 and AD-27 as written. Ruling D79 (2026-12-02) amends MARSHL-CAP-306 again: its premises are corrected for agy
  1.5.22 and it gains the pre-launch hook listing, recorded as a marshal memlog event for the lead's render; AD-11
  target (e)'s trust-dialog wording takes the same correction at that render.
- Dream: `docs/dreams/pyforge-marshal.md`, the 2026-11-30 entry on Phase 3 of the harness parity effort.
- Rulings: D8, D9, D16, D21, D30 (as amended by D37), D31, D33, D34, D38, D46, D47, D50, D57, D60 (a note only: the
  tracked Cursor overlay is marshal Story 137.1's and steward Story 158.7's), D66 (the hand order only: a row-fixing
  Story's review and follow-ups land before a dependent Story's first commit) and D79 (agy 1.5.22's premises; keep the
  trust write and add the pre-launch hook listing), recorded in section 1 of the
  Tier-3 gap analysis
  `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md`
  (section 6, Phase 3 item 13c).
- Epic: Epic 136.
- Ledger key: `136-2-an-antigravity-dispatch-profile-launches-agy-once-its-hook-is-live-verified`.
- Cross-station: steward Story 158.2 writes this profile's `hook_live_verified` and evidence from a live denial, and
  adds `antigravity` to the recorded set of `tests/meta/test_harness_profiles_live_verified.py` (its `_VERIFIED`
  tuple). Hand order:
  136.2, then 158.2's record. For the record to mean an unattended dispatch is guarded, 158.2's denial is observed under
  this profile's flags (`-p`, `--dangerously-skip-permissions`) in a fresh worktree whose exact path is trusted. Until
  158.2's record exists, dispatch refuses this profile before it provisions a worktree, so marshal's trust write never
  runs for that observation; its trust is the operator's own answer to agy's dialog, as in AC6.
- Cross-station: scribe Story 43.3 tracks the curated `.agents/skills` set, which carries `bmad-build-auto` by ruling
  D33, so a dispatch worktree holds the skill the prompt names. Hand order: 43.3 lands before any live Antigravity
  dispatch, which is not a dependency of this Story or of steward Story 158.2's probe (R1). It keeps the `AGENTS.md`
  order 157.3, 157.4, 158.1, 158.2, 158.6, then 43.3, 43.2, 43.1, 43.4.
- Within marshal: Story 136.1 adds `pyforge.core.loop_home`, which the trust step calls, and Story 136.7 makes the
  advisory lock admit one holder at a time (D50). Hand order: 136.1, 136.7, then Story 136.4 (after 136.7's independent
  review and its follow-ups, ruling D66; the sixth look at `8c4eb8103d`, H1, and the seventh look at `a68f8a10f1`,
  J1), then this Story.
- Landing: branch `harness-parity-phase3`, the Phase 3 PR (ruling D30 as amended by D37: it lands its ready Stories,
  and the blocked ones land later in their own PRs); one writer at a time. Hand order: doctor 78.3 with its
  independent review and its follow-ups (D66), 136.1, 136.7 with its independent review and its follow-ups (D66),
  136.4, 136.2, then steward 158.2.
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
- 2026-11-30, after the Fable planning review of `5018d3cb6f` (finding A2) and the operator's ruling D38 of that day:
  D34 as written could never fire, since `dispatch_worktree_path()` puts every dispatch worktree under the primary
  checkout's `.worktrees/`, never under a loop home. The trust write now targets exactly that path for the run, and a
  profile with `[workspace_trust]` whose run worktree is not in the list after the write refuses with `MRS-DISP-003`.
  AC3 names its tests and gains one that drives `_ensure_dispatch_worktree` on a real git fixture. AD-11 (e) and
  MARSHL-CAP-306 move with it (a memlog decision for the render ruling D42 approved). C13: the marshal skill and
  `tests/unit/test_dispatch.py` join the surface. D37: landing reads the Phase 3 PR. Nothing is implemented.
- 2026-11-30, after the re-review of the fix commit `ee376d331d` and the operator's rulings D46 and D47 of that day:
  - R1: scribe Story 43.3 is needed before the first live Antigravity dispatch, not before this Story, so the Deps no
    longer put it first and the `AGENTS.md` hand order stands.
  - R4: the trust step holds `FsPort.acquire_advisory_lock` on the settings file across its read, write and
    read-back, and re-reads the list right before `build_harness.dispatch`. AC3 gains a two-writer test, a lock-timeout
    test and a re-check test. agy's own writes are named as residual risk here and in AD-11 (e).
  - M5: the step runs after the intent entry is journaled (`:3892`) and before the launch (`:3909`), and a launch-spy
    test proves a refusal launches nothing.
  - Lows: `:3180` reads `:3181`; the Story depends on 136.1 and reads the root through `loop_home_root()`; a prefix is
    a path-component ancestor; a provisioned worktree at another path refuses before any write.
  - D46: MARSHL-CAP-306's and MARSHL-CAP-165's clauses this Story builds read `(unbuilt; Story 136.2)` until it lands (memlog
    decisions of that day, for the lead's render).

  Nothing is implemented.
- 2026-11-30, after the third look at `61b3b08a40` and the operator's ruling D50 of that day:
  - T3: the lock this Story holds could admit two holders when three contend (`LocalFs.release_advisory_lock`), so
    "marshal's writers can no longer lose each other's entry" was false. Story 136.7 fixes the primitive in the Phase 3
    PR, this Story depends on it, and the sentence now holds only with 136.7. The residual risk names every writer
    that takes no lock, not agy alone, and no longer names the sidecar unlink.
  - T3's oracle: a barrier inside the lock deadlocks, and two writers cannot show a three-party race. The two-writer
    test meets at a barrier before the lock and asserts that the second writer's read holds the first's entry; a
    control test with the lock stubbed out and a barrier after the read shows the oracle sees a lost entry; and a
    three-writer test joins them. AC3 reads 17 passed.
  - Lows: AC1 runs its new file by name with ten named tests, not `-k`; every command carries `--frozen`; the surface
    names the tracked skill version directory, not the `active` link, which `MRS-GATE-007` cannot match; the
    profile's `~` is expanded and a missing settings file refuses before the lock, so no directory is created; the
    re-check names its injection seam, `run_dispatch`'s `fs` argument.
  - MARSHL-CAP-306's text does not move, so no memlog decision is written for it.

  Nothing is implemented.
- 2026-11-30, after the fourth look at `af667ccc03` and the operator's ruling D57 of that day:
  - The 136.x Low "136.2's three-writer test cannot show the old race": the three-writer test is now described as a
    check that the trust write serializes its readers, not as the race's proof, which is Story 136.7's deterministic
    three-contender test.
  - D57: Cursor's record in `cursor.toml` stands until steward Story 158.7 writes a new one, and steward Story 158.1
    moves only Claude's evidence assertion in `test_harness_profiles_live_verified.py` (F1). AC4 and the
    cross-station note name that file's test and its `_VERIFIED` set rather than line numbers, which 158.1's edit
    shifts.
  - MARSHL-CAP-306's text does not move, so no memlog decision is written for it.

  Nothing is implemented.
- 2026-11-30, after the fifth look at `5719903647` and the operator's ruling D60 of that day: dispatch reads the
  tracked Cursor overlay `_bmad-output/harness-profiles/cursor.toml`, which carries no hook record (G1). Marshal Story
  137.1, on `main` in its own PR, and steward Story 158.7 handle that overlay. A note under Workspace trust says this
  Story's overlay rule covers `[workspace_trust]` only, and that it keeps 137.1's hook-record rule in
  `core/harness_profile.py` when the branch takes `main` in. No AC, surface or CAP text moves. Nothing is implemented.
- 2026-11-30, after the sixth look at `8c4eb8103d` (its High H1 and its 136.x Lows; fix-now, no ruling):
  - The hand order gains Story 136.4 after 136.7's last fix commit, since a 136.4 commit before it would read
    `unpinned` as the preparatory commit of 136.7's three rows. Marshal's order is now doctor 78.3's last fix
    commit, 136.1, 136.7, 136.4, 136.2, then steward 158.2.
  - The `fs_local.py` line citations, which Story 136.7 moves, now name the functions.
  - The workspace-trust note said 137.1 edits `_overlay_hook_record_error`. It does not: 137.1 (PR #2466) left
    `core/harness_profile.py` untouched, and the check has accepted an identical record since Story 135.1. MARSHL-CAP-306's
    text now says so (a marshal memlog decision of that day, under ruling D65).
  - No AC or surface moves. Nothing is implemented.
- 2026-11-30, after the seventh look at `a68f8a10f1` (its High J1; ruling D66 of that day): each row-fixing Story's
  independent review, and its follow-ups, land before any dependent Story's first commit. The hand order now reads
  doctor 78.3 with its review and follow-ups, 136.1, 136.7 with its review and follow-ups, 136.4, 136.2, then steward
  158.2. No AC, surface or CAP text moves. Nothing is implemented.
- 2026-12-02, built in the marshal lane (ruling D70) and committed on the lane branch after Story 136.1; it lands in the
  Phase 3b PR (ruling D75), so status `in-progress` until its merge turn and AC6's attended smoke. Nothing of its
  generated output is committed (the lane protocol's merge-train rule 2).
  - Red first, against the code before this Story, each exit 1:
    - AC1: 9 failed, 1 passed (`test_antigravity_is_not_in_bmadloop_adapter_by_profile` pins a table that does not
      move): `KeyError: 'antigravity'` (no packaged profile), `KeyError: 'MRS-DISP-068'`, the preference walk
      skipping `antigravity` as `MRS-DISP-027` (unknown name) not `MRS-DISP-068`, and
      `AttributeError: 'HarnessProfile' object has no attribute 'workspace_trust'`.
    - AC3: `test_workspace_trust.py` 21 failed (`ModuleNotFoundError: No module named
      'pyforge.marshal.adapters.workspace_trust'`, `KeyError: 'antigravity'`); the three `test_dispatch.py` tests
      (four nodes, the ordering test run with the settings file absent and present) failed the same way.
  - Green: AC1 10 passed; AC2's packaged set reads six; AC3 21 passed in `test_workspace_trust.py` (stable over five
    runs at three workers, the writer tests real processes meeting at a file barrier) and 4 in `test_dispatch.py`;
    AD-11's write-boundary meta-test adds `test_workspace_trust_writes_only_target_e_and_its_sidecar_lock`.
  - AC5: `agy --version` printed `1.1.19` (2026-12-02).
  - AC6, the attended live smoke, is the operator's (ruling D73), requested through the coordinator; the profile ships
    `verified = false` until it exits 0 with the word.
  - Built as specified, with these choices: the trust step is `adapters/workspace_trust.py`
    (`trust_dispatch_worktree`, `recheck_trust`, a `TrustResult` journaled whole); the journal kind is
    `dispatch-workspace-trust`, an observation; the launch outcome's counter follows the trust entry's, since a
    writer's counter is monotonic (AD-28); the previous settings file is kept as `<file>.bak`; a missing list key
    reads as an empty list. `test_packaged_profiles_ship_the_five_declared_clis` is renamed `_six_`, and its
    durations key moves. The `MARSHL-CAP-306` ALLOW entry for `antigravity.toml` in
    `tests/meta/test_spec_names_live_paths.py` is dropped. The wire cell, from `headroom wrap --help` on headroom-ai
    0.37.0: probed, none.
- 2026-12-02, the operator's attended smoke and operator ruling D79 ("Keep trust write too", recorded in section 1 of
  the gap analysis): built in the marshal lane ahead of its Phase 3b merge turn, so status stays `in-progress` until
  that turn. Nothing of its generated output is committed (the lane protocol's merge-train rule 2).
  - **AC5 and AC6, as the operator observed them on 2026-12-02** (copied from `pyforge-marshal`
    `implementation-artifacts/agy-smoke-136-2-2026-12-02.md`):
    - AC5: `agy --version` printed `1.5.22`, exit 0. The binary at `~/.local/bin/agy` was replaced that day at 13:59
      local, most likely by an auto-update; this Story was minted against 1.1.19. Under 1.5.22 the settings file is
      still `~/.gemini/antigravity-cli/settings.json`, its top-level keys `model`, `permissions` and
      `trustedWorkspaces`, and `agy --help` still lists `--dangerously-skip-permissions`, `--print-timeout` and `-p`.
      Re-run in the lane the same day: `1.5.22`, exit 0; `agy --help` re-read for this entry's Problem bullet.
    - AC6: the worktree came from `pyforge steward workspace start agy-smoke-136-2` (rc 0; branch `agy-smoke-136-2`
      from `origin/main` at 2026-12-02T20:27:24Z), with no `.agents/` directory, since scribe Story 43.3 had not
      landed. Before the runs `trustedWorkspaces` held only the primary checkout. From the worktree root, the
      operator ran `agy --dangerously-skip-permissions --print-timeout 10m -p "Reply with the single word HARNESS-OK and
      do nothing else."` twice: on the terminal (started 20:27:50Z) exit 0 in 6 s with `HARNESS-OK` on stdout; with
      stdout and stderr to files, exit 0 in 4 s, `HARNESS-OK` on stdout and stderr empty. Neither showed a trust
      prompt. `settings.json` was unchanged after both (its mtime precedes the runs), and `git status` in the
      worktree was clean. With no prompt there was no operator answer, so no trust entry is recorded.
    - The hook probe, in a fresh `git init` folder outside the repository that agy had never trusted, whose
      `.agents/hooks.json` held one `Stop` hook group, `probe`: `agy -p "/hooks"` exited 0 with no agent turn and
      listed `probe  enabled  Stop  -  command  <log.sh …>`; one `agy --print-timeout 4m -p` turn exited 0 with
      `HARNESS-OK` and no trust prompt, and the `Stop` hook fired with the 1.5.4+ payload (`hookEventName`, `cwd`,
      `workspacePaths` among its keys). `trustedWorkspaces` was unchanged. Not covered: interactive `-i`, a
      `PreToolUse` deny in an untrusted folder, and any agy version but 1.5.22.
  - AC6's expected result holds (exit 0 with `HARNESS-OK`), so `antigravity.toml` ships `verified = true`, the date in
    `notes`, and `test_antigravity_profile_parses_with_binary_agy_and_no_fallback_dir` asserts it.
  - **D79's amendment.** agy 1.5.22 `-p` loads hooks in an untrusted folder, so the 1.1.19 premises are corrected:
    the Problem's agy, workspace-trust and two-writer bullets, a new bullet for the 1.5.22 finding, the profile
    snippet, the `--print-timeout` rationale and the residual risk. The trust write stays as built. The pre-launch
    hook listing is added (Approach, Boundaries, the Given/When/Then, AC10), and AC3's ordering and overlay tests
    move with it. The surface gains `adapters/harness_bmadbuild.py`, `ports/build_harness.py` and
    `tests/unit/test_hook_listing.py`. MARSHL-CAP-306's text moves by a marshal memlog event of 2026-12-02 for the lead's
    render (no `SPEC.md` render in the lane, D71); AD-11 target (e)'s trust-dialog wording carries the same 1.1.19
    premise and is named in that event for the render.
  - Red first, against the code before D79 (the lane HEAD `1395071acc`'s `src/` exported ahead on `PYTHONPATH`),
    exit 1, 20 failed and 1 passed: `test_hook_listing.py`'s 14 nodes on `AttributeError: module
    'pyforge.marshal.core.harness_profile' has no attribute 'parse_hook_listing'` (and `listed_hook_state`,
    `HookListing`), `TypeError: BmadBuildHarness() takes no arguments` and, for the overlay test, a load error naming
    `hook_listing` as an unknown key; the three new dispatch tests and AC3's ordering test's `trusted` case on a
    journal with no `dispatch-hook-listing` entry (`ValueError: list.index(x): x not in list`, and a launch where the
    dropped-entry test expected a refusal); the profile test on `verified` reading `False`; AC3's overlay test on the
    unknown key. The pass is the ordering test's `refused` case, which this change leaves as it was.
  - Green, each exit 0: AC10 17 passed; AC1's and AC2's files 115 passed; AC3's command 25 passed; AD-11's
    write-boundary and AC4's live-verified meta-tests 12 passed; AC7 `pyforge-marshal-test` and AC8
    `pyforge-marshal-live-test` pass; `ruff check`, `ruff format --check` and `mypy -p pyforge.marshal` (220 files)
    clean. The marshal skill's `cli/dispatch.py` citations are re-pointed; no other cited line moved.
  - Built with these choices: the listing runs only in `adapters/harness_bmadbuild.py`, behind
    `BuildHarnessPort.list_hooks`, through a `ProcessPort` the adapter takes at construction
    (`BmadBuildHarness(process=...)`, `PosixProcess` by default), bounded at 60 s; the journal kind is
    `dispatch-hook-listing`, an observation whose payload holds `argv`, `worktree_path`, `hook`, `outcome`,
    `returncode` and the hook's `row` or the `reason`; the refusal's finding reads "cannot launch without its
    guardrail hook listed enabled"; the listing runs before the trust re-check, so the re-check stays the last step
    before the launch; an overlay may never set, change or clear the table; `workspace_trust.py`'s docstring drops
    the 1.1.19 premise.
  - Open for the operator, not acted on: agy 1.5.22's `--settings` takes settings for one session, never saved, so a
    trust entry could ride the launch argv instead of a write to the user's settings file.
- 2026-12-02, the Phase 3b merge turn: the lane took `harness-parity-phase3b` at `7ae3a8bcb9` in once (merge
  `e515e670e4`; memlogs resolved main-first, no `.py` conflict, no cited line of this Story's files moved by the base)
  and re-ran its suites, so status `in-review`. AC6 is closed by the operator's attended smoke of 2026-12-02 (the
  coordinator, that day). The AD-11 (e) wording and agy `--settings` as a trust carrier go to the Phase 3b render and
  the operator at close.
  - Fix-now at that re-run: `pyforge-core-test`'s `test_no_unreparented_exception_root` red on
    `adapters/workspace_trust.py`'s internal `_Malformed(Exception)`, a bare exception root this Story added; it
    now subclasses `PyforgeError` beside `Exception` (memlog events on `spec-pyforge-marshal` and
    `spec-pyforge-core`).
- 2026-12-02, after steward Story 158.2's record: its merge into `harness-parity-phase3b` (`2b2baf26a0`) set
  `antigravity.toml`'s `hook_live_verified = 2026-12-02`, and `pyforge-marshal-test` went red at `06ca3efe7b`. The lane
  took `harness-parity-phase3b` at `06ca3efe7b` in once (merge `bfc7949ded`, no conflict).
  - Red, exit 1, 4 failed: AC1's no-record test, its `--harness antigravity` refusal (the walk now resolves the profile,
    and the trust step calls `resolve_path`, which `test_dispatch.FakeFs` lacks), its `[antigravity, cursor]`
    preference (now `antigravity`), and `tests/meta/test_no_hardcoded_forge_repo.py` (the record's evidence named the
    dispatch-shaped worktree by its absolute path, which spells a repository slug).
  - Fix: AC1's no-record cases read the packaged profile with its record cleared; one test now pins 158.2's record,
    and one resolves `antigravity` with no skip from `[antigravity, cursor]`, so AC1 names eleven tests. The evidence
    names the worktree as `.worktrees/dispatch-pyforge-steward-158-2-hook-live-probe` under the primary checkout, the
    same path with no slug. Green: AC1 11 passed.

## Criteria from v6 epics.md (Story 136.2)

As an operator who dispatches stories unattended,
I want a dispatch profile that launches the Antigravity CLI and stays refused until its deny hook is live-verified,
So that Antigravity becomes dispatchable the day steward records its hook, and never before.

**Type:** feature • **Effort:** M • **Deps:** S-136.1 (the trust step reads the loop-home root through `loop_home_root()`); S-136.7 (the trust write holds the advisory lock, which admits one holder at a time only once 136.7 lands, ruling D50); scribe Story 43.3 before any live Antigravity dispatch, not before this Story (ruling D33: the curated `.agents/skills` set carries `bmad-build-auto`, the skill the dispatch prompt names; re-review R1); steward Story 158.2 then writes the record into this profile from a live denial; the Phase 3 PR, hand order doctor 78.3 with its independent review and its follow-ups (D66), 136.1, 136.7 with its independent review and its follow-ups (D66), 136.4, 136.2, then 158.2 • **FR/AD:** spec-pyforge-marshal:MARSHL-CAP-306 (amended 2026-11-30, for D38 and for R4's lock; its clauses this Story builds tagged `(unbuilt; Story 136.2)`, D46); FR-255 (amended with it); MARSHL-CAP-165 (its `antigravity` entry tagged the same way) and MARSHL-CAP-246 (realized); spec-pyforge-core:CORE-CAP-15 (realized); AD-11 (amended 2026-11-30: write target (e), D34 restated by D38, with its lock and residual risk, its no-loss sentence conditional on Story 136.7, D50); AD-42 (as Story 136.7 amends it); AD-19 and AD-27 as written
**Flag:** `flag-exempt: detector-or-gate` (the gate's input, refused by the gate until recorded)
**Surface:** `src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles/antigravity.toml` (new), `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/harness_profile.py`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/adapters/workspace_trust.py` (new), `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_harness_profile_antigravity.py` (new), `src/shared/packages/pyforge-marshal/tests/unit/test_harness_profile.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_workspace_trust.py` (new), `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch.py`, `src/shared/packages/pyforge-marshal/tests/meta/test_ad11_write_boundary.py`, `.claude/skills/pyforge-marshal/*/pyforge-marshal/SKILL.md` (the tracked version directory `active` names)
**Spec:** `planning-artifacts/specs/spec-136-2-an-antigravity-dispatch-profile-launches-agy-once-its-hook-is-live-verified.md`
**Note:** this Story's overlay rule covers `[workspace_trust]` only. Marshal Story 137.1 (on `main`, in its own PR, ruling D60) and steward Story 158.7 handle the tracked Cursor overlay `_bmad-output/harness-profiles/cursor.toml` and its hook record. 137.1 leaves the overlay check `_overlay_hook_record_error` in `core/harness_profile.py` unchanged: since Story 135.1 it accepts a record identical to the packaged one and refuses any other (MARSHL-CAP-306 as ruling D60 restates it). This Story also edits `core/harness_profile.py`, and never that overlay or that check's hook-record rule.
**Given** marshal's `gemini` profile launches the Gemini CLI (`gemini.toml:17-25`), which reads a different hook file
and maps to bmad-loop's `gemini` adapter. `agy` 1.1.19 is on the operator's `PATH`, and it loads hooks only in a
folder listed in `trustedWorkspaces`, matched by exact path. MARSHL-CAP-306 refuses a profile with no live-verified hook
record.
**When** a new packaged `antigravity` profile launches `agy` with `--dangerously-skip-permissions`,
`--print-timeout 24h` and `-p {prompt}`, every flag before the prompt. It has no model flags, no wrapper, no fix
templates and no hook record, and it declares agy's trust file and key in `[workspace_trust]`. `gemini.toml` stays as
it is. After the run's intent is journaled (`cli/dispatch.py:3892`) and before `build_harness.dispatch` (`:3909`),
marshal adds exactly the path `dispatch_worktree_path()` returns for the run to agy's trust list once, journaled,
holding `FsPort.acquire_advisory_lock` on the settings file across the read, the write and the read-back, and re-reads
the list right before the launch. It refuses the run with `MRS-DISP-003`, the reason named, when that path is not in
the list after the write or at the re-check (D34 restated by D38; re-review R4 and M5). The profile's `~` is expanded
against `HOME`, and a missing settings file refuses before the lock is taken, so no directory is created. Any writer
that takes no lock (agy itself, another tool, a hand edit) is a residual risk AD-11 (e) names; once Story 136.7 lands,
two marshal dispatches cannot lose each other's entry (D50).
**Then** `--harness antigravity` refuses with `MRS-DISP-003`, its skip reading `MRS-DISP-068`. A preference
`[antigravity, cursor]` resolves `cursor`. With a fixture record, the walk reaches `agy`'s binary check. The packaged
set is six. `~`, the primary checkout, the loop-home root and a path-component ancestor are refused with no trust
write, and `…-136-2` is not taken for a prefix of `…-136-20`; a missing or malformed settings file, a lock not
acquired, or a run worktree at another path refuses the run, and a missing file creates no directory; two writers
that meet at a barrier before the lock keep both entries, the second's read already holding the first's, while with
the lock stubbed out and a barrier after the read one entry is lost; a launch spy shows a refusal, the re-check's
included, launches nothing, the dropped entry injected through the dispatch's `fs` argument; a test drives
`_ensure_dispatch_worktree` on a real git fixture and finds that worktree's path, and no other, in the list; and an
overlay may clear `[workspace_trust]`, never set it.
**And** an attended live smoke, in a fresh worktree agy has never trusted, is recorded only as observed (exit 0 with
the word, or the trust prompt as seen). `verified` follows it. The marshal skill's moved citations are re-pointed.
Marshal's suites and `lint-types` exit 0.
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `CORE-CAP-15` and `MARSHL-REQ-255` (FR-255). Restored: `CORE-CAP-15` from `archive-v6/epics.md` line 12619 (Story 136.2's `**FR/AD:**` line: `spec-pyforge-core:CAP-15`); `MARSHL-REQ-255` from `archive-v6/epics.md` line 12619 (Story 136.2's `**FR/AD:**` line: `FR-255`).
