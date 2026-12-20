---
title: "48.4: One memlog event reconciles every atlas path this effort moved"
type: chore
ticket: 4
created: '2026-11-10'
status: done
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
difficulty: medium
story: '48.4'
spec: pyforge-atlas
surface:
  - _bmad-output/projects/pyforge-atlas/planning-artifacts/specs/spec-pyforge-atlas/SPEC.md
  - _bmad-output/projects/pyforge-atlas/planning-artifacts/specs/spec-pyforge-atlas/.memlog.md
  - _bmad-output/projects/pyforge-atlas/planning-artifacts/specs/spec-48-4-one-memlog-event-reconciles-every-atlas-path-this-effort-moved.md
  - _bmad-output/projects/pyforge-atlas/planning-artifacts/briefs/brief-pyforge-atlas-2026-07-25/brief.md
  - _bmad-output/projects/pyforge-atlas/planning-artifacts/prds/prd-pyforge-atlas-2026-07-17/prd.md
  - _bmad-output/projects/pyforge-atlas/planning-artifacts/architecture/architecture-pyforge-atlas-2026-07-17/ARCHITECTURE-SPINE.md
  - _bmad-output/projects/pyforge-atlas/planning-artifacts/epics.md
  - _bmad-output/projects/pyforge-atlas/planning-artifacts/retros/retro-pyforge-atlas-2026-11-*.md
  - _bmad-output/projects/pyforge-atlas/planning-artifacts/implementation-readiness-report-2026-11-*.md
  - docs/dreams/pyforge-atlas.md
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/.memlog.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md
  - scripts/.spec-surface-baseline.json
  - .claude/memory/feedback/a-scoped-spec-surface-stamp-scripts-spec-surface-check-py-wr.md
  - docs/dreams/pyforge-atlas.md
  - scripts/fleet_scan.py
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-atlas-public-contract-is-written-and-held-to/tickets/story-atlas-s-public-contract-is-written-beside-the-sp-plan.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-atlas-public-contract-is-written-and-held-to/tickets/story-the-catalog-and-gate-companions-name-every-datas-plan.md
  - docs/dreams/pyforge-unifying-strategy.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** Chain mechanics, no Spec or code defect of its own. Six stories (46.1, 47.1, 47.2, 48.1, 48.2, 48.3) of this unit change files in the Spec's `surface:`; `spec-surface` reads a move as reconciled only when the owning Spec's memlog names the path in full. Parallel appends to one memlog tail conflict on every merge and a union merge leaves two `updated:` keys, so one story writes one event after the others are on the branch. And ATLAS-CAP-73, minted `(ready 2026-11-10)` at the mint and built by Stories 47.1 and 47.2 in this PR, must read shipped when the chain closes: ruling 6 of the second addendum flips the markers of capabilities this PR builds at each station's closing Story, and this is atlas's.

