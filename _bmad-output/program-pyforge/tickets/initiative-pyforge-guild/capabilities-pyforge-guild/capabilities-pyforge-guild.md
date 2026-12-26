---
title: "pyforge-guild: the former text of each capability line"
type: companion
parent: initiative-pyforge-guild
created: '2026-12-19'
---

# pyforge-guild: the former text of each capability line

Companion to `initiative-pyforge-guild.md`. Each capability line of the ticket states its intent as one EARS clause;
the line's former text, its intent and its `Success:` clause, is kept here byte for byte under the capability's id
(operator ruling 2026-12-18 (dm), 'Companion file (Recommended)'; guild Story 166.3, spec-pyforge-steward:STEWRD-CAP-200).
A change to a capability's text goes through `bmad-agent-po`, its decision first on the initiative's `.memlog.md`.

## GLDCHR-CAP-1

a constitutional change is auditable. Success: every substantive change lands as a dated **Realization log** entry naming what it superseded and why; the superseded text is quoted, not deleted.

## GLDCHR-CAP-2

the Charter never asserts enforcement that does not exist. Success: each "enforced, not merely asserted" claim names a detector, and that detector fails when the claim is violated.

## GLDCHR-CAP-3

*(Re-based 2026-09-09; the superseded success criterion, quoted per GLDCHR-CAP-1: "`STATIONS` and `GUILD_DREAMS` agree across `bmad_drift_check.py` and `generate.py`" — neither file holds them any more. Doctor Story 6-8 moved the constants into `docs/governance/guild-roster.json` and 6-9 retired the copy, reasoning preserved at `scripts/fleet_scan.py:995-1003`; `generate.py` is gone, with `retired-console-check` existing to fail CI if it returns. The Charter's one capability about keeping constants true was being graded against a comparison that cannot be performed.)* a value the Charter fixes (the eight stations, the `guild` Dreams, the Dream statuses and types) is declared once and read everywhere. Success: `docs/governance/guild-roster.json` is the sole declaration; a hardcoded copy of `stations` / `guild_dreams` / `dream_statuses` / `dream_types` anywhere is a finding on sight. Live readers today: `scripts/fleet_scan.py:1002-1003`, `pyforge.doctor.sources.factory:1295`, `pyforge.doctor.sources.chain:838-852`. **The unguarded mirror recorded here on 2026-09-09 is closed** (doctor Story 21.4, `done` 2026-09-10): `chain.py`'s `_load_constitutive` reads `guild_dreams` through `_load_dream_roster`, and the literal survives only as `_CONSTITUTIVE_FALLBACK`, used with a named warning when the roster is unreadable or empty. The superseded text, quoted per GLDCHR-CAP-1: "**One unguarded mirror is outstanding:** `pyforge.doctor.sources.chain:96` hardcodes `CONSTITUTIVE = frozenset({"pyforge-charter"})` and gates on it at `:634`, while the same module reads statuses, types and stations from the roster; it agrees today by luck, not by construction, and a second `guild` Dream would leave `chain.py` reporting it unowned while `factory.py` and `fleet_scan.py` permit it. A doctor story is minted for the fix (re-point `CONSTITUTIVE` at `guild_dreams` through `_load_dream_roster`) — doctor's verb under §5's outcome/mechanism rule, not a guild edit."

## GLDCHR-CAP-4

every noun does one job, every job has one noun. Success: a new organizational concept either maps to one of the seven or the Lexicon gains an entry — never a synonym smuggled into prose. **Ruling, 2026-09-09:** *an external vocabulary that overlaps the Lexicon is recorded here as a cross-walk and never enters the seven; adopting one of its terms as a Lexicon noun requires a §-level amendment with its own Realization-log entry.* Without that ruling, GLDCHR-CAP-4 read literally would COMPEL the Lexicon to grow to nine or ten to absorb a third-party whitepaper's Frames, Ops and Organizational Memory — none of which is an organizational concept.

## GLDCHR-CAP-5

*(Absorbed 2026-08-08 from `spec-pyforge-genesis`.)* a reader can answer "who are the Smiths, and what does each own?" without reading code. Success: the roster, each station's mandate, motto and craft, and the `owner:` through-line are readable from the Charter alone.

## GLDCHR-CAP-6

*(Absorbed 2026-08-08.)* the frontmatter contract (`type` · `owner` · `status`) and the Dream lifecycle are documented where Dreams live. Success: `docs/dreams/README.md` states the vocabulary, the lifecycle order, and the practice/dream distinction, and matches what the detectors enforce.

## GLDCHR-CAP-7

*(Absorbed 2026-08-08.)* the Charter's own enforcement claims are real. Success: `dream-unowned` fires on a Dream with no station, a station outside the eight, or a `guild` the roster's `guild_dreams` does not name (until 2026-11-25 this clause read "a `guild` that is not this Charter"; §5 as amended 2026-09-14 also admits a gate that judges all eight Smiths); the Guildhall refuses to publish an unattributable row (§7); and `guild_dreams` as declared in `guild-roster.json` matches the Dreams §5 admits (re-based 2026-09-09; the superseded clause, quoted per GLDCHR-CAP-1: "`GUILD_DREAMS` in **both** detectors matches the one Dream §5 names"). **The Guildhall half is UNBACKED as of 2026-09-09** — the console it gated is retired and no successor surface enforces attribution, so §7's central claim is currently an assertion rather than an enforcement, which is what GLDCHR-CAP-2 forbids in GLDCHR-CAP-2's own document. It stays recorded, not quietly dropped, pending the Guildhall-referent amendment (see `open_questions:`).

## GLDCHR-CAP-8

*(Absorbed 2026-08-08.)* the operating model is legible as something installable elsewhere, without that record drifting into the buildable installer the Marshal owns. Success: the Charter's § *Satellite: The Seed* states the master idea, the alignment instrument and the greenfield/brownfield seed, and names the installer as Marshal-owned buildable work rather than describing its verbs; no constitutive document specifies installer behaviour.

## GATCOV-CAP-1

`coverage_gate.py` lives where no station it gates also governs it — under this guild-owned Spec's surface, physically outside every `pyforge.<station>` package (the `scripts/` drivers move with it out of `spec-pyforge-testing-charter`'s surface). Success: no `pyforge.<station>` module is the evaluator of that same station's CI gate; the eight `pyforge-<station>-coverage-gate` pixi tasks and each station's gate job in `pyforge-station-tests.yml` call the new home (until 2026-11-25 this line named `coverage-gates.yml`, which steward Story 117.2 retired); the AD-3/AD-4 import-linter contract that names `pyforge.marshal.coverage_gate` is amended with its reasoning in the same change. *(Ruled: the host is the Guild. `pyforge-gates` — a ninth package with no Smith — was rejected as the `owner: crew` shape.)*

