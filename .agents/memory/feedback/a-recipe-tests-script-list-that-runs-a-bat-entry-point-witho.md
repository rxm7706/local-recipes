---
name: "a-recipe-tests-script-list-that-runs-a-bat-entry-point-witho"
description: "In a recipe script test, call each .bat entry point in the win branch; without call only the first command runs"
metadata:
  type: feedback
---

A recipe `tests: - script:` list that runs a `.bat` entry point without `call` stops after that command on Windows, and rattler-build reports `all tests passed!`. The commands of the list are one cmd script; a `.bat` run without `call` takes control and the script ends with its exit code.

**Why:** on 2026-12-23 conda-forge/bmad-method-feedstock run 51250995535 (7.3.0 build 0, rattler-build 0.82.0), job `win_64_nodejs24`, ran `bmad-method --help` and nothing after it: `bmad-method --version` and `uv --version` never ran, while job `linux_64_nodejs24` ran all three. `Scripts/bmad-method.bat` is the entry point there. Found while adding `bmad-install-all` tests to `recipes/bmad-method`, which would have been dead on Windows the same way.

**How to apply:** split the list with `if: unix` / `then:` / `else:` and write `call <tool> ...` for each `.bat` or `.cmd` entry point in the `else:` branch; an `.exe` (`uv`) needs no `call`. A pipe (`tool.bat --help | findstr ...`, as `recipes/bmad-eval-quality` has) also returns. A Linux build proves only the unix branch (skill rule G114): read the Windows job log of the feedstock PR for each command of the list, not only for the pass line.

Enforcement: prose — conda-forge-expert skill, recipe tests of a noarch recipe with __win
