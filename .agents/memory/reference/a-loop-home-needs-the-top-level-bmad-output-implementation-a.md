---
name: "a-loop-home-needs-the-top-level-bmad-output-implementation-a"
description: "Loop homes: marshal init writes both top-level links; prove-landed asks marshal homes and preflight --check"
metadata:
  type: reference
---

**How to apply:** a home that fails with `MRS-PREFLIGHT-005` needs `marshal init <slug>`; one that fails with `MRS-PREFLIGHT-014` is behind `main` and needs `marshal refresh`. An agent runs `prove-landed --no-init` and `preflight --check` only; `marshal init`, `marshal refresh` and a `preflight` without `--check` are the operator's.
