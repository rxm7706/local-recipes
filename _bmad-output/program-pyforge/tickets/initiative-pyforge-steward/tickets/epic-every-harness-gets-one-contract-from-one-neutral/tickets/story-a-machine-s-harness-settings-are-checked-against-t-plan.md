---
title: "168.2: a machine's harness settings are checked against the repo's policy, and setup installs the baseline"
type: feature
ticket: 2
created: '2026-12-19'
status: done
story: 168-2-a-machine-s-harness-settings-are-checked-against-the-repo
spec: spec-pyforge-steward
difficulty: 'medium'
flag:
  key: pyforge.steward.machine_baseline
  provider: openfeature-file
  default: {production: off, staging: on, dev: on}
  scope: global
  fallback: "steward session check reports its eight rows and steward setup installs the git hooks only, as before"
  cleanup: 90 days after ON in every environment (Q4)
surface: ["src/shared/packages/pyforge-steward/src/pyforge/steward/session.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/bootstrap.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/machine_baseline.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/cli.py", "src/shared/packages/pyforge-steward/tests/unit/test_session.py", "src/shared/packages/pyforge-steward/tests/unit/test_bootstrap_setup.py", "src/shared/packages/pyforge-steward/tests/unit/test_machine_baseline.py", "src/shared/packages/pyforge-steward/tests/**", "docs/governance/machine-baseline.toml", "src/platform/config/flags.json", "src/platform/config/flag-overlays.json", "src/shared/packages/pyforge-core/tests/unit/test_flags.py", "src/platform/tests/test_openfeature_file_flags.py", "docs/governance/flag-inventory/pyforge-steward.md", "docs/how-to/configure-your-coding-agent.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/**", "docs/foundry/capability-ledger.yaml", "docs/foundry/capability-id-map.yaml", "docs/reference/roadmap.md"]
context:
  - docs/dreams/pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md
  - src/shared/packages/pyforge-steward/src/pyforge/steward/session.py
  - src/shared/packages/pyforge-steward/src/pyforge/steward/bootstrap.py
  - docs/governance/guild-roster.json
  - AGENTS.md
  - .claude/settings.json
  - docs/reference/story-spec-flag-block.md
  - docs/how-to/configure-your-coding-agent.md
warnings: []
---

<intent-contract>

## Intent

**Problem:** The 2026-12-19 audit read the user-level settings on the lead's machine. They carry denials the repository lacks (auto-mode soft-denies of `gh api -X DELETE` and of destructive `kubectl` writes), an auto-approval hook with a path hard-coded to one home folder, and the per-folder trust that gates project hooks and `@` imports. Antigravity's user allowlist permits `git commit` and `git push origin main`; the primary checkout's local Claude Code settings permit `pkill -f` and the retired project launcher. AGENTS.md and the commit-message hook forbid an attribution trailer, yet Claude Code's own attribution default is not switched off in the checked-in `.claude/settings.json`, so each session is told to add the trailer and then refused. `steward session check` reports eight rows (pixi, bmad-method, token kit, codegraph, gh, ticket store, scribe, git hooks) and none of this; `steward setup` installs the git hooks only.

