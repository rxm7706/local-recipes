# pyforge-atlas — per-epic retrospectives (tracked, durable)

**Tier 2, git-tracked — deliberately not `implementation-artifacts/retros/`.**

The default BMAD home for retros is Tier-3 `implementation-artifacts/`, which is
gitignored. This project is the reason not to use it: its own
`implementation-artifacts/deferred-work.md` is **truncated to 9 of 54 entries**
(collateral of the 2026-07-19 copy failure), and because the directory is
gitignored there is no tracked copy of the other 45. The deferrals were made
honestly; the record of them was lost.

A retrospective of a **shipped** effort is permanent record, in the same class as
the story specs this repo promoted to `planning-artifacts/specs/` on 2026-07-25.
So these land tracked.

## Provenance

Atlas ran through an **in-session agent loop**, not `bmad-loop`, so no
`.bmad-loop/runs/` journals exist. These retros are reconstructed from
**tracked** evidence only:

- `archive/_bmad-output/projects/pyforge-atlas/spec-archive/pyforge-atlas-effort-run-log.md` — per-wave narrative, PR
  numbers, per-story review findings, the 54-deferral index
- `archive/_bmad-output/projects/pyforge-atlas/spec-archive/retro-story-files/` — 20 reconstructed story files with Dev
  Agent Record / Completion Notes / File List / Review Triage Log
- `../archive-v6/epics.md` — intent + acceptance criteria
- merged PRs **#58–#105** and the `main` commit log

Waves map 1:1 to epics: Epic 1 = Wave 0 · 2 = A · 3 = B · 4 = C · 5 = D · 6 = E ·
7 = F · 8 = G · 9 = H.

## Status

| Epic | Wave | Retro |
|---|---|---|
| 1–8 | 0, A–G | this directory, written 2026-07-25 |
| 9 | H | this directory (`epic-9-wave-h-karpathy-wiki.md`), written 2026-08-02, plus the CFE Rule-2 retro — skill v8.78.0→v8.79.0, PR #103. The two are complementary, not duplicative: Rule-2 covers skill/phase-engineering guidance, this directory covers epic execution quality. `sprint-status.yaml` recorded Epic 9's retro `done` on the Rule-2 retro alone before the epic-format one existed — the 11-day gap between them is the currency finding that prompted writing it. |
| 10 | I | this directory (`epic-10-wave-i-post-audit-truth-up.md`), written 2026-08-02 (epic shipped 2026-07-29) |
| 12–19 + canopy ATLAS-CAP-19 slice | post-migration growth window | this directory (`retro-pyforge-atlas-2026-08-26.md`), written 2026-08-26 as one station retro covering 2026-08-02 → 2026-08-26 (chain-currency sweep; the per-epic-retro convention resumes for future epics) |
| 19–23 + Epic 24 at 3 of 4 (pre-rekey 20–25) | the turn-on window | this directory (`retro-pyforge-atlas-2026-09-14.md`), one station retro covering 2026-08-26 → 2026-09-14 (chain-currency sweep); written under the numbering before the 2026-09-17 rekey |
| — | the fleet lint / type gate | this directory (`retro-pyforge-atlas-2026-09-20.md`), what steward Story 66.1's first run found in this station |
| 25–29, 31 | fixes, a new dataset and a second type gate | this directory (`retro-pyforge-atlas-2026-10-15.md`), one station retro covering 2026-09-20 → 2026-10-15 (chain-currency `code→retro`); moved the `epic-N-retrospective` keys for 25–29 and 31 to `done` |
| 30, 32–35, 37, 38 (+ 27.6, 36.1–36.2) | atlas fills its own data, the boards read it | this directory (`retro-pyforge-atlas-2026-10-25.md`), one station retro covering 2026-10-15 → 2026-10-25 (chain-currency `code→retro` and `behind-code`, after marshal Story 103.1's numpy declaration); moved the `epic-N-retrospective` keys for 30, 32–35, 37 and 38 to `done`; 36 stays open on 36.3 |

Epics 1–8 written 2026-07-25, one week after ship (2026-07-18), on the
operator's decision to run rather than waive them. Epics 9–10 written
2026-08-02 to close the gap the dashboard's currency check flagged. The
2026-08-26 station retro closed the next `code→retro` gap (Epics 12–19 and the
ATLAS-CAP-19 first slice) in a single evidence-based document.
