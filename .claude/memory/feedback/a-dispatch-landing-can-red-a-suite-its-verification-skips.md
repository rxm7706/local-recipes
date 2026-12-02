---
name: "a-dispatch-landing-can-red-a-suite-its-verification-skips"
description: "After a dispatch lands, read main's CI: its verification never runs another station's suite"
metadata:
  type: feedback
---

A dispatch landing verifies the station's own `verify_commands` plus what marshal derives for every dispatch: the surface guard, `lint-types`, `pyforge-core-test`, `deferred-work-check`, and the coverage gate of each station whose `src/` the story touched (`_verify_commands_with_surface_guard` in `src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_verify.py`). Dispatch branches skip pr-preflight, so another station's suite, live-tree tests included, never runs, and a landing can leave main red there.

**Why:** on 2026-09-30 scribe 25.1 landed code that `ruff format` rewrites, and lint-types stayed red under two later landings; on 2026-10-02 steward 83.2 closed ledger rows with uncited `verified:` lines, reddened doctor's live-tree test on main, and doctor 40.1's landing was then refused (MRS-DISP-044) on a test it never touched. Stories 79.2 and 83.2 added lint-types and deferred-work-check to every dispatch verification; the cross-station gap remains.

**How to apply:** after each landing, read main's CI for the merge commit (`gh run list --repo rxm7706/local-recipes --branch main`) before building on it. When a landing is refused on a test the story never touched, run that test on `origin/main` first: a red main is the earlier landing's defect, to be fixed there and recorded on the owning Spec's memlog.
