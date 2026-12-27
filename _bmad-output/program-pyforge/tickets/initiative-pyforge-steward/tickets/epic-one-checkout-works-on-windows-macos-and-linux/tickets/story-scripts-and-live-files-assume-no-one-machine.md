---
id: 6
type: story
title: "scripts and live files assume no one machine"
parent: epic-one-checkout-works-on-windows-macos-and-linux
covers: [STEWRD-CAP-217, STEWRD-REQ-92]
after: [4, 5]
refined: false
hitl: false
risk: medium
flag-exempt: no-new-user-surface   # existing tasks keep their names
surface: ["scripts/**", ".scripts/logging_utils.sh", "tests/**", ".vscode/settings.json", "recipes/backports.tarfile/recipe.yaml", "recipes/celery/recipe.yaml", "recipes/contextlib2/recipe.yaml", "recipes/copulas/recipe.yaml", "recipes/easydict/recipe.yaml", "recipes/filelock/recipe.yaml", "recipes/django-lasuite/SUITENUMERIQUE_SUMMARY.md", "recipes/podman-desktop/**", "docs/reference/**", ".github/workflows/checkout-portability.yml", "docs/governance/ci-surfaces.yaml", "docs/reference/github-workflows.md", "scripts/pixi_version_registry.py", "_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/oracle-map.md"]
---

# scripts and live files assume no one machine

## Description

One script keeps its cache in a literal temporary folder, four scripts lack the executable bit, and a few live files hold one machine's home folder. Each is made neutral. Two literal temporary paths are deliberate and stay.

## Requirements

- **STEWRD-REQ-92 — temporary folder:** No script under `scripts/` or `.agents/scripts/`, and no station code, shall write under a literal `/tmp` or `/dev/shm`, except the two named in this Story.
- **STEWRD-REQ-92 — executable:** Each tracked shell script that is run by its path shall hold the executable bit.
- **STEWRD-REQ-92 — home folder:** No live file shall hold `/home/rxm7706`.
- **STEWRD-REQ-92 — GNU options:** `tests/test_load_env.sh` shall pass on macOS with the environment's own tools.

## Invariants & Boundaries

- The first exception is the lock of `scripts/platform-ci-local.sh`: one fixed path for the whole machine, so that two runs cannot take two locks (Story 153.2).
- The second is the socket folder of `scripts/scribe_pg.py`: a longer path passes the kernel's limit for a socket (Story 22.1).
- The rule is about writing. A comment, a default that Python itself falls back to (`machine.py`), a workflow and a container file are outside it.
- A dated record keeps the home folder it recorded: a Dream, a ticket, an archive, and marshal's own run records under `.bmad-loop/`.
- Must not change: a script's command line.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| live files | a scan for the home folder and the temporary folders outside dated records | nothing found but the two exceptions | a meta-test, red first |
| executable | `git ls-files -s` on scripts run by path | mode 100755 | the same meta-test |
| GNU options | `tests/test_load_env.sh` on `macos-latest` | passes | the workflow |

Verify: the scan is red before the edits and green after them

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-one-checkout-works-on-windows-macos-and-linux/epic-one-checkout-works-on-windows-macos-and-linux.md
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md, STEWRD-CAP-217
- dream — docs/dreams/pyforge-steward.md, 2026-12-26