**Approach:** Operator ruling 2026-12-19 (ek), principle P6, and (eq). A policy file, `docs/governance/machine-baseline.toml`, lists: the allow patterns the repository forbids, each naming the AGENTS.md Policy line or `session_denials` row it comes from; the guards each machine needs (git hooks installed, folder trust for the checkout, each harness's own commit attribution off); and, per harness, which user-level settings and allowlist files to read, named relative to the user's home and resolved at run time. A new module, `machine_baseline.py`, reads them. `steward session check` gains three report rows, `machine-allows`, `machine-guards` and `machine-only-denials`, which never change its exit code (the eight rows' convention). `steward setup` installs the guards it can by a documented setting: the git hooks as today, and attribution off for each harness whose settings document a key; it prints each write, and `--dry-run` writes nothing. Folder trust is reported with the operator's step unless the harness documents a supported way to grant it; writing a harness's internal trust state is out of scope (Epic 168, Notes). Both additions sit behind `pyforge.steward.machine_baseline`. The checked-in `.claude/settings.json` change of ruling (eq) is a patch the Story delivers with its parity-test change, verified on a scratch clone; the operator lands it, and the setting is the one the Claude Code settings documentation names on the day the Story reads it.

Ledger key: `168-2-a-machine-s-harness-settings-are-checked-against-the-repo`. Type / Effort / Deps: feature / medium / none. Lane group: deliver.

### Living CAP citations

- STEWRD-CAP-203 (this Story builds it).
- STEWRD-CAP-5 (the session check's rows and its never-fatal convention).

## Boundaries & Constraints

**Always:**
- Write each new test first and run it red against the unchanged tree; record the command and its exit code in the plan's Result.
- Read every verdict from its exit code, never through a pipe.
- Work in the Story's own worktree; commit with `git -C <worktree> commit`, a plain-English subject and no attribution line.
- Register the flag in the four places `docs/reference/story-spec-flag-block.md` names, and test both flag states.
- Read a user-level file only; write one only through `steward setup` with the flag on and never under `--dry-run`.

**Never:**
- Never run a bare `spec_surface_check.py --write-baseline`, a full `pr-preflight` while another runs on the machine, or `tickets.py mark ... built|done`.
- Never write a home-directory path, or the name of a file in an agent's private memory, into a repository file.
- Never edit a dated Dream entry, a memlog line already written, or a plan at `done`.
- Never edit `.claude/settings.json`, `.claude/settings.local.json` or any harness settings file in the branch: the checked-in change is the operator's patch.
- Never write a harness's internal folder-trust state.

## Acceptance Criteria

1. On a fixture home holding an allow of `git push origin main`, an allow of `pkill -f`, an allow of the retired launcher, untrusted project hooks and attribution on, `steward session check` (flag on) reports each by name under its row, and its exit code equals the same run's on a fixture without them. Tests in `test_session.py` or `test_machine_baseline.py`, shown failing first.
2. On a clean fixture home the three rows report nothing.
3. With the flag off, `steward session check` prints exactly its eight rows and `steward setup` does what it does today (one test per command runs both flag states).
4. `steward setup` with the flag on, on a fixture home, installs the git hooks and switches attribution off for each harness whose settings document a key; the check then reports no missing guard except folder trust, which it names with the operator's step. `steward setup --dry-run` leaves the fixture home byte-identical.
5. The flag is registered in `flags.json`, `flag-overlays.json`, core's `test_flags.py` and the platform's `test_openfeature_file_flags.py`; those tests pass.
6. The settings patch sets the attribution key the Claude Code settings documentation names (its address and the date read are in the Result); `git apply --check` of the patch on the branch head exits 0, and with it applied on a scratch clone `test_instruction_surface_parity.py` passes.
7. `git diff origin/main...HEAD -- .claude/settings.json .claude/settings.local.json` prints nothing, and no repository file the Story adds names a home-directory path.
8. Steward's two suites exit 0.
9. STEWRD-CAP-203's row in `pyforge-steward/oracle-map.md` names the modules and tests that realize it, replacing the `none` row minted with this Story, or keeps `none` with its reason in Notes; `test_oracle_map.py` passes.
10. STEWRD-CAP-203's capability-ledger row is written by `pyforge steward cutover plan --append`, and its id-map row by the fold script's `--append-row` once that writer is on the integration branch; `capability-ledger-check` exits 0 with no warning for STEWRD-CAP-203.

</intent-contract>

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-steward pyforge-steward-test` -- expected: exit 0
- `pixi run --frozen -e pyforge-steward pyforge-steward-live-test` -- expected: exit 0
- `pixi run --frozen -e pyforge-guild python -m pytest src/shared/packages/pyforge-core/tests/unit/test_flags.py -q` -- expected: exit 0
- `pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/unit/test_session_machine_baseline.py -q` -- expected: exit 0 (runs the flag `pyforge.steward.machine_baseline` in both states through flagd trees)
- `pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py -q` -- expected: exit 0

**Manual checks:**
- `pixi run --frozen -e pyforge-guild pyforge steward session check` on the operator's machine lists the three new rows; the Result quotes them with every home path shown as `~`.
- `flag-gate-check`, `spec-surface-check`, `docs-currency-check` and `lint-types` exit 0.

## Result

Built 2026-12-19 in the Story's own worktree, and reviewed on 2026-12-20 by six independent reviews; the review round's fixes are the last section here.
Each verdict is read from an exit code, never through a pipe. The build's first-run logs (the reds, the gates, the manual check) were kept in its scratch
folder, outside the repository. The table below gives each red's count and exit code as the build's first run logged it, with the command that re-runs the
test now; every command runs from the repository root. The status stays `in-review`; the reviewer and the lead own what follows.

**What changed.** `docs/governance/machine-baseline.toml` is the policy: the settings files each harness keeps, the allows the repository forbids (each naming
its source), and the guards each machine needs. `machine_baseline.py` reads it and the files, and answers the three rows (`machine-allows`, `machine-guards`,
`machine-only-denials`); `session.py` adds them after the eight, as advisory rows that never change the exit code; `bootstrap.py` adds the baseline to `steward
setup` (Claude Code's documented `attribution` setting off in the user's settings, one printed line for each write) and to `--dry-run`, which runs no step and
writes nothing (`cli.py`). Folder trust is only ever reported, with the operator's step (ruling (eu)). All of it sits behind `pyforge.steward.machine_baseline`.

**Plan changes, by ruling.** Ruling (eu) narrows the Approach's "folder trust unless the harness documents a supported way to grant it" to report-only: setup
never writes a harness's trust state and never switches a prompt off, so AC4 names folder trust as the one guard still reported afterwards. The CAP-203 line of
the initiative ticket still says setup installs "folder trust"; it changes only through `bmad-agent-po`, so the planning agent owns that line (review finding 6).

**Red first** (the red column is the build's first run; the commands are the re-runnable form, and each exit now is 0, read again on 2026-12-20):

| Red | Command (the test files or test) | Red | Green now |
| --- | --- | --- | --- |
| 1 | `pixi run --frozen -e pyforge-steward pytest` on `tests/unit/test_machine_baseline.py`, `test_session_machine_baseline.py`, `test_bootstrap_machine_baseline.py`, `tests/meta/test_machine_baseline_policy.py` before the module existed | 4 collection errors, exit 2 | exit 0 |
| 2 | the same environment, `test_session_machine_baseline.py` and `test_bootstrap_machine_baseline.py` against the unchanged `session.py` and `bootstrap.py` | 14 failed, 3 passed, exit 1 | exit 0 |
| 3 | `pixi run --frozen -e pyforge-guild python -m pytest src/shared/packages/pyforge-core/tests/unit/test_flags.py -q` before the flag was registered | 3 failed, 2 passed, exit 1 | 5 passed, exit 0 |
| 4 | from `src/platform`: `pixi run --manifest-path ../../pixi.toml --frozen -e platform-ci-test pytest tests/test_openfeature_file_flags.py -q`, before the flag was registered | 3 failed, 51 passed, exit 1 | 54 passed, exit 0 |
| 5 | `pytest src/shared/packages/pyforge-steward/tests/meta/test_skf_steward_skill.py -k test_the_skill_describes_the_machine_baseline_on_setup_and_on_session_check` against the unchanged skill text | 1 failed, exit 1 | exit 0 |
| 6 | `pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py -k test_project_settings_switch_claude_code_attribution_off` with the operator patch's test and `.claude/settings.json` unpatched | 1 failed, 265 deselected, exit 1 (re-run 2026-12-20 on a scratch clone) | with the whole patch: 266 passed, exit 0 |
| 7 | `test_machine_baseline.py -k test_antigravity_trusts_a_worktree_only_by_its_own_path_never_through_the_main_checkout` before the trust rule | 1 failed, exit 1 | exit 0 |
| 8 | `test_machine_baseline.py -k test_a_trust_state_file_that_does_not_parse_is_named_on_the_guards_row_and_never_printed` before the rule | 1 failed, exit 1 | exit 0 |
| 9 | `test_machine_baseline.py -k test_a_machine_without_git_on_the_path_still_judges_trust_by_the_checkouts_own_path` before the rule | 1 failed, exit 1 | exit 0 |

(Rows 1, 2, 5, 7, 8 and 9 use `pixi run --frozen -e pyforge-steward pytest <file> -q`.)

**AC by AC** (file:line on this tree):

1. `tests/unit/test_machine_baseline.py:40` reports each forbidden allow, missing guard and machine-only denial by name, with its source;
   `tests/unit/test_session_machine_baseline.py:113` shows the exit code with the departures equal to the exit code without them, and `:132` the text report.
2. `tests/unit/test_machine_baseline.py:84` (a clean home reports nothing on each row) and `tests/unit/test_session_machine_baseline.py:160`.
3. Session, flag off: `test_session_machine_baseline.py:68` (the eight rows, the home never read) and `:91` (flag on, the three follow the eight). Setup, flag off:
   `tests/unit/test_bootstrap_machine_baseline.py:58`; flag on `:79`; the dry run in both flag states `:157`.
4. `machine_baseline.py:679` (`install_baseline`) writes only a guard the policy marks `install = true`; `bootstrap.py:756` (`_machine_baseline_steps`),
   `:781` (`_setup_dry_run`) and `:807` (`_setup_with_baseline`) wire it into setup; `test_bootstrap_machine_baseline.py:79` runs setup with the flag on,
   `test_machine_baseline.py:661` shows a dry run byte-identical, `:674` that afterwards only folder trust is missing, `:642` that folder trust is reported and
   never written.
5. `src/platform/config/flags.json:1623`; `src/platform/config/flag-overlays.json:111`, `:223` and `:335` (dev on, staging on, production off);
   `src/shared/packages/pyforge-core/tests/unit/test_flags.py:266` and `:426`; `src/platform/tests/test_openfeature_file_flags.py:890`. Both test files pass (table, rows 3 and 4).
6. The patch below sets the attribution key the Claude Code settings documentation names, in the documented object form (`commit` and `pr` empty,
   `sessionUrl` false). **Address and date read:** `https://code.claude.com/docs/en/settings-reference#attribution`, read 2026-12-19
   (`docs/governance/machine-baseline.toml:210`, `docs/how-to/configure-your-coding-agent.md:127`). `git apply --check` of the patch on this branch's head exits 0; applied on
   a scratch clone, `test_instruction_surface_parity.py` passes (266 passed, exit 0), and its new attribution test fails with `.claude/settings.json` unpatched
   (exit 1, table row 6). The operator applies it; this branch does not touch `.claude/settings.json`. The patch file is `operator-168-2-attribution.patch`
   (sha256 `316ecb0b010ee2e384153da0efcd07e867d16b5867747b43168ef3ae711585d4`), kept in the review-fix scratch folder `rf-s1` and in the build's lane folder; its whole text:

```diff
diff --git a/.claude/settings.json b/.claude/settings.json
index 25c4b5fecc..faa4982db7 100644
--- a/.claude/settings.json
+++ b/.claude/settings.json
@@ -35,6 +35,11 @@
       "Bash(git push -f *)"
     ]
   },
+  "attribution": {
+    "commit": "",
+    "pr": "",
+    "sessionUrl": false
+  },
   "enabledPlugins": {
     "pyright-lsp@claude-plugins-official": true,
     "egm@egm": true
diff --git a/src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py b/src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py
index 0f3c670344..77da236632 100644
--- a/src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py
+++ b/src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py
@@ -450,6 +450,19 @@ def test_project_settings_custom_instructions_point_at_agents_md() -> None:
     assert not listed, f"customInstructions restates AGENTS.md principles {listed}; point at the section instead"
 
 
+def test_project_settings_switch_claude_code_attribution_off() -> None:
+    """AGENTS.md § Policy forbids a `Co-Authored-By` line and any AI attribution in a commit message, and the commit-msg
+    hook refuses one, yet Claude Code adds its own trailer and pull-request line unless a settings file says not to. The
+    checked-in settings switch both off (operator ruling 2026-12-19 (eq), steward Story 168.2), in the object form of
+    Claude Code's documented `attribution` setting: the form `false` needs Claude Code 2.1.281, and an older release
+    skips a whole settings file that holds a value it rejects, hooks and permissions included."""
+    settings = json.loads((_repo_root() / ".claude" / "settings.json").read_text(encoding="utf-8"))
+    attribution = settings.get("attribution")
+    assert isinstance(attribution, dict), f"`attribution` must be the object form, got {attribution!r}"
+    assert attribution.get("commit") == "" and attribution.get("pr") == "", attribution
+    assert attribution.get("sessionUrl") is False, attribution
+
+
 def _mode_check_script() -> Path:
     return _repo_root() / "scripts" / "claude_instruction_mode_check.py"
 
```

7. `git diff 45c072f8d0..HEAD -- .claude/settings.json .claude/settings.local.json` prints nothing (exit 0). `tests/meta/test_machine_baseline_policy.py:79` holds the
   policy to no home-directory path, and `home-path-citations-check` exits 0 on this tree.
8. `pixi run --frozen -e pyforge-steward pyforge-steward-test`: exit 0 (3082 passed, 3 skipped; the concurrency segment 33 passed).
   `pixi run --frozen -e pyforge-steward pyforge-steward-live-test`: exit 0 (2589 passed, 4 skipped; the preflight segment 75 passed). Both read on 2026-12-20, after the review fixes.
9. `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/oracle-map.md:214` names `machine_baseline.py`, `session.py`, `bootstrap.py` and
   six test files; `meta/test_oracle_map.py` passes (26 passed with `test_skf_steward_skill.py`, exit 0).
10. `docs/foundry/capability-ledger.yaml:6541` and `docs/foundry/capability-id-map.yaml:2029`; `capability-ledger-check` exits 0. The ledger note still says
    "never built ... ready-for-dev"; it is stale only once the Story is `done`, and the lead owns the row.

**Manual check** (`pixi run --frozen -e pyforge-guild pyforge steward session check`, run on 2026-12-20 from a linked worktree on the operator's machine, with the
flag on in dev; the three rows as printed, Antigravity's settings file named by what it is and each other home path as `~`; the entries are the operator's own allowlist and denials, and the check printed no value
the policy does not use). The exit code is 1 because of the machine's own `token-kit` and `codegraph-index` rows, which are not the baseline's:

```text
  WARN machine-allows: 7 allow(s) permit what the repository forbids
       - Claude Code .claude/settings.local.json (main checkout): Bash(pkill -9 -f bmad-spec) -- `pkill` is forbidden ...
       - Claude Code .claude/settings.local.json (main checkout): Bash(bash scripts/bmad-switch pyforge-herald) -- `scripts/bmad-switch` is forbidden ...
       - Claude Code .claude/settings.local.json (main checkout): Bash(pkill -f "tail -f") -- `pkill` is forbidden ...
       - Claude Code .claude/settings.local.json (main checkout): Bash(pkill -9 -f "bmad-spec\\|uv run") -- `pkill` is forbidden ...
       - Claude Code .claude/settings.local.json (main checkout): Bash(scripts/bmad-switch pyforge-herald *) -- `scripts/bmad-switch` is forbidden ...
       - Claude Code .claude/settings.local.json (main checkout): Bash(pkill -f "http.server 8000") -- `pkill` is forbidden ...
       - Antigravity (its user settings file): command(git push origin main) -- `git push origin main` is forbidden ...
  WARN machine-guards: 2 guard(s) missing on this machine
       - folder trust (Antigravity): this checkout is not trusted, so the harness runs none of its hooks -- operator step: open this checkout in Antigravity ...
       - attribution (Claude Code): the harness adds its own commit and pull-request attribution -- run `steward setup`
  WARN machine-only-denials: 2 denial(s) are held on this machine and not in the checked-in settings
       - Claude Code ~/.claude/settings.json: Bash(gh api -X DELETE:*) against rxm7706/local-recipes
       - Claude Code ~/.claude/settings.json: kubectl destructive writes (delete/scale/patch) against argocd, keycloak, cnpg-system, metallb-system, kube-system, nebari-system namespaces
```

The build's first manual check, run from the worktree, saw one allow only (Antigravity's): the `pkill` and `bmad-switch` allows live in the main checkout's local
settings file, which a worktree did not read (review finding 2, fixed below).

**Review round of 2026-12-20: findings fixed.** Each fix has a test that fails with its source change reverted (`git diff <commit>^ <commit> -- <source file> | git apply -R`, then the command; restore with `git checkout -- <source file>`):

| Finding | Commit subject (first words) | Test and command | Red (source reverted) | Green |
| --- | --- | --- | --- | --- |
| 1 (major): marshal counted an advisory row as a failure | "Marshal's steward session-check reader skips advisory rows ..." | `pixi run --frozen -e pyforge-marshal pytest src/shared/packages/pyforge-marshal/tests/unit/test_dispatch.py -k advisory` (3 tests; `dispatch.py:675` `_failing_rows`, used at `:687` and `:728`) | 3 failed, exit 1 | 3 passed, exit 0; marshal package half exit 0 |
| 2 (major): a worktree did not read the main checkout's `.claude/settings.local.json` | "... reads the main checkout's local settings file from a worktree" | `test_machine_baseline.py -k "worktree or main_checkout"` (a real `git worktree add`; `machine_baseline.py:211` `_locations`, `:278` `_read_all`, reusing `_checkout_roots` at `:421`) | 3 failed, 4 passed, exit 1 | exit 0 |
| 4 (minor): `--dry-run` listed the git hooks twice | "steward setup --dry-run no longer lists the git hooks guard ..." | `test_bootstrap_machine_baseline.py` (`:157` for the `[True]` case; `:201` keeps the guard listed with no hook config; `machine_baseline.py:522`) | 1 failed, 8 passed, exit 1 | 9 passed, exit 0 |
| 7 (nit): a prefix match missed `git -C <dir> push origin main`, `sudo pkill`, `gh api --method DELETE` | "... judges an allow by the command it runs ..." | `test_machine_baseline.py -k judged_by_the_command` (`machine_baseline.py:325` `_command_run`, `:349` `_forbids`) | 1 failed, exit 1 | exit 0 |

Finding 3 (this section) is the Result itself. Finding 5 (nit, `CLAUDE_CONFIG_DIR` not honoured: the user settings and `.claude.json` are read and written under the home folder) is not fixed:
the documentation saved in the build's lane folder says only that Claude Code "stores your settings, session history, and plugins" there, and names no location for `.claude.json`, so a
mapping would guess; it needs a policy field naming the variable for each user-layer file and is its own Story. Finding 6 is the planning agent's.

The gates on the final tree: `pixi run --frozen -e pyforge-guild lint-types` exit 0; `flag-gate-check` exit 0; `docs-currency-check` exit 0 (the three how-to pages that cite the changed
marshal `dispatch.py` were re-read against the change and their `verified:` bumped to 2026-12-20; `configure-your-coding-agent.md`'s `machine-allows` row now names the worktree file and the wrappers);
`spec-surface-check` exit 2, drift on this Story's own steward files only, which the lead stamps.
