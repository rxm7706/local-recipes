---
title: "the BMAD recipes match conda-forge"
ticket: 3
status: built
baseline_revision: "9d469d589e00bc9eed296dbe00c2eb03f58c2a50"
---

# 55.3 result

MASON-CAP-18. Minted 2027-01-01 on the operator's ask of that date (the mason Dream's entry).

Read on 2027-01-01 from each feedstock, each upstream repository and npm. Builds ran on linux-64 with rattler-build and the
estate's conda-forge pinning.

## What moved

| Recipe | From | To | Build |
|---|---|---|---|
| `bmad-method-test-architecture-enterprise` | 4.10.3 | 5.0.0, the feedstock's files at `9091cbcff` | 2 packages (Node 24 and 26), tests passed |
| `bmad-module-skill-forge` | 14.2.0 | 14.6.4, the feedstock's text at `f2ca0a4` | 2 packages (Node 24 and 26), tests passed |
| `bmad-labs-skills` | commit `81fe19ed` | commit `c8de4cb1`, build 2 | tests passed |
| `bmad-suite` | 2026.12.24 | 2027.1.1, floors 5.0.0 and 14.6.4 | tests passed, against the local build of Test Architect 5.0.0 |
| `bmad-autopilot` | 0.1.0 | the same version | the `skip` its lint refused is gone; tests passed |
| `bmalph` | 2.11.0 | the same version, the feedstock's text at `95cfbe9` | tests passed |
| `bmad-method-wds-expansion` | 0.4.3 | build 1, with a Windows command | tests passed |

## Acceptance

| Case | Evidence |
|---|---|
| version | `bmad-eval-quality` 10.3.0, `bmad-loop` 0.13.2 and `bmalph` 2.11.0 equal their feedstocks; `bmad-method` 7.3.0 is at build 3, ahead of build 2. |
| latest | `bmad-builder` 2.2.2, `bmad-creative-intelligence-suite` 0.3.2, `bmad-manticore` 4.0.0, `bmad-method-skills` 7.3.0, `bmad-method-wds-expansion` 0.4.3 and `bmad-autopilot` 0.1.0 equal upstream's latest. |
| text | The files of the two moved recipes and of `bmalph` equal the feedstock's, above the recipe's own notes. |
| build | The table above. |
| config | conda-smithy 2026.12.22 lints all 19 recipes with exit 0. |
| ARM | No `conda-forge.yml` of a BMAD recipe cross-builds `linux_aarch64` or `osx_arm64`. |
| suite | `tea-trace` takes the place of `bmad-tea-install` in the suite's test, since the conda-forge package has no such command. |
| gone | `bmad-dashboard`, `mybmad-dashboard`, `bmad-dashboard-extension`, `bmad-module-template` and `bmad-utility-skills` name `upstream-repository-gone`. |

Left as they are: Skill Forge is at 14.6.6 upstream, and the recipe takes what conda-forge publishes. `bmad-eval-quality`'s
`conda-forge.yml` now leads its feedstock, which still cross-builds ARM. Not run here: Windows, macOS and ARM builds.

## Review

Review 1, 2027-01-01, an independent agent that did not build this: every criterion met but the two that need the network, with two findings on what the files would do on a feedstock.

| Finding | Severity | Answer |
| --- | --- | --- |
| Seven recipes listed `win_64` with no platform guard, so both legs would publish one file name and a Windows upload could leave Linux with no command | medium-high | the seven list no platform now; `build.sh` writes both systems' commands, `bmad-method-wds-expansion`'s since this Story |
| `bmalph` lacked its feedstock's `git`, `jq` and `nodejs >=20` and said it had no feedstock | medium | it takes the feedstock's text |
| `bmad-dashboard` is `noarch: python` with `inspection: hint` | low | left: it packages an editor extension, not a Python wheel, and its source is gone |
