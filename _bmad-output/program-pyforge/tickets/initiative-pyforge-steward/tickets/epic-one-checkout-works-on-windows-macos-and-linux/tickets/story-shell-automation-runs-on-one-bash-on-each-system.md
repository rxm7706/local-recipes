---
id: 4
type: story
title: "shell automation runs on one bash on each system"
parent: epic-one-checkout-works-on-windows-macos-and-linux
covers: [STEWRD-CAP-217, STEWRD-REQ-94, STEWRD-REQ-92]
after: [1]
refined: false
hitl: false
risk: high
flag-exempt: no-new-user-surface   # existing tasks keep their names
surface: ["pixi.toml", "pixi.lock", "environment.yaml", "docs/how-to/pixi-tasks.md", "scripts/**", "tests/**", "src/shared/packages/pyforge-steward/src/pyforge/steward/**", "src/shared/packages/pyforge-steward/tests/**", "src/shared/packages/pyforge-core/**", "src/shared/packages/pyforge-mason/**", ".agents/skills/conda-forge-expert/**", "docs/reference/**", ".github/workflows/checkout-portability.yml", "docs/governance/ci-surfaces.yaml", "docs/reference/github-workflows.md", "scripts/pixi_version_registry.py", "_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/oracle-map.md"]
---

# shell automation runs on one bash on each system

## Description

Ten pixi tasks and one activation script need bash or another POSIX tool. Each system ships its own tools in its own versions: macOS has bash 3.2, Windows has bash only inside its Linux subsystem, and Ubuntu 26.04 has core tools that are not GNU's. conda-forge has bash 5.3 for Linux and macOS, and its `git` for Windows holds bash 5.3 with sed, grep, awk and find. This Story makes the pixi environment's bash and tools the ones that run, on all three.

## Requirements

- **STEWRD-REQ-94 — one bash:** Each pixi environment shall hold bash 5.3 and the GNU tools that the scripts of this repository use, on each system it is built for.
- **STEWRD-REQ-94 — found first:** WHEN a pixi task calls `bash`, it shall start the environment's bash.
- **STEWRD-REQ-94 — first line:** A tracked shell script that this repository starts shall begin with `#!/usr/bin/env bash`.
- **STEWRD-REQ-94 — found by code:** WHEN station code or a skill script starts `bash`, it shall resolve it on the path first, and start what it found.
- **STEWRD-REQ-94 — no twin:** IF a tracked batch or PowerShell file outside `recipes/` is not on a named list, THEN a test shall fail and name it.
- **STEWRD-REQ-92 — activation:** The `cfe` and `local-recipes` environments shall activate on Windows with the variables they set on Linux.
- **STEWRD-REQ-92 — UTF-8:** Each pixi environment shall set `PYTHONUTF8=1`.

## Invariants & Boundaries

- Must not change: a task's name, or its result on Linux.
- The packages go into the `interpreter` feature, the only one that all 34 environments list. On Linux and macOS they are `bash`, `coreutils`, `sed`, `grep`, `gawk` and `findutils`; on Windows they are the `git` package. An environment with no Windows build gets nothing there.
- Five environments also hold `m2-bash` 5.2 on Windows: `cfe`, `local-recipes`, `build`, `win` and `pyforge-foundry-full`. Both packages install `Library/usr/bin/bash.exe` and `sh.exe`, and the one written last wins (their file lists, read 2026-12-27). So where a recipe tool needs `m2-bash`, that environment takes bash from `m2-bash` at 5.3 and does not get `git`; every other environment takes it from `git`.
- The Linux packages add about 8 MB of download to each environment, so to each container image too.
- `#!/bin/bash` stays in `.scripts/logging_utils.sh`, which is conda-forge's own, and in the two scripts of `src/platform/utility/`, which run where there is no pixi. `.claude/hooks/session-start.sh` is in the patch of Story 211.7.
- Windows looks in its system folder before the path when Python starts a bare `bash`, and finds the one of its Linux subsystem. Four places start it so today: mason's `cfe.py`, the skill's `build_bmad_suite.py`, and steward's `preflight_ci.py` and `preflight_suite_reduction.py`.
- The named list starts with three files: conda-forge's own `.scripts/run_win_build.bat`, Sphinx's `src/platform/docs/make.bat`, and the twin that pixi needs to activate an environment on Windows.
- The operator's "all automation" is read as all shell automation. A check written in Python stays Python.
- A change to `pixi.toml` regenerates `environment.yaml` and `docs/how-to/pixi-tasks.md` in the same pull request.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| one bash | each environment's packages for each system, read from the lock | bash 5.3 and the tools are there, and no older `bash` or `m2-bash` | a meta-test, red first |
| found by code | a scan for a process call that starts a bare `bash`; the resolver with a Windows path | none; the environment's bash | a meta-test and a unit test, red first |
| UTF-8 | `pixi run` in each environment | `PYTHONUTF8` is 1 | the meta-test, read from the manifest |
| first line | each tracked shell script outside `recipes/` and the named exceptions | `#!/usr/bin/env bash` | the meta-test, red first |
| one owner | the installed `bash.exe` of each of the five environments on `windows-latest`, and the package that lists it | one package owns the file, and it prints 5.3 | the workflow |
| found first | `bash --version` through `pixi run` on Linux, macOS and Windows, in `pyforge-guild` and in `cfe` | version 5.3, from the environment's folder | `checkout-portability` |
| no twin | a batch file added outside the list | the test fails | the meta-test |
| activation | `cfe` activated on `windows-latest` | the same variable names as on Linux | the workflow |

Verify: on the three runners, `pixi run` starts bash 5.3 from the environment's own folder

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-one-checkout-works-on-windows-macos-and-linux/epic-one-checkout-works-on-windows-macos-and-linux.md
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md, STEWRD-CAP-217
- dream — docs/dreams/pyforge-steward.md, 2026-12-27
