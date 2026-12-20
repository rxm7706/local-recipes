---
title: "50.1: Every herald capability's marker and text say what is true"
type: chore
ticket: 1
created: '2026-11-10'
status: done
difficulty: heavy
story: '50.1'
spec: pyforge-herald
surface:
  - _bmad-output/projects/pyforge-herald/planning-artifacts/specs/spec-pyforge-herald/SPEC.md
  - _bmad-output/projects/pyforge-herald/planning-artifacts/specs/spec-pyforge-herald/.memlog.md
  - _bmad-output/projects/pyforge-herald/planning-artifacts/deferred-work-ledger.md
  - _bmad-output/projects/pyforge-herald/planning-artifacts/specs/spec-50-1-every-herald-capability-s-marker-and-text-say-what-is-true.md
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/.memlog.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/research/cutover-readiness-audit-2026-11-10.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/deferred-work-ledger.md
  - docs/dreams/pyforge-herald.md
  - docs/dreams/pyforge-unifying-strategy.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md
warnings: [oversized]
deferred:
  - id: DW-herald-50-1-3
    summary: "48 open rows of herald's deferred-work ledger carry no severity, so a sweep cannot rank them."
    evidence: "The 2026-11-10 cutover readiness audit counted 68 open rows of 113 (1 high, 3 medium, 16 low, 48 unlabelled); Story 50.1's build re-counted the same figures on 2026-11-11. Fix: one `bmad-loop sweep` over herald's ledger, which labels each open row or closes it."
    location: _bmad-output/projects/pyforge-herald/planning-artifacts/deferred-work-ledger.md
    severity: low
  - id: DW-herald-50-1-4
    summary: "CAP-51's success clause that `deck-sync-proof`'s opt-in live run still passes is unproven: Story 25.1 did not re-run the live proof after the Guild-env move, and the only live runs, on 2026-09-19, refused the standalone HTML read-back (DW-FU-23-6-1)."
    evidence: "Story 25.1's spec records the residual risk: the opt-in live run was not re-run there. The two live runs of 2026-09-19 (`sync-proof-2026-09-19.md`) both ended `failed` on the standalone HTML read-back. Fix: once DW-FU-23-6-1 is fixed, the operator runs `HERALD_LIVE_SYNC_PROOF=1 pixi run -e pyforge-herald deck-sync-proof -- --slug pyforge-warden` twice and records both reports; live Design credentials make it operator-owned."
    location: src/shared/packages/pyforge-herald/src/pyforge/herald/sync_all.py
    severity: low
---

<intent-contract>

## Intent

**Problem:** At `82a2b18828` herald's Spec does not describe its code. 19 capability markers read shipped, 37 read
ready and 5 read in-progress (HERALD-CAP-37, HERALD-CAP-38, HERALD-CAP-39, HERALD-CAP-48, HERALD-CAP-49), against a ledger of 152/152 stories done, so 42
markers are stale. HERALD-CAP-44, HERALD-CAP-45, HERALD-CAP-46, HERALD-CAP-49, HERALD-CAP-52, HERALD-CAP-53 and HERALD-CAP-56 describe the retired docsite as live.
HERALD-CAP-38 names a webhook route the code does not serve. HERALD-CAP-6 claims a narration extractor and a video pipeline that are
in no tracked path. HERALD-CAP-11 claims a cost derivation that was never built. Deck counts disagree across HERALD-CAP-4..HERALD-CAP-30, and
four modules over 500 lines (`agent_sdk_transport.py`, `deck_qa.py`, `pptx_pipeline.py`, `pptx_native.py`) are named
by no capability (`_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/research/cutover-readiness-audit-2026-11-10.md`, MUST 1 and MUST 2).

