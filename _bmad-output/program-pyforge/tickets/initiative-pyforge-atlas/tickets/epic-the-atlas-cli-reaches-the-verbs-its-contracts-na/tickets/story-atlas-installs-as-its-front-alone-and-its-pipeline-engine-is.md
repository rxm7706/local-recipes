---
id: 3
type: story
title: "Atlas installs as its front alone, and its pipeline engine is an extra"
parent: epic-the-atlas-cli-reaches-the-verbs-its-contracts-na
covers: [ATLAS-CAP-74, ATLAS-REQ-83]
after: [1]
hitl: false
risk: medium
flag-exempt: no-new-user-surface   # no verb, option or setting is added; the one new path, the re-run, is CORE-CAP-18's kill switch pyforge.marshal.front_door_rerun
surface: ["src/shared/packages/pyforge-atlas/src/pyforge/atlas/__main__.py", "src/shared/packages/pyforge-atlas/src/pyforge/atlas/cli_front.py", "src/shared/packages/pyforge-atlas/src/pyforge/atlas/engine_kedro.py", "src/shared/packages/pyforge-atlas/src/pyforge/atlas/__init__.py", "src/shared/packages/pyforge-atlas/pyproject.toml", "src/shared/packages/pyforge-atlas/pixi.toml", "pixi.toml", "pixi.lock", "tests/packaging/test_dependency_completeness.py"]
---

# Atlas installs as its front alone, and its pipeline engine is an extra

## Description

`pyforge-atlas --help` and `pyforge atlas run …` to answer in the session default without Kedro's closure, and `pyforge-atlas[kedro]` to bring the engine

## Requirements

Verify: a plain `pyforge-atlas` install carries pyforge-core alone and answers `--version`, `--help` and the verb list with no engine module loaded, runs a verb in `-e pyforge-atlas` through CORE-CAP-18's re-run or refuses naming it and `pyforge-atlas[kedro]`; the `kedro` extra is the same in pyproject.toml and the member pixi.toml; `engine_kedro.py` is the one CLI module that imports Kedro; the dependency gate reds a base module that imports the engine; the guild's lock holds `pyforge-atlas` and no kedro or pandas, and `-e pyforge-atlas` is unchanged

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-atlas-cli-reaches-the-verbs-its-contracts-na/epic-the-atlas-cli-reaches-the-verbs-its-contracts-na.md
