---
id: 1
type: story
title: "The product's folder builds by itself and its tests run from the installed package"
parent: epic-pyforge-knowledge-packs-prove-the-thin-path
covers: [KNWPCK-CAP-1, E01-L06]
invariants: [INV-1, INV-2, INV-5, INV-6]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md]
after: []
surface: ["src/domains/pyforge-knowledge-packs/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "scripts/.spec-surface-baseline.json", ".github/workflows/pyforge-knowledge-packs*", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/marshal-policy.toml", "docs/reference/station-verify-commands.md", "docs/governance/ci-surfaces.yaml", "docs/reference/github-workflows.md", "scripts/pixi_version_registry.py", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md"]
refined: true
hitl: false
risk: high
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# The product's folder builds by itself and its tests run from the installed package

## Description

The folder `src/domains/pyforge-knowledge-packs/` holds its own manifest, lock, Apache-2.0 licence, `README.md`, a `SECURITY.md` that says where a security problem is reported, and lanes. The wheel installs into a clean environment and answers `--version`. The lanes test the installed package and never the source folder. The sandbox tool for the offline gate is named, and the spine's Alone trial is run. The repository's own `.gitignore` drops `pixi.lock`, `lib/` and `build/` among others, so the folder carries a `.gitignore` of its own that takes each file of the product back in. The folder's glob joins the unit's `surface` on scribe's ticket in the same pull request. So does one verify command in scribe's `marshal-policy.toml` that runs the folder's lanes.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The folder copied alone to an empty place builds and the wheel installs clean; `--version` and `python -m pyforge_knowledge_packs --version` print the release, the contract versions and the config schema; the built metadata names exactly PyYAML and `packaging` and requires Python 3.11 or later; a lane fails when a module of the product was loaded from the source folder; a scan of the wheel finds no file from outside the folder, no import of the estate's `pyforge` namespace and no file under a licence other than Apache-2.0; the import-contract test fails when a module other than `proof` or `watch` imports a module that `pyforge-knowledge-packs:AD-3` lists, and is shown failing with such an import; a workflow, `.github/workflows/pyforge-knowledge-packs.yml`, on a pull request that touches the folder, builds, installs, runs the folder's lanes from the installed package and makes one symbolic link on Linux, macOS and Windows runners, `gh pr checks` on the Story's pull request exits 0 and lists each of that workflow's jobs by name as pass, and the result file records each system's answer with the run's address; `git check-ignore --no-index -q` exits 1 for the folder's `pixi.lock` and for a `pixi.lock` under `tests/fixtures/`; the ticket's `surface` for `pyforge-knowledge-packs` names the folder, with its scoped stamp, and `pixi run -e pyforge-guild detectors-ci` exits 0 on the Story's branch. The folder's `SECURITY.md` names GitHub private vulnerability reporting on this repository and says that a report is answered within 14 days, the result file records that `gh api repos/rxm7706/local-recipes/private-vulnerability-reporting` reads `enabled` as true, and the folder's `README.md` says that one person carries the product. The built metadata carries a floor for PyYAML and for `packaging`, and one lane installs exactly those floors and runs the folder's tests. The folder registers the pytest markers `covers` and `priority` of the test design, a run fails on any other marker, and each test this Story adds carries both. Every action the folder's workflow uses is pinned to a full commit SHA. Scribe's `marshal-policy.toml` gains, in the same pull request, one verify command that runs the folder's lanes, and it exits 0 on the Story's branch. The folder's `pyproject.toml` lists under `authors` the maintainer's git author name and no e-mail address, and the folder's lock holds `bandit` and `pip-audit`, which Story 70.1 runs. After the runs, the session that dispatched the Story writes the Alone trial's answer, each system's from its run, in the folder's `gates/records/trial-alone.md` with `commit`, `date`, `by` and `result`, and commits it on the pull request's branch before the merge. `pixi run -e pyforge-guild scripts-lib-test` exits 0 on the Story's branch.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-pyforge-knowledge-packs-prove-the-thin-path/epic-pyforge-knowledge-packs-prove-the-thin-path.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, section `E01`, lines 6
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, section Decisions of the first release, `pyforge-knowledge-packs:AD-1`, `pyforge-knowledge-packs:AD-2`, `pyforge-knowledge-packs:AD-3`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md, section Coverage plan
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md

## Notes

- Build it with `marshal factory dispatch pyforge-scribe 69.1 --hold-landing`. The session commits and does not push; the landing opens a draft pull request, on which the product's workflow runs. The lead reads the runs with `gh pr checks`, writes their address into the result file and merges.
- The manifest is `pyproject.toml` with the pixi tables; confirm pixi reads it, else a `pixi.toml` beside it (`pyforge-knowledge-packs:AD-1`).
- Name the sandbox tool for the gate and what stands in for it on macOS and Windows.
- The folder's lock is a pixi lock (ruling 31), and the product depends on PyYAML and `packaging` only (ruling 32).