**Approach:** The mint (2026-11-10) logged fourteen `decision` entries on the Spec's memlog, each marked "Story 50.1
renders", carrying the operator's rulings of 2026-11-10 (second addendum, rulings 2 and 4); the mint's review added a
fifteenth on 2026-11-11, which gives HERALD-CAP-44, HERALD-CAP-52, HERALD-CAP-53, HERALD-CAP-56 and HERALD-CAP-61 their shipped markers, so each of the 38
`ready` markers at the mint has an instruction (36 leave `ready`; HERALD-CAP-46 and HERALD-CAP-62 keep it). This story writes one
`change` entry with the shipped-date table, then renders every group in one anchored script re-derive, then writes
the deferred-work rows. No code changes. It is the first build-time writer of the Spec; Story 50.2 is the second and
last.

- **Markers.** A marker reads `(ready <date>)`, `(shipped <date>)` or `(retired <date>[: <reason>])`. A qualifier may
  follow a semicolon: `not met: <clause>, DW-<id>`, `operator act open, DW-<id>`, `superseded by CAP-n`. An existing
  `; amended …` or `; extends …` tail stays. There is no `(unbuilt)` marker.
- **Shipped dates.** Each shipped date is the landing of the last story whose FR/AD line cites the capability (every
  such story is `done`), read from `git log --merges --grep 'Merge pyforge-herald/<key>'` or from the story spec's
  flip to `done`. The table goes in the `change` entry and in this spec's Spec Change Log. The stories of Epics 50
  to 52 that cite HERALD-CAP-43 or HERALD-CAP-61 (Story 51.1 through FR-12.5, Story 51.2) count or mend what the shipped capability
  already does, so they hold no marker at `ready`; only HERALD-CAP-46 (Story 51.1 changes what it does) and HERALD-CAP-62 (Story
  50.3 realizes it) keep `ready`.
- **The groups**, as the memlog decisions state them:
  - HERALD-CAP-20..HERALD-CAP-35, HERALD-CAP-40..HERALD-CAP-43, HERALD-CAP-51, HERALD-CAP-54, HERALD-CAP-55, HERALD-CAP-57, HERALD-CAP-58, HERALD-CAP-60: `(ready …)` becomes
    `(shipped <date>)`. Text is unchanged, unless a success clause is found unproven; then the capability takes
    `; not met: <clause>, DW-<id>` with a new row.
  - HERALD-CAP-37 and HERALD-CAP-48: `(in-progress …)` becomes `(shipped <date>)`.
  - HERALD-CAP-45 and HERALD-CAP-49: `(retired 2026-10-15: carried by HERALD-CAP-61, Story 43.7)`. Intent and success move to the past
    tense and name `pages-build`, `pages-check` and `pages.yml`'s pull-request build as what stands in their place.
  - HERALD-CAP-44, HERALD-CAP-52, HERALD-CAP-53 and HERALD-CAP-56: intent and success are restated to the live end state, as the decision says,
    and `(ready …)` becomes `(shipped <date>; …)`, the existing tail kept (the 2026-11-11 decision).
  - HERALD-CAP-36 and HERALD-CAP-50: `(shipped <date>; not met: a live second run never reports all-unchanged, DW-FU-23-6-1)`.
  - HERALD-CAP-38 (ruling 4): the route is corrected to `/stations/herald/api/v1/webhooks/on-ship` and `/on-pr-close`, and
    success takes the operator-run form: the endpoint, its HMAC check, and the operator task `herald-ship-local`.
    Marker `(shipped <date>)`, with no not-met qualifier.
  - HERALD-CAP-39 (ruling 4): success takes the operator-run form. `herald scheduler run` is one cron-shaped pass that the
    operator runs, or schedules with an optional crontab line. Marker `(shipped <date>)`.
  - HERALD-CAP-61: `(ready 2026-10-14; …)` becomes `(shipped <date>; …existing tail…; not met: /changes/ and /status/runs/
    publish 'input absent', DW-steward-43-6-1)` (the 2026-11-11 decision), and the intent names
    `docs-site/src/lib/herald-pages.ts` and `docs-site/src/lib/agent-surface.ts`.
  - HERALD-CAP-47 and HERALD-CAP-59: `(shipped <date>; operator act open, DW-herald-egm-2026-11-01-1)`.
  - HERALD-CAP-6 (ruling 4): `(retired 2026-11-10: no video was rendered and the extractor is in no tracked path)`. Intent
    and success move to the past tense. The 27 tracked narration extracts and the master script under
    `presentations/*/src/marp/` stay as history.
  - HERALD-CAP-11 (ruling 4): the cost-derivation clause is struck. Cost and the unblock narrative are operator-entered
    fields of `herald progress --update`. The marker stays `(shipped 2026-09-17)`.
  - HERALD-CAP-4, HERALD-CAP-8, HERALD-CAP-10, HERALD-CAP-15, HERALD-CAP-16, HERALD-CAP-23 and HERALD-CAP-30: each deck count is dated to its capability's day. One
    sentence in HERALD-CAP-30 says the live count is whatever `herald deck status` lists (17 directories on 2026-11-10).
  - HERALD-CAP-1, HERALD-CAP-26, HERALD-CAP-41 and HERALD-CAP-57: the intent names the module that realizes the capability
    (`transport/agent_sdk_transport.py`, `deck_qa.py`, `pptx_pipeline.py`, `pptx_native.py`).
