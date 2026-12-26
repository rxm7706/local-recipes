---
id: 10
type: bug
title: "docs currency does not check a cited path under `.agents/`"
parent: epic-every-registered-page-is-read-and-the-documentat
covers: [DOCTOR-CAP-84]
after: []
refined: true
hitl: false
risk: low
severity: P2
surface: ["src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/docs_currency.py", "src/shared/packages/pyforge-doctor/tests/unit/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md", "scripts/.spec-surface-baseline.json"]
---

# docs currency does not check a cited path under `.agents/`

## Description

The docs currency source does not check a path a page cites under `.agents/`. A page that cites a file there that no longer exists is not reported, though the same citation under `.claude/` or `docs/` is. Team memory lives under `.agents/` since scribe Epic 46, and the knowledge packs join it.

## Reproduction

Read on branch `pyforge-knowledge-packs` on 2026-12-25: `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/docs_currency.py` builds `_PATH_RE` from the folder names `docs`, `src`, `recipes`, `_bmad-output`, `.github` and `.claude`. A backticked path that starts with `.agents/` does not match, so the source has no path to judge. Not run: the builder shows it red first, with a fixture page that cites a missing file under `.agents/`.

## Cause Hypothesis

The pattern lists the top-level folders by name, and `.agents` was not added when team memory moved there.

## Acceptance Criteria

- **BUG-01 — Missing path:** WHEN a mapped page cites a path under `.agents/` that does not exist, the docs currency source shall report the page and the path.
- **BUG-02 — Existing path:** WHEN a mapped page cites a path under `.agents/` that exists, the docs currency source shall report nothing for that citation.
- **BUG-03 — Regression tests:** WHEN the test suite runs, the new regression tests shall fail without the fix and pass with it.
- **BUG-04 — No-change proof:** IF the reproduction passes on current code, THEN the implementer shall record the proof in the result file without editing this ticket file.

Verify: a page that cites a missing path under `.agents/` is reported, shown red first; a page that cites an existing one is not

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-every-registered-page-is-read-and-the-documentat/epic-every-registered-page-is-read-and-the-documentat.md
- dream — docs/dreams/pyforge-doctor.md, 2026-12-25

## Notes

- Dream: `docs/dreams/pyforge-doctor.md`, 2026-12-25. The live tree may hold citations that go red once the pattern reads `.agents/`; each is fixed in the same change.
