---
name: "operator-rulings-of-2026-12-23-on-the-conda-forge-expert-ski"
description: "Operator rulings 2026-12-23 on CFE: lint pin 2026.12.22, below-floor python_min, --no-config switch, platform scope"
metadata:
  type: project
---

Operator rulings of 2026-12-23 on the conda-forge-expert skill. The lead put four recommendations to the operator, who answered "Apply all four". (1) The lint pin `CFE_CONDA_SMITHY_SPEC` is `conda-smithy==2026.12.22`, the version at which R1-004 (a `noarch: python` test runs on the floor and on a newest Python) is a lint error; a recipe that trips it is fixed when it is touched, and recipes are never swept for it. (2) A `context.python_min` below the conda-forge floor stays on the local mirror, as the ruling of 2026-12-16 says, and is dropped from a pull request to a feedstock or to staged-recipes unless `run` caps Python below the floor. (3) `CFE_RATTLER_NO_CONFIG=1` makes the skill's builders pass `--no-config` to rattler-build; it is off by default, because a rattler configuration can be the only route to conda-forge behind a firewall. (4) The skill's scripts are supported on Linux and macOS for now. A review the same day changed how the fourth was applied: on Windows the pixi config reader takes no system file, because pixi reads its two `C:\ProgramData` files only when no non-administrator can modify them and the reader cannot check that.
