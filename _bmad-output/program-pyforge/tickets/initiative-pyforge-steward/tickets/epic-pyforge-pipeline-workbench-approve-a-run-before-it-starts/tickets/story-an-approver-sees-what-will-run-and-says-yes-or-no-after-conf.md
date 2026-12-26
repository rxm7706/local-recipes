---
id: 3
type: story
title: "An approver sees what will run and says yes or no, after confirming who they are"
parent: epic-pyforge-pipeline-workbench-approve-a-run-before-it-starts
covers: [PPLWKB-CAP-24, PPLWKB-CAP-11, E09-R02]
invariants: [INV-8, INV-10, INV-31]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html]
after: [2]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# An approver sees what will run and says yes or no, after confirming who they are

## Description

An approver finds the requests that wait, reads exactly what will run and what differs from the last run, and approves it or says no. The decision counts only after a fresh sign-in in the console.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of an approval, of a no, and of each refused way to approve pass (this Story's part of `P1-016`); `Waiting for you` in the top bar counts and lists the requests that wait for this person, and one request is one page: who asks and in whose name, and the commit, the package lock, the parameters and the inputs, each with what differs from the last run (E09-R02); a yes moves the run to `queued` and names the digest of the fixed request; a no moves it to `rejected` with a reason, and the run's page says by whom and why (`pyforge-pipeline-workbench:AD-15`, `pyforge-pipeline-workbench:AD-17`); an approval is refused when it comes with an API token, from the command line with a token, and from a sign-in that was confirmed more than 10 minutes before (INV-10); a person without the role that approves is refused, and each decision leaves one audit event; no act approves more than one request; the scan of each page of this Story, in both themes, finds nothing; the keyboard walk ends; each page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-approve-a-run-before-it-starts/epic-pyforge-pipeline-workbench-approve-a-run-before-it-starts.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E09: Approve a run before it starts, Delivers
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-10 and INV-22
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-15`, `pyforge-pipeline-workbench:AD-17`, `pyforge-pipeline-workbench:AD-43`, `pyforge-pipeline-workbench:AD-45`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section People and Agents, *Approving (E09)*
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html, the state approve
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, P1-016

## Notes

- Unknown: the architect says how the supervisor checks an approval that `web` wrote (spine, *Explicitly deferred decisions*), and by which route the API offers an approval when INV-10 takes none that comes with a token; the product manager says what becomes of a queued run whose approver has lost the role, and whether an approval lapses
- The designer redraws the sketches of approval when this epic is taken up (ruling 46).
