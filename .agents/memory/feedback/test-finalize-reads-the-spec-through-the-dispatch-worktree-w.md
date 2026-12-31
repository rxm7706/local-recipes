---
name: "test-finalize-reads-the-spec-through-the-dispatch-worktree-w"
description: "A finalize spec-path assertion takes the ticket-plan path the fixture wrote, never a leftover module global"
metadata:
  type: feedback
---

test_finalize_reads_the_spec_through_the_dispatch_worktree_when_the_primary_does_not_hold_it calls _frr_setup(..., spec=False), so it never rewrites _FRR_SPEC_REL. Isolated or unlucky xdist then asserts the leftover default of _FRR_SPEC_REL while finalize publishes the ticket-plan path. Take spec_rel from _write_tracked_spec_79's return value.

Enforcement: prose — test_dispatch_land_finalize
