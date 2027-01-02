---
sources:
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/status.py
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_stale.py
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_verify_fix.py
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_verification_journal.py
  - scripts/promote_sprint_status.py
  - scripts/loop_stall_check.py
  - .agents/skills/bmad-loop-resolve/SKILL.md
  - .agents/memory/reference/bmad-loop-escalation-and-landing-traps.md
  - .agents/memory/reference/fleet-landing-pass-liveness.md
verified: 2027-01-01
---

# Troubleshoot BMAD Agent Loops

This playbook is designed for Station Operators to diagnose and unblock automated agents that are stuck in continuous loops, failing to advance their stories, or causing state regressions.

## Symptoms of a Stuck Agent
- A continuous cycle of identical tool calls and errors.
- A run that reads `dev-running` forever: `bmad-loop status` reports the last phase the engine *wrote*, so a session blocked on an interactive dialog in its tmux pane never advances and its log stops growing (`loop-stall-check`). That parked check reads `pyforge.marshal.gate.loop_stall_check` from `origin/main` and skips when the switch is off; its own pytest fixture still runs it.
- A story re-dispatched on every drain because its merged work never reached its status (a merged story that still reads `backlog`).
- The agent creates new branches but never pushes or raises a PR.

## Step 1: Find the run and decide whether it is alive
Start from Marshal, which derives everything from journals and run state:
```bash
pixi run -e pyforge-guild marshal status --project <slug>
pixi run -e pyforge-guild marshal watch --project <slug>            # ground-truth + delta + next-check delay
pixi run -e pyforge-guild marshal status --project <slug> --run <run_id>
```
`UNSUPERVISED` means no Marshal supervisor sidecar, not a dead engine. Before killing or relaunching anything, confirm liveness in the loop home with `bmad-loop status <run_id> --json` and `bmad-loop list --json`; a dispatch session's log can be followed with `marshal factory dispatch-attach`.

A dispatch run whose recorded worktree is gone, and that never finished, is **stale**: it never reads as live or blocks the next dispatch on its station. `marshal status` and `fleet-picture` report it as stale, the next dispatch on that station warns with `MRS-DISP-065`, and a resume or `dispatch-attach` on it refuses with `MRS-DISP-023`. Both messages name the remedy: move the run dir into the station's `implementation-artifacts/dispatch-runs-quarantine/` and list it in that folder's `README.md` (moving it back reverses it).

