---
id: 4
type: story
title: "The release workflow builds and publishes from the folder"
parent: epic-pyforge-knowledge-packs-install-and-prepare-a-repository
covers: [KNWPCK-CAP-1]
invariants: [INV-2, INV-6]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md]
after: [1]
surface: ["src/domains/pyforge-knowledge-packs/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "scripts/.spec-surface-baseline.json", ".github/workflows/pyforge-knowledge-packs*", "docs/governance/ci-surfaces.yaml", "docs/reference/github-workflows.md", "scripts/pixi_version_registry.py", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md"]
refined: true
hitl: false
risk: high
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# The release workflow builds and publishes from the folder

## Description

One workflow builds from the folder on the product's two tag patterns, checks the tag against the version, installs the wheel clean, runs the lanes and publishes with attestations from a job that does nothing else; on a pull request that changes it, it builds and checks and publishes nothing; the GitHub release is not marked latest. Nothing is published by this Story.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The step that compares tag and version is a script in the folder with a test in which it exits 0 for equal values and 1, printing both, when they differ; a test builds the sdist and the wheel from the folder, lists the sdist's contents and fails on a file from outside the folder; a script in the folder takes a workflow file's path and exits 1 unless its tag filter is the two patterns and no other form, the publish job runs only for such a tag, it alone holds `id-token: write`, it names the environment `pypi-pyforge-knowledge-packs`, it needs the job that builds and runs the lanes and runs nothing but the download of the built files and the PyPA action, every action is pinned to a full commit SHA and the GitHub release is set not latest; the script's tests show each rule failing on a fixture file, and the Story runs it on the real workflow, where it exits 0, the command and its exit value in the result file. The workflow is `.github/workflows/pyforge-knowledge-packs-release.yml`. It also runs on a pull request that changes it: `gh pr checks` on the Story's pull request lists its build job as pass and its publish job as skipped, and the result file records the run's address. The release's install instructions name a built package only. `pixi run -e pyforge-guild detectors-ci` and `scripts-lib-test` exit 0 on the Story's branch.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-pyforge-knowledge-packs-install-and-prepare-a-repository/epic-pyforge-knowledge-packs-install-and-prepare-a-repository.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, section Invariants
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, section Decisions of the first release, `pyforge-knowledge-packs:AD-14`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md, section Coverage plan
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md

## Notes

- conda-forge is not part of this Story; it comes on the operator's ask.
- Build it with `marshal factory dispatch pyforge-scribe 56.4 --hold-landing`. The session commits and does not push; the landing opens a draft pull request, on which the release workflow's build job runs. The session that dispatched it reads the run with `gh pr checks`, writes its address into the result file and merges.
