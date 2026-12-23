---
title: "170.4: the estate installs conda-forge bmad-method 7.3.0"
ticket: 4
status: done
interactive: false
review: none
---

# 170.4 result

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| STEWRD-CAP-196 — pin | `pixi.toml:58` and `pixi.toml:2426` read `>=7.3.0,<8` | read | pass |
| STEWRD-CAP-196 — lock | `pixi.lock` records `bmad-method-7.3.0-h1f5b060_0` and `h3ae0c29_0` | `pixi lock --check` with pixi 0.85.0 | exit 0 |
| installed | `pyforge-guild` | `pixi list -e pyforge-guild bmad-method` | 7.3.0 `h1f5b060_0` |
| export | `environment.yaml:13` | `pixi project export conda-environment -e build` | `bmad-method >=7.3.0,<8` |
| checks | catalogs and pin test | `pin-policy-check`, `skill-lock-check`, `bmad-estate-check`, `llms-full-check`, steward pin meta-test | exit 0 |

## Review

Reviewed on 2026-12-23 by independent sessions with no shared context, in two passes (pull request 12). Marked `done` through `tickets.py mark` on 2026-12-23, after the landing (merge `506a2822a9`).