## GATCOV-CAP-2

`coverage_thresholds.toml` cannot be lowered by the station it binds without the judging station's verdict. Success: the thresholds file lives in `docs/governance/` beside `guild-roster.json`, carrying the same "changing this file is a governance act" `$comment`; changing any station's floor is a §5 decision reviewed by someone other than that station. *(Ruled: data-only was **not** sufficient — §6 names *weaken, re-threshold, disable*, and moving only the data protects one of the three — so GATCOV-CAP-2 lands together with GATCOV-CAP-1, never instead of it.)*

## GATCOV-CAP-3

an import-linter contract forbids any `pyforge.<station>` module from evaluating that station's own CI gate. Success: reintroducing this shape fails a test rather than waiting for a future audit. This defect survived because nothing could see it. *(Ruled: yes.)*

## GATCOV-CAP-4

`scripts/coverage_gates_ci.py`'s base normalizer names `refs/remotes/origin/<name>` for a bare branch name (what `GITHUB_BASE_REF` holds) and for `origin/<name>` (what the pixi tasks pass) -- an `origin/<name>` expression such as `origin/main~1` too -- and leaves a sha, a full ref, any other revision expression and a slash-named bare name alone (`release/2026` has `upstream/main`'s shape; CI passes the full ref). Git resolves a short name to a local branch or tag of that name before `refs/remotes/<name>`, so a stray `origin/main` at HEAD emptied the touched-module diff and the gate passed having judged nothing. Success: with a local branch or tag named `origin/main` at HEAD, the driver's touched-module list is the one the remote-tracking ref gives; with none, every list is unchanged; a push event's sha still passes through; no pixi task argument changes, and the station selection of `pyforge-station-tests.yml` (a diff the driver never sees; it lived in `coverage-gates.yml` until steward Story 117.2 retired that workflow) names `refs/remotes/origin/${GITHUB_BASE_REF}` too.

