---
type: epic
title: "A frontmatter reader that stops at the fence, not at the first dashes (spec-pyforge-doctor CAP-81)"
parent: initiative-pyforge-doctor
covers: [DOCTOR-CAP-81]
sources: []
companions: []
after: []
status: done
risk: low
---

# A frontmatter reader that stops at the fence, not at the first dashes (spec-pyforge-doctor DOCTOR-CAP-81)

## Description

Minted 2026-09-19 from `spec-pyforge-doctor` DOCTOR-CAP-81, seeded 2026-09-18 (night) in `docs/dreams/pyforge-doctor.md`'s
Realization log (Dream-append-first). `sources/chain.py::_frontmatter_parse` splits a spec on the first `---`
*anywhere in the file* (`text.split("---", 2)`), not on a line-anchored fence. Marshal Story 50.5's tracked spec quotes
a `"---"` fence inside its first deferral's `evidence:`, so the YAML was cut mid-scalar, `yaml.safe_load` still returned
a mapping, and the detector saw one deferral where two exist: the first lost its `location:` (and so its fingerprint,
`fdd6bce25c09` for `3bc3d91bdf95`), the second — severity *high* — was invisible to `deferred-work` and to
`deferred_work_intake.py`, which reported "all 118 already in tracked ledger". Reconciled by hand that night
(DW-FU-50-5 rewritten in full-parse form, DW-FU-50-6 added). The same helper also marks any prose file containing a
`---` horizontal rule as unparseable frontmatter (`if "---" in text: return {}, True`). Every Doctor source that reads
frontmatter through this helper (spec status, deferrals, surface, ownership) inherits the fix. **HARD boundaries:** the
refusal semantics of Story 17-1 / FR-144 stay — an unbounded or non-mapping block is `({}, True)`, never a silent `{}`;
the exit-code domain is untouched; Story 27.4 remains a reserved hole (`rekey-2026-09-18.md`).

## Outcome

Minted 2026-09-19 from `spec-pyforge-doctor` DOCTOR-CAP-81, seeded 2026-09-18 (night) in `docs/dreams/pyforge-doctor.md`'s Realization log (Dream-append-first).

## Requirements

- DOCTOR-CAP-81: a frontmatter reader that stops at the fence, not at the first dashes

## Done when

- Every story of this epic is done and requirements DOCTOR-CAP-81 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, section Requirements

## Notes

- Converted from v6 `## Epic 28` (ledger key `epic-28`: done).
