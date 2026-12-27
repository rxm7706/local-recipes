---
id: 8
type: story
title: "a new machine is ready from pixi alone"
parent: epic-one-checkout-works-on-windows-macos-and-linux
covers: [STEWRD-CAP-217, STEWRD-REQ-91, STEWRD-REQ-93, STEWRD-REQ-95]
after: [1]
refined: false
hitl: false
risk: medium
flag-exempt: no-new-user-surface   # rows of steward init, a list and a tutorial step
surface: ["docs/how-to/set-up-macos-windows-or-linux.md", "src/shared/packages/pyforge-steward/src/pyforge/steward/machine.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/bootstrap.py", "src/shared/packages/pyforge-steward/tests/**", "docs/governance/machine-readiness.yaml", "docs/governance/machine-readiness.schema.json", "docs/governance/machine-setup.toml", "docs/governance/machine-setup.schema.json", "docs/tutorials/onboard-a-machine.md", "docs/how-to/bootstrap-a-machine-with-steward.md", "docs/how-to/work-from-a-fresh-clone.md", ".github/workflows/checkout-portability.yml", "docs/governance/ci-surfaces.yaml", "docs/reference/github-workflows.md", "scripts/pixi_version_registry.py", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/oracle-map.md"]
---

# a new machine is ready from pixi alone

## Description

A person installs pixi by hand; `bash`, `git`, `gh` and Python then come from pixi, and the clone needs no sign-in. Windows needs two switches first, or links become text files. `steward init` gains a row for each setting. A tracked list names every other program with its source, package and version for each system.

## Requirements

- **STEWRD-REQ-91 — long paths:** WHEN `steward init` runs on Windows, it shall report whether git's `core.longpaths` and the system's long-path setting are on.
- **STEWRD-REQ-91 — links:** WHEN `steward init` runs on Windows, it shall report whether Developer Mode and git's `core.symlinks` are on.
- **STEWRD-REQ-91 — real links:** IF a tracked link is not a link in the working tree, THEN `steward init` shall report it and print the remedy.
- **STEWRD-REQ-91 — place:** IF the main checkout is not at the standard path that `docs/governance/machine-readiness.yaml` names, THEN `steward init` shall advise it.
- **STEWRD-REQ-91 — guide:** `docs/how-to/set-up-macos-windows-or-linux.md` shall go from pixi to a clone at the standard path, with the Windows switches and the git identity before the clone.
- **STEWRD-REQ-95 — programs:** `docs/governance/machine-setup.toml` shall give each program its page, the profiles that need it, and for each system its source, package, version and commands.
- **STEWRD-REQ-95 — one source:** A readiness row that tells how to install a listed program shall point to the list, and repeat no command.
- **STEWRD-REQ-95 — complete:** IF `steward init` looks for a program that the list lacks, THEN the list's test shall fail and name it.
- **STEWRD-REQ-93 — proof:** WHEN `checkout-portability` runs, it shall fail unless `steward init --json` reports each setting as it is, before and after the setting is made.

## Invariants & Boundaries

- The list's programs are written in the form that the product `pyforge-machine-setup` reads (its PRD, section The lists), so that one file serves both. It refuses a field that its schema lacks. The product adds its other tables to the same file later.
- The head of the file gives the install command for each source once: `pixi`, `apt`, `brew`, `cask` and `winget`. On Windows `bash` is a command of the package `git`.
- The list replaces the table of programs in the guide, which then points to it. The note of the readiness row that says "or the OS package manager" goes.
- The two settings that need an administrator, and the identity of git, are required rows; the others here are advisory.
- The place row is advisory: it never changes the exit code. It judges the main checkout and not a worktree, so it asks git for the common folder.
- The standard path is data. Code holds no path, and the row holds it relative to the home folder.
- Hooks are installed after the clone, because they live in the clone; the existing `git-hooks` row stays.
- The workflow turns git's long-path setting off after its checkout to show the state before the setting; the checkout itself needs it.
- Must not change: the rows `git-identity`, `git-hooks` and `hook-python`, except that the remedy of `hook-python` points to the list.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| settings | each setting on and off, read through a stand-in | ok and fail | steward's unit tests, red first |
| real links | a checkout made with `core.symlinks=false` | the row fails and names a link | the same tests |
| place | a checkout elsewhere; a worktree of a well-placed checkout | an advice; none; exit code unchanged | the same tests |
| programs | the list against its schema, against the programs `steward init` looks for, and against the readiness remedies | valid, complete, and no command repeated | steward's meta-tests, red first |
| proof | `windows-latest`, before and after the settings | the statuses change as the settings do | the workflow |

Verify: `steward init --json` on `windows-latest` reports a missing setting before it is made and ok after it

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-one-checkout-works-on-windows-macos-and-linux/epic-one-checkout-works-on-windows-macos-and-linux.md
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md, STEWRD-CAP-217
- dream — docs/dreams/pyforge-steward.md, 2026-12-27

## Notes

### Programs, checked on 2026-12-27 against each vendor's page, Homebrew's and winget's records and conda-forge

| Program | Profile | Source |
| --- | --- | --- |
| pixi | desktop | its own installer; by hand |
| bash, git, gh, Python, node | desktop | pixi, on each system, at a tracked version (Story 211.9); Windows gets bash inside `git` |
| Claude Desktop, Claude Code | desktop | Anthropic's apt repository or script; Homebrew; winget |
| Cursor, Cursor CLI | desktop | cursor.com; winget |
| Antigravity, Antigravity IDE, `agy` | desktop | antigravity.google; Homebrew; winget |
| Docker Engine, Docker Desktop, Podman, Podman Desktop, a compose front end | container | each vendor; apt; Homebrew; winget; Flathub |
| kind | pod | its own page; Homebrew; winget |
| OpenShift Local (`crc`) and the pull secret | ocp | Red Hat; no Homebrew or winget package |
| Apple's SDK | recipes for macOS built on Linux | Apple; its licence applies |

kubectl, helm, rattler-build, conda-build, conda-smithy, the anaconda.org client, age, PostgreSQL and Redis come from the pixi
environments and need no installer. The place for uploads is the `selfexplainml` channel of anaconda.org; reading it needs no
sign-in.