**Approach:**
- **ATLAS-CAP-73 flips first (ruling 6).** Once Stories 47.1 and 47.2 are both `done`, append one memlog `change` entry (`uv run _bmad/scripts/memlog.py append --workspace _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas --type change --text "ATLAS-CAP-73 ... (ready 2026-11-10) becomes (shipped <date>) ..."`) that flips ATLAS-CAP-73's marker from `(ready 2026-11-10)` to `(shipped <date>)`, the date the later of Stories 47.1 and 47.2 reached `done`, read from its story spec's Auto Run Result (never guessed); the provenance notes after the date stay. Render it into `SPEC.md` through the anchored script render the operator approved for this PR (ruling 7 of the second addendum: a python3 script that asserts each anchor occurs exactly once before it replaces it), then run the bmad-spec self-validation twice and log each pass as a memlog event (`Self-validate pass 1/2 after script render …`, `… pass 2/2 …`). The diff of `SPEC.md` holds the ATLAS-CAP-73 heading line and the `updated:` stamp, nothing else.
- **One reconcile event.** `python _bmad/scripts/memlog.py append --workspace _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas --type event --text "Surface reconcile 2026-11-10 (Stories 46.1, 47.1, 47.2, 48.1, 48.2, 48.3): <every path, full and repo-relative, space-separated>"`, the list taken from `git diff --name-only $(git merge-base origin/main HEAD) HEAD -- src/shared/packages/pyforge-atlas _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/deferred-work-ledger.md`. A line that groups files by directory or names basenames reconciles nothing.
- **Co-governors.** `pyforge-steward/spec-pyforge-unifying-strategy` holds every atlas path (both manifests, AGENTS.md, src and every test, the 14 views files among them) and `pyforge-marshal/spec-pyforge-core` holds the atlas `src` paths (the 7 views modules, `query_plane_boot.py` and `dashboard/identity_gist.py` among them). Each needs the same paths named in its own memlog before its scoped stamp takes; those memlogs are steward's and marshal's, the baseline is doctor's (Story 58.4), and this story hands them the list. The atlas Spec's `surface-drift-exclude:` leaves the member manifests and six marked test modules to the unifying-strategy Spec alone, so the atlas event may name them without harm and the unifying-strategy event must.
- **Chain close.** After the last memlog append (the reconcile event follows the flip and its two passes), re-stamp `updated:` on the atlas brief, PRD, spine and `epics.md`, each with one dated `Currency reconciliation` line, on its own day; write `retros/retro-pyforge-atlas-<date>.md` through `bmad-retrospective`, dated on or after the last commit that touched `src/shared/packages/pyforge-atlas/pyproject.toml`; write a fresh `implementation-readiness-report-<date>.md` through the bmad readiness check (the newest, 2026-08-10, passed its 90-day shelf life on 2026-11-08); add one closing line `- **<date> (cutover readiness, closed)** — …` at the end of `docs/dreams/pyforge-atlas.md` § Realization log, after the 2026-11-10 (cutover readiness) entry, naming ATLAS-CAP-73 shipped.
- A stamp is valid only until the next edit in the surface: nothing of this unit lands after it.

Ledger key: `48-4-one-memlog-event-reconciles-every-atlas-path-this-effort-moved`.
Type / Effort / Deps: chore / M / S-41.2, S-46.1, S-47.1, S-47.2, S-48.1, S-48.2, S-48.3.

### Living CAP citations

- `spec-pyforge-atlas` ATLAS-CAP-73 (its marker only: ready → shipped, ruling 6 of the second addendum); otherwise chain mechanics (CHAIN-STANDARD § 3 step 7) over `spec-pyforge-atlas`'s `surface:`; no FR

## Acceptance Criteria

Each command runs from the worktree root; read every verdict from its exit code, never through a pipe.

- **AC1 — The memlog names, in full, every path under the package and the deferred-work ledger that differs from main.** Expected: exit 0; prints the path count (about 90, the 14 deleted views files among them) and [].

  ```bash
  python3 -c 'import subprocess,sys;base=subprocess.run(['"'"'git'"'"','"'"'merge-base'"'"','"'"'origin/main'"'"','"'"'HEAD'"'"'],capture_output=True,text=True).stdout.strip();paths=subprocess.run(['"'"'git'"'"','"'"'diff'"'"','"'"'--name-only'"'"',base,'"'"'HEAD'"'"','"'"'--'"'"','"'"'src/shared/packages/pyforge-atlas'"'"','"'"'_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/deferred-work-ledger.md'"'"'],capture_output=True,text=True).stdout.split();m=open('"'"'_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/.memlog.md'"'"').read();bad=[p for p in paths if p not in m];print(len(paths),bad);sys.exit(1 if bad or not paths else 0)'
  ```

- **AC2 — The memlog keeps one `updated:` key and its fidelity check passes.** Expected: exit 0.

  ```bash
  test "$(grep -c '^updated:' _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/.memlog.md)" -eq 1 && pixi run -e pyforge-guild memlog-fidelity-check
  ```

