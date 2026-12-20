---
name: "when-code-or-a-script-shells-out-to-a-tool-add-the-tool-to-e"
description: "A tool code shells out to belongs in each pixi env that runs it; a copy in ~/.local/bin hides the gap until CI"
metadata:
  type: feedback
---

When code or a script shells out to a tool, add the tool to every pixi environment that runs that code, and regenerate environment.yaml with the lock. A copy on the machine's own PATH, such as one in ~/.local/bin, satisfies the local full preflight while CI's pixi environments fail with "executable not found".

**Why:** on 2026-12-17 the BMAD v7 wave 2 PR (#2553) passed the local full preflight and then failed four CI jobs (pip-install, core-live-test, testing-kit-live-test, marshal-live-test) because the v7 ticket script runs uv, which only the machine had. Steward Story 164.16 adds it to the environments.

**How to apply:** before relying on a tool, check that `.pixi/envs/<env>/bin/<tool>` exists for each environment that runs the code, not only that the command works in your shell.
