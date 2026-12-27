---
id: 5
type: story
title: "station code runs on Windows or says where it runs"
parent: epic-one-checkout-works-on-windows-macos-and-linux
covers: [STEWRD-CAP-217, STEWRD-REQ-92]
after: [2]
refined: false
hitl: false
risk: high
flag-exempt: no-new-user-surface   # existing verbs keep their options
surface: ["src/shared/packages/pyforge-core/src/pyforge/core/**", "src/shared/packages/pyforge-core/tests/**", "src/shared/packages/pyforge-steward/src/pyforge/steward/**", "src/shared/packages/pyforge-steward/tests/**", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/**", "src/shared/packages/pyforge-scribe/src/pyforge/scribe/**", "src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/**", "src/shared/packages/pyforge-warden/src/pyforge/warden/**", "src/platform/config/local_dev/keys.py", "scripts/**", "tests/scripts/**", "docs/how-to/pixi-tasks.md", "docs/reference/**", ".github/workflows/checkout-portability.yml", "docs/governance/ci-surfaces.yaml", "docs/reference/github-workflows.md", "scripts/pixi_version_registry.py", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/oracle-map.md"]
---

# station code runs on Windows or says where it runs

## Description

Three steward modules and one script import a POSIX-only module when they load, so each fails on Windows with a bare import error. Some process calls act differently there: the shared `is_alive` would send a real event. Each case is fixed, or stops with a message that names Windows and says where to run it.

## Requirements

- **STEWRD-REQ-92 — one lock:** `pyforge.core` shall provide one file lock that works on Windows, macOS and Linux.
- **STEWRD-REQ-92 — its users:** steward's `workspace`, `keys` and `estate_verify` modules and `scripts/spec_surface_check.py` shall take their lock without importing `fcntl` when they load.
- **STEWRD-REQ-92 — alive:** WHEN `is_alive` runs on Windows, it shall send no signal to the process.
- **STEWRD-REQ-92 — refusal:** IF the full preflight or a marshal run starts on Windows, THEN it shall exit non-zero, name Windows and say where to run it.
- **STEWRD-REQ-92 — no Windows build:** IF a task's environment has no Windows build, THEN `docs/how-to/pixi-tasks.md` shall name the systems that the task runs on.
- **STEWRD-REQ-92 — encoding:** Each `read_text`, `write_text` and `open` of a text file in the non-test code of `scripts/` and `src/` shall name its encoding.

## Invariants & Boundaries

- Must not change: a lock's behaviour on Linux and macOS, and that marshal refuses to run on Windows (ruling D50); its message gains the place to run it.
- `scripts/spec_surface_check.py` runs outside the package: it keeps its own small lock when `pyforge.core` cannot be imported.
- `scribe-pg` and the platform's object storage have no Windows environment, so pixi refuses before their code starts. The text that sends a Windows user to `silo` is corrected, because the lock holds no Windows build of it.
- Today ten environments have no Windows build: `osx`, `gcloud`, `pyforge-scribe-pg`, `platform-object-storage`, `platform-dev`, `platform-ci-test`, `python-agent-platform`, `mcp-host`, `dbgpt-sidecar` and `pyforge-foundry-full-stack`.
- 36 calls in 20 files lack an encoding today. Test code and the `conda-forge-expert` scripts keep theirs; `PYTHONUTF8=1` (Story 211.4) covers them (operator question d).

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| imports | each module with the POSIX-only modules blocked | imports | unit tests, red first |
| lock | two processes take one lock | the second waits or is refused, on each system | core's unit tests; the workflow's Windows job |
| alive | a live and a dead process on Windows | true and false; the live one keeps running | the workflow's Windows job |
| refusal | the full preflight and a marshal run, with the platform read as Windows | the message and a non-zero exit | unit tests |
| docs line | each task of an environment with no Windows build | its systems are named | a meta-test on the generated page, red first |
| no Windows build | `pixi run -e pyforge-scribe-pg scribe-pg-up` on `windows-latest` | a non-zero exit and a message that names the platform | the workflow |
| encoding | a scan of the non-test code of `scripts/` and `src/` | no call without an encoding | a meta-test, red first |

Verify: the station command line loads on `windows-latest`, and the full preflight there names Windows and stops

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-one-checkout-works-on-windows-macos-and-linux/epic-one-checkout-works-on-windows-macos-and-linux.md
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md, STEWRD-CAP-217
- dream — docs/dreams/pyforge-steward.md, 2026-12-26