- **AC3 — The Spec and the tree agree about the retired runtime.** Expected: exit 0 (Story 48.3 deletes `views/`, ruling 6 of the second addendum; Story 46.1 renders ATLAS-CAP-44..ATLAS-CAP-47 retired).

  ```bash
  test ! -e src/shared/packages/pyforge-atlas/src/pyforge/atlas/views && grep -q '(retired 2026-09-09' _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md
  ```

- **AC4 — no unreconciled drift row names pyforge-atlas/spec-pyforge-atlas (the closer's memlog names every changed path; doctor 58.4 stamps).** Expected: prints 0, exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild python -m pyforge.doctor.sources spec-surface --json > "${TMPDIR:-/tmp}/ss.json"; python3 -c "import json,sys;d=json.load(open(sys.argv[1]));rows=d if isinstance(d,list) else (d.get('findings') or d.get('rows') or []);n=[r for r in rows if r.get('check') in ('drift','drift-presumed') and sys.argv[2] in json.dumps(r)];print(len(n));sys.exit(1 if n else 0)" "${TMPDIR:-/tmp}/ss.json" pyforge-atlas/spec-pyforge-atlas
  ```

- **AC5 — the atlas retro is dated on or after the last package-manifest commit.** Expected: prints two dates, the retro's not earlier; exit 0.

  ```bash
  python3 -c "import glob,re,subprocess,sys;f=sorted(glob.glob('_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/retros/retro-pyforge-atlas-2026-1*.md'));d=re.search(r'\d{4}-\d{2}-\d{2}',f[-1]).group(0) if f else '';c=subprocess.run(['git','log','-1','--format=%cs','--','src/shared/packages/pyforge-atlas/pyproject.toml'],capture_output=True,text=True).stdout.strip();print(d,c);sys.exit(0 if d and d>=c else 1)"
  ```

- **AC6 — atlas's readiness gate is fresh.** Expected: lists one file or more.

  ```bash
  ls _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/implementation-readiness-report-2026-1*.md
  ```

- **AC7 — docs/dreams/pyforge-atlas.md records the close.** Expected: prints 1 or more.

  ```bash
  grep -c 'cutover readiness, closed' docs/dreams/pyforge-atlas.md
  ```

- **AC8 — atlas's chain is current: no feeds finding and no shelf finding, read from the exit code.** Expected: exit 0 (1 is a finding, 2 could not run; never through a pipe).

  ```bash
  pixi run --frozen -e pyforge-guild chain-currency-sweep-check -- --project pyforge-atlas
  ```

- **AC9 — ATLAS-CAP-73 reads shipped, and the memlog carries the `change` entry that flipped it (ruling 6).** Expected: prints True, exit 0; then the grep exits 0.

  ```bash
  python3 -c 'import re,sys;s=open('"'"'_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md'"'"').read();l=re.search(r'"'"'(?m)^- \*\*ATLAS-CAP-73 — .*$'"'"',s).group(0);ok='"'"'(shipped 2026-1'"'"' in l and '"'"'(ready '"'"' not in l;print(ok);sys.exit(0 if ok else 1)' && grep -qE '^- \(change\) .*ATLAS-CAP-73.*\(shipped 2026-1' _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/.memlog.md
  ```

## Boundaries & Constraints

**Always:**
- Name every path in full; write exactly one reconcile event.
- Re-stamp the chain after the last memlog append, on the same day.
- Flip ATLAS-CAP-73 through a memlog `change` entry and the anchored script render, both self-validate passes logged.

**Never:**
- Never group paths by directory or basename; never write a second `updated:` key.
- Never stamp a Spec this change did not touch.
- Never hand-edit `SPEC.md`; never flip ATLAS-CAP-73 before Stories 47.1 and 47.2 are both `done`, and never touch another capability's marker (Stories 46.1 and 46.2 own those).

</intent-contract>

## Binding

- Parent: `spec-pyforge-atlas` ATLAS-CAP-73 (its marker only: ready → shipped, ruling 6 of the second addendum); otherwise chain mechanics (CHAIN-STANDARD § 3 step 7) over `spec-pyforge-atlas`'s `surface:`; no FR.
- Dream: `docs/dreams/pyforge-atlas.md` § *Realization log*, the 2026-11-10 (cutover readiness) entry; the operator's rulings of 2026-11-10 in `docs/dreams/pyforge-unifying-strategy.md` § Realization log (the entry of that date and its two addenda).
- Epic: Epic 48, minted 2026-11-10 with this story.
- Ledger key: `48-4-one-memlog-event-reconciles-every-atlas-path-this-effort-moved`.
- Deps: S-41.2, S-46.1, S-47.1, S-47.2, S-48.1, S-48.2, S-48.3.
- Cross-station deps: steward:S-121.7 (the capability ledger regenerated from the swept Specs).
- Followed by: doctor:S-58.4 (the branch's baselines and the scoped stamps; it depends on this story, not the reverse).
- Flag: none (`type: chore`: planning artifacts only, no runtime path; spec-feature-flag-governance Q1).
- Surface: `marshal-policy.toml` `[epic_surfaces]."48"`, narrowed by this spec's `surface:`.
- Minted 2026-11-10 in the atlas mint of the one cutover-readiness PR (branch `cutover-readiness-2026-11-10`); built in the same PR.

## Verification

**Commands:**
- `pixi run -e pyforge-atlas kedro-catalog-check` — expected: exit 0.

**Run before the push:** the acceptance commands above, each read from its exit code.

## Auto Run Result

Status: backlog (minted 2026-11-10).

Build 2026-11-12 (wave BUILD-10; the status moves at the ledger close, not here):
- **ATLAS-CAP-73 flip (ruling 6).** Memlog first: one `change` entry, `(ready 2026-11-10)` becomes `(shipped 2026-11-11)`,
  the provenance notes after the date kept. Neither 47.1's nor 47.2's Auto Run Result carries a done date (each key
  moves at the ledger close), so the date is read from each build commit with `git log -1 --format=%cs`, the rule the
  scribe and mason closers of this PR used: 47.1 `d063699879` and 47.2 `7554595df4`, both 2026-11-11. The success
  command exits 0 (21 passed) before the flip. Then the anchored script render of `SPEC.md` (two anchors, each
  asserted once; a check-only run and a dry-run copy first, the file byte-identical to the dry run; a second run
  refuses): the diff is the `updated:` line (now `"2026-11-12"`, its prior comment kept after `Prior "2026-11-10":`)
  and ATLAS-CAP-73's heading, nothing else. Then both self-validate passes, logged as `event` entries (73 headings before
  and after, only ATLAS-CAP-73's changed; `pyforge.steward.cutover_ledger.marker` reads `('shipped', '2026-11-11')`;
  `capability-ledger-check` exits 0; undoing the two replacements gives the prior file byte for byte).
- **One reconcile event.** `Surface reconcile 2026-11-12 (…)` names the 58 paths `git diff --name-only` lists between
  the merge base `82a2b18828` and HEAD `7b6286bd7b` under the package and the deferred-work ledger (14 deleted), each
  in full, and `contract.md` on the integrator ruling of 2026-11-12 (spec-124-5). It carries the day it was written,
  2026-11-12, where the Approach's template reads 2026-11-10 (the mint's day); `spec_surface_check.py` reads paths,
  not the date. The co-governors' lists: `pyforge-steward/spec-pyforge-unifying-strategy` takes all 57 package paths,
  `pyforge-marshal/spec-pyforge-core` the 9 under `src/shared/packages/pyforge-atlas/src/` (`views/` × 7,
  `query_plane_boot.py`, `dashboard/identity_gist.py`); both are handed over in the event text for their closers.
- **Chain close, after the last memlog append, on 2026-11-12.** The brief, PRD, spine and `epics.md` each move
  `updated:` to `"2026-11-12"` (prior comment kept) and gain one `## Currency reconciliation — 2026-11-12 (Story 48.4)`
  section of one paragraph. `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/retros/retro-pyforge-atlas-2026-11-12.md` was written through `bmad-retrospective`
  (headless; machine verdict `rejected` because the built keys are not `done` in the feed yet; ten findings, five
  proposed actions). `implementation-readiness-report-2026-11-12.md` was written through `bmad-sprint-planning`'s
  readiness gate (headless, readiness only: gate PASS). `docs/dreams/pyforge-atlas.md` § Realization log gains the
  `(cutover readiness, closed)` line after the 2026-11-10 entry.
- **Commands.** AC1 prints `58 []`, exit 0. AC2 exits 0, but its `pixi run` has no `--frozen`, and on this branch's
  moved path-dependency manifests it rewrote `pixi.lock` (herald, mason and scribe source hashes); the file was put
  back from `HEAD` at once (no git write) and the check re-run with `--frozen`, exit 0; `pixi.lock` is unchanged. AC3
  exit 0. AC4 prints 0, exit 0 (before the event it printed 10 `drift-presumed` rows, every one a listed path). AC5
  prints `2026-11-12 2026-11-11`, exit 0. AC6 lists the new report. AC7 prints 1. AC8 exits 0 (`pyforge-atlas:
  current`; before this story it reported code→retro feeds, the 2026-08-10 gate's shelf and the spine behind code).
  AC9 prints True and the grep exits 0. Verification: `pixi run --frozen -e pyforge-atlas kedro-catalog-check` exits 0
  (70 passed); `pyforge-atlas-test` exits 0 (2928 passed, 17 skipped; 57 passed, 1 skipped) and
  `pyforge-atlas-live-test` exits 0 (368, 164, 103 passed). `chain-completeness-check`, `dream-chain-check`,
  `dreams-hygiene-check`, `deferred-work-check`, `ledger-regression-check`, `story-status-check`, `ad-citation-check`
  and `fr-without-cap-check` exit 0; `memlog-fidelity-check` exits 0.

## Planned deferral (written at build)

The rows below are not in the deferred-work ledger and not in this spec's frontmatter (`deferred-work-check` reds a
frontmatter row with no tracked ledger twin); this story's files do not include
`_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/deferred-work-ledger.md`, so the change's ledger close writes
them.

- **`DW-atlas-47-1-1`** and **`DW-atlas-41-2-1`**: the two rows Stories 47.1 and 41.2 hand to "the atlas station
  closer", verbatim from their § Planned deferral (written at build). `DW-atlas-47-1-1` is open;
  `DW-atlas-41-2-1` is written resolved: the flip `assert dups["pyforge-atlas"] == []` is in
  `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_one_chain_fr_arrows.py:179`.
- **`DW-atlas-48-4-1`** (low; owner atlas; location
  `src/shared/packages/pyforge-atlas/tests/meta/test_catalog_contract.py`): `_gate_problems` (lines 268-273) checks a
  `gate-contract.md` table row only for its task existing in the feature it names, so a row for a task that runs no
  pytest over the package passes (the `kedro-test` alias row today; a `viz` row passes too, reproduced 2026-11-12 with
  the module's helpers). Fix: refuse a table row whose task is not a derived gate, or move the alias row out of the
  table (spec-pyforge-atlas:ATLAS-CAP-73, the other direction of its success). Retro 2026-11-12 finding 7.
- **`DW-atlas-48-4-2`** (low; owner atlas; location `src/shared/packages/pyforge-atlas/src/pyforge/atlas/`): the one
  member-root rule has four resolvers, `query_plane_boot._member_root` (line 81) and `dashboard/identity_gist._member_root`
  (line 204, the same body, Story 48.2), `dashboard/data.default_data_root` (line 127) and `admission._resolve_base`
  (line 328). Fix: fold them into one helper in the next story that touches one (spec-pyforge-atlas:ATLAS-CAP-69). Retro
  2026-11-12 finding 9.

## Spec Change Log

- 2026-11-10: minted from the station Dream's entry of 2026-11-10 (cutover readiness) under the operator's rulings of 2026-11-10 ("Accept all", "Retire both", "Accept all, run mint"). Acceptance adjusted by the rulings: the retired-runtime check no longer carries the stopped-48.3 branch (ruling 6).

- 2026-11-10 (review of the mint): re-scoped to apply ruling 6 of the second addendum (markers of capabilities this PR builds flip to shipped at the station's closing Story): the story now flips ATLAS-CAP-73 to `(shipped <date>)` by a memlog `change` entry and the anchored script render after Stories 47.1 and 47.2 are done, before the reconcile event and the re-stamp; `SPEC.md` joins `surface:`; AC9 checks the marker. doctor:S-58.4 moves from cross-station deps to `Followed by:` (58.4 lists this story among its own deps). The closing Dream line goes at the end of § Realization log.

- 2026-11-10 (second review of the mint): the Problem counts six stories that change files in the Spec's `surface:` (46.1, 47.1, 47.2, 48.1, 48.2, 48.3), the six the reconcile event already names.

- 2026-11-11 (third review of the mint): AC4 writes and reads `"${TMPDIR:-/tmp}/ss.json"`, so it runs where `TMPDIR` is unset (it exited 1 there whatever the drift state); Deps take the `S-<epic>.<num>` grammar doctor's forward-dependency detector parses (every dep is an earlier epic or this one, so the key stays `backlog`).

## Review Triage Log

- (none yet)

## Criteria from v6 epics.md (Story 48.4)

As the spec-surface detector, and the operator who reads atlas's chain at the end of the change,
I want one memlog event that names, in full, every atlas path this effort moved, and the atlas chain re-stamped after it,
So that the surface reads reconciled, no two stories conflict on the memlog's tail, and the chain reads current.

**Type:** chore • **Effort:** M • **Deps:** S-41.2, S-46.1, S-47.1, S-47.2, S-48.1, S-48.2, S-48.3 • **FR/AD:** spec-pyforge-atlas ATLAS-CAP-73 (its marker only: ready → shipped, ruling 6 of the second addendum); otherwise chain mechanics (CHAIN-STANDARD § 3 step 7; spec-pyforge-atlas `surface:`); no FR
**Flag:** none (`type: chore`)
**Surface:** `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md` (ATLAS-CAP-73's marker, through the anchored script render); `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/.memlog.md` (ATLAS-CAP-73's `change` entry and its two self-validate events, then one `Surface reconcile` event); the brief, the PRD, the spine and `epics.md` (`updated:` and one dated `Currency reconciliation` line each); `retros/retro-pyforge-atlas-<date>.md` (new, through `bmad-retrospective`); `implementation-readiness-report-<date>.md` (new); `docs/dreams/pyforge-atlas.md` (one closing line at the end of § Realization log)
**Spec:** `planning-artifacts/specs/spec-48-4-one-memlog-event-reconciles-every-atlas-path-this-effort-moved.md`
**Given** six stories of the unit (46.1, 47.1, 47.2, 48.1, 48.2, 48.3) change files in the Spec's `surface:`, and parallel appends to one memlog tail conflict on every merge
**When** every other story of the unit is on the branch and the capability ledger is regenerated (steward Story 121.7)
**Then** ATLAS-CAP-73 reads `(shipped <date>)`, the date the later of Stories 47.1 and 47.2 reached done, through a logged `change` entry and render; one event names every changed path under the package and the deferred-work ledger in full, the memlog keeps one `updated:` key, the Spec and the tree agree that `views/` is gone, the retro and a fresh readiness report exist, and the Dream records the close
**And** `spec-surface` shows no unreconciled atlas drift row and `chain-currency-sweep-check -- --project pyforge-atlas` exits 0
**Status:** done