A dispatch that refuses with **`MRS-DISP-003`** after an **`MRS-DISP-068`** warning skipped every harness it could use because none carries a live-verified deny-hook record (`hook_live_verified` in marshal's packaged dispatch profile). An unattended dispatch runs only on a harness whose session hook has been seen to deny a governed write, a gated shell command and an MCP submission call in a live session; today that is Claude and Cursor. The record is written only by that live verification, never by a repo overlay, so the fix is to dispatch on a recorded harness (`--harness claude` or `--harness cursor`), not to add the field.

## Step 2: Halt a runaway loop
Stop a live bmad-loop run (engine plus agent session) from its loop home:
```bash
bmad-loop stop <run_id>
```
For a paused-on-escalation run, do not re-arm blindly — the re-arm default re-implements the story from scratch. Preserve first (`.agents/memory/reference/bmad-loop-escalation-and-landing-traps.md`). On worktree-isolation runs (`restore_supported: false` in the resolve context), `--restore-patch` is refused — read the saved patch as evidence only (`.agents/skills/bmad-loop-resolve/SKILL.md` § Special case: a review-stage `intent gap` with a saved patch).

## Step 3: Read what the agent recorded
1. **The initiative's memlog:** `_bmad-output/program-pyforge/tickets/initiative-pyforge-<station>/.memlog.md` is the append-only, chronological log of the initiative the station's Specs are folded into. Did the dev or review session record a blocker, a deviation, or an escalation there?
2. **The run journal:** each run's `journal.jsonl` under the station's loop home (`~/.bmad-loops/<station>/`, or under the root `BMAD_LOOP_HOME_ROOT` names) is what `marshal status` and the watchdogs read.
3. **Team memory:** `scribe recall` answers from the compiled knowledge graph with a citation, or says it has no grounded coverage — useful for "has this trap been seen before?", not for the run's own state:
   ```bash
   pixi run -e pyforge-guild scribe recall "<what you are seeing>" --mode memory
   ```

## Dispatch verification fix turn (one per run)

When `pyforge.marshal.verify_fix_loop` is on (dev and staging; off in production), a dispatch run that finishes its build session but refuses at verification gets **one** fix turn: the supervisor launches a short fix session, commits its edits, reconciles spec-surface drift, and re-runs verification once.

- **`MRS-GATE-001`** — a story verify command named in the story spec refused (for example `pixi run -e pyforge-marshal pyforge-marshal-test`).
- **`MRS-GATE-015`** — an independent cross-surface command refused (for example `pixi run -e pyforge-guild flag-gate-check`, `platform-ci-local -- --test`, or `bmad-estate-check`).

The fix-turn prompt lists **exactly** the failed command(s) quoted from the verification OUTCOME, with exit code and a scrubbed output tail. The session must re-run those same commands verbatim to confirm the fix — not a substitute task or a raw package `tests/` tree.

If re-verification is still red, the run parks with **`MRS-DISP-060`**, naming the still-failing command (never `null`). There is no second fix turn in the same run; the one-turn budget applies across both gates.

Read the turn from the run's `journal.jsonl`: look for `dispatch-verify-fix` INTENT/OUTCOME entries (including `trigger_gate` and `failed_gates` on the INTENT). The verification OUTCOME's `failed_commands` rows carry the command, exit code, output tail, and `gate` (`MRS-GATE-001` or `MRS-GATE-015`).

## Step 4: Inspect the Status Drift
A common failure mode is an agent operating against a stale story status. Since the move to BMAD v7 a story's status is the `status:` of its plan, or of its result file (`story-<slug>-result.md`) where it has no plan, in its initiative of the ticket tree (`_bmad-output/program-pyforge/tickets/initiative-pyforge-<station>/`), which upstream v7's `tickets.py mark` writes. For example, a merged story that still reads `backlog` respawns on every drain until its status is corrected.

1. **Check the story status:**
   ```bash
   pixi run -e pyforge-guild story-status-check
   ```
   This reports a story that reads `done` with no landing evidence while the harness records it as deferred, escalated or abandoned, so the board never over-reports and the next run never skips a story that still needs doing.

2. **Correct the status:**
   When a story has landed and still reads an earlier status, the lead session marks it with `tickets.py mark <ref> done`, as [the execution-branch procedure](build-a-story-on-the-bmad-v7-execution-branch.md) describes. The v6 `sprint-ledger-sync` promoted the Tier-3 feed to a tracked ledger twin that the v7 store no longer reads, so it does not correct a v7 status.

## Step 5: Validate the "One Chain" Governance
Check that the station still has one active Dream, one Spec, one PRD, one spine, and one epic chain. A second Dream file or Spec folder minted without a `fold-exemption:` is what `chain-sprawl-check` reports; agents do not refuse to run on it, so it surfaces as a detector finding, not a stall:
```bash
pixi run -e pyforge-guild chain-sprawl-check
```
See [One-Chain Station Ops](one-chain-station-ops.md) for the fold.

## Step 6: Re-dispatch on a clean worktree
If the session's worktree is hopelessly broken but the planning artifacts (Tier 2) are intact:
1. Do **not** modify files in `implementation-artifacts/` by hand.
2. Stop the run (Step 2) and let `marshal retire --project <slug>` (dry-run first, `--execute` to delete) or `python scripts/worktree_sweep.py` clear what is provably safe — both preserve unmerged work rather than deleting it.
3. Dispatch a fresh, isolated session for the story; every dispatch provisions its own worktree from `origin/main`:
   ```bash
   pixi run -e pyforge-guild marshal factory dispatch <slug> <story-key>
   ```
   The wider dispatch/land workflow is in [Driving a PyForge station backlog](driving-a-pyforge-station-backlog.md).
