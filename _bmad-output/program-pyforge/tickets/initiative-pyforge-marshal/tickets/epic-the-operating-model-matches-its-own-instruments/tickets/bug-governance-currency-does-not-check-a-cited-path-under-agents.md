---
id: 9
type: bug
title: "governance currency does not check a cited path under `.agents/`"
parent: epic-the-operating-model-matches-its-own-instruments
covers: [MARSHL-CAP-107]
after: []
refined: true
hitl: false
risk: low
severity: P2
surface: ["scripts/governance_currency_check.py", "tests/scripts/test_governance_currency_check.py", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md", "scripts/.spec-surface-baseline.json"]
---

# governance currency does not check a cited path under `.agents/`

## Description

The governance currency check does not check a path a governed document cites under `.agents/`. A dead path there is not reported, though `AGENTS.md` and the other governed documents cite that folder for team memory, the hooks and the skills.

## Reproduction

Read on branch `pyforge-knowledge-packs` on 2026-12-25: `scripts/governance_currency_check.py` builds `_PATH` from the folder names `docs`, `src`, `recipes`, `_bmad-output`, `.github` and `.claude`. A backticked path that starts with `.agents/` does not match. Not run: the builder shows it red first, with a fixture document that cites a missing file under `.agents/`.

## Cause Hypothesis

The pattern lists the top-level folders by name, and `.agents` was not added when the neutral folder came into use.

## Acceptance Criteria

- **BUG-01 — Missing path:** WHEN a governed document cites a missing path under `.agents/`, the governance currency check shall report the document and the path.
- **BUG-02 — Existing path:** WHEN a governed document cites a path under `.agents/` that exists, the check shall report nothing for that citation.
- **BUG-03 — Regression tests:** WHEN the test suite runs, the new regression tests shall fail without the fix and pass with it.
- **BUG-04 — No-change proof:** IF the reproduction passes on current code, THEN the implementer shall record the proof in the result file without editing this ticket file.

Verify: a governed document that cites a missing path under `.agents/` is reported, shown red first; one that cites an existing path is not

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-the-operating-model-matches-its-own-instruments/epic-the-operating-model-matches-its-own-instruments.md
- dream — docs/dreams/pyforge-marshal.md, 2026-12-25

## Notes

- Dream: `docs/dreams/pyforge-marshal.md`, 2026-12-25. The live documents may hold citations that go red once the pattern reads `.agents/`; each is fixed in the same change.
