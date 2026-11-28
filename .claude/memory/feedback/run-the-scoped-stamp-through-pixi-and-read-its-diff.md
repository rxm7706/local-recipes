---
name: "run-the-scoped-stamp-through-pixi-and-read-its-diff"
description: "Run the scoped stamp via pixi run -e pyforge-guild python; a green spec-surface-check does not prove the stamp ran"
metadata:
  type: feedback
---

Stamp with `pixi run --frozen -e pyforge-guild python scripts/spec_surface_check.py --write-baseline --spec <project>/<spec>`. AGENTS.md and docs/how-to/reconcile-spec-surface.md print a bare `python scripts/spec_surface_check.py …`, which works only in a shell where the pyforge-guild environment is active; an agent shell has no `python` on PATH and exits 127. spec-surface-check can read green once the memlog moved even if the stamp never ran, so confirm the stamp by its own exit code and by the baseline diff (`git diff scripts/.spec-surface-baseline.json`).

**Why:** 2026-11-27, doctor Story 69.1 (PR #2436): a bare-python stamp exited 127 and the following green check hid it. Settled 2026-11-28: `command -v python` fails in an agent shell; both forms run the same script.

**How to apply:** Use the pixi form from agent shells; read the stamp's exit code and the baseline diff, never only the next check.

**Source:** archive/.claude/memory/feedback/traps-met-making-the-chain-currency-sweep-scan-the-fleet-onc.md item (9)
