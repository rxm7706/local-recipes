---
name: "on-2026-12-24-two-branches-in-two-worktrees-each-red-a-full"
description: "Run the full pr-preflight at --jobs 2; at --jobs 4 its own lanes time out on the ticket-store lock"
metadata:
  type: feedback
---

On 2026-12-24 two branches, in two worktrees, each red a full pr-preflight at --jobs 4 on a quiet machine with one test failing on 'timed out waiting for ticket store': test_detectors_blocking_step_is_green_on_this_branch[ticket-trace] in scripts-lib-test on one (three runs, a different initiative each time), test_the_source_reads_a_report_for_each_initiative_of_this_repository in pyforge-doctor-live-test on the other. The same trees passed at --jobs 2 (33 of 33 lanes, twice, on the first). tickets.py takes one lock for the whole store, waits 30 seconds, polls every 0.05 seconds and keeps no queue; several lanes each run the ticket trace over nine initiatives, and at four lanes one waiter starves. detectors-ci beside the failing test alone does not reproduce it, so it takes a third lane; which one was not isolated. Until the lanes that use the store are kept apart, start the full gate with --jobs 2 and expect about 20 minutes for 33 lanes.

Enforcement: prose — pass --jobs 2 to the full pr-preflight until its lanes stop sharing the ticket-store lock
