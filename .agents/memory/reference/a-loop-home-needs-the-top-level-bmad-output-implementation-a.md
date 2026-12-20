---
name: "a-loop-home-needs-the-top-level-bmad-output-implementation-a"
description: "Loop homes: marshal init writes both top-level links; prove-landed asks marshal homes and preflight --check"
metadata:
  type: reference
---

A loop home needs the top-level `_bmad-output/implementation-artifacts` link, because the installed `_bmad/bmm/config.yaml` resolves `implementation_artifacts` there; without it bmad-loop finds no sprint status. `marshal init <slug>` writes it since marshal Story 136.8 and refuses, never repoints, a link that names another project. `pyforge steward upgrade prove-landed` takes its loop homes from `marshal homes` and judges each with `marshal preflight <slug> --check`, which writes nothing (steward Story 100.14, marshal Story 136.9). **How to apply:** a home that fails with `MRS-PREFLIGHT-005` needs `marshal init <slug>`; one that fails with `MRS-PREFLIGHT-014` is behind `main` and needs `marshal refresh`. An agent runs `prove-landed --no-init` and `preflight --check` only; `marshal init`, `marshal refresh` and a `preflight` without `--check` are the operator's.
