---
title: "168.2: a machine's harness settings are checked against the repo's policy, and setup installs the baseline"
type: feature
ticket: 2
created: '2026-12-19'
status: in-review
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
- `pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py -q` -- expected: exit 0

**Manual checks:**
- `pixi run --frozen -e pyforge-guild pyforge steward session check` on the operator's machine lists the three new rows; the Result quotes them with every home path shown as `~`.
- `flag-gate-check`, `spec-surface-check`, `docs-currency-check` and `lint-types` exit 0.
