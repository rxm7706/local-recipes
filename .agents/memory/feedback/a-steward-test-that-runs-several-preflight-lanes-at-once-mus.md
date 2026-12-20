---
name: "a-steward-test-that-runs-several-preflight-lanes-at-once-mus"
description: "A test that runs preflight lanes at once passes logical_cores to run_preflight; otherwise the host's core count decides"
metadata:
  type: feedback
---

A steward test that runs several preflight lanes at once must pass logical_cores to run_preflight, not only jobs. Since Story 117.3 critical-path admission (flag pyforge.steward.preflight_critical_path, default on) admits a lane only while its weight fits the free cores, and the core count comes from the host (_logical_core_count, sched_getaffinity) unless the caller passes it. On a host with fewer cores than the lanes the test needs in flight, admission holds a lane back: the test goes red, or passes without running what it tests (a lane crashes on a peer wait, a stop never happens), or takes the full length of a sleeper. Check a new test pinned to one and two cores: taskset -c 0 and taskset -c 0,1 with pytest src/shared/packages/pyforge-steward/tests/unit -k preflight in -e pyforge-steward. Steward Story 117.57 (2026-12-11, on the BMAD v7 execution branch) fixed sixteen such tests with LOGICAL_CORES = 8 after steward-test failed twice on CI; at that time 15 test ids failed at one core and 4 at two.
