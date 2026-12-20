---
type: epic
title: "Every capability ships behind a flag — the rule, the gate outside every station, and the retrofit inventory (spec-feature-flag-governance CAP-1, CAP-2, CAP-7; CAP-4's gate clause)"
parent: initiative-pyforge-doctor
covers: []
sources: []
companions: []
after: []
status: done
risk: low
---

# Every capability ships behind a flag — the rule, the gate outside every station, and the retrofit inventory (spec-feature-flag-governance FTFLAG-CAP-1, FTFLAG-CAP-2, FTFLAG-CAP-7; FTFLAG-CAP-4's gate clause)

## Description

Minted 2026-09-28 (night) from `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md` (owner Dream
`docs/dreams/feature-flag-governance.md`, **`owner: guild`** — the third instance of the Charter §5 shape, after
coverage-gate-independence and one-chain-per-station). The **outcome** is the Guild's; the **mechanism** is Doctor's under
§5's outcome/mechanism rule — Epic 24's relay, which Epics 25 and 32 followed. Every story below binds to a CAP id on a
Spec that lives in `docs/governance/`, not in this project's `specs/` tree; INV-A does not scan that directory, so these
citations and the Spec's own `.memlog.md` are the only places its stories are enumerated. Doctor mints no CAP and no FR
for them (the Epic 24/25/32 precedent). **Ruled and closed before minting** (Spec memlog 3 and 23; do not re-open): every
capability, blocking; a closed exemption list — `flag-infrastructure`, `docs-only`, `recipe-build`,
`planning-ledger-only`, `detector-or-gate` — plus a retrofit; a post-rule-date `type: feature` story spec is refused and a
pre-rule one warns; `fix`, `chore` and `docs` stories need no flag; a CLI verb whose flag is OFF stays listed and refuses
with its station's usage code; a flag lives 90 days after it is ON everywhere; global flags only; one retrofit flag per
CAP; `detectors-ci` reds and Marshal refuses from the same rule date (2026-09-28). **HARD boundaries:** Charter §6 — the
evaluator and its data ship in `scripts/` and `docs/governance/`, outside every `pyforge.<station>` package, Doctor's
included: Doctor is constitutionally advisory, so a blocking gate cannot live in `pyforge-doctor` either (the
coverage-gate-independence resolution, Story 24.1); one tree, `src/platform/config/flags.json` (canopy:AD-11), never a
second; a flag-OFF check is never a silent green, and gates are exempt (`detector-or-gate`); the gate is one detector
inside `detectors-ci`, never a second PR verdict. **Cross-station relays** (each minted `blocked`; the operator flips it,
because marshal's `Deps:` parser is station-local — the Story 33.1 precedent): Story 34.3 waits on steward Stories 76.1
and 76.2 (Guild DOCTOR-CAP-5: per-environment overlays and the flag metadata); Story 34.5 waits on marshal Story 74.1 (Guild
DOCTOR-CAP-4: the testing kit's flag fixture). Marshal Story 74.2 (Guild DOCTOR-CAP-3, the dispatch refusal) waits on Story 34.2 here.
DOCTOR-CAP-7's retrofit stories are each Smith's, minted after Story 34.4's inventory lands. Every story here is itself
`flag-exempt:` (`flag-infrastructure`, or `detector-or-gate` for a gate).

## Outcome

Minted 2026-09-28 (night) from `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md` (owner Dream `docs/dreams/feature-flag-governance.md`, `owner: guild` — the third instance of the Charter §5 shape, after coverage-gate-independence and one-chain-per-station).

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, section Requirements

## Notes

- Converted from v6 `## Epic 34` (ledger key `epic-34`: done).
