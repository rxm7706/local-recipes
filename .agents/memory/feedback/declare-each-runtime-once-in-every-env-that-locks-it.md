---
name: "declare-each-runtime-once-in-every-env-that-locks-it"
description: "Declare Python or nodejs once and give its feature to every environment that locks it, found from the lock"
metadata:
  type: feedback
---

Python is declared once in `[feature.interpreter.dependencies]` and target-version-check holds it. nodejs follows the same rule: an environment can carry nodejs only because a package pulls it in, with no feature naming it (six did), so find the environments from `pixi.lock`, not the manifest, and give each the declaring feature. The single nodejs is on the 24 line because marp-cli 4.2.3 requires nodejs <25 (a 26.x declaration fails to solve in pyforge-guild on osx-arm64); give an environment whose package pulls in an unpinned nodejs the `node` feature, whose `[feature.node.dependencies]` is the only place pixi.toml may declare nodejs (`scripts/target_version_check.py` fails any other feature that declares it). Tests that compare an environment's whole feature list (bmad-suite-full, pyforge-marshal) red when a runtime feature is added; update them in the change.

**Why:** PR #2415 and PR #2417 (2026-11-27, steward Epics 148 and 149).

**How to apply:** Grep the lock for the runtime per environment before declaring it; run the station suites that pin feature lists.

**Source:** archive/.claude/memory/feedback/traps-met-holding-the-platform-to-one-pixi-one-python-and-on.md item (6), item (4), item (9), archive/.claude/memory/feedback/traps-met-declaring-the-estate-s-python-once-and-moving-pixi.md item (3)
