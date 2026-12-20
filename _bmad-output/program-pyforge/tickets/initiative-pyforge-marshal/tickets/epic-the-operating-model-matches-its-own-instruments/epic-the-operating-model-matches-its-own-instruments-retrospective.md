---
epic: epic-the-operating-model-matches-its-own-instruments
date: '2026-09-07'
---

<!-- from v6 retros/epic-32-retro-2026-09-07.md -->

# Epic 32 — fleet consistency standard

Hand-authored from the session's own record (commits, detector runs, suite output) rather
than generated: this effort was operator-driven end-to-end in one session, so there is no
bmad-loop run journal to summarise. Every figure below is reproducible from the commands
named beside it.

## What shipped

| Story | Capability | Outcome |
|---|---|---|
| 32.1 | MARSHL-CAP-1 standard is 6.12-accurate | `EXEMPLAR-STANDARD.md` 687 → 522 lines |
| 32.2 | MARSHL-CAP-5 declared floor = tested floor | 8 packages to `>=3.14`; `pyforge-atlas-test` added |
| 32.3 | MARSHL-CAP-4 naming is machine-classifiable | 8 reports renamed; marshal's retros out of Tier-3 |
| 32.4 | MARSHL-CAP-3 no artifact the toolchain drops | 8 × `epics-with-stories.md` retired |
| 32.5 | MARSHL-CAP-2 one suite vocabulary | ~300 test files moved; 8 names → 3 |
| 32.6 | MARSHL-CAP-6 governance docs can't rot | `governance-currency` detector |
| 32.7 | testing-charter MARSHL-CAP-4 (amended) | first fleet coverage measurement; CI to all 8 |

## What the effort got right

**The audit-before-delete gate earned itself immediately.** Story 32.4 made "read all eight
files" a precondition, not a formality, because steward's test-tier mandate had been found by
accident inside one of them. The mechanical line-diff then cleared all eight honestly —
herald's file looked 94% novel and turned out to be a verbose rendering of 30 stories its
`epics.md` already carried among 64. Without the audit that would have read as "delete it, we
checked" or "keep it, it looks important." Neither would have been true.

**A green suite gated every move, never the diff.** Five stations' trees moved; each landed
as its own commit behind its own passing suite. That caught the atlas path bug (below) at the
one moment it was cheap.

**Detectors caught what humans missed, twice.** `chain-completeness` refused a `ready` Spec
with no epic — correctly, and before any code moved. `governance-currency`, on its very first
real run, found that `AGENTS.md` pointed at `_bmad-output/projects/local-recipes/`, a project
INV-2 dissolved: an agent following that line looked in a directory that does not exist.
Nobody had noticed in the weeks since.

## What went wrong, and what it teaches

**A blanket transformation was wrong for three of 36 cases.** Moving atlas's tests one level
deeper, every `Path(__file__).parents[N]` was incremented. That is correct only for references
that *escape* the tests tree. Three referenced targets that moved *with* the file, where the
relative depth is unchanged — and a fourth pattern (`MEMBER_DIR.parents[3]`, derived rather
than from `__file__`) had to be left alone entirely. **Lesson: a depth shift is not a global
constant; it applies to references that cross the moved boundary, not to those inside it.**
The suite found all three in one run, which is the argument for the green-suite gate.

**The new detector's first cut was wrong in exactly the way the standard warns about.** It
assumed every backticked `bmad-*` token was a skill and reported `bmad-loop` (the orchestrator
package), `bmad-switch` (a script) and `bmad-groundtruth` (a pixi task) as dead references.
INV-0 records this precise failure — *"a detector's own bugs propagate outward as confident,
wrong numbers"* — and the fix was to derive resolution from the tree (skill, script, task, or
dependency) rather than hand-list exceptions.

**The chain-currency cascade was under-estimated at planning time.** A one-line
`requires-python` change moved three stations' `spec` stage (the memlog dates it, by design),
which put their PRDs out of currency, which required a genuine prd/spine/epics reconcile plus
a frontmatter `updated:` bump each. Then moving test files moved six stations' `code` stage
past their last retro. **Lesson: in this fleet the cost of a change is not the size of the
diff; it is the number of chain stages the diff dates forward.** Worth pricing that in before
committing to a fleet-wide edit, not after.

**A `| tail` pipe masked an exit code twice.** Both times it briefly read as a false green
before being re-checked without the pipe. Cheap to avoid, easy to repeat.

## Deliberate non-goals held

Coverage was **not** re-minted here: it amends `spec-pyforge-testing-charter` TEST-CAP-4, which
already owned it. `EXEMPLAR-STANDARD.md` was **not** deleted despite "replace" being the
operator's first framing — `pixi.toml`'s `dream-chain` detector names it as its `Contract:`
and 33 files reference it, so it was rewritten as this Spec's companion instead. That
correction was surfaced and confirmed before any work began.

## Measurement

The fleet's coverage was measured for the first time (`coverage-baseline-2026-09-07.md`):
station totals **84–98%**. The gate's floors were left at 80/70 rather than seeded downward,
because `coverage_gates_ci.py` already gates only *touched* modules — the ratchet the operator
asked for already existed, in the right place. No grandfathering mechanism was invented and no
floor was fabricated.

## Action items

1. **Mechanise INV-2/INV-3** into `pyforge.doctor.sources` — still measured only by hand-run
   `find`/`grep`. Spec open question; owner undecided between marshal and doctor.
2. **Decide the django/portal `--cov` target.** `package_src()` resolves to
   `pyforge-<station>/src/pyforge/<station>`, so `django-pyforge`'s `mcp_auth.py`,
   `access.py`, `rate_limit.py`, `middleware.py` and `circuits.py` sit outside every coverage
   target by construction. Spec open question.
3. **`bmad-project-context` and the ignore markers.** `AGENTS.md`'s
   `governance-currency:ignore` markers sit inside the managed block, which is replaced on
   refresh. If a refresh drops them the detector goes red — the correct failure direction —
   but whether the skill should preserve them is unresolved.
4. **The Tier-3 retro trap is fleet-wide.** Marshal's four epic retros were found in
   gitignored `implementation-artifacts/`, one worktree teardown from the loss that cost
   warden 13 story specs. The other seven stations were clean, but nothing prevents a
   recurrence — a detector for "retros in Tier-3" would be cheap.

## Acceptance

Epic 32 accepted: MARSHL-CAP-1 through MARSHL-CAP-6 delivered and verified, MARSHL-CAP-4 of the testing charter
amended and measured. Stories 32.1–32.7 `done`.