## FTFLAG-CAP-1

Every story spec of `type: feature` minted on or after 2026-09-28 carries one of two things. The first is a `flag:` block: the key (`pyforge.<station>.<capability>`), the provider (the one OpenFeature tree), the default per environment, the scope (`global` in v1), the fallback (the legacy behaviour) and a cleanup date. The second is a `flag-exempt:` value from a closed list in `docs/governance/guild-roster.json`. Success: The roster carries `flag_exemptions` holding exactly `flag-infrastructure`, `docs-only`, `recipe-build`, `planning-ledger-only` and `detector-or-gate`, with a "governance act" `$comment`. The block's shape is documented where `bmad-build` and Marshal read story specs. A machine can identify a post-rule-date `type: feature` spec that carries neither.

Until 2026-12-24 the line read: "Every story spec of `type: feature` minted on or after 2026-09-28 shall carry a `flag:` block or a `flag-exempt:` value from the roster's closed list." It was reworded on that date, after the epic's closure check found it did not describe the tree under BMAD v7 and the operator ruled "All four now"; the initiative's memlog holds the decision.

On 2026-12-24 the operator added a sixth value to the closed list ("Add the value"): `no-new-user-surface`, for a Story that adds nothing a user runs. Doctor Story 89.2 writes it to the roster; its meaning is in `docs/dreams/feature-flag-governance.md`, entry of that date. So the Success above reads six exemptions, not five.

On 2026-12-25 the operator added a seventh value ("New value 'standalone-product'", ruling 58 of `docs/dreams/pyforge-pipeline-workbench.md`): `standalone-product`, for a Story that builds a product that stands alone and is switched by a flag of its own. Doctor Story 89.8 writes it to the roster; its meaning is in `docs/dreams/feature-flag-governance.md`, entry of that date. So the Success above reads seven exemptions.

## FTFLAG-CAP-2

A check in `scripts/`, in the `scripts/coverage_gate.py` shape, reds five cases: a post-rule-date `type: feature` story spec with neither a block nor an exemption; an exemption value not on the closed list; a flag key that is not in the tree, unless a story of the key's owning station retired it; a key in the tree that no code reads; a flag still in the tree 90 days after it went ON in every environment. It warns, and never reds, on stories minted before the rule date. **Retirement.** A story spec retires a flag with `retires-flag: <key>`. The key's owning station is its `pyforge.<station>.` prefix, else the tree's `metadata.owner` while the tree holds the key; the two must agree. Only the owner's declaration retires the key. The gate reds three more cases: a `retires-flag:` declared by a story spec of another station, at any status, when the key's owner is known; it never counts as a retirement; a declared key, gone from the tree, that a tracked file able to act on a flag still names (code, configuration, workflows, site content; not prose, tests or the planning record), whoever declared it; a tree flag whose `metadata.owner` names a station other than its prefix. A retirement declared while the key is still in the tree changes nothing. Out of the gate's sight: a key no `done` spec's block names (it can leave the tree with no declaration), a reader that builds the key from parts, an environment stand-in for a flag, and a reader inside a class the gate never reads. Success: `detectors-ci` runs the gate from the rule date. No `pyforge.<station>` module hosts it, and a meta-test or import-linter contract pins that. A key that a `done` spec's block names leaves the tree with no finding only through its owner's retirement story, once no reader the gate can see names it. *Mechanism stories: Doctor's.*

## FTFLAG-CAP-3

Marshal consults the FTFLAG-CAP-2 gate during dispatch preflight and refuses a story the gate would red, with a named MRS code, before any session starts. MRS-GATE-010 refuses only after the work is done. Success: Dispatching a post-rule-date `type: feature` story that has no flag block exits with the refusal and zero changed paths. A pre-rule-date story dispatches with a warning. The refusal starts the same day FTFLAG-CAP-2 reds in CI. *Stories: Marshal's.*

