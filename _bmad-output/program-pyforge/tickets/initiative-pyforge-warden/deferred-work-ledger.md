---
doc_type: deferred-work-ledger
project: pyforge-warden
date: 2026-07-29
status: promoted-verbatim
---

# pyforge-warden — deferred-work ledger (TRACKED)

**Promoted verbatim from Tier-3 on 2026-07-29 to make it durable.**

`implementation-artifacts/deferred-work.md` is **gitignored**: it does not survive a
clone or a bmad-loop worktree teardown, and this repo has already lost data that way
(pyforge-atlas's live ledger is still truncated to 11 of 64 entries, collateral of the
2026-07-19 copy failure). Until today this project had **no tracked ledger at all**, so
its entire deferred-work record — 62 KB — existed only in
scratch space. Found by `scripts/deferred_work_check.py`.

**This is a COPY, not a curation.** Bodies are unedited; nothing has been given a
resolution, re-severitied, or reconciled against what has since shipped. Treat entry
*status* fields as of their authoring date, not as current. The one intentional edit is
id renaming, below.

Durability first; curation is owned follow-up work.

## Curation — 2026-11-10

Story 25.4 (warden Epic 25, the cutover readiness plan of 2026-11-10) curated this ledger. The rows were re-read on 2026-11-11 against branch `cutover-readiness-2026-11-10` at `72f3e3158f`. The paragraphs above describe the 2026-07-29 promotion and stay as its record.

- Every row open at the start of the pass, 55 of 70, was re-read against the tree and gained one `verified: 2026-11-11 — <still-open|done> — <evidence>` line that cites a path:line, or a command with its exit code. Where a row's span runs on past a `## Deferred from:` heading, the new line sits at the end of the span, after the 2026-09-02 mechanical line, so that it is the row's latest; such a line names its row's id.
- Four rows closed with `status: done 2026-11-11` and their evidence: DW-BMAD-LOOP-1, DW-5-1-2, DW-OM-2026-08-24 and DW-FRR-9-3. The other 51 stay open.
- Every open row carries a `severity:` and an `owner:`. Forty legacy rows had no severity, and most rows had no owner. The owner is `warden` unless the fix belongs to another station: `marshal` for the bmad-loop harness rows (DW-BMAD-LOOP-1, DW-CROSS-CUTTING-1) and `steward` for the CI lane (DW-5-2-5). DW-warden-16-3's `medium (unverified)` reads `medium` after its re-read.
- No row's id, `summary:` or `location:` changed: the intake fingerprint is `harvest_fingerprint(summary, location)` (src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:3875), and `deferred_work_intake.py --fix` was not run.
- Eleven rows were added at the end, DW-warden-cutover-2026-11-10-1 to DW-warden-cutover-2026-11-10-11, from the cutover readiness audit (`_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/research/cutover-readiness-audit-2026-11-10.md`). Six of them close on the operator's rulings of 2026-11-10; five stay open.
- Path shorthand in the 2026-11-11 lines: a bare module name (`currency.py:510`) and `data/...` are under `src/shared/packages/pyforge-warden/src/pyforge/warden/`; `pyforge-warden/...` and `django-warden/...` are under `src/shared/packages/`; `bmad_loop/...` is in the `pyforge-guild` environment's site-packages; every other path is from the repo root.

## Ids renamed on promotion

- `DW-1` → **`DW-FU-6-3`** (story `6-3-currency-axis-producer-gate-flags`) — bmad-loop emits a bare
  `DW-<n>` per run, which collides with the next damped story; renamed on promotion.
- `DW-2` → **`DW-FU-5-1`** (story `5-1-actionable-diagnostics-safe-by-default-posture`) — bmad-loop emits a bare
  `DW-<n>` per run, which collides with the next damped story; renamed on promotion.

---

# Deferred Work

## DW-1-1-1 — The loop's exact `[verify]` command (`pixi run -e python-deptry-osv-scanner python-deptry-osv-sc…

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-spine-pypi-engine/tickets/story-frozen-contract-verdict-lattice-projection-safet-plan.md`
  summary: The loop's exact `[verify]` command (`pixi run -e python-deptry-osv-scanner python-deptry-osv-scanner-test`, unfrozen) fails environmentally in every bmad-loop worktree — pixi-build-python 0.8.3 panics (`tools.rs:461` byte-index underflow) when the build `workDirectory` exceeds ~250 chars (run-worktree roots are ~162 chars), and behind it any successful unfrozen re-solve in a worktree rewrites `pixi.lock` with worktree-absolute paths for the gitignored `file://…/build_artifacts` channel (toxic to commit via the loop's `git add -A` squash-merge); switch `.bmad-loop/policy.toml` `[verify]` to `pixi run --frozen -e python-deptry-osv-scanner python-deptry-osv-scanner-test` (or export `PIXI_FROZEN=true` in the engine env / shorten the runs-dir path / pin pixi-build-python past the underflow), and note the related risk that a stale pixi build cache can resolve the package to non-worktree sources, so the verify gate should always run `--frozen` from the worktree root.
  evidence: Reproduced at baseline (before this story's changes) and re-confirmed after — the unfrozen solve dies with "the build backend (pixi-build-python) exited prematurely" during the `python-deptry-osv-scanner` env solve, while `pixi run --frozen -e python-deptry-osv-scanner python-deptry-osv-scanner-test` passes the identical suite (111 passed at implementation, all green at review patch close); a controlled experiment showed the same package solves at a 149-char root and panics at 162 (path-length-driven), and the `detached-environments = true` + `build_artifacts` symlink workaround made the exact unfrozen command pass 111/111 before both tracked files were reverted to keep the story diff clean.

  status: done 2026-07-30

  verified: 2026-07-30 — ALREADY RESOLVED, by the fix this entry itself prescribed. `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/marshal-policy.toml` now declares `verify_commands = ["pixi run --frozen -e pyforge-warden pyforge-warden-test"]` — the `--frozen` switch the entry recommended, so the unfrozen re-solve that rewrote `pixi.lock` with worktree-absolute paths can no longer occur on this station's gate.

  verified: 2026-09-02 — done — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/projects/python-deptry-osv-scanner/implementation-artifacts/spec-1-1-frozen-contract-verdict-lattice-projection-safety.md); ledger status mapped to done; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-BMAD-LOOP-1 — `scm.isolation = \"worktree\"` + `cleanup.trim_artifacts = true` silently lose any dev/review-se…

- source_spec: `docs/specs/bmad-loop-adoption.md`
  summary: "`scm.isolation = \"worktree\"` + `cleanup.trim_artifacts = true` silently lose any dev/review-session update to a gitignored `implementation-artifacts/` file (`tickets.toml`, `deferred-work.md`, a newly-authored `spec-{story-key}.md`) once the run's worktree is torn down after a successful merge. `scm.worktree_seed` copies these files INTO a fresh worktree at start, but nothing copies the worktree's updated copies back OUT before cleanup deletes it — only git-tracked source changes survive the squash-merge, because `implementation-artifacts/` is gitignored by design (CLAUDE.md Tier 3). Net effect: the code ships correctly, but the BMAD paper trail (the sprint-status flip to `done`, the story's own `spec-*.md`, any `deferred-work.md` append the session made) silently vanishes unless a human happens to have a copy in hand and manually reconstructs it. Not story-scoped — will recur for every future bmad-loop-driven story until fixed at the orchestrator level. Fix candidates: (a) sync the worktree's `implementation-artifacts/` back to the main checkout before merge/cleanup (the `worktree_seed` copy, in reverse); (b) don't trim/delete a run's worktree until its gitignored-artifact delta is reconciled; (c) have the merge step in `bmad-loop resume` explicitly copy `implementation-artifacts/` back regardless of git-tracked status."
  evidence: Run `20260716-043830-a9bb` (story `1-5-osv-scanner-as-the-second-engine`, 2026-07-16) — after `bmad-loop resume` completed the merge (`ce2ed97bc4`) and the worktree was torn down, the main checkout's `tickets.toml` still read `1-5-osv-scanner-as-the-second-engine: backlog`, and the worktree's updated `deferred-work.md` (8682 bytes, one new section appended by the review session) plus the newly-authored `spec-1-5-osv-scanner-as-the-second-engine.md` (25308 bytes) were both gone — `.bmad-loop/archive/` had no copy for this run, and `trim_artifacts=true` had already removed `worktrees/`. All three were manually reconstructed from conversation context (the spec had been read in full during the pre-merge spec-approval review) rather than recovered from disk.

  status: done 2026-11-11
  severity: medium
  owner: marshal

  verified: 2026-07-30 — CONFIRMED STILL OPEN at the orchestrator level. bmad-loop has moved 0.8.1 → 0.9.0 and still ships NONE of the three fixes this entry proposed: zero hits for `sync_back`/`copy_back`/`artifacts_back`/`reconcile_artifacts` across every module in `bmad_loop/`. `scm.worktree_seed` remains one-directional (`engine.py:595` `seeds.extend(scm.worktree_seed)` — copy IN only). What HAS changed is a local mitigation, not an orchestrator fix: each loop home now carries `_bmad-output/implementation-artifacts` as a symlink to `projects/pyforge-<slug>/implementation-artifacts` (verified on doctor, warden, herald and marshal). Note the symlink is NOT git-tracked (`git ls-files` returns nothing for it), so it cannot reach a fresh worktree by checkout — it depends on the seed. Scope limit on this check: no run worktrees currently exist (all pruned 2026-07-26), so this is verified by reading bmad-loop 0.9.0's code, not by reproducing the loss.
## Deferred from: code review of spec-1-1-frozen-contract-verdict-lattice-projection-safety (2026-07-13)

- `status_driver.finding_id` has no referential integrity against `findings[]` (models.py:281) — a `policy-violation` report whose driver names a finding absent from `findings[]` validates at both the model and schema layers; blanket enforcement is not safely expressible in 1.1 because the error-driver grammar is owned by Story 1.7 and waiver-suppression semantics by Epic 3. Revisit when 1.7 lands the error-driver grammar.
- PEP-440-equal version spellings (`2.31` vs `2.31.0`) split component identity, double-count inventory, and fork finding IDs across runs whose extractor source flips (inventory.py:94) — `packaging` is already a declared dep that could canonicalize, but changing frozen identity semantics needs spec grounding; owned by the extractor/producer stories (1.3+/2.x).

## Deferred from: code review of spec-1-2-interfaces-null-engine-regression-harness-socket-deny (2026-07-13, Opus cycle 3)

