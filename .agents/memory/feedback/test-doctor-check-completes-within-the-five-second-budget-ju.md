---
name: "test-doctor-check-completes-within-the-five-second-budget-ju"
description: "Before reading a red doctor speed-budget test as the diff's cost, time doctor check on the merge base in the same minute"
metadata:
  type: feedback
---

test_doctor_check_completes_within_the_five_second_budget judges CPU time, and CPU time rises on a loaded host: on 2026-12-24, with another session running four station suites (load average 35 on 16 cores), doctor check took 8.4 s of CPU on the branch and 8.6 to 8.9 s on a detached worktree of the merge base, run in the same minute with the branch's own pyforge-doctor environment. So the branch added nothing and the red was the machine. In the same run ticket-trace failed with 'timed out waiting for ticket store', and its test passed when run alone. Check the load (uptime, and pytest processes of other worktrees) before a full pr-preflight, and do not start one while another session's suites are running.

Enforcement: prose — time doctor check on a detached worktree of the merge base before blaming the diff
