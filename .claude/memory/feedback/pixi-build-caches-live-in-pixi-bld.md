---
name: "pixi-build-caches-live-in-pixi-bld"
description: "The pixi-build cache is .pixi/bld plus .pixi/artifacts-v0 and .pixi/meta-v0; old conda-bld work dirs can go"
metadata:
  type: feedback
---

A checkout's pixi-build cache is `.pixi/bld` (25 GB on 2026-11-27, with its own Python interpreters), plus `.pixi/artifacts-v0` and `.pixi/meta-v0`; there is no `.pixi/build`. Old conda-build work directories collect under the environment that ran the build, `.pixi/envs/<env>/conda-bld/<recipe>_<timestamp>` (`cfe` or `build` since 2026-12-03; on 2026-11-27 `local-recipes` held 2,924 of them, 982 MB), and can be deleted; keep the `noarch/` and `linux-64/` channels.

**Why:** PR #2417 (2026-11-27), while finding which Pythons a checkout still holds.

**How to apply:** Clear disk from those paths only; never delete the channel directories.

**Source:** archive/.claude/memory/feedback/traps-met-holding-the-platform-to-one-pixi-one-python-and-on.md item (7)
