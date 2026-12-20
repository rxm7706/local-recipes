---
title: "129.1: A sample of the 2026-11-05 audit's untriaged findings is triaged and recorded"
type: chore
ticket: 1
created: '2026-11-28'
status: done
difficulty: 'small'
story: 129-1-a-sample-of-the-audit-s-untriaged-findings-is-triaged-and-recorded
spec: spec-pyforge-marshal
surface:
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/research/egm-audit-2026-11-05.md
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-129-1-a-sample-of-the-audit-s-untriaged-findings-is-triaged-and-recorded.md
review_loop_iteration: 0
followup_review_recommended: false
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/research/egm-audit-2026-11-05.md
  - .claude/memory/project/operator-inbox-as-of-2026-09-19-the-asks-a-session-cannot-cl.md
warnings: []
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** The 2026-11-05 EGM audit left 918 medium and low findings untriaged. The research file priced a first pass
over all of them at about $175 and a sample of 60 at about $11; the operator inbox held the decision (item 14). On
2026-11-28 the operator chose the sample.

**Approach:** Draw 60 of the 918 at random with seed `20261128`, stratified by station and stage in proportion to the
pool. Six Sonnet agents check 10 each against `main` (`479b25f3a6`), each giving a verdict (holds, partially holds,
already fixed, does not hold), a severity after triage, a recommendation (accept, reject, defer), a reason with
file:line, and a fix for each accept. Append to `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/research/egm-audit-2026-11-05.md`: the method, the counts, the accept
rate by reviewer severity with its interval, a recommendation on the remaining 858, the accepted findings with their
fixes for the operator's ruling, the deferred ones, STW-D-F1's confirmation, and every sampled finding's row. A bare
`CAP-n` of another station is qualified with its Spec.

Ledger key: `129-1-a-sample-of-the-audit-s-untriaged-findings-is-triaged-and-recorded`. Type / Effort / Deps: chore / S /
none.

### Living CAP citations

- `spec-pyforge-marshal` MARSHL-CAP-302 (realized, no text change): the audit sweep and its durable residue.

## Boundaries & Constraints

**Never:** fix a sampled finding in this story; change the severity a reviewer gave in the audit's own reports.

</intent-contract>

## Acceptance Criteria

- **AC1 — Every sampled finding has a row.** `grep -c '^| S[0-9][0-9] | ' _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/research/egm-audit-2026-11-05.md` prints 78 (60 sample rows and 18 accepted-fix rows).
- **AC2 — The research file passes the citation and currency checks.** `pixi run -e pyforge-guild python scripts/ad_citation_check.py` and `pixi run -e pyforge-guild python scripts/chain_currency_sweep_check.py --project pyforge-marshal` exit 0.

## Binding

- Parent capability: `spec-pyforge-marshal` MARSHL-CAP-302 (realized, no text change).
- Dream: `docs/dreams/pyforge-marshal.md` § Realization log, the 2026-11-28 entry on the untriaged findings.
- Epic: Epic 129. Ledger key `129-1-a-sample-of-the-audit-s-untriaged-findings-is-triaged-and-recorded`, minted `in-progress`.

## Spec Change Log

- 2026-11-28: minted and built in one PR on the operator's "Run the 60 sample".

## Review findings (round 1, 2026-11-28)

- The counts, the interval (Clopper-Pearson 25.1-54.6 % for 18 of 46) and 8 re-checked verdicts held.
- **Minor, one phrase, two verdicts.** S06 was rejected and S60 accepted for the same skill-frontmatter phrase. Fixed: the research file says S06 is covered by S60's ruling.

## Criteria from v6 epics.md (Story 129.1)

As the operator deciding whether to triage the 918 untriaged audit findings,
I want a stratified sample checked against the current tree, with the accept rate it implies,
So that I spend on a full pass only if the sample says it pays.

**Type:** chore • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-marshal MARSHL-CAP-302 (realized, no text change); no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/research/egm-audit-2026-11-05.md`
**Spec:** `planning-artifacts/specs/spec-129-1-a-sample-of-the-audit-s-untriaged-findings-is-triaged-and-recorded.md`
**Given** 918 medium and low findings from the 2026-11-05 audit that no one has triaged
**When** 60 of them, stratified by station and stage with a fixed seed, are checked against `main` by six Sonnet agents
**Then** the research file records every sampled finding's verdict, severity after triage and recommendation, the accept rate by reviewer severity, and a recommendation on the remaining 858
**And** the 18 accepted findings are listed with their fixes for the operator's ruling, and STW-D-F1's confirmation is recorded
**Status:** done