## FTFLAG-CAP-4

`pyforge-testing-kit` ships a flag fixture and an ON/OFF parametrize helper. The fixture uses OpenFeature's `InMemoryProvider` for unit tests, and a temporary flagd FILE tree for integration tests and for Playwright against a started server. A flagged story's Verification names such a test. For a CLI verb, the OFF case asserts that the verb is listed as disabled and that it refuses with the station's usage code. Success: The kit's own tests exercise both states. The FTFLAG-CAP-2 gate can tell when a story's Verification names no two-state test. *Stories: Marshal's (the kit is Marshal's cross-station seam).*

## FTFLAG-CAP-5

Per-environment overlays make "off in production" a value. Each flag carries its owner, story key, created date, ON-everywhere date and cleanup date in flagd `metadata`. Steward's `.steward/flags.json` folds into the one tree, fixing AD-11's review-blocking shape now. Success: There is one tree with per-environment values, and the FTFLAG-CAP-2 gate reads its metadata, including the 90-day clock. `sprint_ledger_query` evaluates through OpenFeature. *Stories: Steward's.*

## FTFLAG-CAP-6

`_bmad/custom/bmad-spec.toml`, `bmad-build.toml` and `bmad-tea.toml` carry the Architect, Builder and TEA mandates (declare the flag, wrap the logic, test both states) as persistent facts or review layers. No installer-owned `SKILL.md` is edited. Success: A fresh `bmad-build` session on a flagged story names the flag key and the two-state test without being prompted. `bmad-method update` preserves the overrides. *Stories: Marshal's.*

Until 2026-12-24 the line read: "The `_bmad/custom/` overrides `bmad-spec.toml`, `bmad-build.toml` and `bmad-tea.toml` shall carry the Architect, Builder and TEA flag mandates." It was reworded on that date, after the epic's closure check found it did not describe the tree under BMAD v7 and the operator ruled "All four now"; the initiative's memlog holds the decision.

The first paragraph names files of before BMAD v7. Since the move the mandates sit in `bmad-agent-po.toml`, `bmad-agent-dev.toml` and `bmad-tea.toml`, and the session of its Success is one of the developer persona.

## FTFLAG-CAP-7

Doctor inventories each station's existing CAPs whose code is reachable at runtime (portal, REST, MCP tools and CLI verbs) against the tree. A key its owner retired (FTFLAG-CAP-2) reads as retired, named by the retiring story, never as a missing key. Each Smith then mints its own retrofit stories, one flag per CAP, defaulting ON so each flag works as a kill switch. Every pre-rule-date backlog story gains a block or an exemption. Success: The inventory is a checked-in report per station, joined through landed stories only (a later chore citing a CAP range never hides a runtime row; a blocked story never makes an unbuilt capability runtime; each CAP is attributed to the Spec it sits beside). Every `runtime` row names a flag key, or the exempt retrofit story that covers it from its `Parent:` line under the roster's `flag_retrofit_cover_exemptions` (the flag platform's own capability; a capability that is itself a gate). The FTFLAG-CAP-2 warnings on live pre-rule specs reach zero (a done story's capability is retrofitted at the CAP; its spec is never rewritten). No station's exit-code domain changes. An invariant's switch makes the dependent verb refuse, never re-opens the defect. A retrofit key is ON everywhere on mint day, so its Q4 clock runs from that day and the owning station's retirement story is minted with it. *Inventory and the measure: Doctor's. Retrofit stories: each Smith's, minted after the inventory lands (executed 2026-10-26, operator rulings R1–R8).*

## CHNSTN-CAP-1

New work is a dated section in the station Dream, a memlog append and a `CAP-n` on the station Spec, and a Story. A *new* `docs/dreams/*.md` or `specs/spec-*/` folder carries a frontmatter `fold-exemption:` from the closed list `different-owner` · `different-lifecycle` · `cross-station-seam` · `governance`. A dated section *is* a Dream seed (compatible with the 2026-09-12 ruling). Success: `AGENTS.md`, `CLAUDE.md`, and `docs/dreams/README.md` state the rule and the list; the Lexicon amendment is logged in `spec-pyforge-charter`'s memlog.

## CHNSTN-CAP-2

A doctor source that fails any new Dream or Spec folder (against a dated baseline) lacking a valid `fold-exemption:`; wired into `detectors-ci` as a real FAIL, not advisory. Success: An unexempted new folder reds CI; this Spec's own Dream (exemption `governance`) passes.

## CHNSTN-CAP-3

The whole chain is rebased to one current state across all four BMAD phases — analysis, planning, solutioning, implementation — numbered sequentially from 1, no gaps, no legacy ranges. (a) `covers-dreams:` on `spec-pyforge-<s>` for every folded Dream; (b) CAPs re-minted sequentially with provenance for every open *and* shipped Spec (`CAP-n ← spec-old CAP-m, shipped <date>`); (c) old Spec folders become `absorbed` pointers keeping their memlogs; (d) each folded Dream's whole body carried verbatim into a dated section of `pyforge-<s>.md`, and its file moved to `archive/docs/dreams/` with no banner (CHNSTN-CAP-11, 2026-09-29, which superseded the step this line named until 2026-11-25: Dreams archived in place with `Consolidated into` banners); (e) surface manifests merged with scoped baseline stamps; (f) PRD re-derived with FR ← CAP; (g) `epics.md` re-derived with epics and stories renumbered sequentially, story-spec files renamed with their stories, and the ledger regenerated from the Tier-3 feed through a **re-key map** (old key → new key, shipped in the PR) so a `done` row moves as `done`, never as drop+add. Done work keeps its status, not its number. The record survives; derived bodies are disposable (Constraints, precedence). Success: Exactly one Spec folder with an open status per station **plus its declared seams** — a folder that survives the fold carries `fold-exemption: cross-station-seam` (marshal: `spec-pyforge-core`, `spec-pyforge-testing-charter` — the kernel and the testing kit, imported by every other station, regenerated by the foundry as their own leaves); `dream-chain`, `dreams-hygiene`, `spec-surface`, `chain-completeness`, `story-status` green; every prior memlog entry still present.

## CHNSTN-CAP-4

The station Spec's memlog is a per-CAP-range shard set (or a compiled summary the derive reads first); `memlog.py append` routes by CAP. Mandatory before the marshal pilot's fold lands. Success: A marshal re-derive reads less than the whole log; entry count is preserved across the shard.

## CHNSTN-CAP-5

*(amended 2026-10-26: a requirement cites defined CAPs only; the 2026-10-25 "cite the constraint" rulings are reversed — CHAIN-STANDARD §12)* Every requirement in a PRD (`FR-n`, `NFR-n`, or a lettered NFR family `NFR-<L>n`) cites one or more *defined* capabilities — `← CAP-m` against the station Spec's definition lines, or `← spec-<x> CAP-m` against the named Spec's — and nothing else: never a Spec Constraint, a Charter clause, an AD or a decision id. The arrow is traced from the CAP's intent and success, never numbered in sequence. A Spec Constraint reaches code through an AD that names it by its bolded lead; a Constraint that promises a user- or operator-visible guarantee is minted as a CAP through `bmad-spec` with the Constraint as provenance; a HOW-only PRD line is not a requirement and lives in the PRD's Constraints and Guardrails section naming its AD. Each PRD's frontmatter carries `fr-derivation-from: <date>` and the PRD is re-derived as a step of each fold PR, never backfilled later. Doctor `fr-without-cap` (doctor DOCTOR-CAP-92) fails a post-date requirement with no CAP, a non-CAP arrow, a cite that resolves to no definition line, an unhyphenated, malformed or duplicate id and a counted run — on new findings only, against `docs/governance/fr-baseline.json`, which only shrinks. Success: Zero non-CAP arrows and zero post-date requirements without a CAP fleet-wide; the baseline's `projects` map is exactly the pre-rule arrowless population and shrinks as each station's backfill story lands; `fr-without-cap` green on `main`.

## CHNSTN-CAP-6

The eight `spec-pyforge-<s>` read **`ready`** — "the contract binds" — and stay there; `shipped` belongs to CAPs (each reads `(ready <date>)`, then `(shipped <date>)`, or `(retired <date>[: <reason>])`; CHAIN-STANDARD § 4) and stories. *(Corrected 2026-09-16 from `in-progress`: that is a state, not an act, and vocabulary CAP-1/2 already wanted it gone — it retires from the Spec enum at the rebase, 17 → 0.)* Station Dreams then read `specified` by the README's existing rule ("a Spec at `ready` or beyond") and never flip again — no fifth status (the roster's act-based ladder rejected `building` for the same reason it would reject `living`). One README sentence records the consequence; the eight `realized` station Dreams that today carry progress phrases under a terminal label (`status-body-consistency` warns on herald, marshal, mason) are corrected by the same act. Success: No station Spec is terminal; every station Dream reads `specified`; `status-body-consistency` reports zero findings on the eight station Dreams; `dream_statuses` in the roster is unchanged; no Spec in the fleet reads `in-progress`.

