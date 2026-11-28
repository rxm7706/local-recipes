---
name: "pre-run-slow-to-find-lanes-before-a-full-preflight"
description: "Pre-run the touched station's halves and setup steps before a full preflight, or pass -- --keep-going"
metadata:
  type: feedback
---

A full pr-preflight stops at the first red lane, so each run (100 to 220 s) shows one gap. Before the first full run: run the touched station's package half and live half (`pyforge-<station>-test`, `pyforge-<station>-live-test`; a new steward test module needs an oracle-map.md row, a contract.md row for each new environment variable, and, when it is a live_tree test that hands the repository root to code, a ROOT_HANDOFF_INPUTS entry in test_station_tests_trigger_map.py, which only the live half checks), every scripts lane that reads its source, `pyforge steward cutover plan --append` for a new CAP (else doctor's test_live_cutover_ledger reds 'unclassified CAP-N'), `_bmad/scripts/bmad_tea_playwright.py` for a new story, and `pixi run -e pyforge-scribe-pg scribe-pg-up`. When many lanes may red, pass `-- --keep-going` to see them all in one run. To measure a touched run, use a scratch clone with `refs/remotes/origin/main` set to its HEAD.

**Why:** Five changes between 2026-11-26 and 2026-11-27 (PRs #2395, #2410, #2415, #2436, #2438); stop-on-red hid five red lanes behind detectors-ci on PR #2415.

**How to apply:** Run the list above, then `PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight -- --keep-going`.

**Source:** archive/.claude/memory/feedback/traps-met-declaring-the-estate-s-python-once-and-moving-pixi.md item (9), archive/.claude/memory/feedback/traps-met-rebalancing-herald-s-live-shards-and-fixing-its-pa.md item (11), archive/.claude/memory/feedback/traps-met-making-the-chain-currency-sweep-scan-the-fleet-onc.md item (7), archive/.claude/memory/feedback/traps-met-minting-one-herald-capability-with-a-docs-only-sto.md item (1), archive/.claude/memory/feedback/traps-met-sharding-platform-ci-s-test-job-and-building-the-l.md item (5), archive/.claude/memory/feedback/traps-met-cutting-the-preflight-and-ci-time-2026-11-26-branc.md item (5), archive/.claude/memory/feedback/traps-met-running-doctor-s-speed-budget-test-alone-in-the-pr.md item (4)
