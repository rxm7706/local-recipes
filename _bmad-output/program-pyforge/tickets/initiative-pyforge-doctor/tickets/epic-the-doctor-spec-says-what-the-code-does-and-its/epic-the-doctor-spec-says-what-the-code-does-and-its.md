---
type: epic
title: "The doctor Spec says what the code does, and its public contract is written once (spec-pyforge-doctor CAP-96..CAP-99; decisions D1 and D4)"
parent: initiative-pyforge-doctor
covers: [DOCTOR-CAP-94, DOCTOR-CAP-95, DOCTOR-CAP-96, DOCTOR-CAP-97, DOCTOR-CAP-98, DOCTOR-CAP-99, DOCTOR-CAP-100, DOCTOR-CAP-26, DOCTOR-CAP-27, DOCTOR-CAP-30, DOCTOR-CAP-31, DOCTOR-CAP-32, DOCTOR-CAP-33, DOCTOR-CAP-35, DOCTOR-CAP-37, DOCTOR-CAP-38, DOCTOR-CAP-39, DOCTOR-CAP-40, DOCTOR-CAP-41, DOCTOR-CAP-44, DOCTOR-CAP-45, DOCTOR-CAP-46, DOCTOR-CAP-47, DOCTOR-CAP-48, DOCTOR-CAP-49, DOCTOR-CAP-50, DOCTOR-CAP-51, DOCTOR-CAP-52, DOCTOR-CAP-53, DOCTOR-CAP-54, DOCTOR-CAP-55, DOCTOR-CAP-56, DOCTOR-CAP-58, DOCTOR-CAP-60, DOCTOR-CAP-61, DOCTOR-CAP-63, DOCTOR-CAP-64, DOCTOR-CAP-65, DOCTOR-CAP-66, DOCTOR-CAP-67, DOCTOR-CAP-68, DOCTOR-CAP-70, DOCTOR-REQ-29, DOCTOR-REQ-30, DOCTOR-REQ-31, DOCTOR-REQ-28]
sources: []
companions: []
after: []
status: done
risk: low
---

# The doctor Spec says what the code does, and its public contract is written once (spec-pyforge-doctor DOCTOR-CAP-96..DOCTOR-CAP-99; decisions D1 and D4)

## Description

Minted 2026-11-10 from the station Dream's entry of the same date and the operator's rulings of 2026-11-10. The Spec trails the code: 40 capabilities carry an in-progress, draft or missing marker and 17 a stale ready one against 172 of 172 stories done, the read-only rule contradicts `doctor flags kill-switch`, three verbs are named against five, and three sources, the MCP tools and the public contract have no capability. Story 57.1 makes the markers and text say what the code does (decision D4; the closed one-time campaigns retire by ruling), Story 57.2 writes the public contract once with a meta-test that reds what it lacks (decision D1), and Story 57.3 closes doctor's chain of this change.
**HARD boundaries:**
- Marker grammar is CHAIN-STANDARD section 4 as steward Story 120.3 amends it: `(ready <date>)`, `(shipped <date>)`, `(retired <date>[: <reason>])`, semicolon qualifiers; no `(unbuilt)` token.
- the initiative ticket changes only through the memlog and one re-derive per story (the anchored script render, both self-validate passes logged); its frontmatter stays `status: ready`.
- `doctor flags kill-switch` stays Doctor's one actuator; no code changes in Story 57.1.

## Outcome

Minted 2026-11-10 from the station Dream's entry of the same date and the operator's rulings of 2026-11-10.

## Requirements