- **Deferred-work ledger.** Rows are written by hand, before the Spec cites them:
  - `DW-herald-50-1-3`: new, low, open; this spec's planned deferral (below), written with its `deferred:` entry.
  - `DW-herald-egm-2026-11-01-1` gains one sentence: 'Re-measured 2026-11-10: snapshot 63 rows (3 stuck, 2
    paused-manually) against 75 registry rows (59 live, 9 retired, 7 opt-in-off); doctor Story 58.4 refreshes it once
    at the head of the cutover-readiness branch (operator ruling 2026-11-10).'
  - `DW-21-7-1` gains one sentence: 'Repo copy re-read clean in the 2026-11-10 audit; Design-side read-back pending
    the operator.' It stays open (ruling 7 of the second addendum).
  - The plan reserved `DW-herald-50-1-1` (the uncalled webhook and the uninstalled schedule) and `DW-herald-50-1-2`
    (the HERALD-CAP-6 extractor and the HERALD-CAP-11 cost derivation). Neither is minted, because ruling 4 closed both gaps.

Ledger key: `50-1-every-herald-capability-s-marker-and-text-say-what-is-true`.
Type / Effort / Deps: chore / L / —.

## Boundaries & Constraints

**Always:**
- Memlog first: one `change` entry with the shipped-date table. Then one anchored script render of `SPEC.md`: assert
  each anchor occurs exactly once before replacing it, and assert 62 capability lines in order before and after.
  Then self-validate pass 1 (coherence) and pass 2 (preservation), each logged as a memlog `event`.
- Leave the HERALD-CAP-46 and HERALD-CAP-62 blocks exactly as the mint wrote them (they read `ready` until Stories 51.1 and 50.3
  land; Story 50.2 flips them).
- Keep every CAP id, order, title and provenance arrow. A retired name survives only in a sentence that says retired,
  `until <date>`, replaced or no longer.
- Write the deferred-work rows by hand before the Spec cites them.

**Never:**
- Never hand-edit `SPEC.md` with Edit or Write, and never run a bare `--write-baseline`.
- Never build an unmet clause, never add a kill switch, and never write `(unbuilt)`.
- Never write `sprint-status-ledger.yaml`, the PRD, the spine, the brief or `epics.md` (the mint and Story 50.2 own
  them). Never touch the capability ledger's modes (control-plane, steward Stories 121.3 and 121.7).

## Acceptance Criteria

Each verdict is read from the exit code, never through a pipe.

- **AC1 — The mint ran first.** HERALD-CAP-62 exists, and every new story has its ledger key and its matrix row:
  `grep -c '^- \*\*HERALD-CAP-62 — ' _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md && pixi run -e pyforge-guild story-status-check && pixi run -e pyforge-guild tea-playwright-check`.
  Expected: prints `1`, then exit 0 twice. A failure blocks the story (status `blocked`, condition: mint incomplete);
  it is never fixed by hand-editing `SPEC.md`.
- **AC2 — Every marker is dated, and none reads in-progress.** Every capability line opens with one dated `ready`,
  `shipped` or `retired` marker, and `ready` survives only where a story is open. Expected: exit 0, printing
  `62 [] ['HERALD-CAP-46', 'HERALD-CAP-62']`.

