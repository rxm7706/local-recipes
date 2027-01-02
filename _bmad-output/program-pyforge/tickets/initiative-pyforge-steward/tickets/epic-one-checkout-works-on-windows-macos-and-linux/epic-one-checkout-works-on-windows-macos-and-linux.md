---
type: epic
title: "One checkout works the same on Windows, macOS and Linux (STEWRD-CAP-217)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-217, STEWRD-REQ-90, STEWRD-REQ-91, STEWRD-REQ-92, STEWRD-REQ-93, STEWRD-REQ-94, STEWRD-REQ-95, STEWRD-REQ-96, STEWRD-REQ-97]
sources: [docs/dreams/pyforge-steward.md]
companions: []
after: []
risk: high
refined: true
---

# One checkout works the same on Windows, macOS and Linux (STEWRD-CAP-217)

## Description

Minted 2026-12-27 from the station Dream's entries of 2026-12-26, "One checkout works the same on Windows, macOS and Linux", and 2026-12-27, "A new machine starts from pixi alone, shell automation is bash, and the machine setup is a product". Steward Story 126.1 removed one case clash and added no guard, and three more came. This epic removes them, refuses the next one, makes the station code neutral or honest about Windows, brings a new machine to its first clone from pixi alone, and gives each shell the same versions of the same tools.

## Outcome

The operator works on a Windows, macOS or Linux machine from the same commit with the same files, and a change that would break one of the three is refused before it is committed.

## Requirements

- STEWRD-CAP-217: Steward shall keep one checkout of this repository working the same on Windows, macOS and Linux, and refuse what one of them cannot hold.
- STEWRD-REQ-90 (FR-91): IF a change tracks a name, line ending, link or path that one of the systems cannot hold, THEN a repository check shall fail. ← STEWRD-CAP-217
- STEWRD-REQ-91 (FR-92): `steward init` shall report each Windows, macOS and Linux setting that a checkout of this repository needs. ← STEWRD-CAP-217
- STEWRD-REQ-92 (FR-93): IF a station verb or pixi task cannot run on Windows, THEN it shall stop and say where to run it. ← STEWRD-CAP-217
- STEWRD-REQ-93 (FR-94): WHEN a pull request changes how the repository is checked out, CI shall prove a clean checkout on GitHub's free macOS and Windows runners. ← STEWRD-CAP-217
- STEWRD-REQ-94 (FR-95): Shell automation shall be bash, run on each system by the bash that the pixi environment holds. ← STEWRD-CAP-217
- STEWRD-REQ-95 (FR-96): A tracked list shall name each program a machine needs, where it comes from and how it is installed on each system. ← STEWRD-CAP-217
- STEWRD-REQ-96 (FR-97): A machine set up by the guide shall take bash, git, gh and Python from conda-forge through pixi, at the tracked versions. ← STEWRD-CAP-217
- STEWRD-REQ-97 (FR-98): On a machine set up by the guide, bash shall be the default shell and find pixi's four programs first for people and programs. ← STEWRD-CAP-217

## Story Coverage Matrix

| Story | Slice | Requirements covered |
| --- | --- | --- |
| 211.1 | a clean checkout is clean on Windows, macOS and Linux | STEWRD-REQ-90, STEWRD-REQ-93 |
| 211.2 | a guard refuses what one of the three systems cannot hold | STEWRD-REQ-90 |
| 211.3 | the pillow recipe holds every file it names | STEWRD-REQ-90 |
| 211.4 | shell automation runs on one bash on each system | STEWRD-REQ-94, STEWRD-REQ-92 |
| 211.5 | station code runs on Windows or says where it runs | STEWRD-REQ-92 |
| 211.6 | scripts and live files assume no one machine | STEWRD-REQ-92 |
| 211.7 | a push and a session from Windows say what ran | STEWRD-REQ-92 |
| 211.8 | a new machine is ready from pixi alone | STEWRD-REQ-91, STEWRD-REQ-93, STEWRD-REQ-95 |
| 211.9 | every shell finds the same tools on each system | STEWRD-REQ-96, STEWRD-REQ-97, STEWRD-REQ-93 |
| 211.10 | Windows can check out every tracked name | STEWRD-REQ-90 |

## Done when

- Stories 211.1 to 211.9 are done and STEWRD-CAP-217 holds.
- Story 211.10 is done: a full Windows checkout of this repository succeeds, and the Windows-names check refuses a tracked name that holds a colon.
- `checkout-portability` is green on `ubuntu-latest`, `macos-latest` and `windows-latest`.
- The operator has cloned the repository once on macOS and once on Windows, and `git status` was empty.

## Boundaries

- Non-goal: renaming planning tickets, syncing Claude memory, and any feedstock or staged-recipes pull request (the operator's words).
- Non-goal: running the full preflight on Windows (the lead's reading; operator question b).
- Non-goal: the private files, their archive, the one setup command and its skill. They are the product `pyforge-machine-setup` (docs/dreams/pyforge-machine-setup.md), and this epic does not wait for it.
- Touch point: warden's test corpus loses one duplicate folder; its governing initiative is warden's.
- Touch point: the session hook and the harness settings files are changed only by a patch the operator lands (STEWRD-CAP-205).

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, STEWRD-CAP-217
- dream — docs/dreams/pyforge-steward.md, 2026-12-26 and 2026-12-27
- prior work — steward Story 126.1

## Notes

- Decision: 2027-01-02 — operator: 'ok then lets go with that order -- first lets Pull 211.10 before four-at-once. Windows still cannot check out the 18 names.' Story 211.10 is Wave 5 step 0. Stories 211.1 to 211.9 stay unbuilt. STEWRD-CAP-217 stays ready until those nine Stories are done.

A person makes REQ-96 and REQ-97 true by following `docs/how-to/set-up-macos-windows-or-linux.md`; `steward init` reports what is not so yet. Nothing in this epic writes a start-up file.

Questions put to the operator with this plan. The Stories are written on the lead's pick, which is not a ruling:

- a. The path limit: 242, today's longest, or 219 with a list of the 43 longer paths that may only shrink. Pick: 242.
- b. A push from Windows: the pre-push hook runs the checkout guard and says that the full preflight did not run; the merge still waits for a full preflight on Linux or macOS. Story 211.7 carries it, with a line in `AGENTS.md`. Pick: yes.
- c. The session guard lets a command through when `python3` is missing. Claude Code can be told to block instead, by a line in `.claude/settings.json` that only the operator lands (Story 211.7). Pick: land it.
- d. The `conda-forge-expert` scripts read files without naming an encoding in 57 places. `PYTHONUTF8=1` covers them. Pick: no edits.
- e. Bash as the default shell on macOS and Windows too (Story 211.9). The operator asked on 2026-12-27 how to change it; that the epic therefore holds each machine to it is the lead's reading. Pick: yes.
- f. The GNU tools: Ubuntu 26.04 ships a rewrite of the core tools in Rust, and `mawk`. The pixi environments bring the GNU ones on Linux too, beside the four programs the operator named (Story 211.4). Pick: yes.
