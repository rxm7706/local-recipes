---
id: 7
type: story
title: "a push and a session from Windows say what ran"
parent: epic-one-checkout-works-on-windows-macos-and-linux
covers: [STEWRD-CAP-217, STEWRD-REQ-92]
after: [2, 5]
refined: false
hitl: true
risk: high
flag-exempt: detector-or-gate
surface: ["docs/how-to/set-up-macos-windows-or-linux.md", "scripts/pre_push_preflight.sh", "scripts/commit_msg_hook.py", "scripts/nic_config_secret_scan.py", "scripts/precommit_ruff_fix.py", ".pre-commit-config.yaml", "tests/scripts/**", "src/shared/packages/pyforge-steward/tests/**", "AGENTS.md", "docs/reference/agent-instruction-notes.md", "docs/reference/agents-md-on-trigger.md", "docs/how-to/**", ".github/workflows/checkout-portability.yml", "docs/governance/ci-surfaces.yaml", "docs/reference/github-workflows.md", "scripts/pixi_version_registry.py", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/oracle-map.md"]
---

# a push and a session from Windows say what ran

## Description

The full preflight does not run on Windows, so the pre-push hook would refuse every push from there. The hooks of the coding agents call a bare `python3`, which Windows may lack, and a hook that cannot start lets the command through. This Story settles both. The hook files are the operator's to change, so that part is a prepared patch.

## Requirements

- **STEWRD-REQ-92 — push:** WHEN a push starts on Windows, the pre-push hook shall run `checkout-portability-check` and say that the full preflight did not run.
- **STEWRD-REQ-92 — push refused:** IF that check fails, THEN the hook shall refuse the push.
- **STEWRD-REQ-92 — record:** WHEN the hook lets a push through without the full preflight, it shall record the push in the skip journal it keeps today.
- **STEWRD-REQ-92 — rule:** `AGENTS.md` shall say that a push from Windows waits for a full preflight on Linux or macOS before its merge.
- **STEWRD-REQ-92 — commit:** The commit hooks shall run on `windows-latest` with the `python3` that pixi installs.
- **STEWRD-REQ-92 — hook patch:** The Story shall hold a patch in which a session guard that cannot start blocks the command.
- **STEWRD-REQ-92 — session start:** The patch shall start `.claude/hooks/session-start.sh` through `bash`, because Windows cannot run it by its path.

## Invariants & Boundaries

- Must not change: the hook on Linux and macOS, and the commit status `pyforge/preflight-full`, which GitHub requires for each merge.
- No agent edits `.claude/settings.json`, `.cursor/hooks.json`, `.agents/hooks.json` or `.agents/hooks/pre-shell.py` (STEWRD-CAP-205). The operator lands the patch or declines it (operator question c), and runs the one live session that proves it.
- Claude Code has a field for this, `onFailure`, from version 2.1.295. Whether Cursor and Antigravity have one is read when the Story is built, and said plainly if they have none.
- The line in `AGENTS.md` is the operator's to approve with this plan (operator question b).

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| push | the hook with the platform read as Windows, on a clean and on a clashing tree | the message, a journal line and exit 0; then a refusal | the hook's tests, red first |
| unchanged | the hook's existing tests | pass | the same test file |
| commit | one commit on `windows-latest` | the hooks run, and a clash is refused | `checkout-portability` |
| patch | the patched files against each harness's own format | valid; the diff touches only the named entries | a test in the Story's proof |
| patch, live | one session with the patch landed and `python3` off the path | the guarded command is blocked | the operator, recorded in the result file |
| session start | the patched command through `bash` on `windows-latest` | it starts, and exits 0 outside a remote session | the workflow |

Verify: on a clashing tree the hook refuses a push from Windows, and on a clean tree it says that the full preflight did not run

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-one-checkout-works-on-windows-macos-and-linux/epic-one-checkout-works-on-windows-macos-and-linux.md
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md, STEWRD-CAP-217
- dream — docs/dreams/pyforge-steward.md, 2026-12-26
