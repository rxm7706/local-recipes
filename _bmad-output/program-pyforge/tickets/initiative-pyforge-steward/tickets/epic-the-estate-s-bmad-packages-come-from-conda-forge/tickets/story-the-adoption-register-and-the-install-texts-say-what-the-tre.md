---
id: 3
type: story
title: "the adoption register and the install texts say what the tree does"
parent: epic-the-estate-s-bmad-packages-come-from-conda-forge
covers: [STEWRD-REQ-84, STEWRD-CAP-30]
after: [1, 2]
refined: false
hitl: false
risk: medium
flag-exempt: no-new-user-surface   # the adoption register, the install texts and the checks that read them follow the tree
---

# the adoption register and the install texts say what the tree does

## Description

The register's six rows name the versions the lock and the skills lock hold, and provisioning commands that run. Its rows 12 and 13, which speak of the environment `bmad-ui` that Story 173.2 removed, say what is so. The install playbook, the install matrix, the fresh-clone check, the upgrade duty's native-path checks and the `--module` help move with them, since each requires the others' text.

## Requirements

Verify: a test fails on a register row whose version differs from the tree's and passes after; `test_fresh_clone_class_path.py` and `test_upgrade_native_path_spot_checks.py` pass against commands that run on the tree; `bmad-estate-check` exits 0 and the estate page's table of sources that disagree names none of the six members; the `--module` help names only rows the module set holds

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-estate-s-bmad-packages-come-from-conda-forge/epic-the-estate-s-bmad-packages-come-from-conda-forge.md
