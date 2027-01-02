---
id: 2
type: story
title: "a guard refuses what one of the three systems cannot hold"
parent: epic-one-checkout-works-on-windows-macos-and-linux
covers: [STEWRD-CAP-217, STEWRD-REQ-90]
after: [1, 10]
refined: false
hitl: false
risk: medium
flag-exempt: detector-or-gate
surface: ["scripts/checkout_portability_check.py", "scripts/spec_surface_allowlist.txt", "tests/scripts/**", "docs/governance/checkout-portability.toml", ".pre-commit-config.yaml", "scripts/precommit_config_check.py", "pixi.toml", "pixi.lock", "environment.yaml", "docs/how-to/pixi-tasks.md", "docs/reference/**", ".github/workflows/checkout-portability.yml", "docs/governance/ci-surfaces.yaml", "docs/reference/github-workflows.md", "scripts/pixi_version_registry.py", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/oracle-map.md"]
---

# a guard refuses what one of the three systems cannot hold

## Description

A check reads git's index and refuses each name, line ending, link or path that Windows, macOS or Linux cannot hold. Story 211.10 lands the Windows-names rule first. This Story extends that same check with the other rules. It runs in `detectors-ci`, before each commit, and in the workflow of Story 211.1. A Linux machine then cannot commit a problem that only shows on another system.

## Requirements

- **STEWRD-REQ-90 — case and Unicode:** IF two tracked files or folders are equal after Unicode NFC and case folding, THEN `checkout-portability-check` shall exit 1 and name both.
- **STEWRD-REQ-90 — encoding:** IF a tracked name is not UTF-8 or not NFC, THEN the check shall exit 1 and name it.
- **STEWRD-REQ-90 — Windows names:** IF a part of a tracked path is a name that Windows reserves or forbids, THEN the check shall exit 1 and name it.
- **STEWRD-REQ-90 — links:** IF a tracked link has an absolute target, THEN the check shall exit 1 and name it.
- **STEWRD-REQ-90 — line endings:** IF a text file is stored with CRLF, or no line-ending rule covers it, THEN the check shall exit 1 and name it.
- **STEWRD-REQ-90 — length:** IF a tracked path is longer than the limit in `docs/governance/checkout-portability.toml`, THEN the check shall exit 1 and name it.
- **STEWRD-REQ-90 — cannot judge:** IF git's index or the limit file cannot be read, THEN the check shall exit 2.
- **STEWRD-REQ-90 — where it runs:** `detectors-ci`, the pre-commit hook set and each job of `checkout-portability` shall run the check.

## Invariants & Boundaries

- The limit starts at today's longest path, 242 characters. The task says 219; 43 paths of 2026-12-26 are longer than that (operator question a).
- Windows reserves device names such as `con` and `nul`, with or without an extension. It forbids nine characters, control characters, and a dot or a space at the end.
- Each finding names the path and the rule it breaks.
- Standard library only, so that the workflow runs it on each system with no environment.
- A path that `.gitattributes` marks binary is not judged for line endings.
- It reads git's index, so the hook judges what is being committed.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| each rule | a temporary repository holding one breach, one case for each rule | exit 1 and the path named; red before the rule exists | `tests/scripts/test_checkout_portability_check.py` |
| the three pairs | the check on commit `f94042dc1`, before any removal | exit 1; all three pairs named | a run recorded in the result file |
| clean tree | the repository | exit 0 in under five seconds | `pixi run -e pyforge-guild checkout-portability-check` |
| three systems | the check on each runner of `checkout-portability` | exit 0 on each | the workflow |
| cannot judge | no repository; a broken limit file | exit 2 | the same test file |
| hook | a commit that adds a clash | the commit is refused | the same test file |

Verify: each rule's test is red without its rule; the check names all three pairs on `f94042dc1` and exits 0 on the finished tree

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-one-checkout-works-on-windows-macos-and-linux/epic-one-checkout-works-on-windows-macos-and-linux.md
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md, STEWRD-CAP-217
- dream — docs/dreams/pyforge-steward.md, 2026-12-26