Until 2026-12-24 the line read: "Each of the eight `spec-pyforge-<s>` Specs shall read `ready` and stay there, `shipped` belonging to capabilities and stories." It was reworded on that date, after the epic's closure check found it did not describe the tree under BMAD v7 and the operator ruled "All four now"; the initiative's memlog holds the decision.

The first paragraph and its Success describe the station Specs of before BMAD v7. Since the move a station's Spec is its initiative ticket, each of the nine reads `in-progress`, and no check enforces that. The station Dreams that read another status than `specified` are in the row DW-doctor-89-3-3.

## CHNSTN-CAP-7

`spec-foundry-regenerate-not-fold`'s memlog names the eight folded station Specs as B's starting five-fields (its CAP-5, "one starting contract across two git roots") **and names this standard** — Dream-append-first, the exemption list, the seam rule, FR ← CAP — as B's starting discipline, so the shape is evergreen across both roots. Success: The first entry existed before the second station fold (steward) landed. The leftover 2026-09-17 CHNSTN-CAP-7 memlog line on `spec-foundry-regenerate-not-fold` names the six parallel-fold Specs (`spec-pyforge-atlas`, `spec-pyforge-doctor`, `spec-pyforge-herald`, `spec-pyforge-mason`, `spec-pyforge-scribe`, `spec-pyforge-warden`); marshal and steward were already named. All eight starting five-fields are on that memlog.

