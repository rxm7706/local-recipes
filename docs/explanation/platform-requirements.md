---
sources:
  - scripts/platform_ci_test_requirements_check.py
  - src/platform/Containerfile
  - .github/workflows/platform-ci.yml
verified: 2026-12-17
---

# Platform Python dependencies — pixi is the sole authority

Every Python dependency of the platform host comes from a pixi environment of the repository's
one `pixi.toml` and its lock. The platform host has no `requirements/` directory.

| Need | Use |
|------|-----|
| Platform CI `test` job | `[feature.platform-ci-test]` / env `platform-ci-test` in repo-root `pixi.toml`; env `pyforge-warden` beside it, which the golden-path tests run (steward Story 117.43) |
| Local platform host + engines | env `platform-dev` (composes `python-agent-platform` + `platform-dev`) |
| Container image (same env as host) | `[feature.python-agent-platform.dependencies]` |

Do **not** add `*.txt` requirement files as an install source:
`pixi run -e pyforge-guild platform-ci-test-requirements-check` fails on one.
