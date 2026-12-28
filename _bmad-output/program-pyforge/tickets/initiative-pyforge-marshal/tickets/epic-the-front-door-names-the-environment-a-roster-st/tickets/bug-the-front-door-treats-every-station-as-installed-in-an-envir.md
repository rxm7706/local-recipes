---
id: 3
type: bug
title: "The front door treats every station as installed in an environment that installs none"
parent: epic-the-front-door-names-the-environment-a-roster-st
covers: [CORE-CAP-11, CORE-CAP-18, MARSHL-REQ-226]
context: [docs/dreams/pyforge-marshal.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/pyforge-core/contract.md]
after: [2]
refined: true
hitl: false
risk: medium
severity: P2
surface: ["src/shared/packages/pyforge-core/src/pyforge/core/dispatch.py", "src/shared/packages/pyforge-core/tests/unit/test_dispatch.py"]
---

# The front door treats every station as installed in an environment that installs none

## Description

In an environment that installs no station, `-e pyforge-core` among them, the front door reads every station of the source
tree as installed. `pyforge atlas --help` there exits 127, or runs another environment's `pyforge-atlas` when that
environment's `bin` is on `PATH`. CORE-CAP-11 says such a token is refused, naming its environment, and CORE-CAP-18 says it runs
in that environment when the environment is installed in the same pixi workspace.

## Reproduction

At `571a8322b`, from the repository root, with the `pyforge-core` and `pyforge-atlas` environments installed:

- Clean `PATH`: `env PATH=/usr/bin:/bin pixi run --frozen -e pyforge-core pyforge atlas --help` exits 127 and prints
  `executable not found: 'pyforge-atlas' ([Errno 2] No such file or directory: 'pyforge-atlas')`.
- `PATH` holding `.pixi/envs/pyforge-guild/bin`: the same command exits 0 and prints the help of
  `.pixi/envs/pyforge-guild/bin/pyforge-atlas`, the guild's front, not `-e pyforge-atlas`.
- Expected in both: one stderr line naming `-e pyforge-atlas`, then atlas's help from that environment, exit 0.

## Cause Hypothesis

`resolve_script_map` finds no installed station distribution in `-e pyforge-core`, since it skips `pyforge-core` itself, and
falls back to the packages tree beside the leaf, which lists all eight stations. Every roster token then maps to a console
script, so `dispatch_argv` never raises the refusal that the re-run starts from.

## Acceptance Criteria

- **BUG-01 — Expected behavior:** WHEN the front door runs in an environment that does not carry a roster station, the front
  door shall treat that station as not installed.
- **BUG-02 — Re-run:** WHEN such a station's own environment is installed in the same pixi workspace, the front door shall run
  it there and return its exit code, as CORE-CAP-18 says.
- **BUG-03 — No borrowed script:** WHEN another environment's `bin` is on `PATH`, the front door shall not run that
  environment's console script for a station this environment does not carry.
- **BUG-04 — Carried stations:** WHEN the environment carries a station, the front door shall dispatch to it directly, as
  before.
- **BUG-05 — Regression tests:** WHEN the test suite runs, new regression tests shall fail without the fix and pass with it.
- **BUG-06 — No-change proof:** IF the reproduction passes on current code, THEN the implementer shall record proof in
  `bug-the-front-door-treats-every-station-as-installed-in-an-envir-result.md` without editing this file (superseding
  `BUG-01` to `BUG-05`).

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-the-front-door-names-the-environment-a-roster-st/epic-the-front-door-names-the-environment-a-roster-st.md
- dream — docs/dreams/pyforge-marshal.md, § 2026-12-27 — The front door refuses or re-runs a station the environment does not install, even with no station installed
- review — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-the-front-door-names-the-environment-a-roster-st/tickets/story-the-front-door-runs-a-roster-station-that-is-not-installed-h-result.md, § Review 2

## Notes

- Decision: 2026-12-27, the operator: "lets fix that old gap - unless its a better fit for later"; it is the front door's own
  defect, so it lands in pull request 60.