- DOCTOR-CAP-94: a change under a rebuilding capability's frozen paths is named
- DOCTOR-CAP-95: every ledger row is true to its capability, its Spec and its expiry
- DOCTOR-CAP-96: `doctor flags kill-switch` is Doctor's one actuator
- DOCTOR-CAP-97: Doctor's public contract is written once, and the package-local half is the oracle
- DOCTOR-CAP-98: the platform's policy suite is judged by Doctor, not by the platform
- DOCTOR-CAP-99: a config key set at two paths of the central BMAD config is named before a render halts on it
- DOCTOR-CAP-100: a chain write off the writer is named
- DOCTOR-CAP-26: The deferred-work sweep shall select tracked entries that carry no `verified:` line or a `verified:` date past a staleness threshold, batched per project.
- DOCTOR-CAP-27: The sweep shall deprioritize entries whose named path has had zero commits since their last verified date.
- DOCTOR-CAP-30: The sweep's selector and verifier shall read any project's source tree, not only the owning project's.
- DOCTOR-CAP-31: The sweep shall surface near-duplicate entries across projects' ledgers as one defect-class group.
- DOCTOR-CAP-32: `fleet_picture.py`'s ATTENTION block shall show the percentage of tracked entries verified within N days, per project.
- DOCTOR-CAP-33: DOCTOR-CAP-10 shall carry the intent and success of the backlog-intake capability that the follow-on Spec `spec-backlog-intake-check` retired on 2026-08-21.
- DOCTOR-CAP-35: A review pass that defers something shall produce an entry whose id follows the owning station's own convention.
- DOCTOR-CAP-37: Doctor's deferred-work gate shall fail only on new entries, the backlog of its blind period being baselined (closed campaign).
- DOCTOR-CAP-38: Doctor's parser shall read every legacy Tier-3 deferral shape, so entries older than DOCTOR-CAP-35 are not skipped (closed campaign).
- DOCTOR-CAP-39: Doctor's promotion of old backlog entries shall mint no second id scheme beside the one DOCTOR-CAP-35 standardized (closed campaign).
- DOCTOR-CAP-40: Doctor's `--fix` mode shall promote legacy backlog entries to the tracked ledger by DOCTOR-CAP-38 and DOCTOR-CAP-39, refusing a duplicate id or summary (closed campaign).
- DOCTOR-CAP-41: After a `--fix` run, Doctor shall re-stamp `scripts/.deferred-work-baseline.json`, so promoted entries are never re-flagged (closed campaign).
- DOCTOR-CAP-44: WHEN a `loop/pyforge-<slug>` branch is N or more commits behind `origin/main`, `fleet_picture.py`'s ATTENTION block shall name it.
- DOCTOR-CAP-45: Doctor's deferred-work coverage check shall compare content as well as id, so a Tier-3 entry tracked under another id is not flagged missing.
- DOCTOR-CAP-46: Doctor's `--fix` promotion shall exclude an already-tracked orphan without aborting its batch, and parse an all-bullet field block whole.
- DOCTOR-CAP-47: Doctor's promotion pipeline shall cover entries that carry a `DW-*` id in Tier-3 but have no tracked twin, using that id verbatim.
- DOCTOR-CAP-48: The repository's documentation shall state each fact useful to an operator once under `docs/`, with `AGENTS.md`, `CLAUDE.md`, `README.md` and `SKILL.md` pointing at it.
- DOCTOR-CAP-49: The docs consolidation shall move each unique operational step of the marshal and package guides into existing tutorial, how-to or explanation files (closed campaign).
- DOCTOR-CAP-50: Doctor shall keep no intake-spec tier (retired 2026-10-10: the tier is gone, with its index and its check).
- DOCTOR-CAP-51: Intake shall route by `docs/intake/README.md` and mint no Dream YAML onto gist dumps (closed campaign).
- DOCTOR-CAP-52: Each inbound link to the five planning files that moved shall resolve (retired, campaign closed).
- DOCTOR-CAP-53: The repository shall track no `docs/dashboard/kedro-viz/`, the board being published as the workflow artifact `kedro-viz-export` (retired 2026-10-15).
- DOCTOR-CAP-54: A new Doctor source shall flag a leftover-shelf file that is neither on the MAP, nor intake-routed, nor archived, nor a named exception, warn-only.
- DOCTOR-CAP-55: Doctor's catalog shall answer, for one document, catalogued and specced, catalogued but unbuilt, or new (closed campaign).
- DOCTOR-CAP-56: The fleet's reference table of what done and clean means shall hold no stale or wrong row (closed campaign).
- DOCTOR-CAP-58: Doctor shall report an unspecced Dream quietly in the report an operator checks every landing pass, without a separate `dream-chain` run.
- DOCTOR-CAP-60: Every authoritative source that describes what Doctor is and what Herald owns shall agree with itself (closed campaign).
- DOCTOR-CAP-61: Doctor's documentation work shall correct the four confirmed decay findings in `README.md` and `CLAUDE.md` (closed campaign).
- DOCTOR-CAP-63: Doctor's documentation work shall adopt a Diátaxis-adapted information architecture for the general-facing documentation layer, excluding the BMAD spec-driven tier.
- DOCTOR-CAP-64: The general-facing docs layer shall give a discoverable Tutorials path and a discoverable How-to-Guides path.
- DOCTOR-CAP-65: `README.md`, `CLAUDE.md` and `AGENTS.md` shall point into the reorganized general-docs structure instead of duplicating it (closed campaign).
- DOCTOR-CAP-66: Every commented-out `pixi.toml` candidate shall carry exactly one of five dispositions: blocked, archived, stale, ready or unexamined (closed campaign).
- DOCTOR-CAP-67: Every active dependency below its conda-forge latest shall carry a disposition naming the exact upstream package and spec read off a resolved build (closed campaign).
- DOCTOR-CAP-68: Every active dependency not resolved from conda-forge shall carry a disposition cross-referenced against the owning recipe's status (closed campaign).
- DOCTOR-CAP-70: Every active dependency without a `[Conda-Forge Packaging] <name>` tracking item on the project board shall carry a visibility-gap disposition (closed campaign).
- DOCTOR-REQ-29 (FR-29): Doctor's kill switch, its one actuator, shall let an operator disable one flag. ← DOCTOR-CAP-96
- DOCTOR-REQ-30 (FR-30): Doctor shall own the verdict on the platform policy suite, failing on a failing manifest-only suite. ← DOCTOR-CAP-98
- DOCTOR-REQ-31 (FR-31): Doctor shall warn of a central BMAD config key set at two paths, naming both paths. ← DOCTOR-CAP-99
- DOCTOR-REQ-28 (FR-28): Doctor's suite shall fail when the code has an entry that `contract.md`, Doctor's one public-contract companion file, lacks. ← DOCTOR-CAP-97