## CHNSTN-CAP-8

CHNSTN-CAP-3 executed on pyforge-marshal: 58 Spec folders → 1, 55 Dreams → 1 (eight already folded 2026-08-08), CHNSTN-CAP-4 sharding live, CHNSTN-CAP-5 PRD re-derive done. Success: Marshal renders one Dream, one Spec, one PRD, one spine, one `epics.md`; planning detectors green; `fleet-picture` story counts unchanged; CHAIN-STANDARD §7 checklist green.

Until 2026-12-24 the line read: "The marshal fold shall execute CHNSTN-CAP-3 on `pyforge-marshal`: 58 Spec folders to 1, 55 Dreams to 1, sharding live, PRD re-derived." It was reworded on that date, after the epic's closure check found it did not describe the tree under BMAD v7 and the operator ruled "All four now"; the initiative's memlog holds the decision. The first paragraph's "sharding live" left the line with it.

## CHNSTN-CAP-9

`CHAIN-STANDARD.md` (companion) holds the fleet's terms, each defined once (§ 0: A writes every Dream, Frame, Spec and the capability ledger until the flip, and B rebuilds from Dream plus memlog and the re-derived Spec, a Frame being a pointer, not a seed), the hierarchy (one of each per station, plus declared seams, the Guild chain and marshal's declared factory-doc set), the relations (every arrow points up: Dream section → CAP → FR → AD → Story → ledger key → story spec → code), the sequence (four BMAD phases, seven acts, none skipped), one closed status enum per tier and three closed CAP markers (`(ready <date>)`, `(shipped <date>)`, `(retired <date>[: <reason>])`, each taking optional qualifiers after a semicolon), one name-form per concept, one id family per job, and the fold-PR checklist. Composed from the existing rulings — `vocabulary-one-name-one-job` CAP-1..8, the steward spine's station token, the README ladder, AGENTS.md § Dates, the Charter Lexicon — **with their grandfathering removed**, never new vocabulary. The rebase is when grandfathering ends: every story minted through one function (the 53 spelling divergences go), `DW-<STATION>-<n>` as the one deferred-work family (1,338 ids re-key through the fold map), `<STATION>-<n>` as the one rule-id family per station (the 14-prefix long tail retires), memlog types closed at the 13 live ones. Code-cited ids migrate when their module is next touched — a planning artifact never waits on code. Success: The page exists as a companion; each fold PR's §7 checklist is green; detectors read the declared vocabulary source (vocabulary CAP-2), never the page; every rule on the page cites the ruling it comes from; after the last fold, zero topic-word `DW-` families and zero station-local rule-id prefixes remain in planning artifacts.

