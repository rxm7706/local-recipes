---
title: "141.1: a dispatch launches bmad-agent-dev in auto mode"
type: chore
ticket: 1
created: '2026-12-22'
status: done
story: 141-1-a-dispatch-launches-bmad-agent-dev-in-auto-mode
spec: spec-pyforge-marshal
difficulty: hard
covers: [MARSHL-CAP-313, MARSHL-REQ-266]
surface: ["src/shared/packages/pyforge-marshal/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/**", "docs/dreams/pyforge-marshal.md", "docs/foundry/capability-ledger.yaml", "docs/foundry/capability-id-map.yaml", "docs/reference/roadmap.md"]
---

# 141.1 plan

## Intent

Move marshal's dispatch to the skill BMAD v7.3.0 builds with, by the operator's ruling of 2026-12-22.

## Tasks

1. Write tests for the launch text, the result-file status and the live callers; run them red.
2. Change the adapter's launch text, the plan template path, the retrieval override name and `marshal watch`'s label.
3. Gloss history where it names the old skill; rewrite none of it.
4. Run both halves of the marshal suite in `-e pyforge-marshal`.

## Verification

- `pixi run -e pyforge-marshal pyforge-marshal-test`
- `pixi run -e pyforge-marshal pyforge-marshal-live-test`

## Result

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| MARSHL-CAP-313 — launch text | `src/shared/packages/pyforge-marshal/src/pyforge/marshal/adapters/harness_bmadbuild.py:102` `_BUILD_LAUNCH = "bmad-agent-dev in auto mode (--set workflow.interactive=false)"` | read | pass |
| MARSHL-CAP-313 — ticket + story dispatch | `harness_bmadbuild.py` emits `_BUILD_LAUNCH` for both a story spec and a ticket | `pyforge-marshal-test` | 14055 passed |
| MARSHL-REQ-266 — live callers | `cli/dispatch.py:2,275,3770`, `cli/watch.py:47` `_DISPATCH_PATTERN = "bmad-agent-dev"` | `rg bmad-build-auto src` → only history gloss + `_HARNESS_DONE_MARKERS` recognition (`core/dispatch_supervisor_finalize.py:29`) | pass |
| MARSHL-CAP-313 — readiness standard | `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/challenge.py:87` names `bmad-agent-dev`'s factory contract; v7.3.0 ships no plan template | read | pass |
| MARSHL-CAP-313 — retrieval override | `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/planning_graph.py:59` names `_bmad/custom/bmad-agent-dev.toml` as the override that reads the fallback mode | read | pass |
| MARSHL-REQ-266 — status from a result file | `src/shared/packages/pyforge-marshal/tests/unit/test_ticket_dispatch_readers.py:284` | `pytest src/shared/packages/pyforge-marshal/tests/unit/test_ticket_dispatch_readers.py` | pass (run by the reviewer of 2026-12-23 with six other marshal files: 367 passed) |
| open after the review | `bmad-agent-dev`'s result file carries no `followup_review_recommended` and no `deferred:` key (`.agents/skills/bmad-agent-dev/references/finalize.md:7`), so marshal's one follow-up review and its deferral carry have nothing to read from a v7.3.0 build | read | not fixed here; named on the pull request |
| suites | both marshal halves | `pyforge-marshal-test`; `pyforge-marshal-live-test` | exit 0 (14055 passed, 17 skipped; 722 passed) |

## Review

Reviewed on 2026-12-23 by independent sessions with no shared context, in two passes (pull request 12). Marked `done` through `tickets.py mark` on 2026-12-23, after the landing (merge `506a2822a9`).
