---
type: epic
title: "Every capability ships behind a flag — the fixture, the dispatch refusal and the mandate (spec-feature-flag-governance CAP-4, CAP-3, CAP-6)"
parent: initiative-pyforge-marshal
covers: [MARSHL-REQ-152]
sources: []
companions: []
after: []
status: done
risk: low
---

# Every capability ships behind a flag — the fixture, the dispatch refusal and the mandate (spec-feature-flag-governance FTFLAG-CAP-4, FTFLAG-CAP-3, FTFLAG-CAP-6)

## Description

Minted 2026-09-28 (night) from `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md` (owner Dream
`docs/dreams/feature-flag-governance.md`, `owner: guild`), whose *Who does the work* table gives Marshal three of its seven
CAPs: MARSHL-CAP-4, because the testing kit is Marshal's cross-station seam (`spec-pyforge-testing-charter`,
`fold-exemption: cross-station-seam`); MARSHL-CAP-3, because dispatch is Marshal's; MARSHL-CAP-6, because `_bmad/custom/` is where
Marshal already carries bmad-build-auto's facts (Story 46.7). The gate itself (MARSHL-CAP-1, MARSHL-CAP-2, MARSHL-CAP-7's inventory and MARSHL-CAP-4's
gate clause) is Doctor's, doctor Epic 34 (the coverage-gate-independence relay); MARSHL-CAP-5 is steward Epic 76. Marshal mints no
CAP and registers no FR for these stories: the CAPs are the Guild Spec's, enumerated here and in that Spec's `.memlog.md`,
as doctor's Epics 24, 25 and 32 enumerate theirs (PRD § 31.11). A new epic because Epic 73 carries a different Spec.
**HARD boundaries:** Marshal never re-implements the gate's rules — the dispatch refusal consults the `scripts/` gate as a
process and decides nothing about a flag itself (Charter §6: the hand that builds is never the gate that judges); one tree
and one provider (canopy:AD-11), so the fixture's test double is OpenFeature's `InMemoryProvider` and its integration form a
temporary flagd FILE tree — never Waffle, LaunchDarkly or an environment variable; no installer-owned `SKILL.md`,
`customize.toml` or step file is edited; each story here is itself `flag-exempt:`. **Cross-station relay:** Story 74.2
waits on doctor Story 34.2 (the gate and its `--spec` interface) and is minted `blocked`; the operator flips it, because
the `Deps:` parser is station-local (the doctor 33.1 precedent). Doctor Story 34.5 waits on Story 74.1 here.

## Outcome

Minted 2026-09-28 (night) from `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md` (owner Dream `docs/dreams/feature-flag-governance.md`, `owner: guild`), whose *Who does the work* table gives Marshal three of its seven CAPs: MARSHL-CAP-4, because the testing kit is Marshal's cross-station seam (`spec-pyforge-testing-charter`, `fold-exemption: cross-station-seam`); MARSHL-CAP-3, because dispatch is Marshal's; MARSHL-CAP-6, because `_bmad/custom/` is where Marshal already carries bmad-build-auto's facts (Story 46.7).

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 74` (ledger key `epic-74`: done).
