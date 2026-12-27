---
id: 9
type: story
title: "every shell finds the same tools on each system"
parent: epic-one-checkout-works-on-windows-macos-and-linux
covers: [STEWRD-CAP-217, STEWRD-REQ-96, STEWRD-REQ-97, STEWRD-REQ-93]
after: [4, 8]
refined: false
hitl: false
risk: medium
flag-exempt: no-new-user-surface   # rows of steward init, tracked versions and a guide
surface: ["docs/how-to/set-up-macos-windows-or-linux.md", "src/shared/packages/pyforge-steward/src/pyforge/steward/machine.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/bootstrap.py", "src/shared/packages/pyforge-steward/tests/**", "docs/governance/machine-readiness.yaml", "docs/governance/machine-readiness.schema.json", "docs/governance/machine-setup.toml", "docs/governance/machine-setup.schema.json", "pixi.toml", "pixi.lock", "environment.yaml", "tests/**", "docs/tutorials/onboard-a-machine.md", "docs/how-to/bootstrap-a-machine-with-steward.md", "docs/how-to/refresh-the-estate.md", "docs/how-to/pixi-tasks.md", "docs/reference/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/oracle-map.md", ".github/workflows/checkout-portability.yml", "docs/governance/ci-surfaces.yaml", "docs/reference/github-workflows.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
---

# every shell finds the same tools on each system

## Description

Ubuntu, macOS and Windows each ship their own bash, git or Python, in their own versions, and a program's shell often reads other start-up files than a person's. On the operator's Linux machine, on 2026-12-27, only an interactive terminal found pixi's programs. This Story tracks one version of each tool, makes bash the default shell on each system, and makes `steward init` report what each kind of shell finds.

## Requirements

- **STEWRD-REQ-96 — versions:** `docs/governance/machine-setup.toml` shall hold for each system the version of the package that brings `git`, `gh`, Python and `bash`, equal to the one in `pixi.lock`.
- **STEWRD-REQ-96 — one version:** IF two pixi environments hold different versions of one of these programs, THEN a test shall fail and name them.
- **STEWRD-REQ-96 — source:** `steward init` shall report each of the four that is not pixi's, or is not at the tracked version.
- **STEWRD-REQ-97 — default:** `steward init` shall report whether bash is the default: the login shell on Ubuntu and macOS, and Windows Terminal's default profile on Windows.
- **STEWRD-REQ-97 — each start:** `steward init` shall start each kind of shell that its data file lists for the system, and report each one that finds another copy first.
- **STEWRD-REQ-97 — inside an environment:** WHEN a login shell starts inside `pixi run`, the environment's programs shall stay first.
- **STEWRD-REQ-97 — guide:** `docs/how-to/set-up-macos-windows-or-linux.md` shall say, for each system, how bash becomes the default, how to go back, and which start-up files put pixi's programs first.
- **STEWRD-REQ-93 — proof:** WHEN `checkout-portability` runs, it shall fail unless each start of bash on that system finds the four programs in pixi's folder.
- **STEWRD-REQ-93 — shown red:** WHEN the same job runs before the guide's start-up lines are written, the check shall fail.

## Invariants & Boundaries

- The kinds of start are data. Tested: a terminal window, a login, a program's `bash -lc`, a command sent over ssh, the desktop session, an editor's terminal, zsh on macOS, and PowerShell and `cmd` on Windows.
- Some starts read no file and take what started them: a cron line, a systemd user service, `bash -c`, a git hook, and a macOS program opened from the Dock. The guide gives the remedy for cron and services: `bash -lc`.
- `steward init` runs inside a pixi environment, whose path would hide the system's. So it starts each shell with the environment the system itself gives, with no input and with a time limit.
- The system's own copies are neither removed nor changed: Ubuntu and macOS need them to run. A terminal on Ubuntu runs Ubuntu's bash 5.3; the `bash` it finds is pixi's.
- Ubuntu: `~/.bashrc` needs the line at its top, because the file stops a program's shell near its start, and at its end, because later lines change the path. The desktop session starts through a login shell, so it gets what that shell gets.
- macOS: the login shell is `/bin/bash`, which `/etc/shells` lists. It is version 3.2, so `~/.bash_profile` hands a terminal window over to pixi's bash, and stays where it is when pixi's is missing. zsh keeps its lines in `~/.zshenv`, `~/.zprofile` and `~/.zshrc`, because its login step puts Apple's folders first again.
- pixi's launcher `~/.pixi/bin/bash` loses the login start (measured 2026-12-27); a login uses `~/.pixi/envs/bash/bin/bash`.
- Windows has no login shell. A Windows Terminal profile starts pixi's bash and is its default. Windows puts the machine's path before the user's, so a copy installed for all users, or the Linux subsystem's `bash`, comes first in PowerShell, in `cmd` and in a program started from the desktop. The row reports that, and no machine-wide path is changed.
- Python on Windows: the row does not count the Microsoft Store's stand-in for `python3` as a Python.
- This Story checks and explains. A person writes the start-up lines by the guide. Writing them by command is the work of the product (docs/dreams/pyforge-machine-setup.md).
- The row `source` is required for the desktop profile and is judged inside bash. The rows `default` and `each start` are advisory: a Mac that keeps zsh, or a Windows machine with Git for all users, is still ready.
- The workflow starts each shell from an emptied environment, because a runner's own path already holds copies of these programs.
- The versions in the guide's commands are read from the list by a test, so that they cannot part.
- No row prints the value of a variable.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| versions | the list against `pixi.lock`; each environment against the others | equal; today `local-recipes` and `grayskull` fail with git 2.55.0, and `local-recipes` with bash 5.2.37 | meta-tests, red first |
| source | a path with a system copy first; pixi's at another version; pixi's | the row fails and names the copy; fails and names both versions; ok | steward's unit tests, red first |
| each start | a trial home whose terminal finds pixi's programs and whose `bash -lc` does not | the row fails and names that start | the same tests |
| default | a login shell of zsh, and of bash; a Terminal settings file with and without the profile | the row fails; ok | the same tests |
| hand-over | `/bin/bash` 3.2 as login shell, with pixi's bash present, missing and broken | 5.3; 3.2; 3.2 | the workflow on `macos-latest`; the unit tests use a stand-in that prints an older version |
| own environment | `steward init` through `pixi run`, with a system copy first on the system's path | the row still names the copy | the same tests |
| inside an environment | the guide's lines in a trial home, then `bash -lc` inside an environment, by its own bash and by pixi's launcher | the environment's programs are first | the same tests |
| shown red | the same starts before the guide's lines are written | the check fails and names each start | the workflow |
| proof | each start of bash on `ubuntu-latest`, `macos-latest` and `windows-latest` | pixi's four programs, at the tracked versions | the workflow |
| report | PowerShell on `windows-latest`, which has Git and Python for all users | the row names those copies | the workflow |

Verify: on each runner, each start of bash that the data file lists finds bash, git, gh and Python in pixi's folder, at the tracked version

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-one-checkout-works-on-windows-macos-and-linux/epic-one-checkout-works-on-windows-macos-and-linux.md
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md, STEWRD-CAP-217
- dream — docs/dreams/pyforge-steward.md, 2026-12-27