The paragraph above describes the page as the rebase of 2026-11 left it. On 2026-12-24 (doctor Story 89.3) the page was brought to the tree BMAD v7 holds: it draws the program, its initiatives, their epics and each epic's entries under `_bmad-output/program-pyforge/`; it says that a Story is its entry in `tickets.toml`, with a Story file written only when the entry is pulled and a plan or a result file holding the status; it says that a capability's dated marker is the `marker` field of `docs/foundry/capability-id-map.yaml`; and it names no skill, script or file that the tree lacks, which a test of doctor's holds. No rule of the page changed. Where the tree does not meet a rule, a row records it: DW-doctor-89-3 to DW-doctor-89-3-10, among them that nothing moved a marker from `ready` to `shipped` after the move to BMAD v7, which steward Story 179.1 carries by the operator's ruling "Tool plus check".

## CHNSTN-CAP-10

Any agent keeps one chain per station by three verbs: **lock** (Dream-append-first plus `chain-sprawl-check`; day-to-day after the eight station folds is CHAIN-STANDARD §3 — append → memlog → spec → FR ← CAP → story), **exemption** (a new Dream or Spec folder only when `fold-exemption:` is a value from `guild-roster.json` `fold_exemptions`), and **mop** (a fold PR only as cleanup when unexempted satellites already reached `main` — one station, one PR, `fold/<s>`, CHAIN-STANDARD §7). An unexempted satellite on a PR is rewritten to a dated station-Dream section plus a station Spec CAP and the extra file is dropped. The ritual is harness-neutral: the page is the checklist, not a vendor workflow. Success: A new effort adds a dated Dream section, a CAP, and a Story — not a folder; an unexempted satellite file does not land; a mop PR's §7 checklist is green; archived Dreams and absorbed Specs stay archived/absorbed; the ritual can be run from this Dream + this Spec + CHAIN-STANDARD with no harness-specific store or dispatch path.

## CHNSTN-CAP-11

Everything the fleet retires leaves the live tree for one place, `archive/<original path>`, structure-preserving (the rule `archive/docs/README.md` already states), and nothing is deleted. A folded Dream leaves `docs/dreams/` only when its whole body sits, verbatim, in a dated section of its station Dream, with its headings demoted one level. It then moves with `git mv`, and every path reference is repointed. No `Consolidated into` banner: a Dream is live in `docs/dreams/` or archived under `archive/`. The order is: archived Dreams first; then the absorbed and archived Spec folders, each moving with its memlog and every companion; then `docs/intake/`, which keeps only its README, and `docs/specs/`, whose legacy intake-spec tier retires once its last files are carried into a station chain or archived. `docs/dreams/archive/` and atlas's `spec-archive/` fold in. A doctor check proves a fold complete before its file moves. Supersedes CHAIN-STANDARD §7 item 4 and §10 lesson 44. (Operator ruling 2026-09-29.). Success: CHAIN-STANDARD §7 item 4 requires the verbatim fold and the move, and §11 states the one archive home. After the station fold PRs, no file in `docs/dreams/` reads `status: archived`, and the doctor check finds each archived Dream's paragraphs in its station Dream. `docs/dreams/archive/` and atlas's `spec-archive/` are gone. `docs/intake/` holds only its README. `docs/specs/` is gone, with `CLAUDE.md`'s legacy index, `AGENTS.md`'s Tier 1 row and doctor's `check_spec_indexed` retired in the same PR. The console's Archived column still counts archived Dreams. Every move is a `git mv`.
