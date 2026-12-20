---
name: "estate-env-capabilities-belong-to-steward"
description: "Route a capability on the estate's pixi.toml, environments or libraries whole to Steward; never split it"
metadata:
  type: feedback
---

A capability that inspects or changes the libraries in the estate's own `pixi.toml`, or the pixi environments built from it, is Steward's, the whole capability on one Dream: Steward provisions and verifies those environments (`steward provision --list / --env / --verify`; its Dream's § *What it owns* lists "pixi environments"), and `spec-pyforge-unifying-strategy` governs `pixi.toml`. Warden judges scanned repositories on trust axes, and mason's `environment lock` / `check` is conda-lock over a project's own manifests, not the estate's environments.

**Why:** on 2026-10-06 a free-threading readiness check was put on warden's Dream, then split between warden, mason and steward; the operator corrected the routing twice, and the entry now sits on `docs/dreams/pyforge-steward.md` (2026-10-06, "This is Steward's").

**How to apply:** before routing a capability, read each candidate station's Dream § *What it owns* and its station SKILL.md verbs rather than reasoning from a station's general theme. Pick one owner; propose a split only when the operator asks for one. Anything about environments or libraries is judged per platform across `linux-64`, `win-64` and `osx-arm64-min`, never on one platform alone.