## Done when

- Every story of this epic is done and requirements DOCTOR-CAP-94, DOCTOR-CAP-95, DOCTOR-CAP-96, DOCTOR-CAP-97, DOCTOR-CAP-98, DOCTOR-CAP-99, DOCTOR-CAP-100 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, section Requirements

## Notes

- Decision: 2026-12-19 (doctor Story 84.2, `tickets.py status` `undeclared_after`): Story 57.2 waits on Stories 56.1, 56.2, 56.3, 56.4, 56.5; Story 57.3 waits on Stories 56.1, 56.2, 56.3, 56.4, 56.5, so this Epic waits on Epic 56 in the initiative's `tickets.toml`, with `needs` naming the Stories. No id changes. Decision: 2026-12-19 (doctor Story 84.2, `tickets.py status` `order_conflict` and operator ruling (dr)): Epics 57 and 58 are done and wait on each other through single Stories (57.3 on 58.1 and 58.2; 58.4 on 57.1, 57.2 and 57.3), and no Story waits on itself. The wait that closes the loop, Story 57.3 on Stories 58.1 and 58.2, leaves the machine-read `after` and stays as a note on its entry; Epic 58 keeps its declared wait on Epic 57 and the archive copy keeps the Deps. No id changes.
- Decision: 2026-12-26 — canonical alignment: the requirement lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.
