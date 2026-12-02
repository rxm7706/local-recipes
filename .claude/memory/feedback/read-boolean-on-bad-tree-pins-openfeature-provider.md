---
name: "read-boolean-on-bad-tree-pins-openfeature-provider"
description: "In tests, monkeypatch pyforge.core.flags.read_boolean; the real reader pins a process-wide flagd provider that leaks"
metadata:
  type: feedback
---

`read_boolean` in `src/shared/packages/pyforge-core/src/pyforge/core/flags.py` installs OpenFeature's flagd FILE provider process-wide and remembers its source in `_PROVIDER_SOURCE`, skipping re-installation while the source is unchanged. A test that lets the real reader run leaks that state into later tests on the same worker. On a tree flagd cannot parse, a later `installed_flags` teardown re-initialises the errored provider and raises a flagd `ParseError` in an unrelated test; on a one-key `flagd_tree`, the next test reads every other flag as not present; under the kit's in-memory fixture the remembered source goes stale, and a later read evaluates against a no-op provider.

**Why:** PR #2274 (2026-10-29): a teardown ERROR only in pr-preflight's steward live lane; steward 118.2's dispatch (2026-10-31): order-dependent `workspace clean --json` failures; steward Story 153.2's review (2026-11-29): a preflight scope flag read as off, now guarded by `src/shared/packages/pyforge-steward/tests/meta/test_flag_provider_leak_order.py`. Focused runs of one file stay green, and each provider install by the real reader can wait up to 8 s for readiness.

**How to apply:** `monkeypatch.setattr("pyforge.core.flags.read_boolean", lambda _k, default=False, **_: True)` (callers import it function-locally) or patch the caller's own reference; prove real flagd behaviour in a fresh subprocess. Reproduce a suspected leak with `pytest <new-tests> <victim-tests> -p no:xdist -p no:randomly`, and run both station lanes before pushing a flag change.