```bash
python3 - <<'EOF'
import re,sys
t=open('_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md').read()
L=re.findall(r'^- \*\*CAP-\d+ — .*$',t,re.M)
bad=[l[:30] for l in L if '(in-progress' in l or not re.search(r'\((shipped|ready|retired) \d{4}-\d{2}-\d{2}[;:)]',l)]
ready=sorted(re.findall(r'^- \*\*(CAP-\d+) — .*\(ready 20',t,re.M))
print(len(L),bad,ready); sys.exit(0 if len(L)==62 and not bad and ready==['HERALD-CAP-46','HERALD-CAP-62'] else 1)
EOF
```

- **AC3 — Each block says its own state.** Retired, not-met, operator-open and restated capabilities say so in
  their own block, with the row that tracks them. HERALD-CAP-11 no longer claims derivation, and HERALD-CAP-38 and HERALD-CAP-39 carry no
  not-met qualifier. Expected: exit 0, printing `[]`.

```bash
python3 - <<'EOF'
import re,sys
t=open('_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md').read()
def blk(n):
    return re.search(r'^- \*\*CAP-%d — .*?(?=^- \*\*CAP-|^## )'%n,t,re.M|re.S).group(0)
need={45:['(retired 2026-10-15'],49:['(retired 2026-10-15'],36:['not met','DW-FU-23-6-1'],50:['not met','DW-FU-23-6-1'],38:['/stations/herald/api/v1/webhooks/on-ship','herald-ship-local'],39:['herald scheduler run','crontab'],61:['not met','DW-steward-43-6-1','herald-pages.ts'],47:['operator act open','DW-herald-egm-2026-11-01-1'],59:['operator act open','DW-herald-egm-2026-11-01-1'],6:['(retired 2026-11-10','no tracked path'],11:['herald progress --update'],1:['agent_sdk_transport.py'],26:['deck_qa.py'],41:['pptx_pipeline.py'],57:['pptx_native.py']}
bad=[(n,w) for n,ws in need.items() for w in ws if w not in blk(n)]
bad+=[(n,w) for n,w in ((11,'bmad-loop journals'),(38,'not met'),(39,'not met')) if w in blk(n)]
print(bad); sys.exit(1 if bad else 0)
EOF
```

- **AC4 — No retired artifact reads as live.** No retired artifact is a present-tense condition in the intent or
  success of HERALD-CAP-44, HERALD-CAP-45, HERALD-CAP-46, HERALD-CAP-49, HERALD-CAP-52, HERALD-CAP-53 or HERALD-CAP-56. Expected: exit 0, printing `[]`. Today it
  lists HERALD-CAP-44, HERALD-CAP-45, HERALD-CAP-49, HERALD-CAP-52, HERALD-CAP-53 and HERALD-CAP-56; the mint already cleared HERALD-CAP-46.

```bash
python3 - <<'EOF'
import re,sys
t=open('_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md').read()
names=['dashboard.yml','docsite-check.yml','docsite/build.py','site-check','site-verify','site-serve','pages_second_host','with the flag OFF the host inputs','With the flag OFF the host inputs']
ok=re.compile(r'retired|until 20\d\d|no longer|does not exist|replaced')
bad=[]
for n in (44,45,46,49,52,53,56):
    b=re.search(r'^- \*\*CAP-%d — .*?(?=^- \*\*CAP-|^## )'%n,t,re.M|re.S).group(0)
    for line in b.split('\n')[1:]:
        for s in re.split(r'(?<=[.;])\s+',line):
            hit=[x for x in names if x in s]
            if hit and not ok.search(s): bad.append((n,hit,s[:70]))
print(bad); sys.exit(1 if bad else 0)
EOF
```

- **AC5 — The wrong route and the OFF sentence are gone.**
  `git grep -nF -e '/api/herald/webhooks/on-ship' -e 'the flag OFF the host inputs' -- _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md`.
  Expected: exit 1 (no match).
