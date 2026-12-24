---
epic: epic-agent-behaviour-rules-are-checked-at-the-merge
date: '2026-12-24'
verdict: accepted-with-open-items
criteria: declared
headless: true
---

# Retrospective: doctor Epic 86, agent-behaviour rules are checked at the merge bar

## Epic summary

- Tickets: three Stories, 86.1 to 86.3, all `done` (`tickets.py status` on the epic folder: total 3, done 3). No `built` row and no pending ticket.
- Criteria: declared, the epic file's `## Requirements` (DOCTOR-CAP-110, -111, -112) and `## Done when`.
- The three sources are rows of `detectors-ci` (`scripts/detectors.py:392`, `:398`, `:403`). `id-mint-collision` also has a blocking step (`.github/workflows/detectors.yml:386`). `docs/governance/policy-enforcers.toml` holds 16 rows against 16 bullets of `AGENTS.md` § *Policy*, five of them `prose_only`.
- Deferrals: the plans hold no `deferred:` entry, and no open ledger row is numbered for this epic.
- Sources checked: the epic file; the three plans with their Result and review-fix sections; the capabilities companion's three sections; `sources/id_mint_collision.py` by search; the enforcer map; the doctor memlog lines; commits `ffd5d38f`, `874a3d48`, `98699cca` and `9ea840ad`. No detector and no suite was run.

## Environment improvements

Ranked. Each is proposed; none is applied in this run.

1. **Automated check: a fix that changes a source's verdicts cannot leave its capability text behind.** On 2026-12-20 a CI fix (`ffd5d38f`) made `id-mint-collision` read a remote whose fetched heads are all in `origin/main` or the branch as OK. DOCTOR-CAP-110's companion section still says it reports that it could not evaluate "with no other branch readable" and "where no other branch exists". The memlog line that recorded the change was then dropped because no ticket line changed (`874a3d48`), so the change lives in the module's docstring and tests only.
2. **Automated check: the memlog guard must not push a decision off the record.** Scribe's `test_spec_not_behind_memlog` reds a `(decision)` entry with no requirement-line change. Story 86.2 met it and wrote its two lead decisions as `Surface reconcile` events (memlog, 2026-12-19); the fix of item 1 met the same pressure and removed its line. Proposed: the guard counts a change to the capability's companion section as the ticket moving, so a decision that amends companion text stays a decision.
3. **Reviewer guidance: an enforcer claim is proven by planting the violation.** The review of Story 86.3 found two map rows claiming more than their enforcer does. Proposed: a `detector` or `test` enforcer in the map is accepted only after the reviewer plants the breach the bullet names and reads the exit code.
4. **Automated check: a plan's "Left for the closeout" list is answered before `done`.** Story 86.3's first build ran with tests, review and the full `pr-preflight` put off by the operator's ruling of 2026-12-19. Its Result says doctor's three suites, `lint-types`, `docs-currency-check` and the full `pr-preflight` were for the closeout. Its review fixes of 2026-12-20 follow, and `9ea840ad` marks it `done`; no line in the plan records those runs.
5. **Automated check: an epic's open question is closed where it is asked.** `tickets.py status` still counts one open question on this epic (Story 86.1's first live run). Story 86.1's Result answers it: three live runs, no finding.

No line of `AGENTS.md` was found stale by this epic's work, and none is proposed for it.

## Optional code follow-ups

- `pin_policy_check --check` passes a `postgresql` or `libpq` declaration of `>=18` or `18.*`, which the Policy line forbids (the `gap` at `docs/governance/policy-enforcers.toml:80`).
- `bmad-drift` judges only marshal's `implementation-artifacts/` for a tracked file (the `gap` at `docs/governance/policy-enforcers.toml:52`).
- `home-path-citations` counts a plan at `done` and does not judge it, but has no such rule for a `done` result file. Doctor Story 88.1 (`backlog`) carries it.

## Verdict

`accepted-with-open-items`. All three Stories are `done`, and the three requirement copies in the epic file match the initiative ticket's lines. Each plan records a review that found defects and the fixes made.

A closure check has to weigh:

- **DOCTOR-CAP-110's success text against the code** (item 1). The one-line requirement holds; the companion's "could not evaluate where no other branch exists" no longer does for a fetched remote. The text is amended through `bmad-agent-po`, or the behaviour is judged wrong.
- **Re-review records.** Story 86.2 records a passing re-review. Stories 86.1 (verdict CHANGES) and 86.3 record the fixes and no second verdict.
- **Story 86.3's unrun gates** (item 4).
- **Two readings of DOCTOR-CAP-111 are the lead's, not the operator's:** a tool's own file under a hidden home folder is a location, and a skill the lock installs is not judged (memlog, 2026-12-19). Story 86.2 also reports 13 tracked files outside the scanned roots that name a home folder, and did not edit them.
- **What a red reaches.** `home-path-citations` and `policy-enforcers` have no blocking step of their own in the Detectors job, so they fail the local `detectors-ci` and not a CI step.
- **The two `gap` notes above** are Policy lines whose enforcer covers part of the line. DOCTOR-CAP-112 asks for a named enforcer, not a complete one.
- **The epic file has no `status` key.**

## Assumptions

- The scope is the epic alone; scribe's Epic 46 and steward's Epic 168, which shared the effort, were not judged.
- The blocking-step statement rests on a search of `detectors.yml` for the three source names.
- The exit codes and counts in the plans are the builders' and were not re-measured.
- The EGM drift stage of the skill applies to `pyforge-marshal` only and was skipped.
