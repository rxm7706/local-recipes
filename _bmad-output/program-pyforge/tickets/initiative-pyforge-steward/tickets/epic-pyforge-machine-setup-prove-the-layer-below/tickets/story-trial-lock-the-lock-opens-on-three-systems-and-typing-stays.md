---
id: 4
type: story
title: "Trial Lock: the lock opens on three systems and typing stays hidden"
parent: epic-pyforge-machine-setup-prove-the-layer-below
covers: [MCHSTP-CAP-5]
invariants: [INV-8]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/research/t7-trials.md]
after: [1]
surface: ["src/domains/pyforge-machine-setup/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json", ".github/workflows/pyforge-machine-setup.yml", "docs/governance/ci-surfaces.yaml", "docs/reference/github-workflows.md", "scripts/pixi_version_registry.py"]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# Trial Lock: the lock opens on three systems and typing stays hidden

## Description

On the three systems `pyrage` locks and opens the archive's three blocks, the `age` program opens the same file, a private file is made closed to others from its first byte, one for a place in a checkout is made in git's own folder and moved, and a passphrase is read from a terminal without echo. The trial picks the library that gives a test a terminal on Windows.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The job ends at 0 only when an archive made on each system opens on the other two, the five broken archives of `research/t7-trials.md` give no content, `git status` shows nothing of the file in between, the access list of a new file on Windows names the person and the system's administrators only while it is still empty, and a terminal's transcript holds none of the typed words. `gates/records/trial-lock.toml` holds the times and versions.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-machine-setup-prove-the-layer-below/epic-pyforge-machine-setup-prove-the-layer-below.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md, section Invariants
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, `pyforge-machine-setup:AD-7`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md
- trials — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/research/t7-trials.md

## Notes

- Unknown: Only if a row fails: the operator answers the spine's question for this trial.