- **AC6 — Every cited row exists.** Every deferred-work id a capability marker cites has a row in herald's or
  steward's tracked ledger. Expected: exit 0, and the second list is `[]`.

```bash
python3 - <<'EOF'
import re,sys
t=open('_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md').read()
rows=set(re.findall(r'^#{2,3} (DW-[\w-]+)',open('_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/deferred-work-ledger.md').read()+open('_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/deferred-work-ledger.md').read(),re.M))
cited=set(re.findall(r'DW-[A-Za-z0-9][\w-]*\d',' '.join(re.findall(r'^- \*\*CAP-\d+ — .*$',t,re.M))))
missing=sorted(cited-rows)
print(sorted(cited),missing); sys.exit(1 if missing or not cited else 0)
EOF
```

- **AC7 — The new row and the two appends are in the ledger.**
  `grep -c '^### DW-herald-50-1-3:' …/deferred-work-ledger.md; grep -c 'Re-measured 2026-11-10' …/deferred-work-ledger.md; grep -c 'Repo copy re-read clean in the 2026-11-10 audit' …/deferred-work-ledger.md; pixi run -e pyforge-guild deferred-work-check`
  (`…` is `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald`). Expected: prints `1`, `1` and `1`, and the
  detector exits 0.
- **AC8 — The story touched only its files.**
  `git diff --name-only "$STORY_BASE"..HEAD | sort -u`, where `STORY_BASE` is the commit this story's session
  started from. Expected: exactly four paths: `SPEC.md`, `.memlog.md`, `deferred-work-ledger.md` and this story
  spec. `git diff "$STORY_BASE"..HEAD -- …/SPEC.md` shows no edit inside the HERALD-CAP-46 or HERALD-CAP-62 blocks.
- **AC9 — The chain detectors hold.**
  `pixi run -e pyforge-guild chain-completeness-check && pixi run -e pyforge-guild status-body-consistency-check`.
  Expected: exit 0.

</intent-contract>

## Binding

- Capabilities: spec-pyforge-herald HERALD-CAP-1, HERALD-CAP-4, HERALD-CAP-6, HERALD-CAP-8, HERALD-CAP-10, HERALD-CAP-11, HERALD-CAP-15, HERALD-CAP-16 and HERALD-CAP-20..HERALD-CAP-61
  (markers and text only). No CAP is minted, and no FR or AD moves.
- Dream: `docs/dreams/pyforge-herald.md`, Realization log, the 2026-11-10 (cutover readiness) entry. Rulings:
  `docs/dreams/pyforge-unifying-strategy.md`, the three 2026-11-10 entries; for this story, the second addendum's
  rulings 2 (markers) and 4 (HERALD-CAP-6, HERALD-CAP-11, HERALD-CAP-38, HERALD-CAP-39).
- Epic 50. Ledger key `50-1-every-herald-capability-s-marker-and-text-say-what-is-true`.
- Cross-station: steward:S-120.3 amends CHAIN-STANDARD § 4 to the marker grammar this story writes. Steward:S-121.3
  and steward:S-121.7 set HERALD-CAP-6's capability-ledger mode to `retire`. This story leaves both to them.
- Findings closed: audit MUST 1, MUST 2; SHOULD: Spec vs code (HERALD-CAP-11 cost, HERALD-CAP-6 extractor, deck counts); SHOULD:
  chain (Spec behind its memlog).
- Integration: `capability-ledger-check` exit 0 is judged at steward:S-121.7 (regenerated after every Spec sweep),
  not here; until then new ids read `unclassified` by design. The chain-currency sweep is not this story's check;
  Story 50.2 re-stamps the chain.

## Spec Change Log

- 2026-11-10: minted (backlog) from the station Dream's 2026-11-10 (cutover readiness) entry and the operator's
  rulings of 2026-11-10 ("Accept all, run mint"). Ruling 4 replaced the plan's not-met forms for HERALD-CAP-6, HERALD-CAP-11,
  HERALD-CAP-38 and HERALD-CAP-39 with retire, strike and the operator-run form. The plan's rows `DW-herald-50-1-1` and
  `DW-herald-50-1-2` are therefore not minted.
