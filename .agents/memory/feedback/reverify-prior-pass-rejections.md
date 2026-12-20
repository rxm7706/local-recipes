---
name: "reverify-prior-pass-rejections"
description: "In a multi-pass review, test the factual premise of an earlier pass's rejection before inheriting it"
metadata:
  type: feedback
---

When a later review pass meets a finding an earlier pass rejected, test the premise the rejection stated, not only the fact that it was rejected. A rejection that rests on a false fact hides the finding from every later pass, which reads "already rejected" and moves on.

**Why:** steward Story 7.1, 2026-08-09. Pass 3 rejected adding `**/conf/**/*credentials*` to `.dockerignore` on the premise that no such file exists. Pass 4 ran `find . -type d -name conf`, found three `conf/` trees, and found that atlas's orchestration conftest writes `src/shared/packages/pyforge-atlas/conf/local/credentials.yml`, which the built image carried. The pattern now sits in `.dockerignore` with that reason above it. One `docker run --entrypoint ls` in pass 3 would have caught it.

**How to apply:** read the triage log, but treat each rejection's premise as a claim. A premise of fact ("no such file", "nothing reads this") gets the cheapest live test: `git ls-files`, `find`, or listing the built image. A premise of scope ("Story 7.5 owns this") may be inherited.