- Poetry/PDM `pyproject.toml` whose dependencies live outside `[project].dependencies` (`[tool.poetry.dependencies]`, `[tool.pdm]`, optional-dependencies, dependency-groups) currently scans as `not-applicable`/exit-0 — a residual false-green for exit-code-only CI consumers (the only signal is a stderr line an exit-code check never sees). The single-manifest `[project].dependencies`-only extractor is by-design for 1.2; **section-aware discovery + the D2 fail-closed split is owned by Story 1.9.** When 1.9 lands, a dependency-bearing Poetry manifest must resolve to `indeterminate`/exit-1 (or a parsed inventory), never `not-applicable`. A CHARACTERIZATION test (`test_poetry_only_deps_scan_as_not_applicable_KNOWN_GAP` in tests/unit/test_discovery_extract_cli.py) pins the current behavior so 1.9 must consciously flip it. (Also raised — and already recorded — in the dev-session review's defer; re-confirmed by the Opus cycle-3 Blind Hunter.)

## Deferred from: code review of spec-1-3-deptry-as-the-first-engine (2026-07-14, independent Opus cycle)

- **RESOLVED (was deferred from 1.2):** Poetry/PDM deps outside `[project].dependencies` no longer scan as a not-applicable false-green — deptry reads `[tool.poetry.dependencies]` natively (FR9), so 1.3's deptry engine surfaces them as DEP002 (`warn`). The 1.2 characterization test `test_poetry_only_deps_scan_as_not_applicable_KNOWN_GAP` was rewritten to `test_poetry_only_deps_are_covered_by_deptry_natively`.
- Unrecognized deptry record *shape* (not an unknown DEP code — a record whose structure we don't model) escalates the WHOLE scan to `error`/exit-2, while an unknown DEP *code* gracefully degrades to `indeterminate`. A future deptry minor that adds/renames a per-record field would flip every scan to a fleet-wide false-error. Bounded today by the deptry conda version pin (0.25.1) + the schema tests, so deferred as a forward-compat hardening: when deptry is bumped, consider degrading an unrecognized record shape to `indeterminate` (fail-closed-soft) rather than `error` (fail-closed-hard), matching the unknown-code path. (Opus review, medium; not reachable with the pinned deptry.)
- `DeptryEngine` sets `deps_assessed == inventory.count` on any successful parse, regardless of whether deptry actually analyzed any source; a project deptry can't resolve (non-standard layout, or `[tool.deptry] extend_exclude` covering the only importing file) → deptry emits `[]` → report reads `clean`/fully-covered/exit-0. Same class as 1.2's no-scan gap; **owned by Story 1.7's no-scan guard** (already listed in the 1.3 spec residual risks). A future coverage-floor gate (Story 3.1/FR19) must not pass on zero real analysis.

## Deferred from: code review of spec-1-4-osv-db-offline-provisioning-spike (2026-07-14, Blind Hunter + Edge Case Hunter, Opus)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec present; cited paths 1/2 present (absent: _bmad-output/implementation-artifacts); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-11-11 — done — DW-BMAD-LOOP-1: bmad-loop now carries a run's ledger writes back to the main checkout after the merge (site-packages of `pyforge-guild`, bmad-loop 0.12.0): `_carry_harvested_deferrals` re-files an isolated unit's harvested deferrals into the main ledger (bmad_loop/engine.py:8058), `_carry_board_advance` advances the sprint board (bmad_loop/engine.py:8492), and the run commits both paths itself (bmad_loop/worktree_flow.py:2257-2266, :2315). The third loss, a story spec written only in Tier 3, no longer applies: a story spec is tracked under _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/ (AGENTS.md, The tiers, 'Story specs are durable').

## DW-1-4-1 — The 1.4 fixture proves offline OSV matching only for the literal pin `pdos-vuln-fixture==1.0.0`;…

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-spine-pypi-engine/tickets/story-osv-db-offline-provisioning-spike-plan.md`
  summary: The 1.4 fixture proves offline OSV matching only for the literal pin `pdos-vuln-fixture==1.0.0`; PEP-503 name-normalization (e.g. `pdos_vuln_fixture` / `PDOS.Vuln.Fixture`) and PEP-440 version-equivalence (`1.0` vs `1.0.0`) matching against the offline DB are unexercised — Story 1.5's osv-input synthesis + Story 2.1's conda↔pypi identity map must ensure a differently-spelled-but-equivalent package still matches, or a real CVE could be silently missed.
  evidence: osv-scanner matches by normalized package name + version; the spike deliberately used a synthetic exact-name/exact-version fixture for hermeticity, so the normalization paths never ran. Raised by the Edge Case Hunter (EC11) and reflected in the decision record's Residual risks § (version-exact matching only).
- **RESOLVED (Story 5.2, 2026-07-24):** The 1.4 proof test establishes offline behavior by passing `--offline` and pointing at the fixture DB, but does NOT observe the osv-scanner subprocess's network (the in-process socket-deny harness cannot patch a child process) — a future osv that egressed under `--offline` (telemetry, transitive resolution) would pass silently; NFR-S2's central "never fetch silently" claim was trusted, not measured, for the subprocess.
  evidence: `conftest.py`'s socket-deny harness is in-process only (its own docstring notes engine subprocesses are outside it); nothing asserted zero connections occurred. Closed via the lighter "egress counter" alternative this item itself named: `tests/conformance/test_corpus_egress_counter.py` wraps the WHOLE `warden scan` process tree (CLI + every forked engine subprocess) in `strace -f -e trace=network` over the full 5.2 corpus, asserting 0 `connect`/`sendto` syscalls (Linux-only, skip-if-`strace`-unavailable — never a hard requirement elsewhere); live-verified green. Originally: source_spec `_bmad-output/projects/python-deptry-osv-scanner/implementation-artifacts/spec-1-4-osv-db-offline-provisioning-spike.md`, raised by the Blind Hunter (finding 7).

  status: open
  severity: medium
  owner: warden

  verified: 2026-07-30 — STATUS CORRECTED `done` → `open`: this id carries TWO distinct
  deferrals and the `done` came from the wrong one. The SECOND bullet (the osv-scanner
  subprocess-egress gap) is genuinely resolved — `tests/conformance/test_corpus_egress_counter.py`
  exists and wraps the process tree in `strace` (12 references). But the FIRST bullet, the one
  the heading names, is UNTOUCHED: PEP-503 name-normalization against the offline DB is still
  unexercised — zero hits for the underscore spelling `pdos_vuln_fixture` anywhere under
  `tests/`, so only the literal pin `pdos-vuln-fixture==1.0.0` is still proven. Needs SPLITTING
  into two ids; not renumbered here because 69 files cite scoped ids and renumbering breaks
  them. Flagged for the ledger owner.
## Deferred from: code review of spec-1-5-osv-scanner-as-the-second-engine (2026-07-16, review pass)

- `DefaultPolicy.evaluate` (interfaces.py, untouched by the 1.5 diff) unconditionally stamps every engine `ErrorRecord`'s rung driver with `axis=AXIS_VULNERABILITY` regardless of source engine/error kind — pre-existing since 1.2/1.3 (already true for `DeptryEngine`'s own hygiene-axis errors), already explicitly tracked in `interfaces.py`'s own docstring as owned by Story 1.7's error-grammar work; `OsvEngine`'s new errors merely ride the same known, pre-existing path. Owned by Story 1.7.

## Deferred from: code review of spec-1-6-severity-gate-verdict-composition-end-to-end (2026-07-16, review pass)

- `hygiene.py`'s `DEFAULT_HYGIENE_POLICY` golden-equality unit test lacks the structural "never maps to `clean`" guard that 1.6's review just added for `DEFAULT_VULN_SEVERITY_POLICY` (`test_default_vuln_severity_policy_never_maps_to_clean`, `test_vuln.py`) — pre-existing since 1.3, out of 1.6's scope (`hygiene.py`/`test_hygiene.py` untouched by design). Add the equivalent `Status.CLEAN not in DEFAULT_HYGIENE_POLICY.values()` assertion to `test_hygiene.py` when that module is next touched.
- `DEFAULT_HYGIENE_POLICY` (hygiene.py) and `DEFAULT_VULN_SEVERITY_POLICY` (vuln.py) are both unprotected mutable module-level dicts — nothing stops an in-process mutation (accidental or malicious) from altering the effective policy for the remainder of the run. Same latent, low-risk pattern in both tables; no exploit path identified (both are hardcoded, non-overridable-by-config in v1). Consider a `MappingProxyType` wrap or a frozen-dict guard when Story 3.1's `ConfigLoader` next touches this seam.

## Deferred from: code review of spec-6-3-currency-axis-producer-gate-flags (2026-07-23, review pass)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/2 present (absent: _bmad-output/projects/python-deptry-osv-scanner/implementation-artifacts/spec-1-4-osv-db-offline-provisioning-spike.md, tests/conformance/test_corpus_egress_counter.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-11-11 — still-open — DW-1-4-1: the first bullet is narrowed, not closed. PEP 503 spelling is now proven for the name-level tier: pyforge-warden/tests/unit/test_vuln.py:1517-1522 reads `Pdos_Vuln_Fixture` from the offline zip. The osv-scanner match is still proven for the literal spelling only (70 of the 72 fixture-name hits under pyforge-warden/tests spell `pdos-vuln-fixture`, the other 2 are that test), and no test scans a PEP 440 twin (`1.0` against `1.0.0`). The second bullet stays resolved (pyforge-warden/tests/integration/test_corpus_egress_counter.py).

## DW-6-3-1 — The report schema has no `runtime_python` field on `ComplianceReport`/the currency section — epi…

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-multi-axis-expansion-license-currency-kev-epss-a/tickets/story-currency-axis-producer-gate-flags-plan.md`
  summary: The report schema has no `runtime_python` field on `ComplianceReport`/the currency section — tickets.toml's Story 6.3 AC text ("`runtime_python` currency is a first-class field") and the 6.10 decision record (§ 2, which names `runtime_python` as the report-section field distinct from the `!python-runtime` finding-id sentinel) both assume such a field exists, but Story 6.1's actual coordinated schema-update set never included it and `models.py` confirms it was never added. 6.3 cannot add it now (no story after 6.1 may widen the frozen schema) — it represents the Python runtime's currency exclusively via its own `currency:<reason>:!python-runtime@<ver>` `Finding`, which is the only constraint-compliant resolution. Worth a small follow-up: either a documented correction to tickets.toml/the decision record acknowledging the finding-only representation, or a deliberate future schema amendment if a dedicated report-level field is later judged worth the cost.
  evidence: `grep -rn "runtime_python" src/pyforge/warden/*.py report-schema.json` returns nothing outside `currency.py`'s own docstring; `CurrencyInfo` (models.py) carries only `verdict/latest/lag/eol_date/tier`, no report-section-level runtime slot exists on `ComplianceReport` beyond the singular `currency_data: FeedProvenance | None`. Raised independently by the Blind Hunter review pass; the root cause predates this story (Story 6.1's execution never implemented what the decision record assumed), so it is not this story's defect to fix.

  status: open
  severity: low
  owner: warden

  verified: 2026-07-30 — `runtime_python` appears 0 times in both `data/report-schema.json` and `models.py` — the field was never added.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/projects/pyforge-warden/implementation-artifacts/spec-6-3-currency-axis-producer-gate-flags.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-11-11 — still-open — `runtime_python` appears only in a docstring (currency.py:84); models.py and data/report-schema.json carry no such field, so the runtime's currency is still the `!python-runtime` finding alone.

## DW-6-3-2 — `scripts/refresh_endoflife_feed.py` fetches one HTTP request per registry product slug with no r…

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-multi-axis-expansion-license-currency-kev-epss-a/tickets/story-currency-axis-producer-gate-flags-plan.md`
  summary: `scripts/refresh_endoflife_feed.py` fetches one HTTP request per registry product slug with no rate limiting, backoff, or retry — as the bundled `lts-registry.yaml` grows, this is an unaddressed throttling footgun against the real endoflife.date API, and any single transient failure (including a 429) aborts the entire refresh with no partial-progress recovery.
  evidence: Raised by the Blind Hunter review pass; confirmed by reading `scripts/refresh_endoflife_feed.py`'s per-product fetch loop, which has no `time.sleep`/backoff/retry logic between requests. Out of this story's scope (a real design decision — retry policy, backoff curve, partial-write semantics — not a trivial patch); the script is human-run, low-frequency, and off the `scan` runtime path, so this is a hardening item for whenever the registry's product count grows enough to matter.

  status: open
  severity: low
  owner: warden

  verified: 2026-07-30 — `scripts/refresh_endoflife_feed.py:191` and `:205` both iterate `for slug in deduped_slugs`, issuing one `fetch_product_cycles` per slug — the fan-out is unchanged.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/2 present (absent: _bmad-output/projects/pyforge-warden/implementation-artifacts/spec-6-3-currency-axis-producer-gate-flags.md, scripts/refresh_endoflife_feed.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-11-11 — still-open — pyforge-warden/scripts/refresh_endoflife_feed.py:191 and :205 still fetch one product per slug, and `grep -c -E 'sleep|retry|backoff' src/shared/packages/pyforge-warden/scripts/refresh_endoflife_feed.py` prints 0, exit 1: no backoff or retry.

## DW-6-3-3 — `_resolve_from_lines`/`_resolve_from_cycles` (currency.py) compute `lag` by counting entries rel…

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-multi-axis-expansion-license-currency-kev-epss-a/tickets/story-currency-axis-producer-gate-flags-plan.md`
  summary: `_resolve_from_lines`/`_resolve_from_cycles` (currency.py) compute `lag` by counting entries released strictly after the matched one (`>`, not `>=`) — two lines/cycles sharing an identical `released`/`releaseDate` value mutually exclude each other from the count, which can report `lag=0` for a component tied with a same-day alternate release rather than genuinely latest.
  evidence: Raised by the Blind Hunter review pass; confirmed by reading both resolver functions' `sum(1 for ... if released > matched_released)` comparisons. Judged a genuinely ambiguous edge case (whether same-day releases should count as "behind" each other is not obviously wrong either way) rather than a clear defect, and real-world same-day-release collisions across a product's own release history are rare — deferred rather than patched this pass.

  status: open
  severity: low
  owner: warden

  verified: 2026-07-30 — `currency.py:68` still states it outright: '`lag` is an integer count of entries (LTS lines / endoflife.date …)', and `:60` defines `lag > 0` as behind by ANY positive count. Still counting entries, not versions.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/projects/pyforge-warden/implementation-artifacts/spec-6-3-currency-axis-producer-gate-flags.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-11-11 — still-open — both resolvers still count strictly later entries: currency.py:510 (`released > matched_released`) and currency.py:575 (`release_date > matched_release`).

## DW-6-3-4 — `currency.py`'s `DEFAULT_CURRENCY_POLICY` and `config.py`'s `EffectiveConfig.currency_policy` pr…

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-multi-axis-expansion-license-currency-kev-epss-a/tickets/story-currency-axis-producer-gate-flags-plan.md`
  summary: `currency.py`'s `DEFAULT_CURRENCY_POLICY` and `config.py`'s `EffectiveConfig.currency_policy` property hand-duplicate the same `{EOL: WARN, UNKNOWN: WARN}` mapping in two files with no import relationship — only a golden-equality unit test catches drift between them, not the type system. This continues an existing pattern from Story 6.2's `DEFAULT_LICENSE_POLICY`/`license_policy` pair, not a new problem 6.3 introduced.
  evidence: Raised by the Blind Hunter review pass; confirmed both definitions exist independently in `currency.py` and `config.py`. A real fix (deriving one from the other, or a shared module-level table both axes import) would touch the pre-existing 6.2 pattern too — a cross-cutting consolidation out of this story's scope.

  status: resolved
  resolution: 2026-11-30 — fixed: EffectiveConfig.currency_policy non-gating branch returns a copy of currency.DEFAULT_CURRENCY_POLICY (src/shared/packages/pyforge-warden/src/pyforge/warden/config.py:516); test `tests/unit/test_config_currency_policy_share.py::test_currency_policy_returns_monkeypatched_default_currency_policy` (Cursor pilot, Story 38.1)
  severity: low
  owner: warden

  verified: 2026-07-30 — Both tables still exist and can drift: `currency.py:209` `DEFAULT_CURRENCY_POLICY` and `config.py:524` `EffectiveConfig.currency_policy`.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/projects/pyforge-warden/implementation-artifacts/spec-6-3-currency-axis-producer-gate-flags.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-11-11 — still-open — the all-WARN table is still written twice with no import between them: currency.py:209-214 (`DEFAULT_CURRENCY_POLICY`) and config.py:512-515 (the non-gating branch of `currency_policy`, which config.py:493 calls byte-identical).

## DW-6-3-5 — The endoflife.date cache reuses `feeds.DEFAULT_FEED_MAX_AGE_DAYS` (7 days, tuned for KEV's frequ…

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-multi-axis-expansion-license-currency-kev-epss-a/tickets/story-currency-axis-producer-gate-flags-plan.md`
  summary: The endoflife.date cache reuses `feeds.DEFAULT_FEED_MAX_AGE_DAYS` (7 days, tuned for KEV's frequent-refresh cadence) rather than a longer default, despite being provisioned by a manual, human-cadence script — any team that doesn't wire up a weekly `refresh_endoflife_feed.py` cron degrades every tier-2 resolution to `unknown` after one week, incongruous with the bundled LTS registry's considerably more lenient 180-day default for conceptually similar curated, infrequently-updated data.
  evidence: Raised by the Blind Hunter review pass. This story's spec explicitly required reusing `feeds.py`'s shared cache/staleness layer "verbatim" (per tickets.toml's 6.4 AC: "axes never compute staleness," defaults live only in `feeds.py`) — the fail-closed-to-unknown behavior is honest and NFR-37-compliant, not a bug, but the specific 7-day default may be worth reconsidering as a per-feed-type default (or a config override) in a future cross-axis staleness-defaults pass; changing it unilaterally here would mean either touching the shared KEV-serving constant or building a private override, both against this story's explicit boundaries.

  status: open
  severity: low
  owner: warden

  verified: 2026-07-30 — `feeds.py:98` still defines the shared `DEFAULT_FEED_MAX_AGE_DAYS = 7`, and `vuln.py:146` imports that same constant — no endoflife-specific age exists.
## Deferred from: follow-up code review of spec-6-3-currency-axis-producer-gate-flags (2026-07-23, independent follow-up review pass)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/projects/pyforge-warden/implementation-artifacts/spec-6-3-currency-axis-producer-gate-flags.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-11-11 — still-open — DW-6-3-5: feeds.py:99 `DEFAULT_FEED_MAX_AGE_DAYS = 7` is still the only age, read for the endoflife cache at currency.py:761; no endoflife-specific age or config key exists.

## DW-6-3-6 — Both currency resolvers parse and DROP the `lts` boolean (registry `lts_lines` entries and endof…

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-multi-axis-expansion-license-currency-kev-epss-a/tickets/story-currency-axis-producer-gate-flags-plan.md`
  summary: Both currency resolvers parse and DROP the `lts` boolean (registry `lts_lines` entries and endoflife.date cycles both carry it) — `_Resolution`/`CurrencyInfo` retain no LTS signal, so Story 6.5's `--require-lts` escalation ("block on non-LTS where an LTS exists") cannot be evaluated from the data this producer emits; 6.5 will need either a producer amendment threading LTS-ness through (plus a deliberate schema decision, since `CurrencyInfo` is frozen) or a re-resolution inside the verdict layer that would strain the producer/verdict ownership split.
  evidence: `currency._resolve_from_lines`/`_resolve_from_cycles` never read the `lts` key; `CurrencyInfo` (models.py) carries only verdict/latest/lag/eol_date/tier. The 6.3 spec's Never section explicitly assigns the `is_lts`-style schema question to Story 6.5 ("both are Story 6.5's sole design/ownership") — logged so 6.5 plans for the missing input rather than discovering it mid-implementation. Raised by the follow-up Blind Hunter pass.

  status: open
  severity: medium
  owner: warden

  verified: 2026-07-30 — CONFIRMED STILL OPEN. The `lts` boolean is read nowhere in the package — zero hits for `.get("lts")`, `["lts"]` or `is_lts` across `src/pyforge/warden/*.py`; the only `lts`-shaped names are the gate flag `require_lts` (`cli.py:1069`/`:1088`, `config.py:430`/`:964`) and the registry filename. `CurrencyInfo` (`models.py:317-321`) still carries exactly `verdict`/`latest`/`lag`/`eol_date`/`tier` — no LTS signal — so `--require-lts` still cannot be evaluated from what this producer emits. Note Story 6.5 shipped the FLAG without the data behind it, which is the sharper form of the risk this entry raised.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/2 present (absent: _bmad-output/projects/pyforge-warden/implementation-artifacts/spec-6-3-currency-axis-producer-gate-flags.md, src/pyforge/warden/*.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-11-11 — still-open — no module of the package reads the `lts` key (no `"lts"`, `.get("lts")` or `is_lts` in its src), `CurrencyInfo` still carries only verdict, latest, lag, eol_date and tier (models.py:328-332), and `require_lts` only switches the generic currency gate on (config.py:485).

## DW-6-3-7 — `currency:`/`license:` finding ids (`<axis>:<reason>:<name>@<version>`) carry no ecosystem discr…

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-multi-axis-expansion-license-currency-kev-epss-a/tickets/story-currency-axis-producer-gate-flags-plan.md`
  summary: `currency:`/`license:` finding ids (`<axis>:<reason>:<name>@<version>`) carry no ecosystem discriminator while `inventory.merge_components` deliberately keeps the same `(name, version)` DISTINCT across ecosystems — a mixed conda+pypi inventory carrying the same package name@version in both ecosystems (e.g. a pixi env and a requirements.txt both pinning requests 2.31.0) produces two components whose axis findings share ONE id, breaking id-injectivity assumptions (an id-matched waiver suppresses both at once). Pre-existing pattern from Story 6.2's license ids which 6.3 merely mirrors; the id grammar is pinned by the 6.10 decision record § 2, so any fix is a cross-axis, decision-record-level amendment, not a producer patch.
  evidence: `license.py` and `currency._currency_finding` both build `<axis>:<reason>:<name-segment>@<version-segment>` with no ecosystem segment; `merge_components` groups by `(ecosystem, name, version)` and keeps ecosystems distinct by design ("honest count inflation, stated"). Raised by the follow-up Edge Case Hunter pass.

  status: open
  severity: medium
  owner: warden

  verified: 2026-07-30 — CONFIRMED STILL OPEN on both axes. `currency.py:717` builds `id=f"currency:{reason}:{subject_segment}@{version_segment}"` and `license.py:764` builds `id=f"license:{reason_segment}:{name_segment}@{version_segment}"` — neither carries an ecosystem discriminator. Meanwhile `license.py:673-679` still dispatches on `component.ecosystem` (CONDA / PYPI / else), keeping the ecosystems distinct upstream of an id grammar that cannot express the distinction. The id-injectivity break is unchanged.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/projects/pyforge-warden/implementation-artifacts/spec-6-3-currency-axis-producer-gate-flags.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-11-11 — still-open — neither id builder has an ecosystem segment (currency.py:697, license.py:746), while license.py:661-663 still dispatches per ecosystem.

## DW-6-3-8 — The frozen 6.1 model invariant ("currency eol/over-lag finding requires non-null latest/lag/eol_…

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-multi-axis-expansion-license-currency-kev-epss-a/tickets/story-currency-axis-producer-gate-flags-plan.md`
  summary: The frozen 6.1 model invariant ("currency eol/over-lag finding requires non-null latest/lag/eol_date", models.py) makes endoflife.date's documented BOOLEAN `eol` shapes partially inexpressible — `eol: true` (already-EOL, no date published) and `eol: false` on a behind match can only degrade to `currency:unknown`, understating a real EOL as unknown (still WARN in v1 so no gate change, but the verdict text is wrong for the axis whose brand is age-honesty). The expressible half (`eol: false` + fully current → supported, no finding, killing systematic `currency:unknown` noise on real provisioned snapshots) WAS patched this pass. Candidate for a deliberate future schema amendment (nullable eol_date on `currency:eol` findings, or an explicit dateless-EOL marker) — not fixable by any post-6.1 story under the no-schema-widening rule.
  evidence: Confirmed live this pass — implementing verdict=EOL/eol_date=None for `eol: true` turned the suite red at models.py:437 ("currency eol/over-lag finding requires non-null latest/lag/eol_date"); the 6.3 spec's Block-If forbids widening the frozen 6.1 schema, so `_resolve_from_cycles` now documents and degrades those shapes instead. Raised by the follow-up Edge Case Hunter pass (partially patched; remainder schema-blocked).

  status: open
  severity: low
  owner: warden

  verified: 2026-07-30 — CONFIRMED STILL OPEN — the frozen invariant is verbatim intact at `models.py:438`: 'currency eol/over-lag finding requires non-null latest/lag/eol_date'. No nullable `eol_date` variant and no dateless-EOL marker was added, so endoflife.date's boolean `eol: true` (already-EOL, no date published) still has no expressible shape and still degrades to `currency:unknown`. As the entry predicted, this remains unfixable under the no-schema-widening rule — it needs a deliberate schema amendment, not a story patch.
## Deferred from: second follow-up code review of spec-6-3-currency-axis-producer-gate-flags (2026-07-23, bmad-agent-dev review pass)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/projects/pyforge-warden/implementation-artifacts/spec-6-3-currency-axis-producer-gate-flags.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-11-11 — still-open — DW-6-3-8: the frozen invariant is unchanged at models.py:433 ('currency eol/over-lag finding requires non-null latest/lag/eol_date'); a dateless `eol: true` still degrades to `currency:unknown`.

## DW-6-3-9 — `ComplianceReport.__post_init__`'s duplicate-finding-id invariant turns ANY producer-side id col…

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-multi-axis-expansion-license-currency-kev-epss-a/tickets/story-currency-axis-producer-gate-flags-plan.md`
  summary: `ComplianceReport.__post_init__`'s duplicate-finding-id invariant turns ANY producer-side id collision into a report-killing internal error — `assemble_report` runs OUTSIDE the engine seam, so the `ValueError` falls through to `cli.py`'s last-resort net (internal-error exit, NO report emitted, violating the "report still emitted" doctrine every engine crash honors). The currency axis's ecosystem-variant collision (the dominant trigger: it emits an `unknown` finding for every unresolved component) was deduped in-producer this pass, but the license axis retains the same latent pattern — `license.py` dispatches per-ecosystem and can mint colliding `license:unknown:<pkg>@<ver>` ids for the same name+version in conda+pypi when both resolve unresolvable — and the model-level hard-crash posture itself (vs. a typed internal-error record with the report still emitted) is a 6.1-frozen design worth a deliberate revisit alongside the already-ledgered ecosystem-discriminator grammar amendment (separate entry above — do not merge or modify it).
  evidence: Live-reproduced pre-patch this pass — a project with pyproject.toml + pixi.toml both declaring `mystery-pkg==1.0.0` (an ordinary dual-manifest shape) crashed `scan` end-to-end: `merge_components` keeps `(ecosystem, name, version)` identities distinct, currency resolution is ecosystem-agnostic, both components minted `currency:unknown:mystery-pkg@1.0.0`, and models.py's uniqueness check raised straight through to the internal-error exit with no report. Post-patch the same project emits a full report with one deduped finding (verified live). license.py:638's per-ecosystem dispatch leaves the narrower license-side collision reachable (e.g. conda recipe metadata + pypi metadata both unresolved at the same name+version). Raised by the second-pass Blind Hunter.

  status: open
  severity: low
  owner: warden

  verified: 2026-07-30 — CONFIRMED STILL OPEN, exactly as split. The hard-crash posture is unchanged: `models.py:650-655` still raises `ValueError` — 'finding ids must be unique (waiver matching and by-id consumers depend on it)' — and `assemble_report` (`report.py:208`) still runs outside the engine seam, so it still falls through to the internal-error exit with no report. The currency half stays patched: `currency.py:854-869` dedupes in-producer (`deduped: dict[str, Finding]`, `deduped.setdefault(finding.id, finding)`). The license half is still unguarded — `license.py` has NO finding-id dedup (its only 'deduplicated' at `:592` is SPDX-classifier ids, a different thing) while `:673-679` still dispatches per-ecosystem, so colliding `license:unknown:<pkg>@<ver>` ids across conda+pypi remain reachable.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/projects/pyforge-warden/implementation-artifacts/spec-6-3-currency-axis-producer-gate-flags.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-11-11 — still-open — the hard-crash posture stands: models.py:637 still raises on a duplicate finding id. The currency half stays deduped in the producer (currency.py:841-847); license.py has no finding-id dedupe (its only dedupe, license.py:580, is SPDX ids). Read today, not reproduced: `DefaultPolicy.evaluate` drops a repeated id within or across engine results before `assemble_report` (interfaces.py:348-351, called at cli.py:1425), so the license collision probably cannot reach the model check on the `warden scan` path.

### DW-FU-6-3: Follow-up review still recommended for 6-3-currency-axis-producer-gate-flags after the damping cap was spent
origin: review-budget-followup
source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-multi-axis-expansion-license-currency-kev-epss-a/tickets/story-currency-axis-producer-gate-flags-plan.md`
owner: warden
severity: low
reason: The follow-up-review damping cap (limits.max_followup_reviews = 1) was spent with the story finalized (status: done, verify green) while the review pass still recommended an independent follow-up. The work was committed by bmad-loop run 20260723-184834-a653; this entry preserves the lingering recommendation for a deliberate later review.
status: open

verified: 2026-07-30 — CONFIRMED STILL OPEN — the recommended independent follow-up review never happened. `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/` holds one adversarial review (`adversarial-review-pyforge-warden-spec-2026-07-15.md`, which predates this 2026-07-23 story) and five implementation-readiness reports, none covering `6-3-currency-axis-producer-gate-flags`. Grepping the whole planning folder for that story slug matches only the sprint ledger file and this ledger — no review artifact exists. Standing note: the four 6-3-* entries verified alongside this one are themselves the unreviewed residue.

## Deferred from: code review of spec-6-5-two-mode-policy-integration (2026-07-24, Blind Hunter + Edge Case Hunter, Opus)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; cited paths 1/1 present; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

verified: 2026-11-11 — still-open — DW-FU-6-3: no review of 6-3-currency-axis-producer-gate-flags exists: `grep -rln 6-3-currency-axis-producer-gate-flags _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/` exits 0 naming only the sprint ledger and this ledger, and no tracked story spec carries the slug.

## DW-6-5-1 — The bundled `data/lts-registry.yaml` carries a fixed `updated:` date (currently `2026-07-06`) an…

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-multi-axis-expansion-license-currency-kev-epss-a/tickets/story-two-mode-policy-integration-plan.md`
  summary: The bundled `data/lts-registry.yaml` carries a fixed `updated:` date (currently `2026-07-06`) and a 180-day `_REGISTRY_MAX_AGE_DAYS`, but — unlike the KEV and endoflife.date caches, which a `refresh_*_feed.py` script re-provisions — it is a packaged resource with NO runtime refresh path. Story 6.5 makes this consequential: once currency gating (`--max-lag`/`--require-lts`/`--fail-on-eol`) is adopted in production, ~180 days after each release's registry stamp the tier-1 provenance goes stale and the freshness precondition self-degrades EVERY gated scan to `indeterminate`/exit-1 regardless of the project (the intended fail-closed direction — never a false-green — but a fleet-wide false-RED if the bundled registry is not re-stamped). Worth a release-time registry re-stamp checklist item, a longer bundled-tier max-age, or a bundled-registry refresh path — a cross-axis staleness-defaults concern, not fixable inside this story's boundaries.
  evidence: `currency.py:_REGISTRY_MAX_AGE_DAYS = 180` + `_registry_feed_provenance` derive staleness from the registry's own `updated:` field against wall-clock `now`; `engines.CurrencyEngine.run` appends `currency_stale_finding` whenever `self._gating and (currency_data is None or not currency_data.max_age_ok)`. The registry is a pre-existing 6.3 bundled resource (no writer/refresh script exists, only the manual CFE-source re-copy); 6.5 only makes its staleness gate-relevant. Two conformance tests that compared gated-vs-unconfigured findings against the live registry were made time-robust this pass (they now exclude the gate-only `indeterminate:currency-registry-*` provenance id from the producer-invariance comparison), but the underlying operational aging is not a test artifact. Raised by the Blind Hunter review pass (fail-closed, medium).

  status: open
  severity: medium
  owner: warden

  verified: 2026-07-30 — `data/lts-registry.yaml:35` still carries the fixed `updated: 2026-07-06` — 24 days stale as of this check.
## Deferred from: follow-up code review of spec-6-5-two-mode-policy-integration (2026-07-24, bmad-agent-dev follow-up review pass)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/projects/pyforge-warden/implementation-artifacts/spec-6-5-two-mode-policy-integration.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-11-11 — still-open — DW-6-5-1: data/lts-registry.yaml:35 still reads `updated: 2026-07-06` and currency.py:195 keeps `_REGISTRY_MAX_AGE_DAYS = 180` (applied at currency.py:429), so the bundled registry reads stale from 2027-01-02; DW-warden-cutover-2026-11-10-5 carries the refresh.

## DW-6-5-2 — The `warn-as-error` exit projection leaves no trace anywhere in the output — the report persists…

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-multi-axis-expansion-license-currency-kev-epss-a/tickets/story-two-mode-policy-integration-plan.md`
  summary: The `warn-as-error` exit projection leaves no trace anywhere in the output — the report persists `status: warn` alongside `exit_code: 1` with nothing (no report field, no text-render line, no stderr note) explaining the divergence, unlike `--warn-only` (which gets a dedicated FR19 graduate-to-enforcing render nudge) and unlike the gating booleans (surfaced via `AxisCoverage.gating` per FR37). A repo that sets `warn-as-error = true` in TOML reds a teammate's CI with an empty stderr and a report whose findings are all warn-level; a JSON consumer that re-derives exit from status disagrees with the recorded `exit_code`. The frozen schema bars a new report field (post-6.1 no-schema-widening rule), so the fix is a render/stderr transparency line or a deliberate schema amendment — an exit-code-provenance design decision, not a review-pass patch.
  evidence: `report.assemble_report` threads `warn_as_error` ONLY into `exit_code_for(warn_is_error=…)`; `render_text` has the `--warn-only` nudge (report.py) but no warn-as-error counterpart. Raised independently by BOTH the Blind Hunter and the Edge Case Hunter this pass. Pre-existing angle: `verdict.exit_code_for`'s `warn_is_error` knob shipped (tested) in 1.1/1.2 with no surfaced provenance; 6.5 only made it CLI/TOML-reachable.

  status: resolved
  resolution: 2026-11-30 — fixed: render_text prints a [warn-as-error] nudge when warn_as_error is set, status is warn and exit_code is 1 (src/shared/packages/pyforge-warden/src/pyforge/warden/report.py:840); test `tests/unit/test_report_warn_as_error.py::test_render_text_warn_as_error_prints_nudge_when_status_warn_exits_1` (Cursor pilot, Story 38.1)
  severity: low
  owner: warden

  verified: 2026-07-30 — `report.py:229/:464` thread `warn_as_error` only into `exit_code_for(warn_is_error=…)`. It appears 0 times in `models.py` and 0 times in `data/report-schema.json`, so the projection still leaves no trace in the report body.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/projects/pyforge-warden/implementation-artifacts/spec-6-5-two-mode-policy-integration.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-11-11 — still-open — `warn_as_error` reaches only `exit_code_for(warn_is_error=...)` (report.py:481); models.py and data/report-schema.json carry no such field, and `render_text` (report.py:689) prints no note for it.

## DW-6-5-3 — Under an active gate with an absent/stale feed, `CurrencyEngine.run` (deliberately mirroring `Os…

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-multi-axis-expansion-license-currency-kev-epss-a/tickets/story-two-mode-policy-integration-plan.md`
  summary: Under an active gate with an absent/stale feed, `CurrencyEngine.run` (deliberately mirroring `OsvEngine._kev_enrichment`, per the 6.5 intent contract) still reports `deps_assessed == deps_total` in `AxisCoverage` while appending the whole-axis `indeterminate` provenance finding — so an FR37-style coverage consumer renders 100% assessed (green) for an axis the very same report declares untrustworthy. Cross-axis by construction (the 6.4 KEV path has the identical shape); fixing currency alone would desync the two mirrors, so this needs a deliberate cross-axis coverage-semantics decision (e.g. an assessed-vs-trusted split or a provenance-degraded marker) in a future pass.
  evidence: `engines.CurrencyEngine.run` sets `deps_assessed=inventory.count` unconditionally before the gated `currency_stale_finding` append; `_kev_enrichment` is the shipped precedent 6.5 was contractually required to mirror ("exactly as `_kev_enrichment` gates on `fail_on_kev`"). Raised by the Blind Hunter review pass; internally coherent with 6.4, but 6.5 is the story that made the dissonance reachable on a second axis.

  status: open
  severity: low
  owner: warden

  verified: 2026-07-30 — CONFIRMED STILL OPEN, and the ordering the entry describes is visible in one screen. `engines.py:1850-1857` appends `currency_stale_finding(unavailable=currency_data is None)` under the gate, and the coverage block immediately after at `:1863` still sets `deps_assessed=inventory.count` unconditionally — so the same `EngineResult` reports 100% assessed alongside the whole-axis `indeterminate` provenance finding. The 6.4 mirror is intact too (`LicenseEngine` at `:1804` has the identical shape), so this is still the cross-axis coverage-semantics decision the entry called for, not a currency-local fix.
## Deferred from: code review of spec-6-7-epss-feed-the-min-epss-gate (2026-07-24, Blind Hunter + Edge Case Hunter)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/projects/pyforge-warden/implementation-artifacts/spec-6-5-two-mode-policy-integration.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-11-11 — still-open — DW-6-5-3: `CurrencyEngine.run` appends the whole-axis stale finding (engines.py:1976-1985) and still reports `deps_assessed=inventory.count` (engines.py:1992); `LicenseEngine` keeps the same shape (engines.py:1937).

## DW-6-7-1 — `OsvParse.kev_candidates` (the finding.id -> CVE-alias-tuple mapping populated at OSV-parse time…

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-multi-axis-expansion-license-currency-kev-epss-a/tickets/story-epss-feed-the-min-epss-gate-plan.md`
  summary: `OsvParse.kev_candidates` (the finding.id -> CVE-alias-tuple mapping populated at OSV-parse time) is named for its original, KEV-exclusive purpose, but Story 6.7 now feeds the SAME collection into EPSS matching too (`_stamp_epss(..., parse.kev_candidates)`) — it is now generically "the per-finding CVE candidate set any feed enrichment matches against," not KEV-specific data, and the name no longer reflects that. A future third feed consumer would compound the confusion. Renaming it (e.g. to `advisory_candidates`) touches call sites in both the KEV (6.4) and EPSS (6.7) paths, which is a naming-only refactor across two already-shipped/shipping stories, not a single-story patch.
  evidence: `vuln.py`'s `OsvParse.kev_candidates` field (Story 6.4) is read verbatim by both `engines._stamp_kev` and the new `engines._stamp_epss` (Story 6.7's Boundaries explicitly mandate this reuse — "no new candidate-collection mechanism"). Raised by the Blind Hunter review pass (naming/maintainability, not a behavior defect).

  status: open
  severity: low
  owner: warden

  verified: 2026-07-30 — `OsvParse.kev_candidates` is unchanged and now has a second consumer — `vuln.py:85` records that Story 6.7 'reuses `OsvParse.kev_candidates` verbatim'; see also `:122` and `:915`.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/projects/pyforge-warden/implementation-artifacts/spec-6-7-epss-feed-the-min-epss-gate.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-11-11 — still-open — the field is still `kev_candidates` (vuln.py:964) and still feeds EPSS too (vuln.py:85, vuln.py:1127).

## DW-6-7-2 — The EPSS cache reuses `feeds.DEFAULT_FEED_MAX_AGE_DAYS` (7 days) unchanged — the same shared con…

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-multi-axis-expansion-license-currency-kev-epss-a/tickets/story-epss-feed-the-min-epss-gate-plan.md`
  summary: The EPSS cache reuses `feeds.DEFAULT_FEED_MAX_AGE_DAYS` (7 days) unchanged — the same shared constant KEV and endoflife.date use — without reconsidering whether it fits EPSS's own publication cadence. FIRST.org republishes EPSS scores daily and a CVE's score can shift materially within days of active exploitation, so a week-old cached score is treated as fully "fresh" for the entire week; this is arguably the best-fit feed of the three for the existing default (a daily feed, a 7-day ceiling), but the fit was never deliberately evaluated — it was inherited because Story 6.7's boundaries forbid new staleness logic ("`feeds.py` owns cache location/lifecycle/staleness math... no new cache-root or staleness logic"). Same underlying tuning question already ledgered for the endoflife.date feed above; a cross-feed staleness-defaults pass could address both at once.
  evidence: `feeds.py`'s `_epss_enrichment`/`epss_cache_path` reuse `feeds.DEFAULT_FEED_MAX_AGE_DAYS` (7) with no EPSS-specific override; no code path in this diff computes or considers EPSS's real-world update frequency. Raised by the Blind Hunter review pass (product/tuning, not a code defect).

  status: open
  severity: low
  owner: warden

  verified: 2026-07-30 — No EPSS-specific max-age constant exists; the EPSS path still resolves through `feeds.DEFAULT_FEED_MAX_AGE_DAYS` (`feeds.py:98`).
## Deferred from: follow-up code review of spec-6-7-epss-feed-the-min-epss-gate (2026-07-24, bmad-agent-dev follow-up review pass)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/projects/pyforge-warden/implementation-artifacts/spec-6-7-epss-feed-the-min-epss-gate.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-11-11 — still-open — DW-6-7-2: EPSS still uses the shared seven-day age (feeds.py:99, read for EPSS at engines.py:1368); no EPSS-specific age exists.

## DW-6-7-3 — The real FIRST.org EPSS feed (~290k rows, republished daily) was poured into cache conventions s…

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-multi-axis-expansion-license-currency-kev-epss-a/tickets/story-epss-feed-the-min-epss-gate-plan.md`
  summary: The real FIRST.org EPSS feed (~290k rows, republished daily) was poured into cache conventions sized for KEV's ~1.3k entries with no recorded size consideration — `write_epss_cache` pretty-prints with `indent=2, sort_keys=True` (roughly doubling a multi-tens-of-MB cache file), every `OsvEngine.run` re-reads and `json.loads` the ENTIRE document into a ~290k-entry dict even for a 3-dependency scan, and `refresh_epss_feed.py` simultaneously buffers the raw gzip, the full decompressed string, a `splitlines()` list, and the normalized score list (~100MB+ peak). Nothing misbehaves at toy-fixture scale — which is exactly the only scale the test suite exercises — so a real-feed performance/footprint evaluation (compact separators, streaming parse, or a per-run parsed-catalog cache) needs its own deliberate pass; changing only the EPSS copy also diverges from the shared write-shape the KEV/endoflife siblings establish.
  evidence: KEV's shipped catalog is ~1.3k entries vs EPSS's ~290k published rows; `feeds.write_epss_cache` mirrors `write_kev_cache`'s `indent=2, sort_keys=True` verbatim (spec boundary: "siblings of the KEV trio, same shape"); `engines._epss_enrichment` calls `feeds.load_epss_scores(path)` unconditionally per run with no memoization. Raised by the follow-up Blind Hunter pass (real-feed performance regression invisible to the suite).

  status: open
  severity: low
  owner: warden

  verified: 2026-07-30 — CONFIRMED STILL OPEN on all three counts. (1) Pretty-printing unchanged: `feeds.py:249`, `:318` and `:406` all still call `json.dump(document, fh, indent=2, sort_keys=True)` — the EPSS copy at `:406` still mirrors KEV's shape verbatim. (2) No memoization: `load_epss_scores` (`feeds.py:334`) still does a whole-file `path.read_text()` then `json.loads(raw)`, and `engines.py:1212` still calls it per-run with no `lru_cache`/`@cache` anywhere in `engines.py` or `feeds.py`. (3) The refresh script still holds all four buffers live: `scripts/refresh_epss_feed.py:80` `raw_gzip = response.read()`, `:82` `gzip.decompress(raw_gzip).decode("utf-8")`, `:92` `raw_csv.splitlines()`. One change since authoring, and it cuts the wrong way: a review added a per-entry finite/`[0,1]` domain filter inside `load_epss_scores`, so every one of the ~290k entries now costs slightly MORE per load, not less.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/2 present (absent: _bmad-output/projects/pyforge-warden/implementation-artifacts/spec-6-7-epss-feed-the-min-epss-gate.md, scripts/refresh_epss_feed.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-11-11 — still-open — all three counts hold. The cache writers still pretty-print (feeds.py:239, :287, :357, now through `atomic_write_text`); `load_epss_scores` still reads and parses the whole file (feeds.py:315, :319) on every run (engines.py:1361) with no memoization; pyforge-warden/scripts/refresh_epss_feed.py:80, :82 and :92 still hold the gzip, the decoded text and the split lines at once.

## DW-6-7-4 — The `feeds.py` atomic-write shape now carries FOUR copies of a latent double-close: if `json.dum…

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-multi-axis-expansion-license-currency-kev-epss-a/tickets/story-epss-feed-the-min-epss-gate-plan.md`
  summary: The `feeds.py` atomic-write shape now carries FOUR copies of a latent double-close: if `json.dump` raises inside the `with os.fdopen(handle, ...)` block, the context manager closes the fd, then the `except BaseException` handler calls `os.close(handle)` a second time — normally a swallowed EBADF, but in any threaded embedder that fd number may already have been reused, silently closing a stranger's file descriptor. `write_epss_cache` (Story 6.7) is the newest copy, deliberately mirroring `write_kev_cache`/`write_endoflife_cache` "verbatim" per its spec boundary; the unified fix (an fh-opened flag, or closing only pre-fdopen) spans the KEV and endoflife writers that 6.7's own Never-list forbids touching, so it needs a dedicated cross-feed pass.
  evidence: `feeds.py`'s three `write_*_cache` functions (KEV, endoflife, EPSS) share the identical `except BaseException: os.close(handle)` recovery after an `os.fdopen` context manager that already owns (and closes) the same handle; `os.fdopen` docs — the file object takes ownership of the fd. Raised independently by both the follow-up Blind Hunter and Edge Case Hunter passes (latent, unreproducible-when-it-fires class).

  status: done 2026-07-30

  verified: 2026-07-30 — ALREADY RESOLVED. All three atomic-write sites (`feeds.py:257-260`, `:322-325`, `:410-413`) now wrap `os.close(handle)` in `try/except OSError: pass`, with a comment stating the intent — 'tolerate EBADF rather than double-close'. The latent double-close is defused at every site; the entry's 'four copies' is now three, all guarded.

  verified: 2026-09-02 — done — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/projects/pyforge-warden/implementation-artifacts/spec-6-7-epss-feed-the-min-epss-gate.md); ledger status mapped to done; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-6-7-5 — The conformance-suite helper trio is now duplicated wholesale across feed-enrichment test files…

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-multi-axis-expansion-license-currency-kev-epss-a/tickets/story-epss-feed-the-min-epss-gate-plan.md`
  summary: The conformance-suite helper trio is now duplicated wholesale across feed-enrichment test files — `run_scan`/`parse_report` exist verbatim in three files and `load_schema` in four (`test_scan_harness.py`, `test_kev_enrichment.py`, `test_report_schema.py`, `test_epss_enrichment.py`), plus re-copied `_osv_scanner_bin`/`_load_osv_builder`/fixture constants from `test_kev_enrichment.py` — every copy is a future drift site (a schema-path or CLI-invocation change now needs four synchronized edits). Consolidating into a shared `tests/conformance/conftest.py` (or helpers module) touches the pre-existing 1.x/6.4 test files outside any single story's diff, so it needs its own test-infrastructure pass.
  evidence: `grep -l "def run_scan" tests/conformance/` matches test_scan_harness.py, test_kev_enrichment.py, and test_epss_enrichment.py; `def load_schema` additionally in test_report_schema.py; Story 6.7's file re-copies were spec-directed ("mirrors test_kev_enrichment.py's 10-test structure"). Raised by the follow-up Blind Hunter pass (maintainability, not behavior).

  status: open
  severity: low
  owner: warden

  verified: 2026-07-30 — CONFIRMED STILL OPEN and MEASURABLY WORSE — the duplication roughly doubled while the prescribed fix was never started. There is still no `tests/conformance/conftest.py` (file does not exist). Counted by hand today vs the entry's own figures: `def run_scan` 3 → **5** files (adds `test_engine_parallelism.py`, `test_fix_pr_actuator.py`); `def parse_report` 3 → **6** (adds those two plus `test_dogfood.py`); `def load_schema` 4 → **8** (adds `test_engine_parallelism.py`, `test_fix_pr_actuator.py`, `test_baseline_grandfathering.py`, `test_dogfood.py`). `_osv_scanner_bin` sits in 4 files and `_load_osv_builder` in 2. A schema-path or CLI-invocation change now needs EIGHT synchronized edits, not four.
## Deferred from: code review of spec-6-8-baseline-grandfathering (2026-07-24, bmad-agent-dev review pass)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/2 present (absent: _bmad-output/projects/pyforge-warden/implementation-artifacts/spec-6-7-epss-feed-the-min-epss-gate.md, tests/conformance/conftest.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-11-11 — still-open — DW-6-7-5: wider again. Under pyforge-warden/tests, `def run_scan` is in 5 files, `def parse_report` in 6 and `def load_schema` in 10 (8 integration modules and 2 unit modules); the conformance suite now lives in pyforge-warden/tests/integration/ (e.g. pyforge-warden/tests/integration/test_scan_harness.py:69) and still has no shared helper module.

## DW-6-8-1 — `architecture.md`'s "Project Structure" tree (§ around the `waiver.py`/`report.py`/`verdict.py`…

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-multi-axis-expansion-license-currency-kev-epss-a/tickets/story-baseline-grandfathering-plan.md`
  summary: `architecture.md`'s "Project Structure" tree (§ around the `waiver.py`/`report.py`/`verdict.py` entries) is stale for the whole of Epic 6 — it lists none of `license.py`, `currency.py`, `feeds.py`, `actuator.py`, or the FR39 baseline addition to `waiver.py`, even though 6.2/6.3/6.4/6.7/6.8 have all now shipped. This story's own review corrected the (separate) "Module structure" list and the F8/FR39 prose bullets to reflect the single-module `waiver.py` design (see the same file's Architectural-deltas section, corrected 2026-07-24), but the older "Project Structure" tree was already out of date before this story and stayed out of date after it — a full Epic-6 reconciliation of that specific tree is out of this story's scope.
  evidence: The "Project Structure" tree of the station's `architecture.md` (the block containing `waiver.py               # FR24-26 — .yaml read (safe_load) + --bypass stanza (safe_dump)`) has no sibling entries for any Epic 6 module; the separate "Module structure" list a few hundred lines earlier in the same file DOES track them (and was corrected by this review pass for the baseline/waiver consolidation). Raised by the Blind Hunter review pass (documentation drift, not a code defect).

  status: open
  severity: low
  owner: warden

  verified: 2026-07-30 — CONFIRMED STILL OPEN, decisively — the tree is unchanged. `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/architecture-pyforge-warden-2026-07-14/architecture-pyforge-warden-2026-07-14.md:265-300` still lists `waiver.py` with the exact stale comment this entry quoted ('# FR24-26 — .yaml read (safe_load) + --bypass stanza (safe_dump)', no FR39 baseline mention) and carries NO entry for `license.py`, `currency.py`, `feeds.py` or `actuator.py`. The entry's distinction also still holds: those modules DO appear elsewhere in the same file (the 'Module structure' list — license.py ×1, currency.py ×1, feeds.py ×6, actuator.py ×2), just never in the Project Structure tree. Note `:238` declares that tree 'authoritative' where the two disagree, so the stale copy is the one that wins.

## Deferred from: follow-up code review of spec-6-8-baseline-grandfathering (2026-07-24, bmad-agent-dev follow-up review pass)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/2 present (absent: the station's architecture.md, _bmad-output/projects/pyforge-warden/implementation-artifacts/spec-6-8-baseline-grandfathering.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-11-11 — still-open — DW-6-8-1: the Project Structure tree still lists `waiver.py` with the stale comment (_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/architecture-pyforge-warden-2026-07-14/architecture-pyforge-warden-2026-07-14.md:298) and no `license.py`, `currency.py`, `feeds.py` or `actuator.py`; they appear only in the module list (ARCHITECTURE-SPINE.md:231-238).

## DW-6-8-2 — `--baseline-emit` stamps every proposed entry with `expires_at = now + waiver_default_expiry_day…

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-multi-axis-expansion-license-currency-kev-epss-a/tickets/story-baseline-grandfathering-plan.md`
  summary: `--baseline-emit` stamps every proposed entry with `expires_at = now + waiver_default_expiry_days` (default 14) — the WAIVER lifecycle's short-leash default reused unexamined for the baseline's different lifecycle (bulk adoption-time debt vs an individually-signed short-term exception), so a team that commits the emitted file unedited has its entire grandfathered set expire simultaneously two weeks after adoption. The dates are visible in the emitted YAML and the human owns the file (this pass patched the help text to disclose the stamping), but whether baselines deserve their own, longer default (a `baseline_default_expiry_days` config key or `--baseline-emit`-side knob) is a product decision no story has made — the 6.8 spec resolved emit behavior purely by mirroring `emit_bypass_stanza`.
  evidence: `cli.py`'s `--baseline-emit` block calls `emit_baseline_stanza(rungs, now=now, expiry_days=config.waiver_default_expiry_days)`; `config.py` defines `waiver_default_expiry_days: int = 14` with no baseline-specific sibling; the 6.8 review pass added the disclosure to the flag's help text but deliberately did not invent a new config surface. Raised by the follow-up Blind Hunter pass (lifecycle/product tuning, not a code defect).

  status: open
  severity: low
  owner: warden

  verified: 2026-07-30 — `cli.py:686` still documents the stamp as `expires_at = now + waiver_default_expiry_days`; behaviour unchanged.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/projects/pyforge-warden/implementation-artifacts/spec-6-8-baseline-grandfathering.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-11-11 — still-open — `--baseline-emit` still stamps with `config.waiver_default_expiry_days` (cli.py:1568), default 14 (config.py:253); no baseline-specific key exists.

## DW-6-8-3 — An EXPIRED suppression (waiver or baseline) is invisible in the machine-readable contract: `supp…

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-multi-axis-expansion-license-currency-kev-epss-a/tickets/story-baseline-grandfathering-plan.md`
  summary: An EXPIRED suppression (waiver or baseline) is invisible in the machine-readable contract: `suppressions[]` carries applied entries only, and the `[waiver-expired]`/`[baseline-expired]` notices exist solely in `render_text`'s free-text output — so a `--format json` CI consumer cannot distinguish "a new finding appeared" from "a previously-suppressed finding re-blocked because its entry expired." Pre-existing shape from Story 3.3/6.1 (expired waivers were already text-only); Story 6.8 widens the blast radius (a whole grandfathered set can expire at once) but is spec-barred from touching `report-schema.json`/`models.py` ("no 6.x producer story may widen the schema"), so a schema-level `expired_suppressions[]` (or equivalent) needs a dedicated schema-versioned pass covering both origins at once.
  evidence: `report.py` threads `expired_waivers`/`expired_baseline` into `render_text` only; `assemble_report`/`ComplianceReport` accept no expired-notice input; `report-schema.json` has no expired-suppression slot anywhere; conformance test `test_expired_baseline_entry_reblocks_the_finding` shows the JSON document with `suppressions=[]` and no other machine-readable trace. Raised by the follow-up Blind Hunter pass (observability gap in the primary CI surface).

  status: open
  severity: low
  owner: warden

  verified: 2026-07-30 — Neither `models.py` nor `data/report-schema.json` contains any `expired` handling — an expired suppression is still invisible in the machine-readable contract.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/projects/pyforge-warden/implementation-artifacts/spec-6-8-baseline-grandfathering.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-11-11 — still-open — expired notices still reach only `render_text` (report.py:693); models.py and data/report-schema.json have no expired-suppression field (no `expired` in either file).

## DW-6-8-4 — `report-schema.json`'s top-level `suppressions` description (the `"description"` string on the `…

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-multi-axis-expansion-license-currency-kev-epss-a/tickets/story-baseline-grandfathering-plan.md`
  summary: `report-schema.json`'s top-level `suppressions` description (the `"description"` string on the `suppressions` array property, ~line 150) still reads "Story 6.1 populates only the waiver half" — factually stale now that Story 6.8 ships the `origin="baseline"` producer, and self-contradicting within the same file (the `suppressedFinding` def's own description at ~line 551 already says "Story 6.8 the baseline half"). A one-string description fix, but the 6.8 spec froze `report-schema.json` as UNTOUCHED, so it belongs to whichever next story (or maintenance pass) is allowed to touch the schema file.
  evidence: `src/pyforge/warden/data/report-schema.json` line ~150: "Story 6.1 populates only the waiver half; absent/[] on a scan with no applied waivers." vs line ~551's suppressedFinding description: "(Story 6.1 wires the waiver half; Story 6.8 the baseline half)". The file is absent from the 6.8 diff (spec Always-constraint: "models.py/report-schema.json are UNTOUCHED"). Raised by the follow-up Blind Hunter pass (stale contract prose, no behavioral impact — descriptions are non-normative).

  status: open
  severity: low
  owner: warden

  verified: 2026-07-30 — CONFIRMED STILL OPEN, and both halves of the self-contradiction are still in the file verbatim. `data/report-schema.json:150` still reads 'Story 6.1 populates only the waiver half; absent/[] on a scan with no applied waivers.' while `:551` already says '(Story 6.1 wires the waiver half; Story 6.8 the baseline half)'. Still a one-string fix awaiting a story permitted to touch the schema file.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/2 present (absent: _bmad-output/projects/pyforge-warden/implementation-artifacts/spec-6-8-baseline-grandfathering.md, src/pyforge/warden/data/report-schema.json); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-11-11 — still-open — the stale description is still at data/report-schema.json:150 ('Story 6.1 populates only the waiver half'), against data/report-schema.json:555.

## DW-6-8-5 — `load_waivers` still parses with plain `yaml.safe_load`, which silently keeps the LAST of two du…

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-multi-axis-expansion-license-currency-kev-epss-a/tickets/story-baseline-grandfathering-plan.md`
  summary: `load_waivers` still parses with plain `yaml.safe_load`, which silently keeps the LAST of two duplicate mapping keys — two `waivers:` sections in one `.warden-waivers.yaml` (or a duplicated field inside one entry) silently drop the earlier occurrence before `_validate_document`'s duplicate-*id* check can see it. The 6.8 follow-up review fixed exactly this for the BASELINE loader (`_UniqueKeySafeLoader`, a SafeLoader restriction that raises on duplicate keys), but the 6.8 spec's Never-list forbids any edit to `load_waivers`/the waiver-only path, so extending the same loader to the waiver side needs its own small pass (fail direction is closed — dropped entries re-gate rather than suppress — which is why this is deferred, not urgent).
  evidence: `waiver.py`'s `load_waivers` uses `yaml.safe_load(handle)` directly; `_UniqueKeySafeLoader` (added by the 6.8 follow-up review) is wired into `load_baseline` only, with its docstring explicitly recording "load_waivers deliberately keeps stock yaml.safe_load (this story may not alter the waiver-only path)". Confirmed empirically by the Edge Case Hunter pass (PyYAML last-wins on duplicate keys, both loaders affected pre-fix).

  status: resolved
  resolution: 2026-11-30 — fixed: load_waivers parses with _UniqueKeySafeLoader so a duplicate mapping key raises WaiverParseError (src/shared/packages/pyforge-warden/src/pyforge/warden/waiver.py:471); test `tests/unit/test_waiver_duplicate_key.py::test_waivers_duplicate_top_level_key_raises_parse_error` (Cursor pilot, Story 38.1)
  severity: low
  owner: warden

  verified: 2026-07-30 — `waiver.py:508-520` still parses with plain `yaml.safe_load` and its own docstring reaffirms safe_load-only; no duplicate-key guard was added.
## Deferred from: code review of spec-5-1-actionable-diagnostics-safe-by-default-posture (2026-07-24, Blind Hunter + Edge Case Hunter)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/projects/pyforge-warden/implementation-artifacts/spec-6-8-baseline-grandfathering.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-11-11 — still-open — DW-6-8-5: `load_waivers` still parses with plain `yaml.safe_load` (waiver.py:469); `_UniqueKeySafeLoader` (waiver.py:475) still serves the baseline loader only.

## DW-5-1-1 — A hygiene-axis remediation line's manifest+location clause is frequently unavailable because `hy…

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-fleet-readiness-adoption-on-ramp/tickets/story-actionable-diagnostics-safe-by-default-posture-plan.md`
  summary: A hygiene-axis remediation line's manifest+location clause is frequently unavailable because `hygiene.py`'s `_record_to_finding` sets `Finding.subject` to deptry's raw import-module name (e.g. `yaml`, `bs4`, `PIL`, `sklearn`), not the declaring distribution/component name — and this codebase has no existing correlation table from an import name back to a component. `render_text`'s manifest-location lookup (keyed by component name, now also by `pypi_identity.name`) simply omits the clause for these cases, which is spec-compliant (AC1 says "(when known)") but leaves the location half of AC1's promise silently absent for a large share of real-world hygiene findings. A real fix needs an import-name→distribution mapping, which is a substantially larger effort (adjacent to `mapping.py`'s domain) than this story's scope.
  evidence: `hygiene.py:543` sets `subject=module` (the raw deptry-reported import name); the module's own docstring (lines ~17-22) already documents that a module name is "not a distribution name" and cites real examples (PyYAML→yaml, beautifulsoup4→bs4, Pillow→PIL, scikit-learn→sklearn). Raised by the Blind Hunter review pass.
  status: open
  severity: low
  owner: warden

  verified: 2026-07-30 — CONFIRMED STILL OPEN — `hygiene.py:543` still sets `subject=module` (deptry's raw import name). No import-name→distribution correlation table was added, so the manifest-location clause is still silently omitted for hygiene findings.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/projects/pyforge-warden/implementation-artifacts/spec-5-1-actionable-diagnostics-safe-by-default-posture.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-11-11 — still-open — hygiene.py:525 still sets `subject=module` (deptry's import name); the package has no import-name to distribution table.

## DW-5-1-2 — `--doctor` silently no-ops every other `scan` flag it's combined with (`--sbom-output`, `--basel…

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-fleet-readiness-adoption-on-ramp/tickets/story-actionable-diagnostics-safe-by-default-posture-plan.md`
  summary: `--doctor` silently no-ops every other `scan` flag it's combined with (`--sbom-output`, `--baseline`, `--fail-on`, `--allow-licenses`/`--deny-licenses`, `--warn-only`, `--open-fix-prs`/`--fix-prs-dry-run`, etc.) since `_run_doctor` dispatches before any of them are read, with no warning that they were ignored. Low-priority UX polish (no incorrect security/policy behavior results — the flags are simply never consulted), not a functional defect; a future story could add a stderr note when `--doctor` coexists with a policy-affecting flag.
  evidence: `main()`'s `if args.doctor: return _run_doctor(args)` branch (cli.py) precedes `return _run_scan(args)` unconditionally; `_run_doctor` never reads any flag other than `args.path`/`args.format`. Raised by the Blind Hunter review pass.
  status: done 2026-11-11
  severity: low
  owner: warden
  verified: 2026-07-30 — `cli.py:258` still returns `_run_doctor(args)` strictly before the scan path, so every other `scan` flag is still silently no-op'd when `--doctor` is passed.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/projects/pyforge-warden/implementation-artifacts/spec-5-1-actionable-diagnostics-safe-by-default-posture.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-11-11 — done — the fix landed in Story 5.1's own review (2026-07-24, merge d42acfa42a): `_run_doctor` diffs the parsed args against the scan defaults and names every ignored flag on stderr (cli.py:853-877), and pyforge-warden/tests/unit/test_cli_doctor.py:339 pins it. The 2026-07-30 and 2026-09-02 lines read only the dispatch at cli.py:772-774.

## DW-5-1-3 — `report._remediation_line`'s vuln branch recovers the advisory id for display by re-splitting th…

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-fleet-readiness-adoption-on-ramp/tickets/story-actionable-diagnostics-safe-by-default-posture-plan.md`
  summary: `report._remediation_line`'s vuln branch recovers the advisory id for display by re-splitting the finding id (`finding_id.split(":", 2)[1]`), which is already percent-escaped (`_sanitize_id_segment` ran when the id was constructed in `vuln.py`) rather than the raw advisory id available at `Finding`-construction time. A grammar-legal advisory id containing a colon or newline would render its escaped form (e.g. `%3A`) in the human-facing remediation text. Practically unreachable — every real-world advisory id format (GHSA-/CVE-/PYSEC-) never contains a colon or newline — so deferred rather than patched now; a real fix needs either threading the raw advisory id through a second render_text-only side channel or a correct reverse-`_sanitize_id_segment` unescaper.
  evidence: `report.py`'s `_remediation_line` vuln branch splits `finding["id"]` to recover the advisory-id display segment; `vuln.py`'s `_sanitize_id_segment` (via `interfaces._sanitize_id_segment`) already ran on that segment when the id was built. Raised by the Blind Hunter review pass.
  status: open
  severity: low
  owner: warden

  verified: 2026-07-30 — CONFIRMED STILL OPEN, and the pattern has spread. `report.py:619` still recovers the advisory id with `_, advisory_id, _ = finding_id.split(":", 2)` on the already-percent-escaped segment. Three sibling branches now do the same re-split — `:638` (code), `:657` and `:680` (reason) — so a reverse-unescape fix would have four call sites, not one. Still practically unreachable for real GHSA-/CVE-/PYSEC- ids.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/projects/pyforge-warden/implementation-artifacts/spec-5-1-actionable-diagnostics-safe-by-default-posture.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-11-11 — still-open — report.py:636 still re-splits the escaped id, as do report.py:655, :668 and :682.

## DW-5-1-4 — `tests/conftest.py`'s comment describing the ambient offline OSV DB fixture still claims "its ON…

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-fleet-readiness-adoption-on-ramp/tickets/story-actionable-diagnostics-safe-by-default-posture-plan.md`
  summary: `tests/conftest.py`'s comment describing the ambient offline OSV DB fixture still claims "its ONE seeded advisory (`PDOS-FIXTURE-0001`, package `pdos-vuln-fixture`)" — already stale before this story (a `PDOS-FIXTURE-0002` record already existed), and this story's own new `PDOS-FIXTURE-0003` fixture (added for fixed-version extraction coverage) compounds the inaccuracy further. Pre-existing documentation drift, not caused by this story; a one-line comment fix whenever `conftest.py` is next touched.
  evidence: `tests/conftest.py` (~line 277-279) vs `tests/fixtures/osv-db/pypi/` containing `PDOS-FIXTURE-0001.json`, `PDOS-FIXTURE-0002.json`, and (as of this story) `PDOS-FIXTURE-0003.json`. Raised by the Blind Hunter review pass.
  status: open
  severity: low
  owner: warden

  verified: 2026-07-30 — CONFIRMED STILL OPEN and now understated by one more fixture than when written. `tests/conftest.py:278` still claims the single '(`PDOS-FIXTURE-0001`, package `pdos-vuln-fixture`)', while `tests/fixtures/osv-db/pypi/` holds FOUR records: `PDOS-FIXTURE-0001.json`, `-0002.json`, `-0003.json` and `PDOS-KEV-FIXTURE-0001.json` — the KEV fixture landed after this entry was authored.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/3 present (absent: _bmad-output/projects/pyforge-warden/implementation-artifacts/spec-5-1-actionable-diagnostics-safe-by-default-posture.md, tests/conftest.py, tests/fixtures/osv-db/pypi/); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-11-11 — still-open — pyforge-warden/tests/conftest.py:271-272 still names one seeded advisory, while pyforge-warden/tests/fixtures/osv-db/pypi/ holds four records (PDOS-FIXTURE-0001 to -0003 and PDOS-KEV-FIXTURE-0001).

## DW-5-1-5 — The literal argv `["deptry", "--version"]` / `["osv-scanner", "--version"]` now exists independe…

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-fleet-readiness-adoption-on-ramp/tickets/story-actionable-diagnostics-safe-by-default-posture-plan.md`
  summary: The literal argv `["deptry", "--version"]` / `["osv-scanner", "--version"]` now exists independently at three call sites (`DeptryEngine.run`'s own pre-flight, `OsvEngine.run`'s own pre-flight, and the new `run_doctor_checks`) with no shared constant — a future rename or flag change to either pre-flight invocation has to be applied at all three by hand. Pre-existing duplication pattern between the two engines' own pre-flights (Story 6.6) that this story's doctor aggregation extends to a third site rather than introduces fresh; low value to fix in isolation without also touching the two already-shipped, already-tested engine call sites.
  evidence: `engines.py` — `DeptryEngine.run`'s pre-flight, `OsvEngine.run`'s pre-flight, and the new `run_doctor_checks` each declare the same two argv literals locally. Raised by the Blind Hunter review pass.

  status: resolved
  resolution: 2026-11-30 — fixed: one DEPTRY_VERSION_ARGV / OSV_SCANNER_VERSION_ARGV module constant per engine; all four --version call sites read it (src/shared/packages/pyforge-warden/src/pyforge/warden/engines.py:177); test `tests/unit/test_engine_version_argv.py::test_version_argv_constants_reach_self_check_and_engine_preflight` (Cursor pilot, Story 38.1)
  severity: low
  owner: warden

  verified: 2026-07-30 — The literal argv still exists at FOUR sites: `engines.py:725`, `:732`, `:947`, `:1485`.
## Deferred from: follow-up code review of spec-5-1-actionable-diagnostics-safe-by-default-posture (2026-07-24, bmad-agent-dev follow-up review pass)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/projects/pyforge-warden/implementation-artifacts/spec-5-1-actionable-diagnostics-safe-by-default-posture.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-11-11 — still-open — DW-5-1-5: the argv literals sit at four sites: engines.py:898 and :905 (doctor), engines.py:1113 (deptry) and engines.py:1628 (osv-scanner).

## DW-5-1-6 — `vuln._extract_fixed_version` takes the FIRST well-formed `fixed` event in document order (an in…

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-fleet-readiness-adoption-on-ramp/tickets/story-actionable-diagnostics-safe-by-default-posture-plan.md`
  summary: `vuln._extract_fixed_version` takes the FIRST well-formed `fixed` event in document order (an intent-contract-recorded design decision), which for real multi-branch backport advisories (Django/DRF/cryptography-style — one `affected[]` entry or range per release series, oldest branch listed first) typically yields the OLDEST branch's fix, so the remediation line can advise "upgrade django to >= 3.2.20 to resolve GHSA-…" to a user whose installed 4.2.1 already satisfies that bound — self-contradictory, unactionable advice. Taking the MAX well-formed fixed event instead would be universally sufficient (upgrading to the highest fixed version always resolves the advisory) at identical cost and still without any semver-range resolution — but "take the FIRST well-formed fixed event" is written inside the spec's intent contract (Block If), so changing the selection rule needs a spec-level decision, not a review patch.
  evidence: `vuln.py`'s `_extract_fixed_version` returns on the first `isinstance(fixed, str) and fixed` hit across `affected[].ranges[].events[]` in document order; the 5.1 spec's Block If section records "take the FIRST well-formed fixed event found for that advisory … do not build a full semver-range resolver". Both the initial Blind Hunter pass's wording concern ("to resolve" overclaims sufficiency) and this follow-up pass's oldest-branch scenario describe the same selection-rule root cause. Raised by the follow-up Blind Hunter pass.
  status: open
  severity: low
  owner: warden
  verified: 2026-07-30 — `vuln.py:744-750` — `_extract_fixed_version`'s own docstring still specifies the FIRST well-formed `fixed` event in document order.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/projects/pyforge-warden/implementation-artifacts/spec-5-1-actionable-diagnostics-safe-by-default-posture.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-11-11 — still-open — `_extract_fixed_version` still takes the first well-formed `fixed` event in document order (vuln.py:782-784).

## DW-5-1-7 — The remediation line's manifest-location clause unions provenance across ALL same-named componen…

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-fleet-readiness-adoption-on-ramp/tickets/story-actionable-diagnostics-safe-by-default-posture-plan.md`
  summary: The remediation line's manifest-location clause unions provenance across ALL same-named components regardless of version (the first review pass's deliberate anti-clobber fix), so a version-bearing finding (`vuln:GHSA-x:foo@1.0.0`) on a project declaring `foo==1.0.0` only in `requirements.txt` and `foo==2.0.0` in `pixi.toml` renders "declared in pixi.toml [dependencies]; requirements.txt [requirements]" — listing a manifest that declares only the NON-vulnerable version, steering the operator to edit the wrong file. Version-aware keying (name@version when the finding subject carries a version, falling back to the name union otherwise) would restore precision; it needs per-id-family subject parsing and care not to regress the name-only families (hygiene/license/currency/indeterminate), so it is a contained follow-up rather than a review patch.
  evidence: `cli.py`'s `manifest_locations` build unions `component.provenance` per canonicalized name with no version key; `inventory.py` documents that distinct versions of one name stay distinct components, each with its own provenance. Raised by the follow-up Blind Hunter pass.

  status: open
  severity: low
  owner: warden

  verified: 2026-07-30 — CONFIRMED STILL OPEN — `cli.py:1268-1282` still builds `manifest_locations` with no version component: `keys = [_canonical_subject_key(component.name)]` (`:1277`), optionally plus the pypi identity (`:1279`), then unions provenance on collision (`:1281-1282`). A version-bearing finding still renders every same-named component's manifests, including those declaring only the non-vulnerable version.
## Deferred from: second follow-up code review of spec-5-1-actionable-diagnostics-safe-by-default-posture (2026-07-24, bmad-agent-dev third review pass)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/projects/pyforge-warden/implementation-artifacts/spec-5-1-actionable-diagnostics-safe-by-default-posture.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-11-11 — still-open — DW-5-1-7: the map moved to manifest_locations.py (Story 16.6) and still keys by name only: manifest_locations.py:38-42 unions provenance per canonical name, with no version.

## DW-5-1-8 — The `manifest_locations` lookup applies PEP-503 canonicalization (`_canonical_subject_key`) to E…

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-fleet-readiness-adoption-on-ramp/tickets/story-actionable-diagnostics-safe-by-default-posture-plan.md`
  summary: The `manifest_locations` lookup applies PEP-503 canonicalization (`_canonical_subject_key`) to EVERY component name, but the collapse is only semantically valid in the PyPI namespace — conda treats separator-twins (`importlib-metadata` vs `importlib_metadata`, both real distinct conda-forge packages) as different packages, so an environment declaring both merges their declaration sites under one canonical key and a remediation line for either can name the other's manifest location. A correct fix needs an exact-match-first lookup (raw component-name keys tried before the canonical fallback), which reshapes the single-`Mapping` seam `render_text(manifest_locations=...)` currently carries into a two-tier lookup — a contained follow-up, not a review patch, and low consequence (an extra location listed for what is almost always the same upstream project renamed).
  evidence: `cli.py`'s `manifest_locations` build canonicalizes `component.name` unconditionally (`keys = [_canonical_subject_key(component.name)]`) and unions provenance on key collision; `report._canonical_subject_key`'s own docstring justification ("two spellings that collapse together ARE the same PyPI package") holds only for PyPI-namespace names, while the dict is also keyed by conda-native `component.name` for conda/pixi-sourced components. Raised independently by both the Blind Hunter and Edge Case Hunter of the third review pass.

  status: open
  severity: low
  owner: warden

  verified: 2026-07-30 — CONFIRMED STILL OPEN — same code block, the other defect. `cli.py:1277` still applies `_canonical_subject_key(component.name)` unconditionally, with no exact-match-first tier, so conda separator-twins (`importlib-metadata` vs `importlib_metadata` — genuinely distinct conda-forge packages) still collapse to one key and can cross-name each other's manifests.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/projects/pyforge-warden/implementation-artifacts/spec-5-1-actionable-diagnostics-safe-by-default-posture.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-11-11 — still-open — manifest_locations.py:38 still canonicalizes every component name with `_canonical_subject_key`, conda names included; there is no exact-match tier.

### DW-FU-5-1: Follow-up review still recommended for 5-1-actionable-diagnostics-safe-by-default-posture after the damping cap was spent
origin: review-budget-followup
source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-fleet-readiness-adoption-on-ramp/tickets/story-actionable-diagnostics-safe-by-default-posture-plan.md`
owner: warden
severity: low
reason: The follow-up-review damping cap (limits.max_followup_reviews = 1) was spent with the story finalized (status: done, verify green) while the review pass still recommended an independent follow-up. The work was committed by bmad-loop run 20260724-162245-3440; this entry preserves the lingering recommendation for a deliberate later review.
status: open

verified: 2026-07-30 — CONFIRMED STILL OPEN — same as its 6-3 twin, and by the same measurement. No review artifact for `5-1-actionable-diagnostics-safe-by-default-posture` exists anywhere in the planning folder; the story slug matches only the sprint ledger file and this ledger. The damping cap spent its one follow-up and the recommendation has sat unactioned since 2026-07-24.

## Deferred from: code review of spec-5-2-fleet-scale-validation-corpus-oracle-maturation (2026-07-24, bmad-agent-dev review pass)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

verified: 2026-11-11 — still-open — DW-FU-5-1: no review of 5-1-actionable-diagnostics-safe-by-default-posture exists: `grep -rln 5-1-actionable-diagnostics-safe-by-default-posture _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/` exits 0 naming only the sprint ledger and this ledger.

## DW-5-2-1 — The new `ThreadPoolExecutor`-based 4-axis engine fan-out in `cli.py`'s `_run_scan` changes SIGIN…

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-fleet-readiness-adoption-on-ramp/tickets/story-fleet-scale-validation-corpus-oracle-maturation-plan.md`
  summary: The new `ThreadPoolExecutor`-based 4-axis engine fan-out in `cli.py`'s `_run_scan` changes SIGINT latency versus the pre-5.2 sequential loop — `with ThreadPoolExecutor(...) as pool:`'s `__exit__` unconditionally calls `shutdown(wait=True)`, so a `KeyboardInterrupt` raised while `future.result()` is blocked must wait for every already-started engine (including any in-flight deptry/osv-scanner subprocess) to finish before it can propagate, whereas the old loop had at most one engine in flight at a time.
  evidence: `concurrent.futures.Executor.__exit__` hardcodes `self.shutdown(wait=True)`, not parameterizable via the context-manager form; fixing this correctly needs manual `pool.shutdown(wait=False, cancel_futures=True)` handling in an except-path around `future.result()`, which touches interrupt-sensitive code (this project already has an explicit top-level `except KeyboardInterrupt`/exit-130 contract in `main()`) — a deliberate, focused change rather than a same-pass patch. Raised independently by both the Blind Hunter and Edge Case Hunter of the Story 5.2 review pass.
  status: open
  severity: low
  owner: warden

  verified: 2026-07-30 — CONFIRMED STILL OPEN — `cli.py:1345` still uses the context-manager form `with ThreadPoolExecutor(max_workers=len(engines_to_run)) as pool:`, whose `__exit__` hardcodes `shutdown(wait=True)`. Zero occurrences of `cancel_futures` or an explicit `pool.shutdown(` anywhere in `cli.py`, so the SIGINT-latency behaviour is exactly as described.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/projects/pyforge-warden/implementation-artifacts/spec-5-2-fleet-scale-validation-corpus-oracle-maturation.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-11-11 — still-open — cli.py:1374 still uses `with ThreadPoolExecutor(...) as pool:`, and cli.py has no `cancel_futures` and no explicit `pool.shutdown(`.

## DW-5-2-2 — `test_extraction_oracle.py`'s corpus-scale comparison excludes any manifest whose raw text match…

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-fleet-readiness-adoption-on-ramp/tickets/story-fleet-scale-validation-corpus-oracle-maturation-plan.md`
  summary: `test_extraction_oracle.py`'s corpus-scale comparison excludes any manifest whose raw text matches `_EXCLUDED_CONSTRUCT_RE` (`compiler(`/`stdlib(`/`pin_subpackage(`) via a plain substring search over the WHOLE file, not parsed structure — a file that merely mentions one of those strings in a comment or a string literal (e.g. an `about.summary` describing "wraps stdlib(json)") is needlessly excluded from the strict per-file comparison, silently and unmeasurably reducing oracle coverage.
  evidence: `_EXCLUDED_CONSTRUCT_RE.search(text)` runs against the full file text read from disk, not against parsed YAML values; conservative in direction (under-compares rather than mis-compares) so it is safety-neutral, not a correctness bug, but a structural (AST-aware) exclusion would be more precise. Raised by the Blind Hunter of the Story 5.2 review pass.
  status: open
  severity: low
  owner: warden

  verified: 2026-07-30 — CONFIRMED STILL OPEN, at two call sites rather than the one implied. `tests/conformance/test_extraction_oracle.py:87` still defines `_EXCLUDED_CONSTRUCT_RE = re.compile(r"compiler\(|stdlib\(|pin_subpackage\(")` and it is still applied as a raw-text `.search(text)` over the whole file at BOTH `:424` and `:480`. No AST-aware exclusion was introduced.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/2 present (absent: _bmad-output/projects/pyforge-warden/implementation-artifacts/spec-5-2-fleet-scale-validation-corpus-oracle-maturation.md, tests/conformance/test_extraction_oracle.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-11-11 — still-open — pyforge-warden/tests/integration/test_extraction_oracle.py:87 still defines the raw-text `_EXCLUDED_CONSTRUCT_RE`, applied to the whole file at :408 and :462.

## DW-5-2-3 — `scripts/harvest_corpus.py`'s `write_sources_md` hardcodes the 3-bullet "Hand-authored" descript…

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-fleet-readiness-adoption-on-ramp/tickets/story-fleet-scale-validation-corpus-oracle-maturation-plan.md`
  summary: `scripts/harvest_corpus.py`'s `write_sources_md` hardcodes the 3-bullet "Hand-authored" description list in prose rather than deriving it from `_HANDAUTHORED_FIXTURES`, so adding/renaming/removing an entry in that dict silently leaves `SOURCES.md`'s prose out of sync with what is actually on disk (the `handauthored` parameter passed into the function is unused, deliberately `del`'d).
  evidence: `write_sources_md`'s hand-authored section is a fixed `lines` literal, unlike its own upstream half (`upstream_lines`, derived live from `_UPSTREAM_OUT.iterdir()`); making the two symmetric needs each `_HANDAUTHORED_FIXTURES` entry to carry a human-readable description alongside its content, a moderate refactor of a dev-only maintenance script. Raised by the Blind Hunter of the Story 5.2 review pass.
  status: open
  severity: low
  owner: warden
  verified: 2026-07-30 — `scripts/harvest_corpus.py:332` still emits the literal `"## Hand-authored"` heading.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/2 present (absent: _bmad-output/projects/pyforge-warden/implementation-artifacts/spec-5-2-fleet-scale-validation-corpus-oracle-maturation.md, scripts/harvest_corpus.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-11-11 — still-open — pyforge-warden/scripts/harvest_corpus.py:332 still writes the fixed 'Hand-authored' list, and :350 still discards the `handauthored` argument.

## DW-5-2-4 — `test_perf_overhead.py`'s `REPRESENTATIVE_TARGET` hardcodes a single corpus feedstock path (`rec…

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-fleet-readiness-adoption-on-ramp/tickets/story-fleet-scale-validation-corpus-oracle-maturation-plan.md`
  summary: `test_perf_overhead.py`'s `REPRESENTATIVE_TARGET` hardcodes a single corpus feedstock path (`recipes/types-lxml`); since `harvest_corpus.py`'s `harvest_recipes()` wipes and fully re-derives the corpus from the live `recipes/` tree on every re-run, a future re-harvest that happens to occur after that specific feedstock is removed upstream would make the test's own "run scripts/harvest_corpus.py" failure-message remedy actively wrong (re-harvesting cannot restore a recipe no longer present in `recipes/`).
  evidence: `test_perf_overhead.py` references the literal path once, with no fallback/discovery logic if it is absent; low likelihood (an established, actively-maintained feedstock) and low consequence (a loud, clearly-worded test failure rather than a silent gap) but a real edge case. Raised by the Edge Case Hunter of the Story 5.2 review pass.

  status: open
  severity: low
  owner: warden

  verified: 2026-07-30 — `tests/conformance/test_perf_overhead.py:53` still hardcodes `REPRESENTATIVE_TARGET`, asserted present at `:96`.
## Deferred from: follow-up code review of spec-5-2-fleet-scale-validation-corpus-oracle-maturation (2026-07-24, bmad-agent-dev follow-up review pass)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 1/3 present (absent: _bmad-output/projects/pyforge-warden/implementation-artifacts/spec-5-2-fleet-scale-validation-corpus-oracle-maturation.md, tests/conformance/test_perf_overhead.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-11-11 — still-open — DW-5-2-4: pyforge-warden/tests/integration/test_perf_overhead.py:53 still hardcodes `types-lxml` (asserted at :90); the fixture is present today (pyforge-warden/tests/fixtures/corpus/recipes/types-lxml).

## DW-5-2-5 — No CI workflow or scheduled runner ever executes the new `pyforge-warden-test-corpus-oracle` pix…

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-fleet-readiness-adoption-on-ramp/tickets/story-fleet-scale-validation-corpus-oracle-maturation-plan.md`
  summary: No CI workflow or scheduled runner ever executes the new `pyforge-warden-test-corpus-oracle` pixi task (`-m slow`), and Story 5.2's whole-module slow-marking moved the 4 pre-existing precision differential-oracle tests (Stories 2.2/2.3) out of the default `pyforge-warden-test` loop with it — so an extractor change that breaks render-parity on the precision fixtures now merges green through the default gate and only surfaces whenever someone manually remembers to run the slow task, far from the offending commit.
  evidence: A sweep of `.github/workflows/` shows no workflow references any pyforge-warden pixi task (pre-existing — the default task was never CI-wired either, but it IS the loop's canonical verify command, which the slow task is not); `pixi.toml`'s `pyforge-warden-test` now carries `-m "not slow"` and `test_extraction_oracle.py` is module-marked slow per the spec's own recorded deviation. Fixing needs repo-level CI/scheduler wiring (out of the story's package scope). Raised by the follow-up Blind Hunter pass.
  status: open
  severity: medium
  owner: steward
  verified: 2026-07-30 — No file under `.github/workflows/` references the corpus-oracle or corpus-test task — nothing schedules or gates it.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 1/2 present (absent: _bmad-output/projects/pyforge-warden/implementation-artifacts/spec-5-2-fleet-scale-validation-corpus-oracle-maturation.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-11-11 — still-open — `git grep -n 'pyforge-warden-test-corpus-oracle' -- .github docs/governance/ci-surfaces.yaml` exits 1: no workflow and no CI surface names the slow lane, defined at pixi.toml:2799. Owner steward: `.github/workflows/` and the CI surface registry are steward's, and the row stays open until steward's lane lands.

## DW-5-2-6 — `.warden-baseline.yaml`'s first entry hardcodes the running interpreter's patch version in its f…

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-fleet-readiness-adoption-on-ramp/tickets/story-fleet-scale-validation-corpus-oracle-maturation-plan.md`
  summary: `.warden-baseline.yaml`'s first entry hardcodes the running interpreter's patch version in its finding id (`currency:unknown:!python-runtime@3.14.6`), so any pixi-environment Python bump silently un-matches it — the finding resurfaces un-grandfathered as report noise (an unbypassed WARN; exit 0 is unaffected since WARN never gates) while the stale entry sits dead in the committed file until the next regeneration.
  evidence: `currency.py` builds the id from `sys.version_info[:3]`; the test suite is insulated only because `tests/conftest.py` writes its ambient endoflife feed with the dynamically-computed interpreter version, whereas the committed baseline froze the opposite, brittle strategy. A version-agnostic baseline id would need a Story 6.8 match-semantics change (out of 5.2's validation-only scope). Raised independently by both reviewers of the follow-up pass.
  status: open
  severity: low
  owner: warden
  verified: 2026-07-30 — `.warden-baseline.yaml:38` still pins the running interpreter's patch version: `currency:unknown:!python-runtime@3.14.6`.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/2 present (absent: _bmad-output/projects/pyforge-warden/implementation-artifacts/spec-5-2-fleet-scale-validation-corpus-oracle-maturation.md, tests/conftest.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-11-11 — still-open — the entry is already dead: pyforge-warden/.warden-baseline.yaml:38 pins `currency:unknown:!python-runtime@3.14.6`, while `pixi run --frozen -e pyforge-warden python -V` exits 0 printing Python 3.14.7, so that finding is no longer grandfathered.

## DW-5-2-7 — All 19 entries in the committed `.warden-baseline.yaml` expire simultaneously at 2027-07-24T00:0…

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-fleet-readiness-adoption-on-ramp/tickets/story-fleet-scale-validation-corpus-oracle-maturation-plan.md`
  summary: All 19 entries in the committed `.warden-baseline.yaml` expire simultaneously at 2027-07-24T00:00:00Z, so on that date the default-suite dogfood test (`test_dogfood.py`'s clean-state half, not slow-marked) and the `pyforge-warden-dogfood` pixi task both go red by calendar with no code change — an unattended loop would triage it as a code regression. The follow-up review pass documented the event and the correct regeneration command (`python scripts/dogfood_scan.py --emit-baseline`) in the baseline file's own header, but the simultaneous-expiry red-day itself remains scheduled; staggering or deliberately re-stamping expiries ahead of the date is the remaining work.
  evidence: `waiver.py` treats an expired exact-id match as unmatched (rung left blocking, expired-notice collected) and `verdict.py` maps INDETERMINATE to exit 1; the six `indeterminate:no-version:*` findings fire in the test environment too, so the failure is deterministic once the wall clock passes the shared expires_at. Expiry-forces-re-review is Story 6.8's intended design — the defect is only the single shared cliff date. Raised independently by both reviewers of the follow-up pass.

  status: open
  severity: medium
  owner: warden

  verified: 2026-07-30 — Confirmed exactly: all 19 entries carry `expires_at: "2027-07-24T00:00:00+00:00"`, and the file's own note at line 31 records the simultaneity.
## Deferred: upstream bug report — pixi-build-python path panic (2026-07-25)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/projects/pyforge-warden/implementation-artifacts/spec-5-2-fleet-scale-validation-corpus-oracle-maturation.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-11-11 — still-open — DW-5-2-7: all 24 entries of pyforge-warden/.warden-baseline.yaml now share `expires_at: 2027-07-24T00:00:00+00:00` (the file's own note, pyforge-warden/.warden-baseline.yaml:31); the count grew from 19 and the cliff date did not move.

## DW-CROSS-CUTTING-1 — `pixi-build-python` 0.8.3 panics with an unsigned byte-index underflow (`tools.rs:461`, `end byt…

- source_spec: cross-cutting (harness; Marshal station)
  summary: `pixi-build-python` 0.8.3 panics with an unsigned byte-index underflow (`tools.rs:461`, `end byte index 18446744073709551608 is out of bounds for string of length 260`) on any source-package build whose `workDirectory` path is long enough — measured 149-char root OK / 162-char root panics; today's failures had ~238-char workDirectories. **A full upstream-ready report is written and tracked at `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/upstream-report-pixi-build-python-path-panic.md` — deliberately NOT filed (operator decision 2026-07-25); submit verbatim when we choose to.** Nothing to pin to: our backend spec is already `version = "0.*"` and conda-forge's newest IS 0.8.3, so a fix lands automatically once published.
  mitigations shipped: (1) `--frozen` on every build line's `[verify]`; (2) loop homes relocated to a short root `~/.bmad-loops/<slug>` via `scripts/bmad-loop-worktree` (`BMAD_LOOP_HOME_ROOT` overrides) — worst-case workDirectory 238 → 192 chars; (3) new-environment lock bootstrap from the short main checkout before a loop line runs frozen.
  related hazard: a *successful* unfrozen re-solve inside a worktree rewrites `pixi.lock` with worktree-absolute `file://` channel paths — toxic to commit via the loop's `git add -A`. Also in the report.
  status: open
  severity: low
  owner: marshal

  verified: 2026-07-30 — CONFIRMED STILL OPEN — the panicking version is still the one pinned. `pixi.lock` resolves `pixi-build-python-0.8.3` on all three platforms (`:3483` linux-64, `:5205` osx-arm64, `:6302` win-64); no bump past the `tools.rs:461` underflow has landed. As with doctor's DW-1-1-2 the trigger is mitigated by the fleet's move to `~/.bmad-loops/` (157–159 char worktree roots vs the ~173 threshold), but the underlying panic is untouched.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; cited paths 2/2 present; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-11-11 — still-open — mitigated, not fixed: pixi.lock now resolves pixi-build-python 0.8.7, not 0.8.3 (pixi.lock:5151, :6930, :8055); whether 0.8.7 fixes the `tools.rs` underflow is not verified here, and the mitigations (short loop-home roots, `--frozen` verify) stand.

### DW-FU-7-1: SourceEvidence carries no de-duplication across multiple observations of the same PackageIdentity (e.g. a package seen both direct and transitive within one CycloneDX document, or across adapters).

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-one-provenance-trail-one-eligibility-answer/tickets/story-sourcecontract-adapters-the-identity-api-plan.md`
  summary: SourceEvidence carries no de-duplication across multiple observations of the same PackageIdentity (e.g. a package seen both direct and transitive within one CycloneDX document, or across adapters).
  evidence: Story 7.2's union computation is the natural owner of duplicate- identity reconciliation (that is what a union does); Story 7.1's adapters intentionally emit one evidence record per observation. Flagged by the Blind Hunter review pass on the 2026-08-22 loopback.
  location: src/shared/packages/pyforge-warden/src/pyforge/warden/sources.py (CycloneDXSourceAdapter.ingest / ManifestSourceAdapter.ingest)
  origin: spec-deferred 6dbc337850e2 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-08-23 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  resolution: 17-1-eligibility-records-its-policy-and-warden-s-other-open-deferrals-close
  verified: 2026-10-03 — src/shared/packages/pyforge-warden/src/pyforge/warden/eligibility.py:166
  status: closed

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-7-1-2: CycloneDXSourceAdapter.validate() never checks the document's specVersion, so an incompatible/very old CycloneDX schema version would be accepted and processed identically to 1.6.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-one-provenance-trail-one-eligibility-answer/tickets/story-sourcecontract-adapters-the-identity-api-plan.md`
  summary: CycloneDXSourceAdapter.validate() never checks the document's specVersion, so an incompatible/very old CycloneDX schema version would be accepted and processed identically to 1.6.
  evidence: The specific fields this adapter reads (purl, name) are stable across CycloneDX versions in practice, so the practical risk is low; a stricter check needs a policy decision on which versions to accept, which is a value judgment beyond this story's scope. Flagged by the Blind Hunter review pass on the 2026-08-22 loopback.
  location: src/shared/packages/pyforge-warden/src/pyforge/warden/sources.py (CycloneDXSourceAdapter.validate)
  origin: spec-deferred ed16ef95b06d — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-08-23 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  resolution: 17-1-eligibility-records-its-policy-and-warden-s-other-open-deferrals-close
  verified: 2026-10-03 — src/shared/packages/pyforge-warden/src/pyforge/warden/sources.py:275
  status: closed

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-7-2: "Reproducible from provenance alone" (the initiative ticket CAP-2 / tickets.toml AC) does not universally hold: the required_authority_sources policy that actually determines status is never recorded on EligibilityResult or ProvenanceEntry.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-one-provenance-trail-one-eligibility-answer/tickets/story-the-eligibility-union-carries-its-provenance-plan.md`
  summary: "Reproducible from provenance alone" (the initiative ticket CAP-2 / tickets.toml AC) does not universally hold: the required_authority_sources policy that actually determines status is never recorded on EligibilityResult or ProvenanceEntry.
  evidence: Under the default policy (None), the whole-run union of every result's own provenance sources reconstructs the effective required set, so reproducibility holds at the whole-run level. Under an explicit, caller-supplied override, no trace of that override survives in the returned data -- a third party holding only the EligibilityResult tuples (without also knowing the call's required_authority_sources argument) cannot always re-derive status from provenance alone. The caller who supplied the override still holds it themselves, so no information is lost from their vantage point; the gap only bites a downstream/persisted consumer. Story 7.3 (CAP-3, CycloneDX output) is the natural point to decide how/whether to record the effective policy alongside a persisted eligibility report (e.g. as document metadata), since that is the first point "the answer" becomes an artifact a third party could hold in isolation. Raised by the Intent Alignment Auditor review layer on the 2026-08-22 review pass.
  location: src/shared/packages/pyforge-warden/src/pyforge/warden/eligibility.py (compute_eligibility_union)
  origin: spec-deferred e4085f2c412d — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-08-23 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  resolution: 17-1-eligibility-records-its-policy-and-warden-s-other-open-deferrals-close
  verified: 2026-10-03 — src/shared/packages/pyforge-warden/src/pyforge/warden/eligibility.py:101
  verified: 2026-10-03 — src/shared/packages/pyforge-warden/src/pyforge/warden/eligibility.py:118
  verified: 2026-10-03 — src/shared/packages/pyforge-warden/src/pyforge/warden/eligibility_sbom.py:95
  status: closed

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-09-09 — still-open, now BOUND — re-read against live code at HEAD fe4025ea90 (fleet readiness decision batch, row warden-B8). The upstream policy question this entry sits under is ANSWERED: `eligibility.py:113-121` defaults `required_authority_sources=None` to unanimous consensus over every source present in the evidence tuple, and `eligibility.py:128-131` records that shipping no CLI flag or TOML key for it was deliberate. The operator ACCEPTED that deferral 2026-09-09 and it is now a named residual on `spec-package-inventory-eligibility` (Spec moved `ready` → `in-progress`) rather than an open Spec question. THIS ROW STAYS OPEN and is unchanged in substance: an explicit caller-supplied override still leaves no trace in the returned data, so a downstream consumer holding only the `EligibilityResult` tuples cannot always re-derive status from provenance alone. Its close is now BOUND to the same story as the config surface — the config knob and the missing CLI front door are minted together, because a settable policy no CLI can set is unreachable (`grep -n eligib src/shared/packages/pyforge-warden/src/pyforge/warden/cli.py` still returns nothing). Story 7.3, named here as "the natural point to decide", shipped without taking it; the decision point moves to that combined CLI+config story.

## DW-CANOPY-2026-08-24 — Portal rename and URL relocation (Canopy FR-9a/9b)

- source_spec: cross-cutting (pyforge-unifying-strategy Phase 5; steward Story 19.1)
  summary: The shipped compliance portal (`compliance_face` at `/compliance/`, Epic 8) must relocate to `/stations/warden/` behind a permanent redirect and rename to distribution `django-warden`, module `django_warden_fabric`, app label `warden_fabric` (Canopy FR-9a/9b). Existing models stay; portal remains a projection with no second write path. Execution is steward-owned (Epic 19 Story 19.1), not a warden epic — warden's last epic remains 8.
  evidence: pyforge-unifying-strategy realization log 2026-08-24 (portal URL scheme + reusable-app triple); steward `tickets.toml` Story 19.1 AC ("pyforge-warden planning artifacts that named the old app still resolve"); `sprint-change-proposal-2026-08-24-canopy.md` (this pass, planning-only).
  warden_artifact_resolution: Planning artifacts updated 2026-08-24 (`tickets.toml` Canopy obligations section; this ledger entry). No warden specs hard-code `/compliance/`; any operational bookmark to the old path remains valid via FR-9a's permanent redirect.
  owner: pyforge-steward (S-19.1)
  blocked_by: steward Epic 18 chrome/registration seam (S-19.1 deps S-18.1)
  close_when: S-19.1 merges — no `compliance_face` identifier under `src/`, redirect live, app-label migration preserves job rows and migration history
  status: closed
  closed: 2026-08-24
  closed_by: steward Story 19.1 (`django-warden` / `django_warden_fabric` / `warden_fabric`; `/compliance/` → `/stations/warden/` 308)
  recorded: 2026-08-24

  verified: 2026-08-26 — resolved — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to resolved

  verified: 2026-09-02 — closed — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to closed; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-OM-2026-08-24 — Operating-model obligations (all eight stations)

- source_spec: cross-cutting (pyforge-unifying-strategy Grounding Q1–Q8; steward SCP operating-model, §6 revisited)
  summary: Estate OM + CAP-18: shared hook-spec in pyforge-core; Warden Epic 9 is the PR-gate retrofit; this station extracts one process hook spec (today's backend = default plugin).
  owner: station planning (this file) + steward (Canopy FRs) + warden (PR-gate hook specs)
  status: done 2026-11-11
  severity: low
  recorded: 2026-08-24
  close_when: steward S-32.1 done; Warden Stories 9.1–9.3 done (PR-gate hook specs; scanners optional plugins; default run green without Checkmarx); no competing CI verdict

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-11-11 — done — every close_when condition holds. Steward's Story 32.1 is done, and warden's 9.1 to 9.3 are done (_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-pr-gate-hook-specs-scanners-are-plugins/tickets/story-warden-publishes-the-pr-gate-hook-book-plan.md:6, _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-pr-gate-hook-specs-scanners-are-plugins/tickets/story-current-scanners-become-optional-plugins-plan.md:6, _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-pr-gate-hook-specs-scanners-are-plugins/tickets/story-default-warden-stays-green-without-checkmarx-plan.md:6) and on main (`git merge-base --is-ancestor 4104636b34 origin/main` exit 0); the PR-gate hook specs are hooks.py:30-32, and cli.py:1730 keeps Warden the only publisher of the PR-gate verdict.

### DW-FU-11-2: Whether the suite:AD-9 roster lacking a `tea` entry entirely (never provisioned via `steward provision --module tea`) should make the advisory scanner loudly refuse, distinct from today's silent fail-open when only the binary is absent from PATH.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-two-advisory-lenses-beside-the-gate/tickets/story-tea-test-review-is-a-warden-advisory-finding-plan.md`
  summary: Whether the suite:AD-9 roster lacking a `tea` entry entirely (never provisioned via `steward provision --module tea`) should make the advisory scanner loudly refuse, distinct from today's silent fail-open when only the binary is absent from PATH.
  evidence: The lifecycle architecture spine (ARCHITECTURE-SPINE.md suite:AD-10) says "31.1 / 11.2 refuse when the suite:AD-9 roster lacks tea," and its cited template (steward Story 14.9's `--no-shims` flag) implements "refuse" as a real runtime CLI refusal, not a one-time dispatch-time check -- weighing toward a genuine runtime-behavior gap in this diff (the scanner and doctor check both treat "roster lacks tea" and "binary absent from PATH" identically, via fail-open). But Story 11.2's own Given/When/Then in tickets.toml states plainly "the scanner is fail-open when TEA is absent," with no roster/binary distinction -- the more specific, story-level acceptance text this spec was built from. Resolving requires an operator/architect call on which text governs; shipping either reading here without that call risks contradicting the other. If suite:AD-10's runtime-refusal reading is correct, the real gap is medium (an architecture-mandated distinction never implemented; does not affect suite:AD-4's no-competing-verdict invariant either way).
  location: src/shared/packages/pyforge-warden/src/pyforge/warden/tea_advisory.py:TeaAdvisoryScanPlugin._contribute
  origin: spec-deferred 22ec503e4880 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium (unverified)
  promoted: 2026-09-07 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  resolution: 17-1-eligibility-records-its-policy-and-warden-s-other-open-deferrals-close
  verified: 2026-10-03 — src/shared/packages/pyforge-warden/src/pyforge/warden/tea_advisory.py:213
  status: closed

  verified: 2026-09-07 — resolved — suite:AD-10's runtime-refusal reading governs: `run_tea_test_review` (`tea_advisory.py`) now checks the suite:AD-9 roster (`_bmad/custom/config.toml [modules.tea]`) FIRST and raises a new `TeaRosterMissingError` when `tea` has no roster entry at all, regardless of whether a same-named binary happens to be reachable on PATH (a leaked/ambient copy is exactly the ungoverned state suite:AD-10 refuses, not a reason to proceed). `TeaAdvisoryScanPlugin._contribute` re-raises that one exception type instead of swallowing it (every other runner/parse/binary problem still fails open, unchanged); `cli.py`'s `_run_scan` catches it around `invoke_pr_gate` and records it via `_record_error(kind=ErrorKind.CONFIG_VALIDATION, owner="tea-test-review", ...)` — the same treatment `select_scanner_plugins`'s `PluginError` already gets, a real ERROR rung that moves the exit code. This does NOT violate suite:AD-4 ("advisory lenses never gate"): suite:AD-4 governs SCORED findings about the code under scan, not an unmet tool prerequisite — a config-validation refusal is a different kind of signal, with existing precedent one call site up in the same function. A roster entry that DOES name `tea` but whose binary is merely absent from THIS process's PATH remains fail-open exactly as before (unchanged, existing tests updated to set up a roster fixture so they exercise that case specifically rather than conflating it with the no-roster case). Chose fail-closed over fail-open per this repo's own standing precedent that a compliance-adjacent tool silently reporting "fine" when it cannot actually verify anything is a real problem, not acceptable default behavior (`feedback_unauthenticated_github_probes_fail_open`) — a scanner explicitly asked to run a check whose prerequisite was never provisioned must say so loudly, not degrade indistinguishably from a transient PATH hiccup. `tickets.toml` Story 11.2's Given/When/Then updated to state the roster/binary distinction explicitly (it previously read "fail-open when TEA is absent" with no distinction, which is what created this conflict against suite:AD-10 in the first place); suite:AD-10 itself needed no change — its text already matched the resolution. New/updated tests: `test_roster_missing_raises_when_scanner_would_run`, `test_roster_present_but_empty_modules_table_still_refuses`, `test_roster_missing_never_calls_runner`, `test_enabled_plugin_roster_missing_raises_not_fail_open`, `test_full_scan_with_roster_missing_refuses_not_a_silent_pass` (all new); `test_fail_open_when_binary_absent`, `test_absent_binary_never_calls_runner`, `test_enabled_plugin_absent_binary_contributes_nothing` (updated to write a `[modules.tea]` roster fixture first, so they exercise "roster present, binary absent" specifically). Full suite: `pixi run -e pyforge-warden pyforge-warden-test` — 2114 passed, 11 deselected (was 2109 passed, 11 deselected before this change; +5 net new tests). `python -m pyforge.doctor.sources spec-surface` clean after `--write-baseline --spec pyforge-warden/spec-11-2-tea-test-review-is-a-warden-advisory-finding` (scoped).

## DW-warden-tea-advisory-short-base-2026-09-27 — the TEA test-review invocations pass `--base origin/main`, a short name a local branch or tag of that name shadows

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/initiative-pyforge-warden.md` (the TEA advisory); found by doctor Story 31.1 review 1, split out of `DW-marshal-testing-kit-short-origin-main-2026-09-27` by marshal Story 62.1
  summary: `src/shared/packages/pyforge-warden/src/pyforge/warden/tea_advisory.py` passes `_DEFAULT_BASE_REF = "origin/main"` to the external `tea-test-review` binary, and steward's `tea-test-review` pixi task passes `--base origin/main`. If the binary diffs that name, a local branch or tag `origin/main` at HEAD empties the changed-test set and the advisory reviews nothing. Advisory only (never a gate), and how the external binary resolves `--base` is not verified.
  evidence: `grep -n _DEFAULT_BASE_REF src/shared/packages/pyforge-warden/src/pyforge/warden/tea_advisory.py`; `pixi.toml` `tea-test-review` task; the git resolution order marshal Stories 60.1 / 61.1 recorded by probe.
  location: src/shared/packages/pyforge-warden/src/pyforge/warden/tea_advisory.py; pixi.toml `tea-test-review`
  severity: low
  fix: pass `refs/remotes/origin/main` (after confirming the binary accepts a full ref), through warden's chain; steward's task likewise (a `pixi.toml` change regenerates `environment.yaml`).
  status: closed
  resolved: 2026-09-27 (warden Story 13.1, spec-pyforge-warden CAP-23; steward Story 70.1, pyforge-steward:CAP-158) — the advisory's `_DEFAULT_BASE_REF`, steward's `tea-test-review` task and marshal's review lens (the task's one documented caller, whose `--base` replaces the task's) all pass `refs/remotes/origin/main`. Verified against the installed TEA 1.27.2: it diffs `<base>...HEAD` and rejects only an empty base or one starting with `-`.

### DW-FRR-10-2: Follow-up review still recommended for story 10.2

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-warden-owns-its-skill-persona-and-one-portal-job/tickets/story-first-portal-slice-start-get-one-audit-plan.md`
  summary: Story 10.2 landed with `followup_review_recommended: true`; the recommended independent follow-up review has not run and nothing else carries the recommendation.
  evidence: Story 10.2 landed on origin/main (Merge <slug>/<key> into main); Story 66.2 backfill carried the recommended follow-up review.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-warden-owns-its-skill-persona-and-one-portal-job/tickets/story-first-portal-slice-start-get-one-audit-plan.md
  origin: dispatch-followup-review
  severity: low
  promoted: 2026-10-03 — Story 66.2 backfill
  resolved: 2026-10-09 (dispatch-land finalize: Merge pyforge-warden/10-2 into main)
  status: closed

### DW-FRR-1-4: Follow-up review still recommended for story 1.4

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-spine-pypi-engine/tickets/story-osv-db-offline-provisioning-spike-plan.md`
  summary: Story 1.4 landed with `followup_review_recommended: true`; the recommended independent follow-up review has not run and nothing else carries the recommendation.
  evidence: bmad-loop wave landing — the loop's own follow-up budget governed the recommendation.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-spine-pypi-engine/tickets/story-osv-db-offline-provisioning-spike-plan.md
  origin: dispatch-followup-review
  severity: low
  promoted: 2026-10-03 — Story 66.2 backfill
  reason: bmad-loop wave landing — the loop's own follow-up budget governed the recommendation.
  status: closed

### DW-FRR-11-2: Follow-up review still recommended for story 11.2

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-two-advisory-lenses-beside-the-gate/tickets/story-tea-test-review-is-a-warden-advisory-finding-plan.md`
  summary: Story 11.2 landed with `followup_review_recommended: true`; the recommended independent follow-up review has not run and nothing else carries the recommendation.
  evidence: bmad-loop wave landing — the loop's own follow-up budget governed the recommendation.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-two-advisory-lenses-beside-the-gate/tickets/story-tea-test-review-is-a-warden-advisory-finding-plan.md
  origin: dispatch-followup-review
  severity: low
  promoted: 2026-10-03 — Story 66.2 backfill
  reason: bmad-loop wave landing — the loop's own follow-up budget governed the recommendation.
  status: closed

### DW-FRR-2-2: Follow-up review still recommended for story 2.2

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-the-conda-pixi-source-manifest-wedge/tickets/story-non-rendering-extraction-common-case-differentia-plan.md`
  summary: Story 2.2 landed with `followup_review_recommended: true`; the recommended independent follow-up review has not run and nothing else carries the recommendation.
  evidence: bmad-loop wave landing — the loop's own follow-up budget governed the recommendation.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-the-conda-pixi-source-manifest-wedge/tickets/story-non-rendering-extraction-common-case-differentia-plan.md
  origin: dispatch-followup-review
  severity: low
  promoted: 2026-10-03 — Story 66.2 backfill
  reason: bmad-loop wave landing — the loop's own follow-up budget governed the recommendation.
  status: closed

### DW-FRR-6-10: Follow-up review still recommended for story 6.10

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-multi-axis-expansion-license-currency-kev-epss-a/tickets/story-amendment-design-spike-finding-id-families-verdi-plan.md`
  summary: Story 6.10 landed with `followup_review_recommended: true`; the recommended independent follow-up review has not run and nothing else carries the recommendation.
  evidence: bmad-loop wave landing — the loop's own follow-up budget governed the recommendation.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-multi-axis-expansion-license-currency-kev-epss-a/tickets/story-amendment-design-spike-finding-id-families-verdi-plan.md
  origin: dispatch-followup-review
  severity: low
  promoted: 2026-10-03 — Story 66.2 backfill
  reason: bmad-loop wave landing — the loop's own follow-up budget governed the recommendation.
  status: closed

### DW-FRR-6-2: Follow-up review still recommended for story 6.2

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-multi-axis-expansion-license-currency-kev-epss-a/tickets/story-license-axis-producer-gate-flags-plan.md`
  summary: Story 6.2 landed with `followup_review_recommended: true`; the recommended independent follow-up review has not run and nothing else carries the recommendation.
  evidence: bmad-loop wave landing — the loop's own follow-up budget governed the recommendation.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-multi-axis-expansion-license-currency-kev-epss-a/tickets/story-license-axis-producer-gate-flags-plan.md
  origin: dispatch-followup-review
  severity: low
  promoted: 2026-10-03 — Story 66.2 backfill
  reason: bmad-loop wave landing — the loop's own follow-up budget governed the recommendation.
  status: closed

### DW-FRR-7-1: Follow-up review still recommended for story 7.1

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-one-provenance-trail-one-eligibility-answer/tickets/story-sourcecontract-adapters-the-identity-api-plan.md`
  summary: Story 7.1 landed with `followup_review_recommended: true`; the recommended independent follow-up review has not run and nothing else carries the recommendation.
  evidence: Story 7.1 landed on origin/main (Merge <slug>/<key> into main); Story 66.2 backfill carried the recommended follow-up review.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-one-provenance-trail-one-eligibility-answer/tickets/story-sourcecontract-adapters-the-identity-api-plan.md
  origin: dispatch-followup-review
  owner: warden
  severity: low
  promoted: 2026-10-03 — Story 66.2 backfill
  status: open
  verified: 2026-11-11 — still-open — the story spec still records `followup_review_recommended: true` (_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-one-provenance-trail-one-eligibility-answer/tickets/story-sourcecontract-adapters-the-identity-api-plan.md:7), and its Review Triage Log has no follow-up pass.

### DW-FRR-9-1: Follow-up review still recommended for story 9.1

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-pr-gate-hook-specs-scanners-are-plugins/tickets/story-warden-publishes-the-pr-gate-hook-book-plan.md`
  summary: Story 9.1 landed with `followup_review_recommended: true`; the recommended independent follow-up review has not run and nothing else carries the recommendation.
  evidence: Story 9.1 landed on origin/main (Merge <slug>/<key> into main); Story 66.2 backfill carried the recommended follow-up review.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-pr-gate-hook-specs-scanners-are-plugins/tickets/story-warden-publishes-the-pr-gate-hook-book-plan.md
  origin: dispatch-followup-review
  owner: warden
  severity: low
  promoted: 2026-10-03 — Story 66.2 backfill
  status: open
  verified: 2026-11-11 — still-open — the story spec still records `followup_review_recommended: true` (_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-pr-gate-hook-specs-scanners-are-plugins/tickets/story-warden-publishes-the-pr-gate-hook-book-plan.md:8), and its Review Triage Log has no follow-up pass.

### DW-FRR-9-2: Follow-up review still recommended for story 9.2

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-pr-gate-hook-specs-scanners-are-plugins/tickets/story-current-scanners-become-optional-plugins-plan.md`
  summary: Story 9.2 landed with `followup_review_recommended: true`; the recommended independent follow-up review has not run and nothing else carries the recommendation.
  evidence: Story 9.2 landed on origin/main (Merge <slug>/<key> into main); Story 66.2 backfill carried the recommended follow-up review.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-pr-gate-hook-specs-scanners-are-plugins/tickets/story-current-scanners-become-optional-plugins-plan.md
  origin: dispatch-followup-review
  owner: warden
  severity: low
  promoted: 2026-10-03 — Story 66.2 backfill
  status: open
  verified: 2026-11-11 — still-open — the story spec still records `followup_review_recommended: true` (_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-pr-gate-hook-specs-scanners-are-plugins/tickets/story-current-scanners-become-optional-plugins-plan.md:8), and its Review Triage Log has no follow-up pass.

### DW-FRR-9-3: Follow-up review still recommended for story 9.3

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-pr-gate-hook-specs-scanners-are-plugins/tickets/story-default-warden-stays-green-without-checkmarx-plan.md`
  summary: Story 9.3 landed with `followup_review_recommended: true`; the recommended independent follow-up review has not run and nothing else carries the recommendation.
  evidence: Story 9.3 landed on origin/main (Merge <slug>/<key> into main); Story 66.2 backfill carried the recommended follow-up review.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-pr-gate-hook-specs-scanners-are-plugins/tickets/story-default-warden-stays-green-without-checkmarx-plan.md
  origin: dispatch-followup-review
  owner: warden
  severity: low
  promoted: 2026-10-03 — Story 66.2 backfill
  status: done 2026-11-11
  verified: 2026-11-11 — done — the follow-up review ran on 2026-10-08 (the 9.3 follow-up dispatch: 0 patches, `pyforge-warden-test` 2266 passed; a team-memory record of that day), the plan reads `followup_review_recommended: false` (_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-pr-gate-hook-specs-scanners-are-plugins/tickets/story-default-warden-stays-green-without-checkmarx-plan.md:9), and its merge is on main (`git merge-base --is-ancestor f36516e340 origin/main` exit 0).

### DW-warden-14-1: Default pixi-lock solver seam is not exercised end-to-end in CI; unit tests inject the seam only.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-the-fix-pr-actuator-finishes-the-fix-on-the-esta/tickets/story-the-actuator-resolves-the-lowest-osv-fixed-relea-plan.md`
  summary: Default pixi-lock solver seam is not exercised end-to-end in CI; unit tests inject the seam only.
  evidence: Story 14.1 ACs are covered with selective_solver fixtures; real pixi lock in throwaway copy needs a hermetic fixture repo test.
  location: src/shared/packages/pyforge-warden/src/pyforge/warden/fix_solver.py
  origin: spec-deferred 06e7180ee50b — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium (unverified)
  promoted: 2026-10-05 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  resolution: 14-4-the-default-solver-shares-the-manifest-edit-path-and-is-bounded
  verified: 2026-11-01 — src/shared/packages/pyforge-warden/tests/integration/test_fix_solver_real_pixi.py:73 (opt-in `slow`; the real `pixi lock` re-solves a hermetic local-channel fixture repo's copy at a candidate floor, passed on the workspace pixi 0.81.0)
  status: closed

### DW-warden-16-4: Flag-OFF AC asks for byte-identical reports; tests only assert empty discovery and inventory_count.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-warden-scans-the-enterprise-fleet-one-verdict-pe/tickets/story-non-python-lockfiles-scan-through-osv-scanner-s-plan.md`
  summary: Flag-OFF AC asks for byte-identical reports; tests only assert empty discovery and inventory_count.
  evidence: test_flag_off_scan_ignores_npm_lock checks inventory_count==0, not golden JSON equality to pre-story baseline.
  location: src/shared/packages/pyforge-warden/tests/unit/test_non_python_lockfiles.py:125
  origin: spec-deferred 943f3ca4ea90 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  owner: warden
  severity: medium
  promoted: 2026-10-07 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-11-29 — fixed: the flag-off scan's JSON report matches a tree with no package-lock.json, apart from the target path (deferral burn-down, Story 37.2)
  verified: 2026-11-11 — still-open — the flag-off scan test, now `test_flag_off_scan_ignores_package_lock` (pyforge-warden/tests/unit/test_non_python_lockfiles.py:255-277), still asserts exit 0 and `inventory_count == 0`, not a byte-identical report.

### DW-warden-16-4-2: I/O matrix rows for mixed Python+npm repo and clean Go module lack automated coverage.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-warden-scans-the-enterprise-fleet-one-verdict-pe/tickets/story-non-python-lockfiles-scan-through-osv-scanner-s-plan.md`
  summary: I/O matrix rows for mixed Python+npm repo and clean Go module lack automated coverage.
  evidence: No fixture combining pyproject.toml with package-lock.json; no go.sum/go.mod hermetic scan test.
  location: src/shared/packages/pyforge-warden/tests/unit/test_non_python_lockfiles.py
  origin: spec-deferred 95114e710134 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  owner: warden
  severity: medium
  promoted: 2026-10-07 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-11-29 — fixed: a mixed pyproject.toml plus package-lock.json scan, and a clean go.mod/go.sum scan that skips only when osv-scanner is absent (deferral burn-down, Story 37.2)
  verified: 2026-11-11 — still-open — pyforge-warden/tests/unit/test_non_python_lockfiles.py has no fixture with both pyproject.toml and package-lock.json, and its only Go test (test_non_python_lockfiles.py:102-109) checks the scan-path helper, not a hermetic clean-module scan.

### DW-warden-16-4-3: CycloneDX evidence ingestion still calls discover() without native lockfile kinds when CLI flag is on.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-warden-scans-the-enterprise-fleet-one-verdict-pe/tickets/story-non-python-lockfiles-scan-through-osv-scanner-s-plan.md`
  summary: CycloneDX evidence ingestion still calls discover() without native lockfile kinds when CLI flag is on.
  evidence: sources.py ManifestSourceAdapter uses default discover(); fleet evidence path may miss native lockfiles.
  location: src/shared/packages/pyforge-warden/src/pyforge/warden/sources.py
  origin: spec-deferred c3e8260a722f — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  owner: warden
  severity: low
  promoted: 2026-10-07 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open
  verified: 2026-11-11 — still-open — `ManifestSourceAdapter` still calls `discovery.discover(self._target)` with no native lockfile kinds (sources.py:345).

### DW-warden-16-3: Add portal HTTP tests for fleet proposal queue approve/dismiss and flag-off disabled UI.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-warden-scans-the-enterprise-fleet-one-verdict-pe/tickets/story-each-fleet-fix-waits-in-a-proposal-queue-for-ope-plan.md`
  summary: Add portal HTTP tests for fleet proposal queue approve/dismiss and flag-off disabled UI.
  evidence: Service-layer tests cover approve_proposal; no Client tests hit /stations/warden/fleet/proposals/ views.
  location: src/platform/tests/test_warden_fleet_proposals.py
  origin: spec-deferred 9217b8094f0d — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  owner: warden
  severity: medium
  promoted: 2026-10-08 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-11-29 — fixed: the proposals page POSTs approve through approve_proposal, and flag off renders "Approve is disabled (flag off)." (deferral burn-down, Story 37.2)
  verified: 2026-11-11 — still-open — no test drives the portal views with an HTTP client: `fleet_proposal_queue`, `fleet_proposal_approve` and `fleet_proposal_dismiss` (django-warden/src/django_warden_fabric/views.py:254, :271, :297) are named in no test, and src/platform/tests/test_warden_fleet_proposals.py:447-756 calls the service layer. Severity re-read: medium.

### DW-warden-16-1: Fleet inventory never retires FleetRepo rows for repos deleted or renamed upstream; Story 16.2 still clones them.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-warden-scans-the-enterprise-fleet-one-verdict-pe/tickets/story-warden-inventories-an-operator-designated-github-plan.md`
  summary: Fleet inventory never retires FleetRepo rows for repos deleted or renamed upstream; Story 16.2 still clones them.
  evidence: persist_fleet_repos only upserts each listed repo (update_or_create on organisation + full_name); a row whose repo left the listing keeps its last values, and Story 16.2's fleet run iterates every FleetRepo row of the organisation. Retiring or flagging stale rows changes 16.2's fleet-run behaviour, so it needs its own story.
  location: src/shared/packages/django-warden/src/django_warden_fabric/fleet_inventory.py:266
  origin: review send-back — independent review iteration 2, finding N6b (`[minor]` `[defer]`), hand-recorded by the iteration-2 fix pass
  owner: warden
  severity: medium
  promoted: 2026-10-11 — recorded by hand from the story spec's Review Triage Log
  resolution: 2026-11-28, warden Story 35.2 (`35-2-a-vanished-or-renamed-repository-goes-inactive-in-the-fleet-inventory`, branch `egm-sample-accepts-2026-11-28`; EGM sample finding S54) - `FleetRepo.active` (migration 0005): a complete listing marks rows it no longer names inactive, `run_fleet_run` scans active rows only, and a row that reappears is reactivated; rows are never deleted.
  status: resolved
  verified: 2026-11-11 — still-open — `persist_fleet_repos` still only upserts (django-warden/src/django_warden_fabric/fleet_inventory.py:332-344), and the fleet run still iterates every row of the organisation (django-warden/src/django_warden_fabric/tasks.py:281).

### DW-warden-18-1: Leak guard Rule T compares fixed strings, so a listed term wrapped across lines or written with zero-width or full-width characters passes.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-the-leak-guard-keeps-the-fleet-target-private-no/tickets/story-the-leak-guard-forbids-the-listed-terms-everywhe-plan.md`
  summary: Leak guard Rule T compares fixed strings, so a listed term wrapped across lines or written with zero-width or full-width characters passes.
  evidence: _leak_guard_violations lowercases each scanned file and tests `term in lower` for each listed term. A multi-word term split by a line break, a term with a zero-width character inside it, or a term in full-width forms matches no listed string. Story 18.1 does not require these cases; a paragraph split is already a recorded residual risk of the spec.
  location: src/platform/tests/test_warden_fleet_inventory.py:859
  origin: review send-back — independent review iteration 1, finding F8 (`[low]` `[defer]`), hand-recorded by the iteration-1 fix pass
  owner: warden
  severity: low
  promoted: 2026-10-12 — recorded by hand from the story spec's Review Triage Log
  status: resolved
  resolution: 2026-11-29 — fixed: Rule T compares NFKC text with zero-width characters removed and whitespace collapsed (deferral burn-down, Story 37.2)
  verified: 2026-11-11 — still-open — Rule T is still a fixed-string test, `term in lower` (src/platform/tests/test_warden_fleet_inventory.py:1044), with no Unicode normalization and no line join.

### DW-warden-103-3-1: `test_warden_keeps_1_for_policy_and_2_for_error` runs in no CI step, so warden's exit-code domain is never checked against doctor's

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-steward-s-ci-estate-and-environment-reports-say/tickets/story-pyforge-ci-is-stdlib-only-as-its-tasks-say-plan.md`
  summary: `tests/scripts/test_exit_code_domains_are_declared.py::test_warden_keeps_1_for_policy_and_2_for_error` guards `pyforge.warden.verdict` with an in-test `pytest.importorskip`. Its comment says it "runs for real in `pyforge-warden`", but nothing runs `tests/scripts` there: the Detectors `scripts-suite` job's environments are `pyforge-ci`, `pyforge-doctor` and `pyforge-guild`, and none of them carries `pyforge-warden`. So the one test that pins warden's `{0, 1, 2}` domain (the domain doctor's `{0, 2}` is documented as a subset of) only ever skips. Steward Story 103.3 runs the file in `scripts-lib-test` (pyforge-guild), where its doctor test runs, and pins `pyforge.warden` in `tests/scripts/test_pyforge_ci_is_stdlib_only.py`'s `PINNED_EXCEPTIONS` against this row. Follow-up, warden's call: run the file (or the test) in a `pyforge-warden` step, or move the assertion into warden's own suite (`pyforge-warden-test`), and drop the pin.
  evidence: Steward Story 103.3 re-review of `570690b7de`, nit 4 (2026-10-17). `tests/scripts/test_exit_code_domains_are_declared.py:57`-`:61` (the test and its `importorskip`); `pixi run --frozen -e pyforge-guild python -c "import importlib.util; print(importlib.util.find_spec('pyforge.warden'))"` prints `None` (read at `570690b7de`); `grep -rn test_exit_code_domains .github/workflows pixi.toml` names no step before this story. In `pyforge-guild` the file runs 10 passed, 1 skipped (this test).
  location: tests/scripts/test_exit_code_domains_are_declared.py:57
  origin: steward Story 103.3 independent re-review, 2026-10-17 (nit 4; no implementation)
  owner: warden
  severity: low
  promoted: 2026-10-17 — recorded with steward Story 103.3's re-review fixes
  status: resolved
  resolution: 2026-11-29 — fixed: the skipping warden test, its PINNED_EXCEPTIONS pin and the pixi.toml comment are gone; pyforge-warden-test holds the domain (deferral burn-down, Story 37.2)
  verified: 2026-11-11 — still-open — the test still guards with `pytest.importorskip` (tests/scripts/test_exit_code_domains_are_declared.py:61), PINNED_EXCEPTIONS still pins it to this row (tests/scripts/test_pyforge_ci_is_stdlib_only.py:171), and pixi.toml:1093 still records that it skips in every scripts-suite step.

### DW-warden-egm-2026-11-1: Operator-owned (EGM audit WAR-CL-1, operator ruling 2026-11-01): a live fleet scan and a live approved fix PR need an operator credential; Story 16.6 lands the approve path tested against a fake forge client only.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/initiative-pyforge-warden.md` (CAP-26); `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-warden-scans-the-enterprise-fleet-one-verdict-pe/tickets/story-fleet-approve-re-solves-and-delivers-the-fix-it-plan.md`; EGM fleet audit 2026-11-01 (marshal Story 113.7), findings WAR-D-C1 and WAR-D-R3, cluster WAR-CL-1
  summary: Operator-owned (EGM audit WAR-CL-1, operator ruling 2026-11-01): a live fleet scan and a live approved fix PR need an operator credential; Story 16.6 lands the approve path tested against a fake forge client only.
  evidence: the 2026-10-11 rulings cover the read-only inventory only (the operator's `gh` login, GET/query); `.memlog.md` decision of 2026-10-11, item (9), names a live fleet run (Story 16.2) and an approved proposal (Story 16.3) on the designated organisation as needing a credential decision of their own, and the 2026-11-01 Story 16.6 and 16.7 decisions keep it the operator's (the read/write token split waits on it). Story 16.6 drives the real `run_actuator` against a fake forge at the HTTP seam with a stubbed solver (`src/platform/tests/test_warden_fleet_proposals.py`); no live approve ran. Residue: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/research/egm-audit-2026-11-01.md`.
  location: src/shared/packages/django-warden/src/django_warden_fabric/tasks.py (`_run_fix_actuator`, `open_fix_proposal`)
  origin: EGM fleet audit 2026-11-01 (marshal Story 113.7), operator ruling 2026-11-01
  fix: the operator rules which credential a live fleet scan and an approved proposal's draft PR use (read and write identities, and where each lives), then runs one live fleet scan and one live approve on the designated organisation and records the result with `scribe capture --type project`; an agent never supplies or improvises a credential.
  owner: warden
  severity: medium
  promoted: 2026-11-01 — EGM audit landing (operator-owned credential decision and live proof)
  reason: credential-bound and outward (a write to a repository outside rxm7706/local-recipes); only the operator does it.
  status: open
  verified: 2026-11-11 — still-open — operator-owned, so it stays open: CAP-29's intent still says which credential a live fleet scan and an approved draft PR use is not yet ruled (_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/.memlog.md:233), and the approve path still runs against a fake forge only (src/platform/tests/test_warden_fleet_proposals.py:447).

### DW-warden-egm-2026-11-05-1: A hard-limit kill leaves the clone directory and a RUNNING row (WAR-M-F18)

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/initiative-pyforge-warden.md`; EGM audit 2026-11-05 (marshal Story 113.18)
  summary: A hard-limit kill leaves the clone directory and a RUNNING row (WAR-M-F18)
  evidence: a 300 s hard-limit kill ends the worker child, so its finally does not run: the clone directory stays and the run stays RUNNING.
  location: src/shared/packages/django-warden/src/django_warden_fabric/tasks.py
  origin: EGM audit 2026-11-05 (marshal Story 113.18)
  fix: add the hard-limit sweep (an orphan clone reaper and a run reconciler), citing Story 16.7's note, and have CAP-26 say 'removed on a caught failure' at its next re-derive.
  owner: warden
  severity: low
  promoted: 2026-11-05 — EGM audit landing (marshal Story 113.18)
  reason: deferred by triage, so it is not among the 53 the operator accepted, and the re-derive of 2026-11-05 left CAP-26's clause: the operator-started worker can be cleared by hand until a story lands.
  status: open
  verified: 2026-11-11 — still-open — django-warden/src/django_warden_fabric/tasks.py has no orphan-clone reaper and no run reconciler; cleanup is still a `finally` that a hard-limit kill skips (the per-repo scan, tasks.py:315-316 and :365; the approve, tasks.py:509-510 and :563).

### DW-warden-cutover-2026-11-10-1: The bundled conda-to-pypi map carries no build-time snapshot and nothing checks its age.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/initiative-pyforge-warden.md`; cutover readiness audit 2026-11-10 (`_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/research/cutover-readiness-audit-2026-11-10.md`)
  summary: The bundled conda-to-pypi map carries no build-time snapshot and nothing checks its age.
  evidence: data/conda_pypi_map.json holds 11,858 name keys and no meta key; mapping.py has no age check; the Spec Constraint 'Bundled data carries its own age' was narrowed to the LTS registry on 2026-11-10.
  location: src/shared/packages/pyforge-warden/src/pyforge/warden/mapping.py; src/shared/packages/pyforge-warden/scripts/generate_conda_pypi_map.py
  origin: cutover readiness audit 2026-11-10 (warden Epic 25)
  owner: warden
  severity: medium
  promoted: 2026-11-10 — cutover readiness plan
  resolution: the narrowed Constraint stands (operator ruling 2026-11-10, operator question Warden 2): no snapshot stamp and no map age gate are built.
  status: done 2026-11-10
  verified: 2026-11-11 — done — the ruling is docs/dreams/pyforge-warden.md:276-277 and the narrowed Constraint _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/.memlog.md:261; the map still has 11,858 name keys and no meta key (data/conda_pypi_map.json), and mapping.py has no age check, as the narrowed Constraint says.

### DW-warden-cutover-2026-11-10-2: `--deterministic` is parsed and never read; the SBOM's `serialNumber` and `metadata.timestamp` differ run to run.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/initiative-pyforge-warden.md`; cutover readiness audit 2026-11-10 (`_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/research/cutover-readiness-audit-2026-11-10.md`)
  summary: `--deterministic` is parsed and never read; the SBOM's `serialNumber` and `metadata.timestamp` differ run to run.
  evidence: cli.py:56-58 and :480-487 call the flag a documented no-op; no module reads args.deterministic; sbom.py:36-40 says both SBOM fields stay volatile in v1. CAP-10 and the Determinism Constraint were re-worded on 2026-11-10 to say so.
  location: src/shared/packages/pyforge-warden/src/pyforge/warden/cli.py; src/shared/packages/pyforge-warden/src/pyforge/warden/sbom.py
  origin: cutover readiness audit 2026-11-10 (warden Epic 25)
  owner: warden
  severity: medium
  promoted: 2026-11-10 — cutover readiness plan
  resolution: the re-worded Spec stands (operator ruling 2026-11-10, operator question Warden 6): `--deterministic` stays reserved, the report is byte-identical by default, and the SBOM's volatile fields are not pinned.
  status: done 2026-11-10
  verified: 2026-11-11 — done — the ruling is docs/dreams/pyforge-warden.md:277-278; CAP-10's correction and the Determinism Constraint are _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/.memlog.md:239 and :262; cli.py:56-58 and cli.py:480-487 still document the no-op, and sbom.py:36-40 the volatile fields.

### DW-warden-cutover-2026-11-10-3: The report schema leaves `advisory` and `actuation` untyped, so the output shapes of CAP-23..CAP-26 are held by `contract.md` and a test, not by the schema.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/initiative-pyforge-warden.md`; cutover readiness audit 2026-11-10 (`_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/research/cutover-readiness-audit-2026-11-10.md`)
  summary: The report schema leaves `advisory` and `actuation` untyped, so the output shapes of CAP-23..CAP-26 are held by `contract.md` and a test, not by the schema.
  evidence: report-schema.json: advisory is ['array','null'] with no items, actuation ['object','null'] with no properties, and no additionalProperties keyword anywhere.
  location: src/shared/packages/pyforge-warden/src/pyforge/warden/data/report-schema.json; src/shared/packages/pyforge-warden/src/pyforge/warden/models.py
  origin: cutover readiness audit 2026-11-10 (warden Epic 25)
  owner: warden
  severity: low
  promoted: 2026-11-10 — cutover readiness plan
  resolution: the schema stays 1.1.0 (operator ruling 2026-11-10, operator question Warden 3): the schema Constraint names the two open slots, and `contract.md` (CAP-28) lists the key sets the code writes there.
  status: done 2026-11-10
  verified: 2026-11-11 — done — both slots are still open, `actuation` with no properties and `advisory` with no items (data/report-schema.json:168-175); the ruling is docs/dreams/pyforge-warden.md:276 and the schema Constraint _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/.memlog.md:263.

### DW-warden-cutover-2026-11-10-4: Warden's tested engine ranges trail the estate (osv-scanner, deptry, pixi, opengrep; tea-test-review has no range).

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/initiative-pyforge-warden.md`; cutover readiness audit 2026-11-10 (`_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/research/cutover-readiness-audit-2026-11-10.md`)
  summary: Warden's tested engine ranges trail the estate (osv-scanner, deptry, pixi, opengrep; tea-test-review has no range).
  evidence: osv-scanner <2.5 (factory env at >=2.7.0), deptry <0.26, pixi <0.82 (host 0.81.0), opengrep <1.31 from channel SelfExplainML on linux-64 only; tea-test-review has no range and needs an agent CLI. engines.py:172-180 and :190-192; the package pixi.toml run-dependencies and its linux-64 target; the root pixi.toml factory pin. An out-of-range engine is exit 2 by design, so the gap is loud, not silent.
  location: src/shared/packages/pyforge-warden/src/pyforge/warden/engines.py; src/shared/packages/pyforge-warden/pixi.toml
  origin: cutover readiness audit 2026-11-10 (warden Epic 25)
  fix: per engine: run the suite and the slow lane against the newer minor in -e pyforge-warden, record the output-shape evidence, widen the range and the pin together (tests/meta/test_engine_version_range_sync.py holds them equal), through steward's estate refresh.
  owner: warden
  severity: medium
  promoted: 2026-11-10 — cutover readiness plan
  reason: needs a run in warden's env and an estate refresh; outside a Spec-truth change
  status: open
  verified: 2026-11-11 — still-open — the ranges are engines.py:172-180 (deptry >=0.25.1,<0.26; osv-scanner >=2.4.0,<2.5; pixi >=0.80.0,<0.82; opengrep >=1.30.2,<1.31) and engines.py:190-192 (tea-test-review: no range, agent `claude`); the matching run pins are src/shared/packages/pyforge-warden/pixi.toml:43-44 and :56-58; the factory pins osv-scanner >=2.7.0 at pixi.toml:2255; `pixi --version` exits 0 printing 0.81.0.

### DW-warden-cutover-2026-11-10-5: The bundled LTS registry (`updated: 2026-07-06`, 180-day max age) reads stale from 2027-01-02.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/initiative-pyforge-warden.md`; cutover readiness audit 2026-11-10 (`_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/research/cutover-readiness-audit-2026-11-10.md`)
  summary: The bundled LTS registry (`updated: 2026-07-06`, 180-day max age) reads stale from 2027-01-02.
  evidence: a gated currency axis then routes to indeterminate. data/lts-registry.yaml:35; currency.py:195 and :409-430; the canonical copy is the conda-forge-expert skill's data file; Story 27.1 makes the parity test fail instead of skipping.
  location: src/shared/packages/pyforge-warden/src/pyforge/warden/data/lts-registry.yaml; .claude/skills/conda-forge-expert/data/lts-registry.yaml
  origin: cutover readiness audit 2026-11-10 (warden Epic 25)
  fix: before 2027-01-02: refresh the canonical registry under the conda-forge-expert skill (with its retro), re-copy the data verbatim into the bundled file, and move test_currency.py's frozen _NOW and affected fixtures.
  owner: warden
  severity: medium
  promoted: 2026-11-10 — cutover readiness plan
  reason: conda-forge-expert data change; needs the skill and a retro
  status: open
  verified: 2026-11-11 — still-open — data/lts-registry.yaml:35 and the canonical .claude/skills/conda-forge-expert/data/lts-registry.yaml:22 both read `updated: 2026-07-06`; currency.py:195 keeps `_REGISTRY_MAX_AGE_DAYS = 180`, applied at currency.py:429; 2026-07-06 plus 180 days is 2027-01-02.

### DW-warden-cutover-2026-11-10-6: The 2026-11-05 EGM audit left 86 medium and 16 low warden findings untriaged.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/initiative-pyforge-warden.md`; cutover readiness audit 2026-11-10 (`_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/research/cutover-readiness-audit-2026-11-10.md`)
  summary: The 2026-11-05 EGM audit left 86 medium and 16 low warden findings untriaged.
  evidence: docs/dreams/pyforge-warden.md Realization log, 2026-11-05 entry; _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/research/egm-audit-2026-11-05.md.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/research/egm-audit-2026-11-05.md
  origin: cutover readiness audit 2026-11-10 (warden Epic 25)
  fix: run the triage through marshal's EGM process with the operator's accept or reject per finding; mint fix stories for the accepted ones.
  owner: warden
  severity: low
  promoted: 2026-11-10 — cutover readiness plan
  reason: operator triage through marshal's EGM process
  status: open
  verified: 2026-11-11 — still-open — _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/research/egm-audit-2026-11-05.md:21 says the 86 medium and 16 low findings are not triaged, and its § Not triaged table (egm-audit-2026-11-05.md:36-41) still counts them; the warden memlog records no later triage.

### DW-warden-cutover-2026-11-10-7: Warden's architecture spine has no numbered AD-n.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/initiative-pyforge-warden.md`; cutover readiness audit 2026-11-10 (`_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/research/cutover-readiness-audit-2026-11-10.md`)
  summary: Warden's architecture spine has no numbered AD-n.
  evidence: stories cite spine sections and other spines' ADs (suite:AD-4, canopy:AD-21). ARCHITECTURE-SPINE.md: its Core Architectural Decisions section is prose; grep for a warden AD-n definition finds none. Story 25.2 corrects the module tree and the floor only.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/architecture-pyforge-warden-2026-07-14/architecture-pyforge-warden-2026-07-14.md
  origin: cutover readiness audit 2026-11-10 (warden Epic 25)
  fix: re-derive the spine with bmad-agent-architect: number the standing decisions (sole-owner verdict, single subprocess site, non-rendering extraction, advisory slots never gate, the actuator carve-out), fold the reconciliation sections into the body, and re-point story FR/AD lines.
  owner: warden
  severity: low
  promoted: 2026-11-10 — cutover readiness plan
  reason: Dream-sized: an architecture re-derive
  status: open
  verified: 2026-11-11 — still-open — the spine's decisions are prose under _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/architecture-pyforge-warden-2026-07-14/architecture-pyforge-warden-2026-07-14.md:121 ('Core Architectural Decisions'); no line of it defines a numbered AD, and the two unqualified citations at ARCHITECTURE-SPINE.md:467 and :472 are the suite spine's suite:AD-9 and suite:AD-10. The mint's solutioning step recorded the same (_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/.memlog.md:259).

### DW-warden-cutover-2026-11-10-8: CAP-26 spanned kernel and portal code, so its kernel half had no rebuild route.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/initiative-pyforge-warden.md`; cutover readiness audit 2026-11-10 (`_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/research/cutover-readiness-audit-2026-11-10.md`)
  summary: CAP-26 spanned kernel and portal code, so its kernel half had no rebuild route.
  evidence: CAP-26 named both halves, the kernel half (fleet_github_rest.py, fleet_github_graphql.py, native_lockfiles.py, the non-Python scan path) and the portal half in django-warden, while docs/foundry/capability-ledger.yaml carries one row per capability; ruling 3 of 2026-11-10 sets modes by where the code lives.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/initiative-pyforge-warden.md (CAP-26); docs/foundry/capability-ledger.yaml
  origin: cutover readiness audit 2026-11-10 (warden Epic 25)
  owner: warden
  severity: medium
  promoted: 2026-11-10 — cutover readiness plan
  resolution: CAP-26 split, the portal half minted as CAP-29 (operator ruling 2026-11-10, operator question Warden 1; the mint's render): CAP-26 keeps the kernel half, mode rebuild; CAP-29 is the portal half, mode A-only, expiry steward Story 121.5.
  status: done 2026-11-10
  verified: 2026-11-11 — done — _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/initiative-pyforge-warden.md:215 (CAP-26, 'amended 2026-11-10: the portal half split to CAP-29') and the initiative ticket:286 (CAP-29, minted 2026-11-10); the modes are _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/.memlog.md:233-234; the ruling is docs/dreams/pyforge-warden.md:274-276.

### DW-warden-cutover-2026-11-10-9: CAP-13..CAP-15 (`sources.py`, `eligibility.py`, `eligibility_sbom.py`) have no CLI verb and no portal caller, and their cutover mode was unruled.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/initiative-pyforge-warden.md`; cutover readiness audit 2026-11-10 (`_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/research/cutover-readiness-audit-2026-11-10.md`)
  summary: CAP-13..CAP-15 (`sources.py`, `eligibility.py`, `eligibility_sbom.py`) have no CLI verb and no portal caller, and their cutover mode was unruled.
  evidence: sources.py, eligibility.py and eligibility_sbom.py (723 lines, four unit modules); git grep finds no import of the three modules outside the package's own tests and each other; the initiative ticket CAP-13..15 as amended 2026-11-10 say 'library surface, no caller'.
  location: src/shared/packages/pyforge-warden/src/pyforge/warden/sources.py; src/shared/packages/pyforge-warden/src/pyforge/warden/eligibility.py; src/shared/packages/pyforge-warden/src/pyforge/warden/eligibility_sbom.py; docs/foundry/capability-ledger.yaml
  origin: cutover readiness audit 2026-11-10 (warden Epic 25)
  owner: warden
  severity: low
  promoted: 2026-11-10 — cutover readiness plan
  resolution: `A-only`, expiry steward Story 44.8 (operator ruling 2026-11-10, operator question Warden 4).
  status: done 2026-11-10
  verified: 2026-11-11 — done — the ruling is docs/dreams/pyforge-warden.md:278-279 and docs/dreams/pyforge-unifying-strategy.md:1208-1209; CAP-13 to CAP-15 carry 'mode A-only, expiry steward Story 44.8' at _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/.memlog.md:242-244; the only imports of the three modules outside the tests are each other's (eligibility.py:45, eligibility_sbom.py:24).

### DW-warden-cutover-2026-11-10-10: `spec-pyforge-warden`'s `surface:` block is the kernel package only, while `django-warden` realizes CAP-16, CAP-17, CAP-29 and the MCP face.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/initiative-pyforge-warden.md`; cutover readiness audit 2026-11-10 (`_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/research/cutover-readiness-audit-2026-11-10.md`)
  summary: `spec-pyforge-warden`'s `surface:` block is the kernel package only, while `django-warden` realizes CAP-16, CAP-17, CAP-29 and the MCP face.
  evidence: the initiative ticket:13-14 surface is src/shared/packages/pyforge-warden/**; the `spec-pyforge-unifying-strategy` surface, in steward's initiative ticket, claims src/shared/packages/django-*/**. A django-warden edit does not ask for a warden memlog line.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/initiative-pyforge-warden.md (frontmatter surface:); src/shared/packages/django-warden/
  origin: cutover readiness audit 2026-11-10 (warden Epic 25)
  owner: warden
  severity: medium
  promoted: 2026-11-10 — cutover readiness plan
  resolution: no co-governance; `contract.md`'s where-it-lives table stands (operator ruling 2026-11-10, operator question Warden 5). The table is Story 26.3's.
  status: done 2026-11-10
  verified: 2026-11-11 — done — the ruling is docs/dreams/pyforge-warden.md:279-280; _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/initiative-pyforge-warden.md:13-14 still lists the kernel package only, and _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md:26 still governs src/shared/packages/django-*/**, as the ruling keeps them.

### DW-warden-cutover-2026-11-10-11: CAP-1..CAP-22's success clauses name no proving test or command inline; `proof-map.md` carries the proof per capability.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/initiative-pyforge-warden.md`; cutover readiness audit 2026-11-10 (`_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/research/cutover-readiness-audit-2026-11-10.md`)
  summary: CAP-1..CAP-22's success clauses name no proving test or command inline; `proof-map.md` carries the proof per capability.
  evidence: the initiative ticket: no command in the 22 blocks, and 18 of them name no test (CAP-5, CAP-6, CAP-9 and CAP-10 gained test names in the 2026-11-10 amendments; python parse, 2026-11-11); CHAIN-STANDARD section 2 (operator ruling 2026-11-01) says a success clause names the command or test that proves it; no detector checks the rule yet. Story 26.2 writes proof-map.md and tests/meta/test_capability_proof_map.py.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/initiative-pyforge-warden.md (CAP-1..CAP-22); _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/proof-map.md
  origin: cutover readiness audit 2026-11-10 (warden Epic 25)
  fix: both rulings it waited on are made (Warden 2 and Warden 6, 2026-11-10): after Story 26.2, one re-derive that appends to each of the 22 success clauses the command proof-map.md names for it (memlog capability entries, script render, both self-validate passes), then proof-map.md keeps only lanes and gaps.
  owner: warden
  severity: low
  promoted: 2026-11-10 — cutover readiness plan
  reason: sequenced after Story 26.2
  status: open
  verified: 2026-11-11 — still-open — in _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/initiative-pyforge-warden.md:66-129 (CAP-1 to CAP-22) no block names a `pixi run` command and 18 of the 22 name no test; proof-map.md does not exist yet (Story 26.2 runs after this story).

### DW-warden-cutover-2026-11-10-12: No test proves CAP-16's success clause: an uploaded pixi.lock returns a job id and completes against the real engines.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/initiative-pyforge-warden.md` (CAP-16); `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/proof-map.md` § Gaps
  summary: No test proves CAP-16's success clause: an uploaded pixi.lock returns a job id and completes against the real engines.
  evidence: django-warden's upload view (`upload_manifest`, django-warden/src/django_warden_fabric/views.py:153) answers 202 with a `job_id` and enqueues `run_compliance_job` (tasks.py:95), which calls the CLI's scan in-process (`_run_warden_engines`, tasks.py:153). No test posts a manifest or runs the task: the platform tests reach the upload only as a redirect and a route resolve (src/platform/tests/test_warden_fabric_rename.py:58-74) and the task only as an AST signature check (src/platform/tests/test_warden_fabric_phases.py:54). Story 26.2's proof map cites those two modules for CAP-16's keys-not-blobs half and records this clause as a gap.
  location: src/shared/packages/django-warden/src/django_warden_fabric/views.py; src/shared/packages/django-warden/src/django_warden_fabric/tasks.py
  origin: Story 26.2 (warden Epic 26, the cutover readiness plan of 2026-11-10): the proof map's Gaps section
  fix: add a platform test that posts a pixi.lock fixture to `/stations/warden/upload/`, reads the `job_id` from the 202, runs the task eagerly against the provisioned warden engines and asserts the job reaches `succeeded` with a report; then cite its module in proof-map.md's CAP-16 row and drop the gap row.
  owner: warden
  severity: medium
  promoted: 2026-11-10 — cutover readiness plan (Story 26.2)
  reason: Story 26.2 writes no new product test (its Never); the test belongs to a django-warden story, the portal half whose mode is A-only.
  status: open
  verified: 2026-11-11 — still-open — `git grep -n -e upload_manifest -e run_compliance_job -e /stations/warden/upload -- src/platform/tests 'src/shared/packages/*/tests'` exits 0 with five hits, all in src/platform/tests/test_warden_fabric_phases.py:54-60 and src/platform/tests/test_warden_fabric_rename.py:61-74 (a signature check, two redirects and a route resolve); none posts a manifest or runs the job.

### DW-warden-cutover-2026-11-10-13: No test proves CAP-17's success clause that a job's reports match the CLI engines byte-for-byte on the same input.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/initiative-pyforge-warden.md` (CAP-17); `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/proof-map.md` § Gaps
  summary: No test proves CAP-17's success clause that a job's reports match the CLI engines byte-for-byte on the same input.
  evidence: `_run_warden_engines` (django-warden/src/django_warden_fabric/tasks.py:153-174) stores the CLI's `--format json` stdout as the job's `report_json` and returns `"{}"` as its `sbom_json` (tasks.py:174), so `job_report` with `kind=sbom` (views.py:319) serves `{}`, while CAP-17's intent names an SBOM rendered from engine output. No test compares a job's stored report with a `warden scan` of the same input: the platform tests that set `report_json` build it by hand (src/platform/tests/test_warden_fleet_proposals.py) or patch `_run_warden_engines` (src/platform/tests/test_warden_fleet_run.py:161). Story 26.2's proof map cites src/platform/tests/test_warden_fabric_phases.py for the monotonic-progress half and records this clause as a gap.
  location: src/shared/packages/django-warden/src/django_warden_fabric/tasks.py; src/shared/packages/django-warden/src/django_warden_fabric/views.py
  origin: Story 26.2 (warden Epic 26, the cutover readiness plan of 2026-11-10): the proof map's Gaps section
  fix: add a platform test that runs one job and `warden scan --format json` on the same fixture and compares the stored report with the CLI's stdout byte for byte; settle the SBOM half with the operator first (render the SBOM through `--sbom-output`, or re-derive CAP-17's intent to say the portal serves no SBOM); then cite the module in proof-map.md's CAP-17 row and drop the gap row.
  owner: warden
  severity: medium
  promoted: 2026-11-10 — cutover readiness plan (Story 26.2)
  reason: Story 26.2 writes no new product test and edits no initiative ticket (its Never); the SBOM half needs a ruling or a re-derive.
  status: open
  verified: 2026-11-11 — still-open — `git grep -n -e job_report -e report_json -e sbom_json -- src/platform/tests 'src/shared/packages/*/tests'` exits 0 and every hit sets `report_json` by hand in src/platform/tests/test_warden_fleet_proposals.py; tasks.py:174 still returns `report_json, "{}", int(code)`.

### DW-warden-review-2026-11-24-1: The upload path marks an unscannable manifest succeeded, and four smaller defects in the web face and the actuator

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-the-documentation-says-what-the-tree-does/tickets/story-the-shelf-the-front-doors-and-the-dossier-say-wh-plan.md` (found by the review that story carries)
  summary: reviewer-reported, left out of Story 28.1 (which closed the access gap only). (1) The upload allowlist is wider than warden's discovery names and the job discards the scan's exit code, so a `requirements.txt` ends `SUCCEEDED` with status not-applicable; `sbom_json` is always `{}` and `?kind=sbom` returns it with 200. (2) Uploaded blobs are never deleted. (3) A failed fix-PR open leaves its branch, and later runs skip the finding; a missing base sha yields a parentless commit; the bearer follows cross-host redirects. (4) An approved fleet proposal can stay `APPROVED` forever if the worker dies. (5) Whole-run actuator failures lose their cause.
  evidence: `src/shared/packages/django-warden/src/django_warden_fabric/views.py:44-53`; `tasks.py:54-118,152-172,280-375,502-563`; `proposals.py:113-154`; `src/shared/packages/pyforge-warden/src/pyforge/warden/actuator.py`.
  location: src/shared/packages/django-warden/src/django_warden_fabric/tasks.py
  origin: the repository review of 2026-11-24 at main `7da08791f3` (nine read-only reviewers; findings marked reviewer-reported were not re-traced by the session lead); written by doctor Story 61.1
  fix: derive the allowlist from discovery and fail a job with no manifest; populate the SBOM or return 404; delete the blob after the job; delete the ref on a failed PR open; allow a stale proposal to be re-approved or dismissed.
  owner: warden
  severity: medium
  promoted: 2026-11-24 — doctor Story 61.1 (the documentation review, branch `docs-verify-2026-11-24`)
  reason: a code, tooling or Spec change outside a documentation story's surface; each needs its own Story under the owning Spec (operator ruling 2026-09-29).
  resolution: 2026-11-25 — warden Story 29.1 (`29-1-an-unscannable-upload-fails-and-the-web-face-and-the-actuator-leave-nothing-behind`), branch `review-defects-2026-11-25`; each defect was first shown by a failing test, recorded in the story spec's Change Log. (1) reproduced and fixed: the upload and the job admit only the names `pyforge.warden.discovery.discovered_manifest_names()` returns (a native non-Python lockfile name only while `pyforge.warden.non_python_ecosystems` is on), a scan that read no manifest fails the job, and `?kind=sbom` is the scan's own SBOM or 404 (`src/platform/tests/test_warden_portal_job_outcomes.py`). (2) reproduced and fixed: the job removes its blob directory when it ends, succeeded or failed (the same module). (3) reproduced and fixed: a pull-request POST that raised deletes the ref it created, an accepted open with no url keeps its branch, a missing base sha fails before any commit, and the token is not sent to another host on a redirect (`src/shared/packages/pyforge-warden/tests/unit/test_actuator_github_client.py`). (4) reproduced and fixed: a stale `APPROVED` proposal can be dismissed, and the proposals page lists it with a Dismiss form only (`src/platform/tests/test_warden_fleet_proposal_recovery.py`, `src/platform/tests/test_warden_fleet_proposal_stale_portal.py`); the re-approve this row's `fix:` names is not built and no row carries it, on the lead's ruling of 2026-11-25: the open task refuses any approval of a proposal queued longer than the approval expiry, so a second approve could not open a pull request, and a retry is a new decision for the operator. (5) reproduced and fixed: a whole-run failure records its exception type and message in `actuation` and on the fleet proposal's error (`src/shared/packages/pyforge-warden/tests/unit/test_actuator.py`, `src/platform/tests/test_warden_fleet_proposal_recovery.py`). No defect was closed as not a defect.
  status: done 2026-11-25

### DW-warden-33-1-1: Remove the old spelling `scan --doctor` one release after Story 33.1

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-warden-s-self-check-is-not-called-doctor/tickets/story-warden-s-self-check-is-self-check-and-doctor-is-plan.md`
  summary: Remove the old spelling `scan --doctor` one release after Story 33.1
  evidence: `src/shared/packages/pyforge-warden/src/pyforge/warden/cli.py` (`OLD_SELF_CHECK_FLAG`, `_SelfCheckAction`)
  location: src/shared/packages/pyforge-warden/src/pyforge/warden/cli.py
  origin: written by Story 33.1 (the self-check rename, branch `self-check-2026-11-26`)
  fix: after the next warden release, drop `--doctor` from the switch, its contract row and its test; `steward init` (`docs/governance/machine-readiness.yaml`) and the docs already use `--self-check` (Story 33.1)
  owner: warden
  severity: low
  promoted: 2026-11-26 — Story 33.1
  resolution: 2026-11-26 — warden Story 33.2 (`33-2-warden-s-doctor-is-gone-and-self-check-is-the-one-spelling`), branch `broken-windows-2026-11-26`, on the operator's ruling of that day: `--doctor` removed now; `warden scan --doctor` exits 2 as an unrecognized argument
  status: closed

### DW-warden-33-1-2: The compiled station skill pyforge-warden still documents `scan --doctor`

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-warden-s-self-check-is-not-called-doctor/tickets/story-warden-s-self-check-is-self-check-and-doctor-is-plan.md`
  summary: The compiled station skill pyforge-warden still documents `scan --doctor`
  evidence: `.claude/skills/pyforge-warden/active/pyforge-warden/SKILL.md`, `context-snippet.md`, `metadata.json`; `tests/meta/test_skf_domain_skill.py` pins the old string
  location: .claude/skills/pyforge-warden/active/pyforge-warden/SKILL.md
  origin: written by Story 33.1 (the self-check rename, branch `self-check-2026-11-26`)
  fix: regenerate the skill with `skf-update-skill` from the renamed source and move the meta-test's pin to `scan --self-check`; then regenerate the mirrors that quote it (the SKF block of `AGENTS.md` through `skf-export-skill`, `docs/reference/skills-catalog.md`, `docs/reference/bmad-estate-llms-full.md` through `scribe catalog bmad-estate --write`); the `presentations/*/project/*.html` decks keep the spelling of the day they were cut
  owner: warden
  severity: low
  promoted: 2026-11-26 — Story 33.1
  resolution: 2026-11-26 — warden Story 33.3 (`33-3-the-warden-station-skill-documents-self-check`), branch `broken-windows-2026-11-26`: the skill regenerated with `skf-update-skill` and re-exported; its meta-test pins `scan --self-check`
  status: closed

### DW-warden-33-3-1: Two citations in the compiled skill pyforge-warden 0.1.2 point a few lines off

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-warden-s-self-check-is-not-called-doctor/tickets/story-the-warden-station-skill-documents-self-check-plan.md`
  summary: Two citations in the compiled skill pyforge-warden 0.1.2 point a few lines off
  evidence: the ComplianceReport schema line cites `cli.py:L31-L33` (the stream-discipline note) and `report.py:L192` (a comment) where the version is `report.py:193` and the urn `data/report-schema.json:3`; "prog is warden" cites `report.py:L193` where `TOOL_NAME` is `report.py:194` and `prog=TOOL_NAME` is `cli.py:446` (the independent skill check of Story 33.3, 2026-11-26)
  location: .claude/skills/pyforge-warden/active/pyforge-warden/SKILL.md
  origin: written by Story 33.3 (branch `broken-windows-2026-11-26`); a compiled citation is not hand-edited, because the provenance map holds it
  fix: at the next `skf-update-skill` run on pyforge-warden, re-point both citations; the verifier checks that a citation resolves, not that it is the right line
  owner: warden
  severity: low
  promoted: 2026-11-26 — Story 33.3
  resolution: 2026-11-26 — warden Story 33.4 (`33-4-the-warden-station-skill-cites-the-schema-s-urn-and-the-parser-s-prog`), branch `skill-citations-2026-11-26`, on the operator's ruling of that day: read against main, both citations were right (`report.py:192` is `REPORT_SCHEMA_VERSION`, `report.py:193` is `TOOL_NAME`; the check had counted one line off); the skill now also cites the schema's urn (`data/report-schema.json:3`) and `prog=TOOL_NAME` (`cli.py:446`), and every citation in it resolves, checked by hand at `afdc9099df`: the provenance verifier ignores a citation that matches no export, so nothing re-checks prose citations when the source moves. The provenance map holds API exports only, so a prose citation is not pinned by it, contrary to the row's assumption.
  status: closed

### DW-warden-cap2-2026-11-28-1: CAP-2 says PyPI inputs reach the engines' native parsers, but discovery never finds requirements.txt or a PyPI lockfile

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/initiative-pyforge-warden.md`
  summary: CAP-2 says PyPI inputs reach the engines' native parsers, but discovery never finds requirements.txt or a PyPI lockfile.
  evidence: `discovery.py` `_DISCOVERED_KINDS` lists pyproject.toml, pixi.toml, environment.yml/.yaml, meta.yaml, recipe.yaml, pixi.lock and conda-lock.yml only; `engines.py` gives osv-scanner a synthesized `-L requirements.txt:<tmp>` built from `[project]` dependencies; `pixi run -e pyforge-warden warden scan <dir holding only requirements.txt and app.py> --warn-only` exits 2 with `error:unparsable-manifest ... no recognized manifest found` (herald Epic 67 review, 2026-11-28; the warden deck now states what discovery reads).
  location: src/shared/packages/pyforge-warden/src/pyforge/warden/discovery.py
  origin: herald Epic 67 independent review and its retrospective, 2026-11-28 (branch `herald-currency-2026-11-28`)
  fix: an operator decision through warden's own chain: either discover requirements.txt and the PyPI lockfiles (poetry.lock, pdm.lock, uv.lock, Pipfile.lock, pylock.toml) and hand them to the engines natively, or amend CAP-2's success clause to the manifests discovery reads.
  owner: warden
  severity: medium
  promoted: 2026-11-28 — herald Epic 67 retrospective (branch `herald-currency-2026-11-28`)
  reason: operator decision
  resolution: 2026-11-29, warden Story 36.1 (branch herald-followups-2026-11-29) - the operator ruled "Build the discovery": behind the kill switch `pyforge.warden.pypi_manifests` (on in every environment), `discovery.py` reads `requirements.txt`, `poetry.lock`, `pdm.lock`, `uv.lock`, `Pipfile.lock` and `pylock.toml`, and `pypi_manifests.py` hands each to osv-scanner 2.4.0's own parser (`-L <file name>:<path>`, parse-only); a `requirements.txt` version is kept only where a line pins it exactly and a line osv-scanner drops stays visible, withheld. CAP-2's text does not move. The probe (`requirements.txt` + `app.py`, `--warn-only`) exits 0 with the flag on and 2 with it off (`tests/unit/test_pypi_manifests.py::test_requirements_only_folder_exits_2_with_the_flag_off_and_scans_with_it_on`).
  status: resolved

### DW-warden-36-1: A non-canonically spelled unused dependency in a root requirements.txt draws deptry's DEP002 twice.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-warden-discovers-the-pypi-manifests/tickets/story-warden-discovers-requirements-txt-and-the-pypi-l-plan.md`
  summary: A non-canonically spelled unused dependency in a root requirements.txt draws deptry's DEP002 twice.
  evidence: deptry reads the root requirements.txt natively (zope.interface) and the synthesized front-door carries the PEP 503 name (zope-interface); a scan of requirements.txt holding an unused `zope.interface==5.0` reports both hygiene:DEP002:zope.interface and hygiene:DEP002:zope-interface (measured 2026-11-29). Both warn-tier; no verdict moves.
  location: src/shared/packages/pyforge-warden/src/pyforge/warden/hygiene.py
  origin: spec-deferred 903e3288b245 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-11-29 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-11-29 — fixed: PEP 503 spellings of one deptry module collapse to one finding (deferral burn-down, Story 37.2)

### DW-warden-36-1-2: osv-scanner lists a uv.lock project's own editable root package as a dependency.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-warden-discovers-the-pypi-manifests/tickets/story-warden-discovers-requirements-txt-and-the-pypi-l-plan.md`
  summary: osv-scanner lists a uv.lock project's own editable root package as a dependency.
  evidence: A uv.lock `[[package]]` with `source = { editable = "." }` comes back from `-L uv.lock:<path>` with its version (a `virtual` source and a pylock.toml `directory` entry are filtered); Warden keeps osv-scanner's listing as is, so the root reaches the axes as a PyPI component of that name.
  location: src/shared/packages/pyforge-warden/src/pyforge/warden/pypi_manifests.py
  origin: spec-deferred d841d34d2303 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-11-29 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-11-29 — fixed: a uv.lock package whose source.editable is the project root is dropped (deferral burn-down, Story 37.2)

### DW-warden-36-1-3: The native-lockfile scan still lets osv-scanner read an osv-scanner.toml beside the lockfile, which can be a symlink out of the target.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-warden-discovers-the-pypi-manifests/tickets/story-warden-discovers-requirements-txt-and-the-pypi-l-plan.md`
  summary: The native-lockfile scan still lets osv-scanner read an osv-scanner.toml beside the lockfile, which can be a symlink out of the target.
  evidence: Story 36.1's review fix hands the PyPI parse run an empty `--config` of Warden's own, because a target's `osv-scanner.toml` is read beside each file osv-scanner parses (measured under strace, osv-scanner 2.4.0): through a symlink that is a file outside the target, and its `PackageOverrides` can drop a locked package from the listing. Story 16.4's native-lockfile run in `native_lockfiles.py` passes no `--config`, so it still reads the target's file. Whether a target's own osv-scanner config may shape Warden's verdict is a ruling, not a mechanical fix.
  location: src/shared/packages/pyforge-warden/src/pyforge/warden/native_lockfiles.py
  origin: spec-deferred ef47e18a1a6e — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-11-29 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open

### DW-warden-40-1: Warden does not confine the TEA runner: it can write to the terminal and into warden's own output, and it can leave a process behind that writes to the project after the scan.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-warden-s-tea-advisory-runs-the-skill/tickets/story-the-tea-advisory-runs-the-skill-through-a-runner-the-operato-result.md`
  summary: Warden does not confine the TEA runner: it can write to the terminal and into warden's own output, and it can leave a process behind that writes to the project after the scan.
  evidence: The runner is started by `subprocess.run` at engines.py:452, called for the runner from engines.py:671, as warden's own user and with warden's environment less `WARDEN_OPTIONAL_SCANNERS` and `WARDEN_TEA_REVIEW_RUNNER`. Stand-in runners through `warden scan` on 2026-12-24, with no session: one wrote a line holding a clean status into warden's standard output through /proc/<ppid>/fd/1 before the real report (exit 1); one wrote that line and killed warden (shell exit 137, that line alone on stdout); one wrote to /dev/tty while warden's stdout and stderr were on /dev/null, and the terminal received the text; one left a process that wrote a file into the project after warden had exited. Confinement would need the runner, and the processes it starts, to be kept from the terminal and from warden's output, to be unable to write to the scanned project, and to be ended when the run ends. This row names the gap and proposes no design.
  location: src/shared/packages/pyforge-warden/src/pyforge/warden/engines.py:452
  origin: spec-deferred 8fa9dfbf08bd — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-12-24 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open

### DW-warden-40-2: A scanned project can turn the TEA advisory's flag on for itself.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-warden-s-tea-advisory-runs-the-skill/tickets/story-the-tea-advisory-starts-nothing-while-its-flag-is-off-result.md`
  summary: A scanned project can turn the TEA advisory's flag on for itself.
  evidence: A scanned project can turn the TEA advisory's flag on for itself. `resolve_flags_path` at src/shared/packages/pyforge-core/src/pyforge/core/cutover_root.py:43 reads the first flag tree it finds from the folder a command starts in, upwards, when `PYFORGE_FLAGS_PATH` is not set and also, without a message, when it names no file. A scan started inside a project that holds its own `src/platform/config/flags.json` reads that tree, so the project decides `pyforge.warden.tea_test_review`; a stand-in runner started that way in the build and in the review of warden Story 40.2. The scanner and the runner still have to be set by the operator, and the how-to says all of this. Severity: medium
  location: src/shared/packages/pyforge-core/src/pyforge/core/cutover_root.py:43
  origin: spec-deferred 39891fbb3817 — ingested from a bullet under `## Follow-ups` (marshal Story 142.2)
  severity: medium
  promoted: 2026-12-24 — ingested from a bullet by scripts/deferred_work_intake.py
  status: open