- 2026-11-11: the mint's review found that the fourteen decisions left HERALD-CAP-44, HERALD-CAP-52, HERALD-CAP-53, HERALD-CAP-56 and HERALD-CAP-61 with
  no instruction to leave `ready`, so a render that followed them would fail AC2. A fifteenth `decision` entry on the
  Spec's memlog gives each a shipped marker; the groups above, the epics.md Story 50.1 block and its reconciliation
  section now say fifteen. AC2 is unchanged.
- 2026-11-11 (build): the Spec's memlog gained one `change` entry with the shipped-date table, then one anchored
  script render (`render_50_1.py`) and the two self-validate events. Each date is the landing of the last story
  before Epic 50 whose FR/AD line cites the capability (a pre-fold id read through its provenance arrow; 'on',
  'extending', 'fix under', 'binds' and 'bound' citations count; Story 47.1's text-only range dates nothing), from
  the latest `Merge pyforge-herald/<key> into main` merge, else the story spec's flip to `done`:

  | Capability | Shipped | Dated by | Source |
  |---|---|---|---|
  | HERALD-CAP-20, HERALD-CAP-21 | 2026-09-20 | 21.4 | flip `5e70a51cc1` |
  | HERALD-CAP-22 | 2026-09-20 | 23.3 (binds lockstep HERALD-CAP-3) | flip `5e70a51cc1` |
  | HERALD-CAP-23 | 2026-09-18 | 21.10 | flip `f603915b4b` |
  | HERALD-CAP-24 | 2026-09-18 | 21.11 | flip `97354c1e50` |
  | HERALD-CAP-25 | 2026-09-16 | 21.12 | flip `91e94bb1f9` |
  | HERALD-CAP-26, HERALD-CAP-27, HERALD-CAP-28 | 2026-09-10 | 19.3 | flip `0be78eee8a` |
  | HERALD-CAP-29 | 2026-09-18 | 23.1 | merge `1dd017bc21` |
  | HERALD-CAP-30 | 2026-09-18 | 23.2 | merge `489a2d2d19` |
  | HERALD-CAP-31, HERALD-CAP-36 | 2026-10-08 | 23.6 (second landing) | merge `a09b5667c5` |
  | HERALD-CAP-32 | 2026-09-17 | 21.3 (carries its absorbed AC; no FR/AD line cites it) | flip `1113e6eceb` |
  | HERALD-CAP-33 | 2026-09-20 | 23.3 | flip `5e70a51cc1` |
  | HERALD-CAP-34 | 2026-09-20 | 23.4 | flip `5e70a51cc1` |
  | HERALD-CAP-35 | 2026-10-15 | 43.2 | flip `97b83c3d6b` |
  | HERALD-CAP-37 | 2026-08-24 | 13.3 | flip `538c7b5652` |
  | HERALD-CAP-38 | 2026-10-11 | 36.1, 19.2 | merges `ededb88c09`, `ba613abab3` |
  | HERALD-CAP-39 | 2026-10-11 | 19.2 | merge `ba613abab3` |
  | HERALD-CAP-40, HERALD-CAP-41 | 2026-09-10 | 19.4 | flip `eac72dfb53` |
  | HERALD-CAP-42 | 2026-08-22 | 15.2 | flip `edf4470ad2` |
  | HERALD-CAP-43, HERALD-CAP-47 | 2026-10-14 | 39.1 | merge `9f79909980` |
  | HERALD-CAP-44 | 2026-10-15 | 43.1, 43.5 | merge `ffeecc36cf`, flip `97b83c3d6b` |
  | HERALD-CAP-48 | 2026-09-18 | 24.1 | merge `fb2e983f96` |
  | HERALD-CAP-50 | 2026-09-18 | 24.3 | merge `709c47bf2f` |
  | HERALD-CAP-51 | 2026-09-20 | 25.1 | flip `4d0776b4d2` |
  | HERALD-CAP-52 | 2026-10-14 | 41.1, 44.1 | merge `afdd7622c3`, flip `2a53695f5a` |
  | HERALD-CAP-53, HERALD-CAP-55 | 2026-10-15 | 43.2 | flip `97b83c3d6b` |
  | HERALD-CAP-54 | 2026-10-11 | 38.1 | merge `e0b8ceae0c` |
  | HERALD-CAP-56 | 2026-10-15 | 42.3 | flip `97b83c3d6b` |
  | HERALD-CAP-57 | 2026-10-08 | 32.3 | merge `e93ba7bf34` |
  | HERALD-CAP-58 | 2026-10-15 | 42.1 | flip `97b83c3d6b` |
  | HERALD-CAP-59, HERALD-CAP-60 | 2026-11-01 | 42.4 | flip `bd154aaa17` |
  | HERALD-CAP-61 | 2026-10-16 | 45.1 | merge `9637751e73` |

  Retired: HERALD-CAP-6 2026-11-10; HERALD-CAP-45 and HERALD-CAP-49 2026-10-15. HERALD-CAP-46 and HERALD-CAP-62 stay `ready`. One shipped-group
  success clause was found unproven: HERALD-CAP-51's "`deck-sync-proof`'s opt-in live run still passes" (Story 25.1 did not
  re-run it; the only live runs, 2026-09-19, refused the standalone HTML read-back), so HERALD-CAP-51 takes
  `; not met: deck-sync-proof's opt-in live run has never passed, DW-herald-50-1-4`, and `DW-herald-50-1-4` joins
  `DW-herald-50-1-3` in the ledger and in this spec's `deferred:` frontmatter.

## Planned deferral (written at build)

The row below is not in the deferred-work ledger yet. This story writes it to
`planning-artifacts/deferred-work-ledger.md`, before its Spec render, and adds it to this spec's `deferred:` frontmatter in the same change,
because `deferred-work-check` refuses a frontmatter deferral with no tracked twin. Station deferred-work rows are
written at build, never at mint.

- **`DW-herald-50-1-3`** (low, open; location `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/deferred-work-ledger.md`): 48 open rows of herald's deferred-work ledger carry no severity, so a sweep cannot rank them. The 2026-11-10 cutover readiness audit counted 68 open rows of 113 (1 high, 3 medium, 16 low, 48 unlabelled). Fix: one `bmad-loop sweep` over herald's ledger, which labels each open row or closes it.

## Criteria from v6 epics.md (Story 50.1)

As a reader who rebuilds herald from its Spec,
I want every capability marker and body to say what the code and the ledger show today,
So that a shipped capability reads shipped, a retired one says what stands in its place, and an unmet clause names the row that tracks it.

**Type:** chore • **Effort:** L • **Deps:** — • **FR/AD:** no FR or AD moves; the text and markers of spec-pyforge-herald HERALD-CAP-1, HERALD-CAP-4, HERALD-CAP-6, HERALD-CAP-8, HERALD-CAP-10, HERALD-CAP-11, HERALD-CAP-15, HERALD-CAP-16 and HERALD-CAP-20..HERALD-CAP-61 (the fifteen memlog decisions marked "Story 50.1 renders": fourteen of 2026-11-10 and the mint review's one of 2026-11-11, which gives HERALD-CAP-44, HERALD-CAP-52, HERALD-CAP-53, HERALD-CAP-56 and HERALD-CAP-61 their shipped markers); CHAIN-STANDARD § 3 step 7 and § 4 • Dream 2026-11-10 (cutover readiness) • operator rulings 2026-11-10 (second addendum, rulings 2 and 4: HERALD-CAP-6 retires, HERALD-CAP-11's cost-derivation clause is struck, HERALD-CAP-38 and HERALD-CAP-39 take the operator-run form)
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `planning-artifacts/specs/spec-pyforge-herald/SPEC.md` (one anchored script render of the memlog's fifteen "Story 50.1 renders" decisions; the HERALD-CAP-46 and HERALD-CAP-62 blocks stay as the mint wrote them); `.memlog.md` (one `change` entry carrying the shipped-date table, then the two self-validate events); `planning-artifacts/deferred-work-ledger.md` (`DW-herald-50-1-3` added; one dated sentence appended to `DW-herald-egm-2026-11-01-1` and one to `DW-21-7-1`, which stays open); its own story spec (`DW-herald-50-1-3` in its `deferred:` frontmatter)
**Spec:** `planning-artifacts/specs/spec-50-1-every-herald-capability-s-marker-and-text-say-what-is-true.md`
**Given** at `82a2b18828` 19 markers read shipped, 37 ready and 5 in-progress against a ledger of 152/152 stories done, and HERALD-CAP-44, HERALD-CAP-45, HERALD-CAP-46, HERALD-CAP-49, HERALD-CAP-52, HERALD-CAP-53 and HERALD-CAP-56 describe the retired docsite as live
**When** the story renders the memlog's fifteen "Story 50.1 renders" decisions in one re-derive, each shipped date read from the landing of the last story before Epic 50 whose FR/AD line cites the capability
**Then** 62 capability lines each open with one dated `ready`, `shipped` or `retired` marker; none reads `in-progress`; `ready` survives on HERALD-CAP-46 and HERALD-CAP-62 only; HERALD-CAP-6 reads retired, HERALD-CAP-45 and HERALD-CAP-49 read retired and carried by HERALD-CAP-61; HERALD-CAP-44, HERALD-CAP-52, HERALD-CAP-53, HERALD-CAP-56 and HERALD-CAP-61 read shipped; HERALD-CAP-36, HERALD-CAP-50 and HERALD-CAP-61 name their unmet clause and its row; HERALD-CAP-47 and HERALD-CAP-59 name the open operator act; HERALD-CAP-38 and HERALD-CAP-39 read the operator-run form and HERALD-CAP-11 the hand-entered cost
**And** no retired artifact is a present-tense condition in HERALD-CAP-44, HERALD-CAP-45, HERALD-CAP-46, HERALD-CAP-49, HERALD-CAP-52, HERALD-CAP-53 or HERALD-CAP-56; every deferred-work id a marker cites has a tracked row; `chain-completeness`, `status-body-consistency` and `deferred-work-check` exit 0
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by herald Story 75.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `HERALD-CAP-20`, `HERALD-CAP-21`, `HERALD-CAP-22`, `HERALD-CAP-23`, `HERALD-CAP-24`, `HERALD-CAP-25`, `HERALD-CAP-26`, `HERALD-CAP-27`, `HERALD-CAP-28`, `HERALD-CAP-29`, `HERALD-CAP-30`, `HERALD-CAP-31`, `HERALD-CAP-32`, `HERALD-CAP-33`, `HERALD-CAP-34`, `HERALD-CAP-35`, `HERALD-CAP-36`, `HERALD-CAP-37`, `HERALD-CAP-38`, `HERALD-CAP-39`, `HERALD-CAP-40`, `HERALD-CAP-41`, `HERALD-CAP-42`, `HERALD-CAP-43`, `HERALD-CAP-44`, `HERALD-CAP-45`, `HERALD-CAP-46`, `HERALD-CAP-47`, `HERALD-CAP-48`, `HERALD-CAP-49`, `HERALD-CAP-50`, `HERALD-CAP-51`, `HERALD-CAP-52`, `HERALD-CAP-53`, `HERALD-CAP-54`, `HERALD-CAP-55`, `HERALD-CAP-56`, `HERALD-CAP-57`, `HERALD-CAP-58`, `HERALD-CAP-59`, `HERALD-CAP-60` and `HERALD-CAP-61`. Restored on the evidence of `archive-v6/epics.md` line 2359, the archived Story's `**FR/AD:**` field, which reads: no FR or AD moves; the text and markers of spec-pyforge-herald CAP-1, CAP-4, CAP-6, CAP-8, CAP-10, CAP-11, CAP-15, CAP-16 and CAP-20..CAP-61 (the fifteen memlog decisions marked "Story 50.1 renders": fourteen of 2026-11-10 and ... The line names `CAP-20..CAP-61`, a range the conversion collapsed to `HERALD-CAP-20`.
