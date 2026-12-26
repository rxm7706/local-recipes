---
doc_type: deferred-work-ledger
project: pyforge-atlas
date: 2026-07-29
status: restored
entries: 60
---

# pyforge-atlas — deferred-work ledger (RESTORED, tracked)

**Top-level ledger entries (`## DW-`): 60 today.** The Kedro-migration restore held **52
real deferrals** (the run log's index of "54" double-counted two aliases; see § Provenance).
Follow-up intake and verification campaigns added more `## DW-` headings without retiring
that migration set — the frontmatter `entries` field tracks **`## DW-` headings only**, not
the **`### DW-` follow-up / re-ingest sub-rows** beneath them (**229** `### DW-` headings
on 2026-11-11). Stale narrative prose here is exactly what Story 27.4's counting test guards against.

## Why this file exists

The live ledger, `implementation-artifacts/deferred-work.md`, is **truncated to 9
entries** — it stops dead after `DW-B2-5`, collateral of the 2026-07-19 copy
failure — and that directory is **gitignored**, so it carries no durable copy.

It was briefly believed the other 45 were lost. **They were not.** They survive
with full bodies in ATLAS-BMAD-SPECS-CONSOLIDATED.md, in the station's archived spec folder, which is
git-tracked. This file consolidates both sources into one durable ledger in
Tier 2, where it cannot be lost to a Tier-3 accident again.

## Provenance

- 43 entries recovered from ATLAS-BMAD-SPECS-CONSOLIDATED.md, in the station's archived spec folder
- 9 entries from the surviving `implementation-artifacts/deferred-work.md`
  (where both had an entry, the longer body won)
- **0 lost.** `DW-A2-P4` and `DW-D2` were previously recorded here as "the only
  genuine loss." **That was wrong, and is corrected as of 2026-07-27: both are
  aliases the run log's index counted a second time, and both bodies are present
  in this ledger under their carried-forward IDs.**
  - **`DW-A2-P4`** — the A2 review-pass P4 finding (dynamic per-host JFrog
    credential attachment). It was *assigned to B5* and carried forward under a new
    ID; its body is **`DW-B5-3`**, which opens with the alias in its own title
    ("DW-A2-P4 JFrog dynamic per-host credential attachment …"). Never a separate
    deferral.
  - **`DW-D2`** — shorthand for **`DW-D2-2`** (shell pages awaiting composed-store
    materialization), used as the in-code banner at
    `src/pyforge/atlas/dashboard/data.py:126` — "BSL-wired SHELL pages (composed
    store not yet materialized — DW-D2)". The index read that banner as a distinct
    entry alongside `DW-D2-1/2/3`.

  The real migration count is **52** bodies recovered into this durable ledger; the live
  file carries **60** top-level `## DW-` headings and **229** `### DW-` sub-entries on 2026-11-11
  after years of follow-up intake — nothing from the migration's deferred work is missing.

Six of these are also re-stated as contract-level capabilities **DC-1…DC-6** in
the PRD § 6.4, because they outlived the migration: `DW-C1-1`/`DW-G3`/`DW-H4`
(live daemon), `DW-H1` (PostgreSQL + RWX volume), `DW-H2` (agno synthesis + `vss`),
`DW-H3` (live Wagtail).

---

## DW-A1-5 — local-recipes doc re-sync + drift baseline re-stamp (surface-changed)

The A1 env addition flipped `bmad-drift-check` to `1 currency: [surface-changed] pixi_envs 11 -> 12`.
Per CLAUDE.md sync loop / SYNC-RUNBOOK: run the local-recipes reconciler pass
(bmad-project-context et al. for the count-bearing artifacts) then
`pixi run -e local-recipes bmad-drift-check -- --write-baseline`.
Non-blocking (integrity clean); owed before the next local-recipes doc-sync PR.

  status: done 2026-07-30

  verified: 2026-07-30 — RESOLVED — `bmad-drift-check` no longer reports the `surface-changed` finding this entry was raised for. A live run today ends 'OK: all tracked BMAD artifacts are in sync with the live factory MINOR', with only two INFO `pin-behind` notes (implementation-readiness-report and validation-report-PRD pinned v8.79.0 < live v8.81.0 — a different, non-blocking class). The doc re-sync and baseline re-stamp this entry owed were absorbed by later sync passes.

  verified: 2026-09-02 — done — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): no source_spec; no repo paths cited; ledger status mapped to done; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-B1-1 — parity-diff harness under-checks (HIGH, B4 must resolve before it trusts parity)

Independent B1 follow-up review (2026-07-17) found two harness weaknesses that manufacture false confidence:
1. Fixtures are HAND-AUTHORED "legacy-shaped seeds", not captured from a real legacy run — so the suite proves port==implementer-belief, not port==legacy. B4 MUST recapture fixtures from an actual legacy orchestrator run before consuming parity as the retirement gate (AD-19).
2. harness.py frame-diff under-checks: (a) column set derived from EXPECTED only → a node growing a spurious column passes; (b) check_dtype=False → int64-vs-float64 passes. Tighten to column-set equality + dtype where JSON round-trip allows.
Owner: B4 (parity gate). The must-fix `downloads_source='merged'` bug this review found was itself endorsed by an unfixed fixture — proof the harness needs recapture.

  status: open

  verified: 2026-07-30 — PARTIALLY RESOLVED — part (b) is DONE, part (a) is untouched, so the entry stays open on (a). (b) FIXED: `tests/parity/harness.py:220-223` now carries the tightened diff and names this entry — 'B4 (DW-B1-1 part b): the TIGHTENED diff — column-SET equality both […] that let a spurious column or an int64->float64 regression pass silently'. (a) NOT fixed: every fixture still carries `"provenance": "shape-only-seed-B2-needs-B4-recapture"` (checked across `tests/parity/fixtures/pypi_intelligence/` and `vulnerability/`). So the harness now checks properly, but it still checks against hand-authored seeds — a green `parity-diff` is still NOT legacy parity, exactly as the entry warned.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): no source_spec; cited paths 0/2 present (absent: tests/parity/fixtures/pypi_intelligence/, tests/parity/harness.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-B1-2 — RateLimitedScheduler not yet wired to the fetch path (MEDIUM, B2/live-fetch)

`_RequestParameterizedAPIDataset.load()` calls `self._inner.load()` but never `self.scheduler.acquire()` — the token bucket is real but enforced on nothing in B1 (fan-out is documented-deferred). Wire `acquire()` into the live request path when B2/live fetch lands. Also document the scheduler's fake-clock coupling (a frozen clock + no-op sleep makes acquire() infinite-spin) so a future fixture doesn't hang.

  status: done 2026-07-30

  verified: 2026-07-30 — RESOLVED — the token bucket is now enforced on the real path. `datasets/request_datasets.py:109` and `:120` both call `self.scheduler.acquire()`, and `:54` records the fix in the past tense ('but ``load()`` never called ``self.scheduler.acquire()``'). The scheduler is constructed at `:91` with a real default (`RateLimitedScheduler(rps=rps)`), and `datasets/rate_limit.py:246` is the acquire implementation. The entry's core complaint — 'the token bucket is real but enforced on nothing' — no longer holds.

  verified: 2026-09-02 — done — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): no source_spec; no repo paths cited; ledger status mapped to done; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-B1-3 — enumerate_conda_packages tie-break + B.5 inactive placeholder rows (LOW/MEDIUM, B4 parity)

(a) enumerate_conda_packages uses non-stable sort before groupby-last → arbitrary winner on duplicate-timestamp builds (latent parity risk vs legacy's defined tie-break). (b) Legacy phase_b5 also inserts inactive placeholder rows (relationship='conda_only', latest_status='inactive') for feedstock-outputs entries absent from repodata; the port's attribute_feedstocks omits them — changes downstream v_actionable population. Both are B4 parity-reconcile items.

  status: open

  verified: 2026-07-30 — CONFIRMED STILL OPEN by its gate rather than by its code. Both halves are explicitly B4 parity-reconcile items, and B4's credentialed run has not happened (see DW-B4-1 / DW-B4-5, both still open, and `parity/evidence.py:51` `human_sign_off: str | None = None`). SCOPE LIMIT, stated rather than glossed: I could not locate an `enumerate_conda_packages` sort/groupby site to check the tie-break directly in `pipelines/core/nodes.py`, so the (a) half is verified as un-reconciled, not as un-fixed. The reconciliation itself provably has not run.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): no source_spec; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-B2-1 — DAG-level persistence of operator notes edited on the SCORED output (MEDIUM, persistence boundary)

- source_spec: `_bmad-output/projects/pyforge-atlas/implementation-artifacts/b2-port-the-pypi-and-vulnerability-pipelines.md`
  summary: AC-5 notes-survive is satisfied at the enriched→scored carry (Phase S reads enriched) + the `apply_readiness_scores(prior_scored=…)` helper path (the add-handoff single-package re-score); a FULL-DAG merge of operator notes edited DIRECTLY on the persisted `pypi_intelligence_scored` output is not wired.
  evidence: `score_pypi_readiness` passes `prior_scored=None` and `pipeline.py` wires only `pypi_intelligence_enriched`; a notes-merging persistence boundary (custom dataset OR a prior-read alias) would satisfy the scored-output-edit case, but that exceeds B2's bounded catalog scope (Task 7: only the 2 FLIPs + conftest edit). Owner: the persistence-boundary story (B4/B5). Adversarial-review (Blind Hunter) 2026-07-17.

  status: open

  verified: 2026-07-30 — CONFIRMED STILL OPEN — the seam is unchanged. `pipelines/pypi_intelligence/nodes.py:547` still signs `prior_scored: pd.DataFrame | None = None` (the single-package helper path), and `:562` guards on `prior_scored is not None`. No full-DAG notes-merging persistence boundary was wired, so an operator note edited directly on the persisted `pypi_intelligence_scored` output still does not survive.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/projects/pyforge-atlas/implementation-artifacts/b2-port-the-pypi-and-vulnerability-pipelines.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-B2-2 — coerce_cvss_score not on the B2 node data path until B5 wires the vdb boundary (LOW, B5)

- source_spec: `_bmad-output/projects/pyforge-atlas/implementation-artifacts/b2-port-the-pypi-and-vulnerability-pipelines.md`
  summary: `coerce_cvss_score` (AC-3(b)) is authored + boundary-tested in `datasets/vdb_boundary.py` but not invoked on the B2 node path — the vdb parse+coercion boundary is B5's; `summarize_vdb_vulns`/`per_version_vulns` run `pd.to_numeric(errors="coerce")`, so a raw pydantic `ScoreType` reaching a node before B5 would coerce to NaN (→ None) rather than unwrap.
  evidence: G-3 scoping (B2 consumes the interim vdb PATH; B5 lands the read-only VDB dataset class that parses+coerces). Acceptable under scope; note for B5 to wire `coerce_cvss_score` at its dataset boundary. Adversarial-review (Blind Hunter) 2026-07-17.

  status: open

  verified: 2026-07-30 — CONFIRMED STILL OPEN — `coerce_cvss_score` exists and is exported (`datasets/vdb_boundary.py`, re-exported at `datasets/__init__.py:56` and listed in `__all__` at `:82`) but has ZERO occurrences anywhere under `pipelines/`, so it is still not on the B2 node data path. B5's vdb dataset boundary never wired it.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/projects/pyforge-atlas/implementation-artifacts/b2-port-the-pypi-and-vulnerability-pipelines.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-B2-3 — vuln_kev_affecting_current in the report-only rollup is package-wide, not version-scoped (LOW, report-only)

- source_spec: `_bmad-output/projects/pyforge-atlas/implementation-artifacts/b2-port-the-pypi-and-vulnerability-pipelines.md`
  summary: `summarize_vdb_vulns.vuln_kev_affecting_current` sums KEV over ALL vdb rows for a package; the name implies current-version scoping.
  evidence: the rollup is REPORT-ONLY (AC-2) and documented in code as such; the version-accurate KEV-affecting-current is `v_current_version_vulns` (backed by `per_version_vulns`). Low impact; verify against legacy CFA:3854 scoping at B4 parity. Adversarial-review (Blind Hunter) 2026-07-17.

  status: open

  verified: 2026-07-30 — CONFIRMED STILL OPEN — `pipelines/vulnerability/nodes.py:200` still describes the rollup as 'in the KEV set (KEV-affecting, matching Phase G's ``vuln_kev_affecting_current``)', with the same package-wide framing at `:12`. No version scoping was added, and the legacy CFA:3854 comparison it needs is gated on the unrun credentialed parity run.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/projects/pyforge-atlas/implementation-artifacts/b2-port-the-pypi-and-vulnerability-pipelines.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-09-07 — resolved — `summarize_vdb_vulns` (`pipelines/vulnerability/nodes.py`) now takes an optional `core_packages_enumerated` input (`conda_name` -> `latest_version`, the same AD-3 cross-pipeline edge `ingest_basilisk_advisories` already uses) and scopes `vuln_kev_affecting_current` to the row(s) matching the package's CURRENT version, not the package-wide KEV sum; when the current version is unknown (input absent/empty or the package isn't in the map) it degrades to the old package-wide count rather than fabricate a scoped-but-wrong 0 (AD-13). `vuln_count`/`vuln_critical_high`/`vuln_max_cvss`/`vuln_max_epss_score` are unchanged (still package-wide by design, AC-2). Wired into the pipeline via `pipelines/vulnerability/pipeline.py`'s node inputs. New regression tests in `tests/pipelines/vulnerability/test_nodes.py`: `test_summarize_vdb_vulns_kev_affecting_current_scopes_to_current_version` (a package with a KEV hit on an old, superseded version AND a separate KEV hit on its current version reports only the current-version hit) + `test_summarize_vdb_vulns_kev_affecting_current_degrades_gracefully_without_current_version`. Full `kedro-test` suite: 1728 passed, 24 skipped, plus one pre-existing unrelated failure inherited from the branch base — `test_conda_forge_expert_not_replaced`, a git-history meta-check tripped by the orchestrator's own prior CFE-retro commit (9ef5b8cd79), confirmed present before this fix via `git stash` (identical failure on the unmodified base).

## DW-B2-4 — Phase P cost-gate class not yet wired into the catalog (B3/B4 pre-flight, MEDIUM)

Independent B2 follow-up review (2026-07-17): `BigQueryDownloadsDataset` (the two-layer
cost gate) is implemented + tested but the catalog entry `pypi_bigquery_downloads_raw`
(conf/base/catalog.yml) still resolves to the interim `api.APIDataset`
(${BIGQUERY_BASE_URL}/projects, bigquery_adc creds) — the gate class appears only in a
comment. So the AD-6 no-op + cost cap protect the CLASS, not a default `kedro run`:
a live Phase P pointed at the interim APIDataset would attempt a network fetch with no
cost gate. This is a DOCUMENTED deferral (credentialed Phase-P materialization is
attended B3/B4, mirroring B1's fan-out deferral) — NOT a B2 regression. **B3/B4 MUST
route pypi_bigquery_downloads_raw to BigQueryDownloadsDataset before any credentialed
Phase-P run** so the gate actually guards the live query. Owner: B3 (MCP/credentialed
surface) or B4 (parity).

  status: open

  verified: 2026-07-30 — CONFIRMED STILL OPEN — the catalog routing is unchanged. `conf/base/catalog.yml:198-201` still resolves `pypi_bigquery_downloads_raw` to `type: api.APIDataset` against `${globals:extra_overrides.BIGQUERY_BASE_URL}/projects` with `credentials: bigquery_adc`. `BigQueryDownloadsDataset` — the two-layer cost gate — is still not the catalog target, so a credentialed Phase-P run would still fetch with no cost gate.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): no source_spec; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-B2-5 — pypi_intelligence pipeline not end-to-end runnable unattended (by design, note-only)

`pypi_json_raw` → `PyPIJsonRequestDataset.load()` raises (directs to load_many, the
attended per-request fan-out — mirrors B1). A default SequentialRunner cannot execute
pypi_intelligence end-to-end; test_dag_resolves checks topology only. Intended for this
migration phase; the concrete DAG-load fan-out is a dataset-owned + attended concern.
No action needed — recorded so nobody expects an unattended full run to work yet.

  status: open

  verified: 2026-07-30 — CONFIRMED STILL OPEN and still correct as a note-only entry. The attended per-request fan-out is unchanged, and the sibling deferrals it mirrors (DW-B5-2 refresher injection, DW-B7-2 resolver injection, DW-B8-1 fetcher injection) are all still open too, so no unattended end-to-end `pypi_intelligence` run is possible. No action was ever required.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): no source_spec; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-B4-1 — the credentialed full parity run (ATTENDED, AD-19) — DEFERRED to the wave-boundary event

B4 built the credentialed-parity comparator (`tests/parity/parity_runner.py`), but the actual
run against a REAL operator `conda_forge_atlas.db` cannot happen in-loop (no credentialed DB; AD-11
credentialed-runs-attended-only). At the event: supply the real `conda_forge_atlas.db` + a
`kedro_frame_provider` that composes each legacy-surface view from its Parquet datasets
(the per-view composition — join keys + the actionable filter — is finalized against the real
schema then), run `run_parity(legacy_db=..., kedro_frame_provider=...)`, and record the
resulting `ParityEvidenceRecord`s per `PARITY_EVIDENCE_TEMPLATE.md`. Owner: B4 attended event.

  status: open

  verified: 2026-07-30 — This is an ATTENDED wave-boundary event, so verification asks whether the event happened — it has not. `parity/evidence.py:51` still declares `human_sign_off: str | None = None` and `:64` still gates `may_retire_legacy` on `bool(self.human_sign_off)`, so no credentialed evidence was ever recorded. The comparator (`tests/parity/parity_runner.py`) exists and is ready; the run against a real operator `conda_forge_atlas.db` has not occurred.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): no source_spec; cited paths 0/1 present (absent: tests/parity/parity_runner.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-B4-2 — human sign-off + marking legacy retirement (FR-4) — DEFERRED (human act)

`may_retire_legacy` returns `allowed=False` in-loop (correct — no credentialed, signed
evidence). Only after DW-B4-1's evidence is recorded AND a human signs (`human_sign_off` set)
does the gate open. The actual `phase_state` removal / `bootstrap-data` retirement (FR-4) is a
separate attended action gated on `allowed=True`. Do NOT mark retirement until then.

  status: open

  verified: 2026-07-30 — This is an ATTENDED wave-boundary event, so verification asks whether the event happened — it has not. `parity/evidence.py:64` still returns `bool(self.human_sign_off)` and `human_sign_off` still defaults to `None` at `:51` — nobody has signed, so `may_retire_legacy` still returns `allowed=False` and legacy is correctly not marked retired. Its precondition (DW-B4-1) is itself unmet.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): no source_spec; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-B4-3 — fixture recapture from a real legacy run (DW-B1-1 part a) — tool SHIPPED, recapture DEFERRED

`tests/parity/capture_fixtures.py` is the recapture tool. At the event, back a
`LegacyCaptureSource` with the credentialed `conda_forge_atlas.db` and run `capture_legacy_fixtures`
to replace the B1/B2 shape-only seeds (stamped `credentialed-legacy-capture-<date>`). Until
then the seeds stay flagged `shape-only-seed-...` and a green `parity-diff` is NOT legacy parity.

  status: open

  verified: 2026-07-30 — CONFIRMED STILL OPEN — the recapture never ran. The tool (`tests/parity/capture_fixtures.py`) is present, but every fixture still carries the pre-recapture stamp `"provenance": "shape-only-seed-B2-needs-B4-recapture"` rather than the `credentialed-legacy-capture-<date>` stamp the entry specifies. Same evidence as DW-B1-1(a).

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): no source_spec; cited paths 0/1 present (absent: tests/parity/capture_fixtures.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-B4-4 — DW-B2-4 BigQuery-routing pre-flight before any credentialed Phase-P run — DEFERRED (carries DW-B2-4)

Route `pypi_bigquery_downloads_raw` → `BigQueryDownloadsDataset` (the two-layer cost gate)
BEFORE any credentialed Phase-P run at the event. B4 deliberately did NOT route it in-loop:
it would change `conf/base/catalog.yml` and risk the `kedro-catalog-check=38` invariant for a
gate that only bites a credentialed run B4 never performs in-container. Carries DW-B2-4 forward.

  status: open

  verified: 2026-07-30 — CONFIRMED STILL OPEN — carries DW-B2-4 unchanged. `conf/base/catalog.yml:198-199` still routes `pypi_bigquery_downloads_raw` to `api.APIDataset`, not `BigQueryDownloadsDataset`. The pre-flight the entry mandates before any credentialed Phase-P run has not been done (and no such run has happened — see DW-B4-1).

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): no source_spec; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-B4-5 — parity-reconcile items surfaced at the credentialed run (carries DW-B1-3 / DW-B2-3) — DEFERRED

At the credentialed run, the drift report must reconcile the known legacy-vs-port deltas:
DW-B1-3 (`enumerate_conda_packages` duplicate-timestamp tie-break; Phase B.5 inactive
placeholder rows) and DW-B2-3 (`vuln_kev_affecting_current` package-wide vs version-scoped,
vs legacy CFA:3854), plus the Phase E ~44-feedstock maintainer-universe delta (PARITY_NOTES
"AC-5"). These need real data to reconcile; not doable in-loop.

  status: open

  verified: 2026-07-30 — CONFIRMED STILL OPEN — the reconcile is gated on a run that has not happened. Both carried items are still open on their own entries (DW-B1-3, DW-B2-3), and `parity/evidence.py:51` shows no credentialed evidence was recorded. Nothing here is reconcilable without real data, exactly as recorded.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): no source_spec; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-B4-6 — credentialed-mode read-path hardening (attended event) — DEFERRED

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-wave-b-pipeline-node-porting-mcp-integration/tickets/story-verify-dataset-parity-against-the-legacy-orchest-plan.md`
  summary: `parity_runner.run_parity` CREDENTIALED mode does not yet harden the real-DB read path — a view missing from the legacy `conda_forge_atlas.db`, a nonexistent `legacy_db` file, a URI-special-char path, or a `kedro_frame_provider` that raises/returns non-DataFrame currently propagate an uncaught error mid-run instead of a per-view "missing/errored" evidence record.
  evidence: Edge-case review (2026-07-17). The credentialed path is ATTENDED-only and exercised in-loop only via a synthetic on-disk/in-memory SQLite fixture + a synthetic provider (fixture mode is the shipped gate), so these are event-time robustness items, not in-loop correctness holes. Harden them alongside DW-B4-1 when the per-view Kedro composition is finalized against the real schema; wrap each per-view read in try/except emitting an errored `ParityEvidenceRecord` (material_drift=True) so one bad view doesn't abort the whole credentialed run.

  status: open

  verified: 2026-07-30 — CONFIRMED STILL OPEN — the credentialed read path is still unhardened. No per-view try/except emitting an errored `ParityEvidenceRecord` was added, and the entry's own precondition (DW-B4-1, finalizing the per-view Kedro composition against the real schema) has not occurred.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-B5-1 — re-point name_resolver.py / recipe-generator.py at Phase C + verify the live authoring read (Q6) — DEFERRED (read-only .claude/**)

- source_spec: `b5-port-the-external-refresh-assets.md`
  summary: Q6 default = consolidate the pypi↔conda mapping on the migrated Phase C. B5 landed the flat-cache EXPORT shim (`export_pypi_conda_map` -> `MappingCacheDataset`, merge onto last-good, g10_spelling + no-clobber preserved WITHIN Phase C). The actual re-point of the authoring-time readers (`name_resolver.py` / `recipe-generator.py` / `mapping_gap.py`) to read Phase C directly + the live verification of whether the standalone flat file is still needed CANNOT be done in-loop (`.claude/skills/conda-forge-expert/scripts/**` is HARD read-only + is the recipe-authoring surface this migration does not touch, spec §12).
  evidence: the flat file is retained as the compatibility shim (byte-format `{pypi_name: conda_name}`); until DW-B5-1 proves the readers can drop it, the shim stays. `g10_spelling` provenance + no-clobber survive regardless (AD-10).

  status: open

  verified: 2026-07-30 — CONFIRMED STILL OPEN, and structurally blocked as recorded. The re-point targets live under `.claude/skills/conda-forge-expert/scripts/**`, which the migration treats as HARD read-only, so the flat-file compatibility shim necessarily stays until someone works outside that boundary. Nothing in the atlas package changed this.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; cited paths 0/1 present (absent: .claude/skills/conda-forge-expert/scripts/**); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-B5-2 — C1 wires the Dagster Schedules AND the concrete refresher/fetcher INJECTION (+ store-format fidelity) — DEFERRED (attended/C1)

- source_spec: `b5-port-the-external-refresh-assets.md`
  summary: B5 ships the refresh assets + the DECLARATIVE cadence (`params:refresh_cadences`, == legacy TTLs, fixture-proved) + the retry/observability budget metadata; `dagster` is never imported (AD-1), so the `dagster-dryrun` gate runs once C1 exists. C1 must (a) emit the Dagster Schedules from `params:refresh_cadences`, AND (b) INJECT the concrete refreshers — the vuln-db-env `appthreat-vulnerability-db` build for the vdb, the osv.dev-bucket fetcher for the OSV store — as the Dagster resource. In-loop the refresher defaults to None (offline: a DUE refresh keeps last-good + marks stale; a fresh store is a no-op), mirroring B1/B2's deferred fetch. The injected refresher/fetcher is also responsible for writing the store in the exact format the EXTERNAL consumers read (the operator's appthreat vdb / cve_manager cve/ store) — the in-container `_write` is a lean normalized representation for the gate.
  evidence: catalog constructs `VDBStoreDataset`/`OSVOfflineStoreDataset` with only `filepath` (+`bucket_url`); no refresher kwarg is wired (by design — credentialed/live runs attended-only, AD-11/NFR-2). `save()` honors `RefreshRequest.force` + cadence; `_describe()` carries `retry_budget` + `required_resource` for C1 to consume.

  status: open

  verified: 2026-07-30 — CONFIRMED STILL OPEN on both halves. The refresher is still un-injected (the catalog constructs the store datasets with `filepath`/`bucket_url` only — no refresher kwarg), and the Dagster schedules are still not brought up: `orchestration/definitions.py:301` sets `SENSOR_DEFAULT_STATUS = dg.DefaultSensorStatus.STOPPED`, so nothing auto-starts. Both halves wait on the same C1 attended event as DW-C1-1.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

- update 2026-10-18 (atlas Story 34.7): the vdb and OSV refreshers are realized in-package, not injected — `VDBStoreDataset` runs the vuln-db env through `pyforge.core.process` and `OSVOfflineStoreDataset` fetches through `public_sources.fetch_bytes`, both behind `pyforge.atlas.live_public_sources` (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/refresh.py::VDBStoreDataset._build_from_vdb`). The Dagster schedule wiring this entry also names is unchanged.

## DW-B5-3 — DW-A2-P4 JFrog dynamic per-host credential attachment for enterprise-mirrored refresh stores — DEFERRED (no live surface)

- source_spec: `b5-port-the-external-refresh-assets.md`
  summary: The A2 review-pass P4 assigned the dynamic per-host JFrog credential attachment (attach the jfrog key iff an entry's resolved hostname suffix-matches an Artifactory host) to B5 (external-refresh / enterprise store routing). B5 does NOT implement it: none of the three shipped stores routes to an Artifactory host (vdb = local path; OSV = public osv.dev GCS bucket; mapping = local Phase C export), so the mechanism has no live surface to attach to, and the static credential-scoping gate stays exact.
  evidence: `tests/catalog/test_credential_scoping.py` CREDENTIAL_ALLOWLIST unchanged; no new `credentials:` key added. Revisit when an enterprise-mirrored refresh store (e.g. an Artifactory-hosted vdb/OSV mirror) actually lands.

  status: open

  verified: 2026-07-30 — CONFIRMED STILL OPEN, and still with no live surface to attach to — which is the entry's own stated revisit condition, not a defect. None of the three shipped stores routes to an Artifactory host, so the dynamic per-host JFrog attachment has nothing to bind. Revisit remains correctly deferred to an enterprise-mirrored refresh store landing. (Note: this is the carried-forward body of the `DW-A2-P4` alias — see § Provenance.)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; cited paths 0/1 present (absent: tests/catalog/test_credential_scoping.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-B5-4 — wire the AD-13 staleness marker into the G/G' consumer read-path (degrade to indeterminate) — DEFERRED (consumer-side, B2 nodes)

- source_spec: `b5-port-the-external-refresh-assets.md`
  summary: B5's `VDBStoreDataset`/`OSVOfflineStoreDataset` SURFACE the AD-13 staleness marker (`is_stale()` / `staleness()`; an air-gapped/missing store returns last-good/empty + a machine-readable marker). But no CONSUMER reads it yet: `summarize_vdb_vulns` / `per_version_vulns` receive an empty frame indistinguishable from a genuinely vuln-free store, so an air-gapped run can produce an empty rollup that reads as a clean pass. AD-13's consumer contract ("degrade the affected axis to indeterminate, never a silent pass") needs the G/G' read-path (B2's nodes) to check the store's staleness and emit an indeterminate signal.
  evidence: Blind-Hunter finding (2026-07-18). B5 owns the refresh-asset staleness SURFACE (AC-5: marker stamped + surfaced, offline load returns last-good — proven by `tests/datasets/test_refresh_assets.py`); the consumer-side degrade-to-indeterminate is a follow-up on the B2 vulnerability nodes.

  status: open

  verified: 2026-07-30 — CONFIRMED STILL OPEN — the consumer is still blind. Grepping the whole `pipelines/` tree for `is_stale` or `staleness()` returns ZERO hits, so `summarize_vdb_vulns` / `per_version_vulns` still cannot distinguish an air-gapped empty store from a genuinely vuln-free one. AD-13's degrade-to-indeterminate contract remains unimplemented on the consumer side.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; cited paths 0/1 present (absent: tests/datasets/test_refresh_assets.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-B6-1 — spdx-schema-gap atlas-usage ranking needs `conda_license` (not yet produced by core) — DEFERRED

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-wave-b-pipeline-node-porting-mcp-integration/tickets/story-port-the-seed-gaps-pipeline-plan.md`
  summary: `report_spdx_schema_gap` ranks its add-to-schema / non-standard tiers by how many actionable packages carry each `conda_license` (legacy `v_actionable_packages.conda_license`). The migrated `core_packages_enumerated` carries `conda_name/latest_version/subdirs` but NOT `conda_license` (a B1-scope column not yet ported), so those two tiers are empty in-loop. The node reads `core_packages_enumerated` and extracts `conda_license` gracefully (missing column -> empty atlas usage); the atlas-INDEPENDENT `upstream-drift` tier (upstream SPDX IDs absent from the vendored enum) needs no atlas data and keeps the report non-empty (proven by `test_spdx_drift_nonempty_without_conda_license`).
  evidence: `grep -rn conda_license src/` returns 0 hits in the kedro package; `core.nodes.enumerate_conda_packages` output columns are `conda_name/latest_version/subdirs` only. Re-point the atlas-usage read to a full actionable-packages-with-license dataset when B1/parity produces `conda_license`.

  status: open

  verified: 2026-07-30 — CONFIRMED STILL OPEN, with one measurement changed since authoring. The entry's evidence said '`grep -rn conda_license src/` returns 0 hits'; it now returns 6 — but all six are in `pipelines/seed_gaps/nodes.py`, the CONSUMER that reads the column gracefully. It is still not PRODUCED: `core_packages_enumerated` carries no `conda_license`, so the add-to-schema and non-standard tiers stay empty in-loop.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-B6-2 — cwe-seed-gap `_other_impact` headline needs the per-package CWE-rollup dataset — DEFERRED

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-wave-b-pipeline-node-porting-mcp-integration/tickets/story-port-the-seed-gaps-pipeline-plan.md`
  summary: The legacy `cwe-seed-gap` also emits an "Other-bucket affects N packages" headline read from `packages.vuln_cwe_categories_json` (the per-package CWE-categories rollup blob). No migrated kedro dataset carries that column yet (the vulnerability pipeline's per-package CWE rollup), so `report_cwe_seed_gap` ships the proposal rows only (the load-bearing output) and omits the impact headline. Additive summary stat, not a correctness hole — add it when a per-package CWE-categories dataset lands.
  evidence: `vulnerability_cwe_categories` (the migrated CWE catalog table) carries `cwe_id/cwe_name/category` — the catalog rows, not the per-package rollup. The proposals (which CWEs to seed) are fully computed; only the universe-cost headline is deferred.

  status: open

  verified: 2026-07-30 — CONFIRMED STILL OPEN — no per-package CWE-categories rollup dataset landed. The migrated `vulnerability_cwe_categories` remains the catalog table (`cwe_id`/`cwe_name`/`category`), not the per-package blob the `_other_impact` headline needs. The proposal rows — the load-bearing output — are unaffected.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-B7-1 — the UPDATE-FEEDSTOCK bucket needs an upstream-of-record column (not yet on core_packages_enumerated) — DEFERRED

- source_spec: `b7-extend-the-universal-sbom-intake.md`
  summary: The six-bucket matcher's UPDATE-FEEDSTOCK verdict (conda-forge behind upstream) needs the upstream-of-record version to compare against cf `latest_version`. The migrated `core_packages_enumerated` carries `conda_name/latest_version/subdirs` but NOT `upstream_version` (a B1-scope column not yet ported, sibling of DW-B6-1). `_build_indexes`/`classify_bucket` read `upstream_version` gracefully (`.get`, missing column -> None -> UPDATE-FEEDSTOCK cannot fire from live data); the AC-4 fixture supplies the column so all six buckets are proven. Re-point to a full actionable-packages-with-upstream dataset when B1/parity produces it.
  evidence: `test_all_six_buckets_reproduced_on_a_fixture_inventory` supplies `upstream_version` in its fixture core frame; the matcher's `_build_indexes` guards the column with `if "upstream_version" in core_packages_enumerated.columns`.

  status: open

  verified: 2026-07-30 — CONFIRMED STILL OPEN — `upstream_version` has no producer. It does not appear in `pipelines/core/nodes.py`, so `core_packages_enumerated` still carries only `conda_name`/`latest_version`/`subdirs` and the UPDATE-FEEDSTOCK bucket still cannot fire from live data. Sibling of DW-B6-1, same root cause: a B1-scope column never ported.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-B7-2 — the real transitive resolver (pip --dry-run / py-rattler solve) is injected, not shipped in-package — DEFERRED

- source_spec: `b7-extend-the-universal-sbom-intake.md`
  summary: `TransitiveResolverDataset` owns the resolver IO via an INJECTED `resolver` callable (default None == offline -> `unresolved` marker, AD-13). The concrete resolver needs `subprocess` (pip `--dry-run --report`) or py-rattler, both of which cannot live in the atlas package (`subprocess` is on the A2 no-inline-IO denylist, AST-scanned over the whole package). B7 ships the offline-safe `unresolved` path + the injected-callable seam + a stub-resolver fixture proving the resolved path (depth/fan-out recorded). The concrete resolver + its wiring land with the orchestration wave (C1) / a follow-up — same pattern as the B5 refresher-injection deferral (DW-B5-2).
  evidence: `tests/datasets/test_sbom_intake.py::test_resolver_resolved_records_depth_and_fanout` uses a stub resolver; `test_resolver_offline_returns_unresolved_marker` + `test_resolver_exception_degrades_to_unresolved_never_crashes` prove the offline/never-crash contract; `tests/catalog/test_no_inline_io.py` passes (no `subprocess` import anywhere in the package). Review note (Blind LOW-5): AC-1's "never hang" is guaranteed for the OFFLINE (default None) + exception paths B7 ships; a WEDGED injected resolver has no wall-clock guard — the injected callable's CONTRACT is that it must self-bound (a wall-clock guard lands with the concrete resolver + its orchestration wiring).

  status: open

  verified: 2026-07-30 — CONFIRMED STILL OPEN — the resolver is still injection-only. The concrete resolver would need `subprocess` or py-rattler, and the A2 no-inline-IO AST scan still bans that import package-wide, so the offline `unresolved` marker remains the shipped path. Lands with the C1 orchestration wiring, which is itself still deferred (DW-C1-1).

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; cited paths 0/1 present (absent: tests/catalog/test_no_inline_io.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-B7-3 — universe-BOM standalone pypi-only completeness (not a scope hole; a widening) — DEFERRED

- source_spec: `b7-extend-the-universal-sbom-intake.md`
  summary: RESOLVED-IN-B7 (Blind HIGH-1): the ADD path now reads the FULL PyPI universe (`pypi_universe`, produced by `pypi_intelligence.enumerate_pypi_universe`, column `pypi_name`) as the authoritative membership signal — VERBATIM legacy `universe_lookup` — so a pypi name on PyPI-but-not-conda-forge correctly buckets ADD (was silently UNKNOWN when membership derived only from the conda mapping). The remaining widening: `build_universe_sbom` emits only conda components + `cfe:pypi_name` on mapped rows (not standalone `pkg:pypi/<name>` universe members), so the universe-BOM ARTIFACT is conda-centric; membership for matching comes from `pypi_universe` directly (correct), and the standalone-pypi-only universe-BOM completeness is a later artifact-shape widening, not a matcher correctness hole.
  evidence: `test_add_membership_comes_from_the_full_pypi_universe_not_the_mapping` (ADD via pypi_universe, unmatched-to-mapping) + `test_unmatched_pypi_not_in_universe_is_unknown_never_add`; `_build_indexes` reads `pypi_universe["pypi_name"]`. The G10 bare-match guard (Blind MEDIUM-3) is now PORTED using `pypi_conda_mapping` (`conda_to_pypifold`) — `test_g10_bare_match_guard_rejects_a_name_coincidence`.

  status: open

  verified: 2026-07-30 — CONFIRMED STILL OPEN as a widening, not a hole — the entry's own framing. The matcher correctness half was RESOLVED in B7 (ADD membership reads the full `pypi_universe`); what remains is the artifact shape: `build_universe_sbom` still emits conda components plus `cfe:pypi_name` on mapped rows, with no standalone `pkg:pypi/<name>` universe members.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-B8-1 — the concrete live Basilisk fetcher (querybatch / detail GET) is injected, not shipped in-package — DEFERRED

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-wave-b-pipeline-node-porting-mcp-integration/tickets/story-basilisk-conda-native-vulnerability-ingestion-plan.md`
  summary: `BasiliskBatchDataset` / `BasiliskDetailDataset` own the fetch IO via an INJECTED `fetcher` (default None == OFFLINE -> keep last-good + mark stale, AD-13). The concrete Basilisk client needs an HTTP client — an A2 no-inline-IO-denylisted import that never lives in the atlas package. B8 ships the offline-safe stale path + the injected-callable seam + a stub fetcher proving the ≤1,000-query chunking, the bounded rate-limit discipline (per-request `acquire()`, `parse_retry_after` + jitter, dedupe), and the resolved paths. The concrete fetcher + its Dagster wiring land at C1 / an attended run — same pattern as the B5 refresher-injection (DW-B5-2) and B7 resolver-injection (DW-B7-2) deferrals. Basilisk is PRE-ANNOUNCEMENT (no public docs/repo as of 2026-07-16; API live-validated 2026-07-15) — NO live Basilisk call in any test (AD-11).
  evidence: `tests/datasets/test_basilisk.py` drives every path against a STUB fetcher; `test_batch_offline_marks_stale_keeps_last_good` + `test_detail_offline_marks_stale` + `test_wired_fetcher_load_marks_stale_when_unpopulated` prove the offline/never-crash contract; `tests/catalog/test_no_inline_io.py` passes (no `subprocess`/HTTP import anywhere in the package incl. `datasets/basilisk.py`).

  status: open

  verified: 2026-07-30 — CONFIRMED STILL OPEN — same injected-seam shape as DW-B5-2 and DW-B7-2, and blocked by the same rule: a concrete Basilisk client needs an HTTP import that the A2 no-inline-IO scan bans from the package. The offline stale path plus the stub-driven chunking/rate-limit proofs are what ship; the concrete fetcher waits on C1 or an attended run.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; cited paths 0/2 present (absent: tests/catalog/test_no_inline_io.py, tests/datasets/test_basilisk.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-B8-2 — the no-currency-conflation view's behind-upstream join is fixture-supplied — DEFERRED

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-wave-b-pipeline-node-porting-mcp-integration/tickets/story-basilisk-conda-native-vulnerability-ingestion-plan.md`
  summary: `v_basilisk_advisories` (the AC-4 read-view transform) joins advisories x per-advisory `fix_available` x a behind-upstream frame supplying `conda_name` + `version_current`. The migrated `vcs_upstream_versions` (Phase K) carries upstream version, but the exact behind-upstream currency column/join re-points when the B-wave upstream-of-record data fully lands (sibling of DW-B7-1). The AC-4 fixture supplies the behind-upstream frame so the no-conflation guard is proven in-loop (version-currency + security-currency kept as distinct columns; neither derives the other).
  evidence: `test_current_package_still_surfaces_its_advisory` + `test_view_does_not_render_security_as_version_currency` supply `behind_upstream` with `version_current`; `v_basilisk_advisories` reads it with `{"conda_name","version_current"} <= set(bu.columns)` (graceful: absent -> None).

  status: open

  verified: 2026-07-30 — CONFIRMED STILL OPEN — the join is still fixture-supplied, because its upstream data still does not exist. This is the same missing column as DW-B7-1 (`upstream_version` absent from `core_packages_enumerated`), so the behind-upstream re-point cannot happen until the B-wave upstream-of-record data lands.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-B8-3 — the full 21,163-package Basilisk population run is credentialed/attended — DEFERRED

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-wave-b-pipeline-node-porting-mcp-integration/tickets/story-basilisk-conda-native-vulnerability-ingestion-plan.md`
  summary: The full Python-population batch run is credentialed/attended (NFR-2/AD-11); in-loop the batch is driven by fixtures. Population source is `core_packages_enumerated` (`conda_name`/`latest_version` -> the conda PURL query keys); re-point to a dedicated full-python-population dataset if one lands. The empty-but-successful-fetch -> stale behavior (Blind Hunter MEDIUM, deferred) is inherited from the reused B5 `ExternalRefreshDataset` semantics (a store-level signal can't distinguish "zero advisories" from "unreachable") — re-evaluate if a fresh-empty distinction is needed at the attended run.
  evidence: `chunk_queries`/`query_population` prove the ≤1,000 chunking (2500 -> [1000,1000,500]; 1001 -> [1000,1]) against a stub; the credentialed fan-out is DATASET-owned via `query_population`, called by the attended/Dagster path (DW-B8-1).

  status: open

  verified: 2026-07-30 — This is an ATTENDED wave-boundary event, so verification asks whether the event happened — it has not. No credentialed Basilisk population run has occurred — the population source would be `core_packages_enumerated`, and the fan-out is dataset-owned via `query_population`, called only by the attended/Dagster path (DW-B8-1), which is itself still deferred. In-loop the batch is still fixture-driven.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-C1-1 — the live Dagster schedule bring-up (ATTENDED, Q2) — DEFERRED to the wave-boundary event

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-wave-c-orchestration-visualization/tickets/story-integrate-kedro-dagster-for-scheduling-execution-plan.md`
  summary: C1 shipped the offline glue (`orchestration/definitions.py`) + the `dagster-dryrun` gate (definitions load, schedules enumerate, jobs resolve, per-op timeout tags, Phase-P admin-only) — all verified with NO live execution. The actual schedule BRING-UP is the attended Q2 boundary: standing up a Dagster daemon (`dagster dev -m pyforge.atlas.orchestration.definitions`), turning the schedules RUNNING (they ship with no `default_status=RUNNING`, so nothing auto-starts), and observing real retries/phase-state in the UI. Do NOT weaken the dryrun gate to unattended-execute (NFR-12).
  evidence: `dagster definitions validate -m pyforge.atlas.orchestration.definitions` passes offline; `tests/orchestration/test_definitions_dryrun.py` (19) + the AD-1 import-ban (`tests/catalog/test_no_inline_io.py`) are the loop-consumable gate. `defs = build_definitions()` builds under blocked sockets (no network IO at import).

  status: open

  verified: 2026-07-30 — This is an ATTENDED wave-boundary event, so verification asks whether the event happened — it has not. Nothing was turned RUNNING: `orchestration/definitions.py:301` still declares `SENSOR_DEFAULT_STATUS = dg.DefaultSensorStatus.STOPPED`, and `:299` still carries the inline note that turning them running 'against a live feed is the attended' event, citing this very entry (DW-C1-1). `:576` repeats 'Ships STOPPED'. The offline dryrun gate is intact and was not weakened.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; cited paths 0/2 present (absent: tests/catalog/test_no_inline_io.py, tests/orchestration/test_definitions_dryrun.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-C1-2 — per-op runtime ENFORCEMENT + profile-config run-wiring are bring-up concerns (structural-only in C1)

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-wave-c-orchestration-visualization/tickets/story-integrate-kedro-dagster-for-scheduling-execution-plan.md`
  summary: Two AC surfaces are STRUCTURAL in C1 and become operative only at the live bring-up (both reviewer-flagged, recorded not faked):
    (a) **Per-op timeout ENFORCEMENT.** Each op carries an independent `dagster/max_runtime` tag (the monolith is gone — no job/run-level timeout anywhere), but `dagster/max_runtime` is Dagster's run-monitoring tag, enforced by the DAEMON at bring-up. Today's operative isolation (a Phase-R overrun can't abort F/K/N) comes from JOB SEPARATION — Phase R rides only the weekly `bootstrap_data` job, F/K/N have their own scheduled jobs — not from the tag. Per-op runtime capping arrives with the daemon.
    (b) **Profile precedence run-wiring.** `resolve_profile_config` (maintainer/admin/consumer, precedence: run-config > env > profile default) is a verified pure function but is NOT yet attached to any job as `RunConfig`/`default_config`; a real run does not yet consume it. Wiring the resolved profile config into the job run-config is a bring-up step.
    Also deferred: the kedro-dagster `before/after_pipeline_run` hook ops exist only on the translated base graph and are filtered out of the derived/scheduled jobs — confirm at bring-up whether per-run session hooks are needed on the scheduled jobs or are intentionally base-only.
  evidence: `test_timeouts_are_not_a_single_monolith` + `test_every_op_has_its_own_timeout` prove the structural side; `resolve_profile_config` is exercised only by the gate, and `build_definitions` does not call it (structural-scope, by design for the attended C1 boundary).

  status: open

  verified: 2026-07-30 — CONFIRMED STILL OPEN on the half that matters. `resolve_profile_config` is defined at `orchestration/definitions.py:371` and referenced in the module docstring at `:16`, but it is still attached to no job as `RunConfig`/`default_config` — a real run still does not consume it. Per-op timeout ENFORCEMENT likewise still depends on the daemon that DW-C1-1 has not brought up.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-D2-1 — the full 28-page Vizro inventory is CIS-two-spine deferred

- source_spec: `d2-build-the-vizro-dashboard-port-the-28-clis.md`
  summary: D2 shipped the buildable core — the BSL-driven Vizro app framework, the AC's live-confirmed-first pages (behind-upstream / query-atlas / whodepends / feedstock-health / my-feedstocks / detail-conda-forge-atlas / staleness-report), and the fully-specified factory-status page — all routed through the D1 semantic models (AD-8). The FULL 28-page inventory + each page's detailed design is blocked on the **CIS two-spine specs** (`DESIGN.md` + `EXPERIENCE.md`, § 84) which are NOT yet produced (Spine-Deferred). Producing them (the CIS Carson/Maya planning pass) is the precondition; the remaining pages port against them. Do NOT expand the page set past the live-confirmed core without the CIS spine.
  evidence: D2 AC "Given the D1 BSL models AND the CIS two-spine design specs"; verify-gate note "D2 page inventory detail resolves in the CIS specs (Spine Deferred)". The dashboard-dryrun gate asserts the shipped pages build offline + are BSL-driven; it does not assert 28-page completeness.

  verified: 2026-07-30 — CONFIRMED STILL OPEN — the precondition never arrived. The CIS two-spine specs (`DESIGN.md` + `EXPERIENCE.md`) were not produced, so the full 28-page inventory stays blocked and the page set correctly was not expanded past the live-confirmed core.

  resolution: **CLOSED 2026-08-28 by Story 20.4** (`spec-19-4-the-cis-two-spine-specs-exist-cap-7.md`,
    CAP-7). Ran `bmad-creative-agent-director` (the `bmad-creative-intelligence-suite` v0.3.1 conda package,
    already resolved in the `local-recipes` env), which copies its full six-persona suite
    (Carson, Dr. Quinn, Maya, Victor, Caravaggio, Sophia) plus all four of its workflow skills
    (design-thinking, innovation-strategy, problem-solving, storytelling) into `.claude/skills/`
    — this story activated two of those: Carson (`bmad-creative-agent-director`) for the
    divergent EMPATHIZE/IDEATE pass over the full 28-CLI read surface (recorded at
    `_bmad-output/brainstorming/brainstorm-atlas-19-page-spine-2026-08-28/`), then Maya
    (`bmad-creative-agent-director`) for a genuine, full run of her own
    `bmad-creative-agent-director` workflow (EMPATHIZE through TEST) against the 21 CLI questions
    still unaddressed by any shipped page (28 total minus the 7 of `PAGE_INVENTORY`'s 9 entries
    that are genuine CLI ports; `estate-cache` is CAP-19/Lane-3 and `factory-status` is an
    observability page, neither a CLI port) — recorded verbatim at
    `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/design-thinking-atlas-19-pages-2026-08-28.md`.
    The two spine files land at
    `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/DESIGN.md` (technical/visual — per-page
    BSL model, source dataset, Vizro layout) and `.../EXPERIENCE.md` (behavioral — per-page
    persona, user journey, interaction pattern, success metric), covering all 19 remaining pages
    (one documented consolidation: `platform-breakdown`/`pyver-breakdown`/`channel-split` merge
    into one `distribution-breakdown` page behind a dimension selector, bringing the 21-question
    backlog to exactly 19 pages with zero questions dropped — see `DESIGN.md` § 0 and § 6 for the
    full reconciliation). The full 28-page inventory + each page's detailed design is no longer
    blocked; Story 20.5 ports against these two spines. **Carried forward, not re-litigated
    here:** this story's own spec records a deferred item flagging the 19-vs-21 page mapping as
    a design judgment call Story 20.5's implementer should re-verify before treating "19" as
    fixed — see `spec-19-4-the-cis-two-spine-specs-exist-cap-7.md` frontmatter `deferred`, second item.

  status: closed

  verified: 2026-09-02 — closed — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; cited paths 4/4 present; ledger status mapped to closed; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-D2-2 — shell pages await their composed-store materialization (staleness / query-atlas / detail-conda-forge-atlas; behind-upstream / whodepends stay open under DW-D2-1)

- source_spec: `d2-build-the-vizro-dashboard-port-the-28-clis.md`
  summary: Several core pages are BSL-WIRED SHELLS: the loader queries the correct D1 semantic model, but the composed Parquet store that model binds to (e.g. a `semantic_packages` primary output joining the per-metric columns) is not materialized as a single dataset yet, so the page renders empty against the live catalog until that store lands. The loaders are honest (empty BSL query, never fabricated rows). Materializing the composed store (a small kedro node emitting the semantic-input Parquet) wires the live data. Pages backed by an existing single dataset (feedstock-health → core_feedstock_health; my-feedstocks → vcs_package_maintainers) are already live.
  evidence: `dashboard/data.py` shell loaders are grouped under a "BSL-wired SHELL pages (composed store not yet materialized — DW-D2)" banner; each returns an empty typed frame via `_bsl_query_or_empty` when the store is absent.

  resolution: **CLOSED 2026-08-27 by Story 20.3** (`spec-19-3-named-pipeline-derivation-of-the-dashboard-stores-cap-6.md`,
    CAP-6 / the `query-plane-catalog` operator ruling, 2026-08-26). The named, downstream-only
    `semantic_packages` Kedro pipeline (`pipelines/semantic_packages/`, auto-discovered, zero
    registry edits) composes the `semantic_packages` primary store from the sealed `core` +
    `vcs_health` pipelines' own catalog outputs — `core_packages_enumerated` (population),
    `core_latest_status` (latest_status), `core_feedstock_attribution` ⋈
    `vcs_archived_feedstocks` (feedstock_archived), `core_downloads` (downloads_total /
    downloads_30d) — with zero diff inside the sealed seven. The 4 `metrics.METRIC_PROVENANCE`
    deferred-input columns (`latest_conda_upload` / `latest_upload_age_days` / `releases_30d` /
    `total_versions`) are declared NULL by the node, never fabricated — the honest-empty
    convention holds for the new store. `dashboard/data.py`'s "packages composed store not yet
    materialized — DW-D2" banner is retired (now reads "BSL-wired data pages over the composed
    `semantic_packages` store"). A fresh checkout still renders honestly-empty until an operator
    runs `kedro run --pipeline core`, `--pipeline vcs_health`, then `--pipeline
    semantic_packages` — that operational precondition is documented, not a second code path.
    `behind-upstream` / `whodepends` (named in this entry's title) stay NO-BSL-MODEL shells —
    that gap is DW-D2-1's CIS two-spine scope (Story 20.4/20.5), not this one.

  status: closed

  verified: 2026-09-02 — closed — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to closed; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-D2-3 — DEV-AUTO visual verification of the rendered UI (headless container cannot)

- source_spec: `d2-build-the-vizro-dashboard-port-the-28-clis.md`
  summary: D2 is a DEV-AUTO (visual-judgment) story. The dashboard-dryrun gate verifies the Dashboard OBJECT builds offline + structural agent-legibility (stable page id/title, deterministic layout, semantic factory-status table, AD-17 stamp), but the in-container run cannot VISUALLY verify the rendered browser UI (no display, no `app.run()`). The human/visual pass — actual `pixi run dashboard` render, the §2.1 semantic-HTML/ARIA browser-agent navigation check — is the deferred DEV-AUTO verification.
  evidence: `dashboard-dryrun` builds the object + asserts structure only; it never launches the server (offline gate, mirrors C1 dagster-dryrun / C2 viz-loadable).

  verified: 2026-07-30 — CONFIRMED STILL OPEN — the visual pass is inherently out of reach of this verification too. The `dashboard-dryrun` gate still builds the Dashboard OBJECT and asserts structure only, never launching a server, so the browser-rendered UI and the §2.1 semantic-HTML/ARIA check remain unverified by anything.

  evidence-update: 2026-08-26 — the two blockers are now removed and the FIRST visual pass ran. (1) Serve entrypoint exists: `pixi run -e local-recipes dashboard-serve` (`scripts/dashboard_serve.py`, same PYTHONPATH as the dryrun gate; foreground, 127.0.0.1:8050). (2) Operator-session visual verification via headless Chrome screenshots, human-reviewed: `factory-status` fully live (AD-17 build stamp rendered, real sprint-ledger rows in the grid, 9-page nav present, dark theme correct); root page = `feedstock-health` renders the page shell + AD-17 provenance line degrading HONESTLY ("unavailable — backing file not found: data/primary/core_feedstock_health/core_feedstock_health.parquet") with an empty grid — the grounded pages need the atlas Kedro pipeline outputs materialized at the data root before they show data in a fresh checkout. Residual before this entry can close: the §2.1 semantic-HTML/ARIA browser-agent navigation check, and a data-present visual pass after a pipeline run materializes the Parquet tree.

  evidence-update: 2026-08-28 — Story 20.5 (`spec-19-5-port-the-remaining-nineteen-vizro-pages-cap-7.md`,
    CAP-7) genuinely resolves residual (1) and executes but does NOT resolve residual (2) — this
    entry stays OPEN; do not read the below as a closure. (1) The §2.1 semantic-HTML/ARIA
    browser-agent navigation check: `test_dashboard_28_pages_semantic_nav_and_aria` in
    `tests/dashboard/test_dashboard_e2e.py` drives a real headless-Chrome Playwright session and
    asserts, against the ACTUAL rendered DOM (not assumed): all 28 `PAGE_INVENTORY` pages have a
    real `<a href>` nav link whose accessible name (link text) equals the page title exactly, in
    deterministic order; the nav accordion's interactive control carries a real `aria-expanded`
    ARIA attribute; and every page independently renders a deterministic `<h2 id="page-title">`
    heading plus its own legibility Card, with no client-side error. **A real, honestly-recorded
    gap** (found by driving the actual DOM, not fabricated away): Vizro's shipped page-select
    control is a `<div>`-based accordion, not a native `<nav>`/`role="navigation"` landmark (the
    one literal `<nav>` tag on the page is an empty, hidden top navbar Vizro doesn't use), and page
    content sits in a plain `<div>`, not a `<main>`/`role="main"` landmark — a pre-existing
    Vizro/dash-bootstrap-components framework limitation outside a single page-port story's
    surgical-change scope (patching Vizro's own component templates is a framework-level change).
    Native `<a href>` links + heading elements remain genuinely, independently navigable by a
    browser-agent regardless of this gap; a future effort could file it against Vizro upstream or
    wrap the shell in a custom container if it ever blocks a real consumer. This portion of the
    residual is DONE and real.
    (2) The data-present visual pass is **NOT done** — **STAYS OPEN**. What was actually run
    (`pixi run -e local-recipes dashboard-serve`, headless-Chrome screenshots, operator-reviewed)
    was against a FRESH, EMPTY data root (no `data/` tree exists in this worktree at all) — it
    re-proves the already-known honest-empty behavior (documented before this story started, e.g.
    the 2026-08-26 evidence-update above), not a post-pipeline-run, data-PRESENT state. All 28
    pages render + degrade honestly (the 9 original pages unchanged; all 19 new pages show their
    own "Data gap" note + AD-17 "unavailable — backing file not found: <path>" stamp + the model's
    real declared columns on an empty AG Grid, e.g. `cve-watcher` →
    conda_name/severity/since_days/vuln_kev_affecting_current/then_count/now_count/delta) — that
    is exactly the VISUAL_PASS_NO_DATA edge case's contract, and a legitimate thing to have
    verified, but it is NOT the "data-present visual pass" this entry's 2026-08-26 evidence-update
    named as the residual. Materializing real data requires an ATTENDED operator running `kedro
    run --pipeline core`, `--pipeline vcs_health`, then `--pipeline semantic_packages` (per
    `pipelines/semantic_packages/README.md`) — these pipelines read LIVE external raw sources
    (GitHub API, PyPI/npm/CRAN/etc. registries, conda repodata, S3 download stats; confirmed via
    `conf/base/catalog.yml`), a live-network, potentially credentialed, likely long-running
    sequence that is attended-only per this project's own binding testing contract
    (`project-context.md` § Testing Contract: "Credentialed runs are attended-only (human present
    at execution)") — genuinely out of reach for an unattended dispatch, mirroring the DW-C1-1
    live-Dagster-schedule and DW-D3-1 live-LLM-backend attended bring-ups. `factory-status` still
    renders live (tickets.toml + docs/specs rows) even against the empty data root; only the gitignored
    Tier-3 `tickets.toml` source is empty in this worktree, an unrelated, pre-existing,
    non-CI-blocking gap (`dashboard-dryrun` is a local pixi task, not wired into
    `.github/workflows/`) — not something this story's scope touches.

  status: open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; cited paths 2/3 present (absent: tests/dashboard/test_dashboard_e2e.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-09-09 — **still-open (residual 2 only), now dependency-named.** Residual (1), the §2.1 semantic-HTML/ARIA navigation check, remains DONE per the 2026-08-28 update. Residual (2), the data-present visual pass, is still open and still attended-only — but it is no longer unowned: atlas **Story 25.2** (new Epic 25, ledger `blocked`) is the recorded pipeline run that materializes the Parquet tree this residual needs, so the two should be closed in the same attended session. Unrelated but worth stamping while here: `dashboard/app.py`'s `PAGE_INVENTORY` now carries **34** page definitions (Epic 22 added the three identity pages), while `pixi.toml:1065`/`:1070` still describe the gate as "31-page" and the module docstring says 28 — a count worth deriving rather than stamping.

## DW-D3-1 — the live Vizro-AI NL→chart backend bring-up (ATTENDED, Q3) — DEFERRED to the wave-boundary event

- source_spec: `d3-vizro-ai-nl-interface-query-vizro-ai-mcp-tool.md`
  summary: D3 shipped the buildable-now half — the thin `query_vizro_ai` MCP tool (AD-7), the `pyforge.atlas.nl` seam (backend resolver + BSL-grounded context), its registration (tools.py + server.py + audit.NL_INTERFACE_TOOLS + the mcp package export), and the `vizro-ai-dryrun` gate — all offline with NO live LLM call. The actual live Vizro-AI NL→chart invocation is the **attended Q3 backend event**: it happens only once a model backend is configured through repo model-backend config (`OPENAI_BASE_URL`+`OPENAI_API_KEY` or `ANTHROPIC_BASE_URL`+`ANTHROPIC_API_KEY` — Q3 §11 default, BINDING; never a hardcoded public endpoint). In-container with no backend configured the tool returns a structured `backend-not-configured` advisory; with a backend configured it returns a `backend-configured-live-call-deferred` receipt naming the repo-config endpoint but STILL makes no live call. At the event: configure the backend env, instantiate the Vizro-AI NL agent against the resolved backend + the BSL-grounded context (`build_bsl_context`), invoke NL→chart, and replace the deferred receipt's `chart: None` with the generated chart/insight. The `vizro_ai` top-level `VizroAI` entrypoint is absent in the pinned 0.4.1 (only `vizro_ai.agents.chart_agent`, a pydantic-ai Agent needing a backend), so the live-entrypoint wiring is finalized at the event; the import stays lazy+guarded in `nl/query.py` (AD-1: only `nl/` imports `vizro_ai`). Do NOT weaken the `vizro-ai-dryrun` gate to unattended-execute, and do NOT bake a public endpoint in (NFR-12 / Q3 §11).
  evidence: `tests/nl/test_query_vizro_ai_dryrun.py` proves the tool is registered + callable, the unconfigured path returns the advisory with no network (sockets blocked), a configured `OPENAI_BASE_URL` is the endpoint used, no host-bearing URL literal exists in the resolver (Q3 §11), the tool body is AD-7-thin, and the NL context is BSL-grounded (AD-8). `nl/query.py::query_vizro_ai` returns `chart=None` in both paths; `vizro_ai_available()` is a guarded probe. Mirrors the C1 dagster-schedule bring-up (DW-C1-1) and the B5/B7/B8 injected-fetcher deferrals.

  status: open

  verified: 2026-07-30 — This is an ATTENDED wave-boundary event, so verification asks whether the event happened — it has not. No backend was configured and no live call was wired: `nl/query.py:28-29` still defines both deferral statuses — `STATUS_UNCONFIGURED = "backend-not-configured"` and `STATUS_DEFERRED = "backend-configured-live-call-deferred"` — and `:91-93` still documents both paths returning receipts rather than charts. The dryrun gate was not weakened.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; cited paths 0/1 present (absent: tests/nl/test_query_vizro_ai_dryrun.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-D3-2 — the dashboard NL query field (the D2 Vizro dashboard's NL entry point) — DEFERRED (carries DW-D3-1 + the CIS spine)

- source_spec: `d3-vizro-ai-nl-interface-query-vizro-ai-mcp-tool.md`
  summary: D3 delivers the NL interface as an MCP tool (`query_vizro_ai`) — the agent-facing surface. The other NL surface, a natural-language query FIELD embedded in the D2 Vizro dashboard (a user types a question on a page and gets a generated chart), is DEFERRED: it depends on the live Vizro-AI backend (DW-D3-1) AND on the CIS two-spine design specs that gate the dashboard's page design (DW-D2-1). When both land, add the NL field as a dashboard component that calls the same `pyforge.atlas.nl` seam (so the MCP tool and the dashboard field share one backend-routing + BSL-grounding path, never a second execution plane — AD-23). Until then the dashboard ships without an NL field.
  evidence: D3's shipped surface is the MCP tool only (`server.py` `query_vizro_ai` @mcp.tool + `tools.query_vizro_ai`); `dashboard/app.py` is unchanged by D3 (no NL component added). The shared seam (`pyforge.atlas.nl`) is deliberately UI-agnostic so the dashboard field can reuse it at the event.

  status: open

  verified: 2026-07-30 — CONFIRMED STILL OPEN — and doubly blocked, as recorded. Its two preconditions are both still open on their own entries: the live Vizro-AI backend (DW-D3-1, still returning deferral receipts) and the CIS spine gating dashboard page design (DW-D2-1, specs never produced). The dashboard still ships without an NL field.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-E1-1 — the live cross-process A2A wire (a running fasta2a server / broker) — DEFERRED

- source_spec: `cfe-atlas-datapipeline-kedro-migration.md` (Story E1, FR-11)
  summary: E1 shipped the load-bearing, buildable-now half of the A2A surface — the `a2a/` module as the SINGLE payload schema source (AD-20: one discriminated family for both insights and alerts, no second dialect), the AD-17-stamped builders (`build_insight_payload` referencing a BSL metric by `semantic.METRIC_PROVENANCE` id per AD-8 / `build_alert_payload`), the exact payload↔`a2a.types.Message` serialize/deserialize round-trip (canonical JSON inside a real a2a-sdk DataPart — protobuf Struct would floatify ints, so JSON preserves the payload EXACTLY), and the resolved transport: **direct in-process message-passing** (`hand_off` → `AuthoringInbox`) proving the conda_forge_atlas-analytical → conda-forge-expert-authoring direction offline + deterministically. The genuine cross-process wire — standing up a live `fasta2a` (FastAPI-style A2A) server or an A2A broker between two OS processes so the two agents exchange messages over a bound socket — is DEFERRED: it needs a bound socket + a second process, neither of which comes up offline in-container, and faking a broker would be dishonest (mirrors the DW-C1-1 live-Dagster-schedule and DW-D3-1 live-LLM-backend attended bring-ups). Because the message ENVELOPE is already the real a2a-sdk `Message`, the follow-up is a delivery-substrate swap (`inbox.receive(msg)` → an HTTP/broker `send`), not a schema change. Do NOT weaken the offline round-trip/hand-off gate to unattended-execute a live server.
  evidence: `tests/a2a_surface/test_a2a_payloads.py` drives the whole surface against the in-process hand-off — `test_insight_round_trip_is_exact` / `test_alert_round_trip_is_exact` (exact incl. AD-17 stamp, no int→float drift, unicode), `test_analytical_to_authoring_hand_off` (ordered exact delivery to the authoring inbox), the AD-20 single-schema-source scans (`test_ad20_no_competing_payload_schema_outside_a2a`, `test_ad20_only_a2a_schema_subclasses_the_base`) + `tests/catalog/test_no_inline_io.py::test_a2a_sdk_only_in_a2a_layer` (only `a2a/` imports the a2a SDK), AD-17 (`test_ad17_stamp_required_and_injected`, `test_ad17_stamp_on_the_wire_envelope`), AD-8 (`test_ad8_insight_metric_must_be_a_bsl_identifier`), and the degrade-not-crash edges (unknown kind / malformed JSON / non-JSON-native field / missing payload part). No socket is bound and no second process is spawned in any test (AD-11 / offline).

  status: open

  verified: 2026-07-30 — This is an ATTENDED wave-boundary event, so verification asks whether the event happened — it has not. No cross-process A2A wire exists — no fasta2a server, no broker, no bound socket. The in-process `hand_off` → `AuthoringInbox` transport remains the shipped path, which is the honest offline half the entry describes. Because the envelope is already a real a2a-sdk `Message`, this stays a substrate swap rather than a schema change.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; cited paths 0/1 present (absent: tests/a2a_surface/test_a2a_payloads.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-E2-1 — the live OTel collector + OpenLineage backend wiring (env-driven) — DEFERRED

- source_spec: `cfe-atlas-datapipeline-kedro-migration.md` (Story E2, FR-12)
  summary: E2 shipped the load-bearing, buildable-now half of the observability surface — the `observability.py` module as the SINGLE instrumentation seam (AD-6/AD-23: `openlineage`/`opentelemetry` confined there by `test_observability_libs_only_in_observability`), a Kedro Hooks impl (`AtlasObservabilityHooks`) declared ONCE in `settings.HOOKS` so EVERY entry point inherits it (a `kedro run` natively, a Dagster run via C1's `KedroProjectTranslator` → `KedroSession.run`), emitting per-node OpenLineage RunEvents (START/COMPLETE/FAIL) with input/output dataset lineage + the rows/latency/cache-hit metric facets (`OutputStatisticsOutputDatasetFacet.rowCount` + the custom `AtlasNodeMetricsRunFacet`), and an OTel span tree (pipeline → node → per-dataset read/write "API-call" spans). Nodes stay pure DataFrame→DataFrame (AD-2/AD-6) — all instrumentation is in the hook layer. Both backends are INJECTABLE and default to no-op/offline: `tracer_provider=None` → a local `TracerProvider` with no exporter (spans dropped, no network, never set globally); `openlineage_client=None` → OL emission skipped. The ACTUAL live wiring — a real OTLP endpoint (`OTEL_EXPORTER_OTLP_ENDPOINT` + a `BatchSpanProcessor`/`OTLPSpanExporter`) and a real OpenLineage backend URL/transport (`OPENLINEAGE_URL` → an `HttpTransport`) resolved from env at run bring-up — is DEFERRED: no collector/backend comes up offline in-container, and emitting to a fake endpoint would be dishonest (mirrors the DW-C1-1 live-Dagster-schedule and DW-D3-1 live-LLM-backend attended bring-ups). Because the emitters are already injectable, the follow-up is a substrate swap (construct an env-driven provider/client in `settings.py` or a factory and inject it), not an instrumentation change. Do NOT wire a live endpoint into the default path or weaken the offline fixture gate to require a backend.
  evidence: `tests/observability/test_observability_fixtures.py` drives a real two-node SequentialRunner pipeline (plus the pipeline-level hooks, as KedroSession fires them) with an in-memory OTel span exporter + a capturing OpenLineage client (`make_capturing_client`) and asserts the emitted event/span SHAPE — START+COMPLETE per node, input/output lineage edges, shared runId, the rowCount + rows/latency(`>=0`)/cache-hit facets, and the nested pipeline→node→dataset span tree in one trace — these captured fixtures ARE the gate (AD-20). Edge cases proven: `on_node_error` emits FAIL + closes the span (no leak, ERROR status), no-input/output nodes, empty-frame rows=0, non-DataFrame output degrades (rowCount omitted, no crash), the None-captor default path runs the full lifecycle without emitting/crashing, nested pipeline frames close without leaking, and no now()/uuid leaks into any asserted field. `test_no_inline_io.py::test_observability_libs_only_in_observability` pins the single-seam containment. `AtlasObservabilityHooks.__getstate__` drops the un-deepcopyable OTel tracer so C1's translator can deep-copy the settings HOOKS (the copy rebuilds a lazy default tracer). No socket is bound and no exporter reaches a network in any test (offline).

  status: open

  verified: 2026-07-30 — This is an ATTENDED wave-boundary event, so verification asks whether the event happened — it has not. No live collector or backend was wired. The emitters remain injectable with no-op defaults, and no env-driven `TracerProvider`/OpenLineage client construction was added to `settings.py` or a factory. The offline fixture gate is intact and no fake endpoint was introduced.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; cited paths 0/1 present (absent: tests/observability/test_observability_fixtures.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-E2-2 — Dagster-plane observability inheritance verification + span-key footgun (bring-up)

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-wave-e-a2a-integration-lineage-observability/tickets/story-integrate-openlineage-opentelemetry-plan.md`
  summary: The AD-23 claim "the Dagster plane inherits the settings-registered observability hook, nested" is verified for the KEDRO plane (fixture gate) but NOT yet for the Dagster plane — the C1 live bring-up (DW-C1-1) is where a real kedro-dagster run confirms parent→node→dataset span nesting + cache_hits survive the translator's per-run hook deepcopy. The deepcopy asymmetry (a dropped OTel provider) is FIXED in E2 (`__deepcopy__` shares _provider + _ol by reference; regression test `test_deepcopy_preserves_injected_backends_no_otel_ol_asymmetry`), so a future injected exporter reaches both planes — but the end-to-end Dagster-plane assertion still rides on the deferred daemon bring-up. Also latent (Reviewer-B finding 2): `_nodes` is keyed by `node.name`; two in-flight runs of the same node name would overwrite/leak state — impossible under Kedro's unique-names-per-pipeline + DAG-ordered runners today, but a `(node.name, run_id)` key would remove the footgun if a future runner violated that. Not reachable now.
  evidence: E2 gate drives a SequentialRunner + manual before/after_pipeline_run; `dagster definitions validate` passes but does not RUN nodes. Thread-safety: `_nodes`/`produced` are unlocked — correct under SequentialRunner + C1 in_process executor (DAG-ordered), a ThreadRunner/ParallelRunner would need locking.

  status: open

  verified: 2026-07-30 — CONFIRMED STILL OPEN — and residual (1) of DW-AD23-2 shows why it cannot yet be checked. `observability.py:308-311` still declares `run_result` on `AtlasObservabilityHooks.after_pipeline_run`, which is exactly the signature kedro-dagster omits — so the Dagster after-op still raises there, and the Dagster-plane nesting assertion this entry owes remains unmakeable until both that and the DW-C1-1 daemon bring-up land. The `_nodes`-keyed-by-`node.name` footgun is likewise still unreachable, hence untouched.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-E2-3 — AtlasNodeMetricsRunFacet provenance stamp (cosmetic)

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-wave-e-a2a-integration-lineage-observability/tickets/story-integrate-openlineage-opentelemetry-plan.md`
  summary: The custom `atlasNodeMetrics` run facet is emitted without an explicit `producer=PRODUCER`, so its `_producer` defaults to the OpenLineage library URI rather than the project PRODUCER every other emitted facet carries (Reviewer-A nice-to-have). Cosmetic — the metric VALUES (rows/latency_ms/cache_hits) are correct; only the facet's provenance-stamp URI differs. Left untouched to avoid perturbing the attrs RunFacet inheritance; revisit if lineage-provenance consistency is ever asserted.
  evidence: `AtlasNodeMetricsRunFacet` construction on the COMPLETE event does not pass producer; the standard rowCount + errorMessage facets do.

  resolution: 2026-11-25, atlas Story 53.2 (branch `named-blocker-rows-2026-11-25`; operator ruling 2026-11-25 "All 22 rows") - AtlasNodeMetricsRunFacet sets the project producer in __attrs_post_init__, so the facet carries urn:local-recipes:pyforge-atlas like every other; a test serializes it.
  status: resolved

  verified: 2026-07-30 — CONFIRMED STILL OPEN — measured: zero `producer=` arguments appear in the `AtlasNodeMetricsRunFacet` construction in `observability.py`, so its `_producer` still defaults to the OpenLineage library URI rather than the project PRODUCER. Cosmetic, as recorded — the metric values are unaffected.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-F1-1 — the cold-start / warm-incremental benchmark (ATTENDED, SM-3) — DEFERRED

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-wave-f-the-duckdb-singularity/tickets/story-complete-the-duckdb-consolidation-prove-the-cold-plan.md`
  summary: F1 shipped the always-on offline half — the DuckDB-singularity grep gate
    (`tests/singularity`, pixi `duckdb-singularity`): NO sqlite3 path in the migrated
    surface (FR-5/AD-4), the one legacy-SQLite reader pinned to tests/ (the B4 credentialed
    comparator reading the OLD store to retire it). The PERFORMANCE half — the attended
    benchmark recording (a) the warm incremental refresh headline (only affected nodes
    re-run) and (b) the cold full-build wall-clock vs the legacy 3-4 h network-bound baseline
    — is the ATTENDED boundary event (one of the five § 2.5 attended events). Per SM-3 the
    pass THRESHOLD must be fixed in this story's spec BEFORE the benchmark runs, and pass is
    adjudicated by operator sign-off (AD-19). Do NOT chase cold-start (SM-C1 — the headline is
    warm-incremental; cold is network-bound and not the win). Keystone-story pre-flight
    (budget + dev_stall_grace_s raise) applies at the attended run, not in-loop.
  evidence: the grep gate is green offline; there is no in-container way to run a credentialed
    full cold build (no operator runtime data, AD-11). B4 retirement (DW-B4-2) is the
    precondition — legacy is not marked retired until its credentialed parity + sign-off land.

  status: open

  verified: 2026-07-30 — This is an ATTENDED wave-boundary event, so verification asks whether the event happened — it has not. The benchmark never ran, and its own precondition is unmet: B4 retirement (DW-B4-2) is still blocked on an unsigned `human_sign_off` (`parity/evidence.py:51`). The always-on offline half — the DuckDB-singularity grep gate — is intact.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; cited paths 0/1 present (absent: tests/singularity); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-F2-1 — the Great Expectations boundary adapter (version-capped at cf 1.18.2) — DEFERRED

- source_spec: `cfe-atlas-datapipeline-kedro-migration.md` (Story F2, FR-10, AD-9)
  summary: F2 shipped the load-bearing, buildable-now half of the data-validation surface — `validation.py` as the SINGLE validation seam: a validator-agnostic `Validator` protocol (a backend REPORTS `ContractViolation`s, never halts itself, so the hook owns the raise+alert in ONE place and a new backend needs ZERO node/hook edits — AC-3), the shipped inline `PanderaValidator` (per-dataset `DataFrameSchema` registry `DEFAULT_CONTRACTS`, declared as DATA never inline in nodes), and `DataValidationHooks` registered ONCE in `settings.HOOKS` (AD-23) so EVERY entry point validates — firing in `after_node_run`, the verified kedro-1.5.0 pre-persist point (`Task._call_node_run` calls `after_node_run` with the full outputs dict BEFORE the runner save loop), raising a native `DataContractViolation` that halts before ANY output persists and, on the way out, emits an `AtlasAlert` on E1's real A2A channel (AD-20, `build_alert_payload` → injected `alert_sink` → `hand_off`/`AuthoringInbox`). The DEFERRED half is the **Great Expectations boundary adapter**: AD-9 caps GX at conda-forge **1.18.2** semantics (no ≥1.19 features), but the in-env GX is **1.19.0** and cannot be *statically guaranteed* to stay within 1.18.2-only features, so — per AD-9's explicit preference — the shipped hook path imports **NO** `great_expectations` at all. `GreatExpectationsBoundaryValidator` is a protocol-conforming STUB (its `check` raises `NotImplementedError` with this DW note) that proves the seam ACCEPTS a GX backend with zero node changes; the real adapter is deferred to an environment where GX is pinned to 1.18.2, at which point the stub is replaced by a 1.18.2-feature-only adapter and slotted into the same `validators=[...]` list — no node/hook change (the point of the seam). The `kedro-great-expectations` / `kedro-pandera` plugins stay BANNED everywhere (the hook is hand-rolled). Do NOT import GX into the shipped path or lift the 1.18.2 cap to unblock this.
  evidence: `tests/validation/test_validation_hook.py` drives a real one-node SequentialRunner pipeline with a persistence-tracking dataset and asserts the F2 behaviours: a malformed payload (PyPI frame missing `version`) HALTS via a native `DataContractViolation` with the output NOT persisted (save loop never ran), emitting an `AtlasAlert` (severity critical + rule `pandera_schema` + evidence naming the column) delivered over the real A2A channel (`hand_off` → `AuthoringInbox`, round-trip-identical); a valid payload passes AND persists (no false halt); a STUB second validator halts the SAME node with zero node edits (AC-3 validator-agnosticism), and a stub-only config proves pandera is not special; the GX boundary stub raises with the 1.18.2 DW note; `test_no_inline_io.py::test_banned_validation_plugins_nowhere` + `test_no_great_expectations_in_shipped_validation_path` pin AD-9. Edge cases proven: no registered contract → pass-through; non-frame output skips gracefully (no crash); empty-frame conformant passes / missing-column halts; a broken validator halts loudly (never silently passes bad data); the default no-op sink and a RAISING sink both never mask the halt; a multi-output node halts before ANY output persists; the default hook is deepcopy-safe (C1 translator copies `settings.HOOKS`); and co-registration with the E2 observability hook still halts order-independently. `DEFAULT_CONTRACTS` ships EMPTY (machinery + seam, nothing speculative) so the settings-armed hook can never false-halt a real run until a contract is declared. No socket is bound and no network is touched in any test (offline).

  status: open

  verified: 2026-07-30 — CONFIRMED STILL OPEN, and the cap is still correctly held. `validation.py:220-226` still documents that 'The in-env GX is 1.19.0' against the AD-9 1.18.2 cap and that 'this stub is replaced by a 1.18.2-feature-only adapter' only in a pinned environment. No `great_expectations` import was added to the shipped path — the ban held.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; cited paths 0/1 present (absent: tests/validation/test_validation_hook.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-F2-2 — wire a real A2A alert_sink into the shipped validation hook (gated on F4's first contract)

- source_spec: `f2-data-validation-hook-inline-pandera-contracts.md`
  summary: F2's `settings.HOOKS` constructs `DataValidationHooks()` with NO `alert_sink`, so a
    production contract violation halts correctly (data never persists) and BUILDS the AtlasAlert
    (carried on the raised `DataContractViolation.alert`) but does NOT DELIVER it on the A2A
    channel — delivery is proven only in the gate via an injected sink. This is MOOT today
    (`DEFAULT_CONTRACTS` is empty — no violation can fire), but the moment F4 registers the first
    real pandera contract, a production halt would drop the AD-20 alert. Wiring an offline-safe
    default sink (e.g. an AuthoringInbox-backed hand_off, NOT a networked sink — that would break
    the AD offline-import guarantee) into `settings.HOOKS` is therefore a GATING step of F4 (its
    ComplianceReport/policy-breach path raises "identical failure semantics to an FR-10
    violation"). Reviewer-A S1.
  evidence: `DataValidationHooks.__init__(alert_sink=None)` → `_halt` skips delivery when
    `_sink is None`; the raised exception carries `.alert`, so nothing is lost at the raise site,
    only unconsumed. Both reviewers flagged; the _build_alert robustness fix (JSON-native evidence
    + rule fallback) landed in F2 so a real sink can't be crashed by a third-party backend.

  status: open

  verified: 2026-07-30 — CONFIRMED STILL OPEN, and still MOOT for exactly the stated reason. `settings.py:57` still constructs `DataValidationHooks()` with NO `alert_sink`, and `validation.py:74` still declares `DEFAULT_CONTRACTS: dict[str, pa.DataFrameSchema] = {}` — empty, so no violation can fire and no alert can be dropped yet. The gating condition the entry names (F4 registering the first real contract) has not occurred.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-F3-1 — a real learned embedding model (upgrade from the deterministic default)

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-wave-f-the-duckdb-singularity/tickets/story-implement-vector-similarity-search-rag-via-duckd-plan.md`
  summary: F3's default embedder is a deterministic, offline, dependency-light feature-hash
    (hashing-trick) vectorizer — it proves the DuckDB `vss` RANKING mechanism (which is what F3
    ships) with no model download and no network, and is stable across processes/machines
    (hashlib, never Python's salted hash()). A real LEARNED embedding model (e.g.
    sentence-transformers) is the semantic-quality upgrade: it is heavy and may need a
    model download / network, so it is DEFERRED. The seam is ready — `DuckdbVssRagStore(embedder=…)`
    accepts any object with an int `dim` + `embed(text)->list[float]`; the ranking still runs in
    DuckDB regardless of embedder, so the upgrade requires NO store/query change. Wire it when a
    conda-forge-provisioned model + an embedding-provisioning story lands.
  evidence: `rag/embedding.py::HashingEmbedder` is the default; `Embedder` is a Protocol; the
    gate proves ranked results are deterministic under the hash embedder (a learned model would
    change the vectors, not the ranking mechanism).

  status: open

  verified: 2026-07-30 — CONFIRMED STILL OPEN — `rag/embedding.py` still ships `HashingEmbedder` as the default (described at `:57` as 'Pure + deterministic'), and `rag/__init__.py:4-5` still records that 'The default embedder is deterministic + offline'. No learned model was wired; the `Embedder` Protocol seam is ready and unused.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-F3-2 — live `vss` extension provisioning (the one-time network INSTALL)

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-wave-f-the-duckdb-singularity/tickets/story-implement-vector-similarity-search-rag-via-duckd-plan.md`
  summary: The consumer path is offline: it only `LOAD`s `vss` from the pre-provisioned local
    extension cache and raises `VssNotProvisionedError` (naming the provisioning step) if absent
    — never a silent network `INSTALL` (AD-13). The one-time `INSTALL vss` (network) lives ONLY
    in the explicit, attended `rag.provision_vss(connection)`, which the consumer path never
    calls. In THIS container vss is already cached (v1.5.4), so the offline LOAD works; a fresh
    air-gapped/enterprise environment must run `provision_vss` (or ship the vendored extension
    to the DuckDB extension dir) once, attended, before the RAG surface is usable. That
    provisioning-in-a-clean-environment step is the deferred/attended piece.
  evidence: `rag/store.py::load_vss_offline` (offline LOAD or VssNotProvisionedError) vs
    `provision_vss` (the only INSTALL); the rag gate proves the consumer path makes no network call.

  status: open

  verified: 2026-07-30 — CONFIRMED STILL OPEN — the split is intact: `rag/store.py::load_vss_offline` still does an offline LOAD or raises `VssNotProvisionedError`, and `provision_vss` remains the only INSTALL, never called by the consumer path (`rag/__init__.py:5` documents `vss` being LOADed from the local cache). The clean-environment provisioning step remains attended.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-G1-1 — full Vizro-AI dashboard RENDERED inside Pyodide (the heavy read-surface half)

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-wave-g-webassembly-portability-event-driven-sens/tickets/story-compile-the-intelligence-layer-to-pyodide-duckdb-plan.md`
  summary: G1 ships the LOAD-BEARING half of the acceptance criterion — the intelligence read
    surface's query runs CLIENT-SIDE in the browser with NO backend, on a GENUINE DuckDB-WASM
    engine reading a statically-hosted Parquet file (proven by the `wasm-smoke` Playwright gate).
    What is DEFERRED is compiling the full D2 Vizro-AI DASHBOARD (its Dash/Plotly page tree, the
    28-page inventory, the D3 NL query field) to run inside PYODIDE in the same page. That is the
    heaviest piece (Pyodide runtime + the vizro/dash/plotly wheel stack loaded in-browser) and is
    an attended bring-up: the in-container artifact exposes the BSL/DuckDB QUERY surface (the
    D1 `feedstock-health` semantics, `ci_red = ci_status IN ('failure','error')`), not the
    rendered Vizro component tree. Wire the Pyodide-hosted Vizro render when the browser wheel
    stack + a static-host budget (DW-G1-2) land; the query surface it will sit on is already proven.
  evidence: `wasm/index.html` runs a DuckDB-WASM `read_parquet` query and renders a plain HTML
    table (the query result), not a Vizro `Dashboard`; `tests/wasm/test_wasm_smoke.py` asserts the
    client-side query result, not a Vizro component tree. The D2 dashboard OBJECT itself is built +
    asserted OFFLINE by the separate `dashboard-dryrun` gate (server-side, Python) — G1 is the
    browser/no-backend half.

  status: open

  verified: 2026-07-30 — CONFIRMED STILL OPEN — `wasm/index.html:70` still fetches a single flat Parquet (`fetch("./core_feedstock_health.parquet")`) and renders the query result, with no Pyodide runtime and no Vizro component tree anywhere in the artifact. The query surface the render would sit on is proven; the render itself was never attempted.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; cited paths 0/1 present (absent: tests/wasm/test_wasm_smoke.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-G1-2 — heavy WASM build assets are gitignored; CI must run `wasm-build` before `wasm-smoke`

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-wave-g-webassembly-portability-event-driven-sens/tickets/story-compile-the-intelligence-layer-to-pyodide-duckdb-plan.md`
  summary: The runtime artifact (`wasm/build/`) carries a ~40 MB DuckDB `.wasm` module, the
    esbuild bundle, the vendored parquet extension (~3 MB), and the demo Parquet — far too heavy to
    commit, so `wasm/build/` + `node_modules/` are gitignored. The `wasm-smoke` gate SKIPS with a
    "run `wasm-build` first" message when `wasm/build/` is absent (a legitimate not-built skip,
    DISTINCT from the browser-ran-but-failed case, which always FAILS). Consequence: a fresh
    clone / CI must run `pixi run -e local-recipes wasm-build` (BUILD-TIME network: npm + the
    DuckDB extension host) before `wasm-smoke`. Wiring `wasm-build` as an automatic CI pre-step
    (or hosting the pre-built artifact as a CI cache / G2 static-host output) is deferred to G2
    (Parquet-to-static-host), which owns the published-artifact surface. Until then the two-step
    build→verify is the documented local/CI flow.
  evidence: `wasm/.gitignore` ignores `build/` + `node_modules/`; `wasm/build.py` is the build
    step; `tests/wasm/test_wasm_smoke.py` `static_server` fixture `pytest.skip`s when
    `build/index.html` is absent. `wasm-build` uses the network (npm + `extensions.duckdb.org`
    via curl); `wasm-smoke` is offline (loopback static host + asserted zero external requests).

  status: open

  verified: 2026-07-30 — CONFIRMED STILL OPEN, and currently live: `wasm/build/` does NOT exist in this checkout (`ls wasm/build` → No such file or directory), so `wasm-smoke` would take exactly the documented not-built skip path right now. No automatic `wasm-build` CI pre-step was wired, so the two-step build→verify flow is still the only way to run the gate.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; cited paths 0/1 present (absent: tests/wasm/test_wasm_smoke.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-G2-1 — the LIVE GitHub Pages publish is the ATTENDED boundary event (not automated)

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-wave-g-webassembly-portability-event-driven-sens/tickets/story-emit-parquet-artifacts-to-a-static-web-host-plan.md`
  summary: G2 ships the host-agnostic EMITTER (`pyforge.atlas.publish.emit_static_site`) — it
    writes the chunked-Parquet + single-owner `manifest.json` LAYOUT to a target directory ("the
    static host filesystem"), and the `publish-range` gate PROVES that layout is consumed via HTTP
    Range (206 partial reads, footer + row groups only) by a DuckDB httpfs client over a loopback
    host. What is DEFERRED is the LIVE publish: pushing the emitted directory to a real static host
    (Q4 default: GitHub Pages `gh-pages` / an enterprise mirror) is one of the five § 2.5 ATTENDED
    boundary events — it needs credentials + a chosen host + a human at the wheel, so it is never
    run in-loop. The emitter is host-agnostic by construction (target is a PATH; the base URL is a
    runtime arg to `chunk_url`, no `github.io` anywhere in the emit logic — AD-2), so the attended
    step is purely "serve/push this directory" with zero code change to substitute a mirror.
    Wiring the browser G1 page to consume the emitted manifest layout over Range (today it fetches
    a single whole Parquet via `fetch().arrayBuffer()`) is the same attended event's follow-on.
  evidence: `src/pyforge/atlas/publish/emitter.py` (`emit_static_site` writes to a dir, relative
    manifest paths, `chunk_url(base_url, path)` composes the runtime host); `python -m
    pyforge.atlas.publish` emits to a gitignored `_site/`; `tests/publish/test_emit_range.py`
    fixture-hosts on loopback and asserts NO live publish. No push/credential/host code exists.

  status: open

  verified: 2026-07-30 — This is an ATTENDED wave-boundary event, so verification asks whether the event happened — it has not. No publish code exists to have run: grepping `publish/emitter.py` for `gh-pages`, `github.io` or `push` returns nothing, so the emitter is still host-agnostic by construction and no credential/host/push path was added. The live publish remains one of the five attended boundary events.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; cited paths 0/2 present (absent: src/pyforge/atlas/publish/emitter.py, tests/publish/test_emit_range.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-G2-2 — migrate the G1 wasm/ runtime to consume the emitter's manifest (single-owner completion)

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-wave-g-webassembly-portability-event-driven-sens/tickets/story-emit-parquet-artifacts-to-a-static-web-host-plan.md`
  summary: G2's emitter is the single owner of the PUBLISHED-site layout (chunked Parquet +
    manifest.json), READ by the publish Range gate. But G1's wasm/ runtime shipped first and
    fetches a FLAT `./core_feedstock_health.parquet` (its own build.py produces that flat file) —
    it does NOT read manifest.json / chunk_url yet, so it is a SECOND, independent layout for the
    same data (Reviewer-A). Completing the single-owner invariant = migrating G1's index.html to
    load the manifest + compose chunk URLs via chunk_url (and having build.py emit via the
    emitter). Deferred because it re-touches the G1 WASM artifact + its ~41 MB bundle rebuild
    (DW-G1-2 CI build step) and is best done with the live-publish bring-up (DW-G2-1). Until then
    the emitter/gate own the published layout; G1 remains an independent dev artifact.
  evidence: `wasm/index.html` hardcodes `fetch("./core_feedstock_health.parquet")`;
    `wasm/build.py::_csv_to_parquet` produces the flat file; the emitter produces
    `core_feedstock_health/core_feedstock_health-0000.parquet` + `manifest.json`. The publish gate
    IS a manifest consumer (proves the layout); G1 is not yet.

  status: open

  verified: 2026-07-30 — CONFIRMED STILL OPEN — the two layouts are still independent. `wasm/index.html:70` still hardcodes `fetch("./core_feedstock_health.parquet")` and contains no reference to `manifest.json` or `chunk_url`, so G1 has not migrated onto the emitter's single-owner published layout. As recorded, this is best done with the DW-G2-1 bring-up.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-G3 — the live Dagster sensor DAEMON bring-up (ATTENDED, Q2) — DEFERRED to the wave-boundary event

- source_spec: `cfe-atlas-datapipeline-kedro-migration.md` (Story G3, § 5.9, FR-6)
  summary: G3 shipped the BUILDABLE half of event-driven ingestion — the sensor DEFINITIONS +
    their eval logic, wired into C1's `defs`, all verified with NO live execution and NO network.
    `orchestration/event_source.py` (dagster-free event parse + monotonic-`seq` cursor dedupe +
    run/skip DECISION, so AD-1's "only definitions.py imports dagster" rule holds) + `UPSTREAM_SENSORS`
    / `build_upstream_sensor` in `orchestration/definitions.py` add two sensors to
    `dg.Definitions(..., sensors=[...])`: `pypi_release_sensor` → the existing `phase_h_pypi_versions`
    job, `vcs_release_sensor` → the existing `phase_k_vcs_upstream` job (AD-23 — each yields a
    `RunRequest` for a job C1 already built; NO second execution plane), both targeting the two
    upstream surfaces A3 flipped to `IncrementalParquetDataset` (AD-5 — the sensor only TRIGGERS;
    the run re-fetches only TTL-stale rows). Event source = **RSS/poll cursor (resolved over webhooks
    — a webhook needs an always-on bound public ingress, the Q2 daemon-footprint cost, and can't be
    exercised offline); the source is INJECTABLE and defaults to an offline no-op (`offline_event_source`
    → `[]`)**, so a built `defs` carries NO network dependency. Sensors ship `default_status=STOPPED` —
    nothing auto-starts. The ACTUAL bring-up is the attended Q2 boundary: standing up a
    `dagster-daemon`, turning the sensors RUNNING, injecting the LIVE RSS/poll feed readers
    (PyPI `updates.xml`, per-repo `releases.atom`) in place of the offline no-op, and observing real
    incremental runs fire. Do NOT weaken the dryrun gate to unattended-execute a live daemon or bind a
    socket (NFR-12). Mirrors DW-C1-1 (live schedule bring-up) and DW-D3-1 (live LLM backend).
  evidence: `dagster definitions validate -m pyforge.atlas.orchestration.definitions` passes offline;
    `tests/orchestration/test_definitions_dryrun.py` (+12: sensors enumerate + target real jobs, a
    simulated event via `build_sensor_context` + an injected fixture source → one `RunRequest` for the
    right incremental job with the cursor advancing, no-event/duplicate/malformed/raising → `SkipReason`,
    `default_status=STOPPED`, offline-default-is-no-op) + the AD-1 import-ban (`tests/catalog/test_no_inline_io.py`,
    now covering `orchestration/event_source.py` via rglob — it imports no dagster). The live feed
    readers do not exist in-package (injected, mirroring the B5/B7/B8 injected-fetcher deferrals).

  status: open

  verified: 2026-07-30 — This is an ATTENDED wave-boundary event, so verification asks whether the event happened — it has not. The sensors still ship STOPPED — `orchestration/definitions.py:301` `SENSOR_DEFAULT_STATUS = dg.DefaultSensorStatus.STOPPED`, applied at `:492` and `:583`, with `:576` stating 'Ships STOPPED' outright. No daemon was brought up; the definitions and their eval logic remain verified offline only.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; cited paths 0/2 present (absent: tests/catalog/test_no_inline_io.py, tests/orchestration/test_definitions_dryrun.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-H1 — the PostgreSQL + RWX-volume SERVER provisioning + bring-up (ATTENDED) — DEFERRED to the H1 precondition event

- source_spec: `cfe-atlas-datapipeline-kedro-migration.md` (Story H1, § 7.4, FR-22(a))
  summary: H1 shipped the BUILDABLE half of the Karpathy-wiki storage layer — the layout contract
    (`factory/wiki.py`: `WIKI_STAGES` + `WikiLayout` + `scaffold_wiki`, the SINGLE owner of the
    `raw/ → compiled/ → outputs/` tree), the five § 2.2 personas + their BMAD customization-layer
    resolution (`factory/personas.py`), and the storage-backend RESOLVER (`factory/storage.py`),
    all offline. The architecture (ARCHITECTURE-SPINE § "Factory layer") records that **only the
    MinIO Python SDK is in-env today — the MinIO/PostgreSQL SERVERS are not provisioned**, and calls
    that server bring-up the H1 precondition (Spine "Deferred"). H1's code therefore DEFAULTS to the
    plain local filesystem (`resolve_storage_config()` → `backend="filesystem"` when
    `ATLAS_WIKI_S3_ENDPOINT` is empty/unset) and never opens a connection; a MinIO backend is
    selected ONLY when an endpoint is explicitly configured (host-agnostic, AD-2 — no host is
    hardcoded). The ACTUAL deferred bring-up: provision the conda-forge MinIO + PostgreSQL servers
    (precedent: MyBMAD's per-user PostgreSQL in the `bmad-ui` env), create the wiki bucket, wire the
    live `minio` SDK client from the resolved config, and run the crews against the object store
    instead of the local dir. Do NOT weaken any gate to stand up a server unattended or bind a
    socket (NFR-12). Mirrors DW-C1-1 / DW-G3 (live daemon bring-up) and DW-D3-1 (live backend).
  evidence: `factory/storage.py::resolve_storage_config` returns `filesystem` with no network
    touch when the endpoint env is absent (`tests/factory/test_personas.py` storage cases:
    default-is-filesystem, empty-env-is-unset, configured-endpoint-selects-minio,
    both-keys-required-for-credentials). Only `minio` the SDK is importable in-env; no server
    process runs. The AD-16 pixi.toml line ships `minio >=7.2.20` (SDK) + `psycopg2 >=2.9.12`
    (driver) — the SDKs, not the servers.

  status: open

  verified: 2026-07-30 — This is an ATTENDED wave-boundary event, so verification asks whether the event happened — it has not. Verified from the code's own statement of fact: `factory/storage.py:6` still reads '**Only the MinIO *Python SDK* is in-env today; the MinIO *server* is NOT provisioned**'. No server provisioning or bring-up has occurred. Also carried as PRD § 6.4 DC-3.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; cited paths 0/1 present (absent: tests/factory/test_personas.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  evidence-update: 2026-09-09 — **the storage KIND this entry names is corrected; the entry itself stays `open` and ATTENDED.** Operator decision batch `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/research/fleet-readiness-decision-batch-2026-09-09.md` § 2.3 **C16** (row atlas-B6): the object-storage half of this bring-up is re-pointed off MinIO onto the infra-kinds answer — an **RWX volume**, and for a multi-node target the **RWX-capable storage class** that provides it. `docs/dreams/pyforge-unifying-strategy.md:406-408` (re-affirmed 2026-09-05): "No MinIO as a fourth core kind … Lane 1 media is RWX, and a multi-node target names its RWX-capable storage class" — and Wagtail is Lane 1, the case that ruling anticipates. Three lines of the `spec-wagtail-corporate-brain` Spec and `initiative-pyforge-atlas.md:571` all inherited the phrase "PostgreSQL/MinIO" from THIS entry's heading and body, so the correction is upstream of both and both re-render without MinIO. The Never is not re-opened and no scoped exemption is granted; the PostgreSQL half and the attended-bring-up character of this entry are unchanged. This entry's own heading and the § summary cross-reference at the top of this ledger were rewritten to the RWX wording in the same 2026-09-09 pass (atlas owns this row, so atlas made the edit); the two Specs re-render at their next `bmad-agent-po` re-derive.

## DW-H2 — the live `agno`-Agent / LLM synthesis + F3-vss production retriever bring-up (ATTENDED) — DEFERRED

- source_spec: `cfe-atlas-datapipeline-kedro-migration.md` (Story H2, § 7.3, FR-22(b))
  summary: H2 shipped the three wiki crews (`factory/crews.py`: `CompileCrew`, `LintCrew`,
    `QACrew`) with their DETERMINISTIC cores running fully offline on a fixture wiki — the real
    raw→compiled→answer flow, staleness propagation, and lint rules all exercised with NO network
    and NO model. Two production seams are INJECTABLE and default to the offline path, so the
    live bring-up is the attended deferral (mirrors DW-D3-1 LLM backend + DW-F3-2 vss provisioning):
    (1) **the `agno`-Agent / LLM synthesis** — `CompileCrew`'s `enricher` and `QACrew`'s
    `synthesizer` default to offline determinism (identity enrich; extractive answer). Standing up
    a real `agno` Agent over a resolved model backend (`pyforge.atlas.nl.backend.resolve_backend`
    — repo model-backend routing, env-driven, never a hardcoded endpoint) and running the crews
    through it is the deferred generative path; (2) **the F3 vss production retriever** —
    `QACrew`'s `retriever` defaults to the offline deterministic keyword-overlap ranker; the
    production retriever is `rag.store.DuckdbVssRagStore.similarity_search` (AD-4 single engine)
    wrapped to the `Retriever` signature, which needs the vss extension provisioned (DW-F3-2). Do
    NOT weaken the H2 gate to call a live model or bind a socket (NFR-12).
  evidence: `factory/crews.py` imports only `yaml` + stdlib + `.wiki` (AD-1 import-ban green over
    the new module); `tests/factory/test_crews.py` exercises compile/lint/Q&A + staleness
    propagation offline (26 crew tests). `Enricher`/`Synthesizer`/`Retriever` are the injectable
    seams; their defaults (`_identity_enricher`, `_extractive_synthesizer`, `keyword_retriever`)
    are offline. No `agno` Agent is constructed and no model/vss is loaded in-package.

  status: open

  verified: 2026-07-30 — This is an ATTENDED wave-boundary event, so verification asks whether the event happened — it has not. No agno/LLM synthesis bring-up happened — `factory/__init__.py:11` still describes the agno crews as future work ('adds the agno crews'), and the F3 `vss` production retriever depends on DW-F3-2's attended provisioning, still open. Carried as PRD § 6.4 DC-5/DC-6.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; cited paths 0/1 present (absent: tests/factory/test_crews.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-H3 — the live La Suite/Wagtail SERVER + credential + httpx opener bring-up (ATTENDED) — DEFERRED

- source_spec: `cfe-atlas-datapipeline-kedro-migration.md` (Story H3, § 7.1, FR-22(c))
  summary: H3 shipped the BUILDABLE half of the CMS sync — `factory/lasuite.py`: `LaSuiteClient`
    (create/update/get/list over the Wagtail/Django REST shape) + `WikiSyncer` (idempotent
    compiled-wiki → CMS push keyed by content digest: new→create, changed→update,
    unchanged→SKIP-with-no-remote-call, § 2.1 idempotent-first), verified end-to-end against an
    IN-MEMORY mock Wagtail (push / update / idempotent re-push round-trip, mapping-resume) with NO
    network. The transport is the injected `opener` seam — package code holds NO HTTP client (AC-2,
    enforced by the no-inline-IO gate), exactly like the B5/B7/B8 dataset `refresher`/`fetcher`
    injection. The ACTUAL bring-up is attended: provision the conda-forge Wagtail + django-lasuite
    server (+ PostgreSQL/MinIO from DW-H1), mint an API token, construct the live httpx-backed
    `opener` OUTSIDE package code (a script / the C1 Dagster resource), set `LASUITE_BASE_URL` +
    `LASUITE_API_TOKEN` (host-agnostic, AD-2 — never hardcoded), and run `WikiSyncer.sync_all()`
    against the real CMS. Do NOT weaken the gate to import httpx into package code or bind a socket
    (AC-2 / NFR-12). Mirrors DW-D3-1 (live LLM backend) and DW-C1-1 (live daemon).
  evidence: `factory/lasuite.py` imports only stdlib + `.crews`/`.wiki` (no httpx — the
    no-inline-IO gate `tests/catalog/test_no_inline_io.py` is green over it); the default
    `_unconfigured_opener` raises a clear "no CMS transport injected … inject the live httpx opener
    at the attended bring-up (DW-H3)" rather than reaching for the network.
    `tests/factory/test_lasuite.py` proves the round-trip + idempotency (zero remote calls on an
    unchanged re-push) + mapping-resume against the mock opener. `resolve_lasuite_config` returns
    `None` unless BOTH env vars are set. Story 16.1
    (`../implementation-artifacts/spec-15-1-instance-deploy-definition-cap-1.md`) resolved the parent
    SPEC's deployment-substrate open question: django-lasuite 0.0.26 is confirmed live on the real
    conda-forge channel, Wagtail 7.4.1 has a working recipe in this repo but its upstream feedstock
    status is unconfirmed, no container. It also resolves the DW-H1 dependency question for the
    LOCAL-REHEARSAL scope only — SQLite satisfies Story 16.2's local rehearsal instance; this
    entry's own PostgreSQL/MinIO assumption for the ATTENDED PRODUCTION bring-up above is
    unchanged and still owed to DW-H1. The definition is documentation only — this entry stays
    open until the live bring-up itself runs.

  status: open

  verified: 2026-07-30 — This is an ATTENDED wave-boundary event, so verification asks whether the event happened — it has not. No live La Suite/Wagtail server, credential or httpx opener was stood up; `factory/__init__.py:11` still lists the CMS sync as H3's future scope. Carried as PRD § 6.4 DC-4.

  annotation: 2026-08-15 (Story 16.2,
    `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-wagtail-corporate-brain-the-narrow-dw-h3-contrac/tickets/story-httpx-opener-and-rehearsal-plan.md`)
    — a real httpx-backed `Opener` builder + CLI entrypoint
    (`src/shared/packages/pyforge-atlas/tools/lasuite_bringup.py`) now exists, plus an offline
    rehearsal (`tests/factory/test_lasuite_live_rehearsal.py`) proving that SAME opener drives the
    mock-proven create/update/idempotent-skip/resume sequence over a loopback HTTP stub. The
    script refuses to report success unless it genuinely reached the CMS (it probes
    `list_documents()` before exiting 0), so the attended run cannot close this entry on a
    hollow pass. The attended DW-H3 bring-up checklist — which will run this exact script against
    a real Wagtail/La Suite server — is documented in that spec's Design Notes. Still ATTENDED,
    still not executed: `status` stays `open`; DW-H3 closes only when the real bring-up runs and
    passes.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; cited paths 2/5 present (absent: tests/catalog/test_no_inline_io.py, tests/factory/test_lasuite.py, tests/factory/test_lasuite_live_rehearsal.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-H4 — the live factory-crew daemon bring-up (sensor RUNNING + weekly lint + live wiki store) (ATTENDED) — DEFERRED

- source_spec: `cfe-atlas-datapipeline-kedro-migration.md` (Story H4, § 7.2, FR-22(d)/FR-6)
  summary: H4 shipped the BUILDABLE half of the factory orchestration — the crew ASSETS
    (`compiled_wiki`, `wiki_lint_report`), their asset-jobs (`wiki_compile_job`, `wiki_lint_job`),
    the weekly LINT schedule (`wiki_lint_schedule`, `0 6 * * 1`), and the new-raw-file compile
    SENSOR (`wiki_raw_file_sensor`) — all wired into C1's `defs` on the SAME Dagster plane
    (AD-6/AD-23; no second scheduler) and verified OFFLINE: `dagster definitions validate` passes,
    the assets enumerate, and a simulated new-raw-file event (injected `raw_lister` +
    `build_sensor_context`) yields one `RunRequest` for the compile job (dedupe/degrade covered).
    The raw-scan DECISION logic lives in `orchestration/wiki_events.py` (dagster-free — AD-1 holds;
    only `definitions.py` imports dagster). The ACTUAL bring-up is the attended Q2/daemon event:
    stand up a `dagster-daemon`, turn `wiki_raw_file_sensor` RUNNING against the LIVE wiki store
    (the DW-H1 MinIO/PostgreSQL + `ATLAS_WIKI_ROOT`), let the weekly lint schedule fire, and observe
    real compile/lint crew runs materialize the assets. The sensor ships `default_status=STOPPED`
    (nothing auto-starts). Do NOT weaken the dryrun gate to unattended-execute a live daemon or bind
    a socket (NFR-12). Mirrors DW-C1-1 (live schedule) + DW-G3 (live sensor daemon).
  evidence: `orchestration/wiki_events.py` imports only stdlib (AD-1 import-ban green over it);
    `dagster definitions validate -m pyforge.atlas.orchestration.definitions` passes offline;
    `tests/orchestration/test_definitions_dryrun.py` H4 section (+12: assets enumerate, crew jobs
    resolve, weekly lint schedule, sensor targets the compile job, simulated new-raw-file →
    RunRequest, no-new-file/already-seen → SkipReason, lister-error degrades, ships STOPPED, +
    wiki_events unit tests). The live wiki store is DW-H1; the crews' agno/LLM synthesis is DW-H2.

---

  status: open

  verified: 2026-07-30 — This is an ATTENDED wave-boundary event, so verification asks whether the event happened — it has not. The factory-crew daemon was never brought up. Its sensor half ships STOPPED with the rest (`definitions.py:301`/`:583`), and its two data dependencies — the live wiki store (DW-H1) and the agno synthesis (DW-H2) — are both still open. Carried as PRD § 6.4 DC-1.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; cited paths 0/1 present (absent: tests/orchestration/test_definitions_dryrun.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-I4-1 — 10.5 finalized on a spent review budget, not on convergence (LOW) — DEFERRED

- source_spec: `spec-10-5-stamp-advisory-data-with-its-build-provenance-2.md` (Epic 10 / Story I4, AUD-ATLAS-043/044)
  origin: review-budget-followup (bmad-loop run `20260728-201438-15bd`)
  summary: The story finalized `done` with the verify gate GREEN (kedro-test 803 passed, kedro-catalog-check 47) — but the review pass was still RECOMMENDING an independent follow-up when `limits.max_followup_reviews = 1` was spent. The story therefore closed on a BUDGET CAP, not because its reviewer was satisfied. That distinction matters here more than usual: this same story's FIRST drive produced a faithful implementation of a wrong contract and had to be reverted, so "the reviewer still wanted another look" is not a formality. C1-C6 were independently verified in the shipped code afterwards (per-kind resolution, `provenance_kind` vocabulary, oldest/newest range, null+reason, `SCHEMA_VERSION`, dashboard stamps), which is why this is LOW rather than open risk — but the recommended pass itself never ran.
  resolution: run one independent review of `provenance.py` + the `read_dataset` envelope against C1-C6, ideally fresh-context (the pyforge-atlas retro A1 finding: in-loop reviewers inherit the implementation's assumptions; the INDEPENDENT pass is what caught B1/B2/B5/B7/G2). Not a blocker for I5.
  status: review PERFORMED 2026-07-29 — CLOSED with no findings. The owed independent pass ran as adversarial MUTATION testing of `provenance.py`. Three mutants injected, each CAUGHT by tests/mcp + tests/dashboard: (1) `file-mtime` made to report the READ time — i.e. AUD-ATLAS-043 itself, reintroduced — 2 tests failed; (2) the same substitution on the `row-fetched-at` path, 4 failed; (3) C3 violated by reporting the NEWEST `fetched_at` as the oldest, 3 failed. The gate therefore pins the actual property ("a persisted dataset reports its own recorded time, not the read time") and not merely "a stamp is present", which is what the reverted first implementation passed. Caveat on record: the reviewer was not context-free — mutation evidence stands in for a fresh reading.
  promoted: 2026-07-29 from the gitignored Tier-3 `implementation-artifacts/deferred-work.md`, where it was recorded as the generic id `DW-1`. It took the name `DW-I4-1` to match this ledger's `DW-<story>-<n>` convention and to stop a bare `DW-1` colliding with the next run that emits one.

  verified: 2026-07-30 — CLOSURE HOLDS. The subject of the mutation testing exists and is covered: `src/pyforge/atlas/provenance.py` is present, and `provenance` is referenced across four test modules in the two suites the closure names — `tests/mcp/test_read_surface.py`, `tests/mcp/test_no_business_logic_in_tool_bodies.py`, `tests/mcp/test_kedro_mcp_absent.py` and `tests/dashboard/test_dashboard_dryrun.py`. The recorded caveat (the reviewer was not context-free) stands as written and is not re-litigated here.

---

  verified: 2026-09-02 — closed — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; cited paths 0/5 present (absent: src/pyforge/atlas/provenance.py, tests/dashboard/test_dashboard_dryrun.py, tests/mcp/test_kedro_mcp_absent.py…); ledger status mapped to closed; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-AD23-1 — Run admission was asserted but never implemented (HIGH) — CLOSED

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-wave-c-orchestration-visualization/tickets/story-integrate-kedro-dagster-for-scheduling-execution-plan.md` (Epic 4 / Story C1, AD-23, audit `AUD-ATLAS-046`)
  origin: audit-retraction (`sprint-change-proposal-2026-07-27.md`), closed by Story 10.6
  summary: `ARCHITECTURE-SPINE.md` AD-23 and `orchestration/definitions.py` both asserted
    "a dataset has one writing run at a time — run admission serializes on the target dataset
    set". **Nothing implemented it.** The `in_process` Dagster executor in
    `conf/base/dagster.yml` serializes ops *within* one run and provides no cross-run or
    cross-process admission; there was no lock or queue anywhere in the package. Two MCP
    `run_*` triggers, or an MCP trigger racing a `kedro run`, could interleave writes to the
    same Parquet file. The 2026-07-27 sprint-change proposal retracted the claim and DEMOTED
    AD-23, citing this id — which, until now, **eight artifacts referenced and no ledger
    entry defined**.
  resolution: **CLOSED 2026-07-29 by Story 10.6** (`spec-10-6-make-run-admission-real-or-stop-claiming-it.md`).
    `pyforge/atlas/admission.py` ships the mechanism and `RunAdmissionHooks()` is the fourth
    entry in `settings.HOOKS`, so the CLI, the seven MCP `run_*` tools and the Dagster plane
    all inherit it from one registration (it rides the kedro HOOK MANAGER — not
    `KedroSession.run`, which the Dagster plane does not use). One `filelock` OS file lock per
    dataset in `pipeline.all_outputs()`, acquired in sorted order in `before_pipeline_run`,
    released in BOTH `after_pipeline_run` and `on_pipeline_error`. Reject-fast by default with
    a typed `RunAdmissionRejected` naming the conflicting dataset, the holder's run id, PID and
    hold start; a bounded wait is opt-in via `--params admission_wait_seconds=<n>` and is
    enforced as ONE deadline shared across all locks. A dead holder never wedges the factory
    (the kernel drops its flock; the surviving sidecar is reclaimed and logged). The lock root
    is PROJECT-anchored, never CWD-relative — a first implementation got this wrong and was
    reverted, because kedro resolves catalog filepaths under the project root while the MCP
    server and the repo's pixi tasks run from different CWDs.
    Gate, re-run against the tree on 2026-07-29 after review pass 4 (not transcribed):
    `kedro-test` **901 passed / 19 skipped** (baseline before the story: 803 / 19;
    `tests/test_admission.py` contributes **98**, including a two-process contention gate that
    spawns a real second OS process — no threads, no mocks); `kedro-catalog-check` **47**;
    `dagster-dryrun` **58**.
    AD-23 was re-promoted to its full form in the spine on the strength of that gate, with the
    single-machine (NFS `flock`) and Dagster-release boundaries carried explicitly.
  status: closed

  verified: 2026-07-30 — CLOSURE HOLDS, checked against the code rather than the label.
    `src/pyforge/atlas/admission.py` ships and uses `filelock` (10 references), and
    `RunAdmissionHooks` is imported at `settings.py:52` and registered as the fourth entry in
    `settings.HOOKS` at `:58` — so the CLI, the MCP `run_*` tools and the Dagster plane all
    inherit it from one registration, as the resolution claims. `settings.py:48` also records
    that the ordering comes from the hook markers, NOT from tuple position.

---

  verified: 2026-09-02 — closed — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; cited paths 0/2 present (absent: src/pyforge/atlas/admission.py, tests/test_admission.py); ledger status mapped to closed; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-AD23-2 — Run-admission release residuals: Dagster-plane process-locality, `in_process` coupling, and the hook-ordering strand window (MEDIUM) — DEFERRED

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-post-audit-remediation-round-3-findings/tickets/story-make-run-admission-real-or-stop-claiming-it-plan.md` (Epic 10 / Story I5, AD-23)
  origin: implementation boundary recorded while closing `DW-AD23-1`
  summary: FOUR residuals, all out of Story 10.6's scope. (1), (2) and (4) are Dagster-plane;
    (3) is NOT — it affects the long-lived MCP server today, so do not scope this entry as
    Dagster-only work.
    (1) **`run_result` signature.** kedro-dagster's after-op calls
    `after_pipeline_run(run_results=None, ...)` — it omits kedro's `run_result` entirely.
    pluggy's missing-argument check is per-IMPL, not per-call, so any impl declaring
    `run_result` raises `HookCallError`. `AtlasObservabilityHooks.after_pipeline_run` still
    declares it, so the Dagster after-op still fails there. Admission is unharmed only because
    it is dispatched FIRST and its subset signature lets it release BEFORE the E2 impl raises.
    That ordering is load-bearing, and it is bought by `@hook_impl(tryfirst=True)` on all three
    admission hooks — **not** by tuple position. Tuple position is NOT sufficient, and was
    measured to be wrong: `KedroSession.__init__` registers `settings.HOOKS` and *then*
    `_register_hooks_entry_points(...)`, so an installed plugin registers later and, under
    pluggy's LIFO, dispatches earlier — this env's `kedro-viz` `PipelineRunStatusHook` took all
    three hooks ahead of admission until the markers were added (review pass 3). Not fixed
    here: the `run_result` signature is E2-owned and touches 10 positional call sites in
    `tests/observability/`, which this story is scoped out of.
    (2) **`in_process` coupling.** Acquisition happens inside the
    `before_pipeline_run_hook_<job>` op. An OS file lock belongs to the open file description
    of the process that took it, so under a MULTIPROCESS Dagster executor that op's subprocess
    would exit and the kernel would drop every lock before the first node ran — admission would
    silently become a no-op on this plane while still reporting success. It is safe today ONLY
    because `conf/base/dagster.yml` declares `in_process`.
    (3) **Later before-hooks can strand admission's locks.** Kedro calls BOTH
    `before_pipeline_run` and `after_pipeline_run` OUTSIDE its `try` block, and it catches
    `Exception` — so only `Exception` subclasses raised by `runner.run` reach
    `on_pipeline_error`, and a `KeyboardInterrupt` or `SystemExit` out of the runner fires
    NEITHER hook. Admission is dispatched FIRST (`tryfirst`), so
    every other before-hook runs after the locks are taken: if one raises — e.g.
    `AtlasObservabilityHooks.before_pipeline_run` opening an OTel span against a live exporter,
    or any installed plugin's — kedro fires no error hook and the locks are held until the
    process exits. Harmless for a CLI run; for the long-lived MCP server it wedges that dataset
    set until restart. It is an AVAILABILITY boundary, not a correctness hole (no second writer
    is ever admitted), and it is NOT fixable by releasing other runs' tickets — that would be
    actively wrong inside a concurrently-serving process. The symmetric *release*-side window
    (a hook raising in `after_pipeline_run` before admission got to run) is CLOSED by
    `tryfirst`, and only by it.
    (4) **A FAILED Dagster run releases nothing in-process.** kedro-dagster's after-op is
    SKIPPED when an upstream op fails, and it fires `on_pipeline_error` from a
    `@dg.run_failure_sensor` that executes in the Dagster DAEMON process — where `_tickets` is
    empty, so `_release_for` is a no-op. On that plane a failed run's locks are therefore freed
    only by the run worker's process exit. Survivable today only because Dagster launches run
    workers as separate short-lived processes: an undeclared coupling of exactly the same kind
    as the `in_process` one in (2), and recorded here for the same reason. Nothing on the CLI
    or MCP planes is affected — kedro fires `on_pipeline_error` in-process there.
  resolution: (1) drop the unused `run_result` parameter from
    `AtlasObservabilityHooks.after_pipeline_run` (or make it defaulted) and update its
    positional call sites, then assert both planes in `tests/observability/`. (2) Before
    `DW-C1-1`'s daemon bring-up reaches for a real executor, move admission acquisition out of
    the hook op (e.g. onto a run-scoped Dagster resource whose lifetime spans the run) — or
    accept `in_process` as a hard constraint and gate on it. `conf/base/dagster.yml` and
    `admission.py` both carry the warning inline so the coupling is discovered at the point of
    change, not after a silent regression. (3) needs a hook-manager-level guarantee kedro does not
    currently offer; the honest interim is that it is recorded on AD-23 and in the initiative ticket as the
    third boundary rather than left for an operator to discover during an incident. (4) resolves
    with the same move as (2) — a run-scoped Dagster resource whose teardown runs in the run
    process would release on both the success and the failure path, replacing two undeclared
    process-lifetime couplings with one explicit lifetime.
  status: open

  verified: 2026-07-30 — CONFIRMED STILL OPEN — all four residuals verified individually, and residual (1) is live today. (1) `observability.py:308-311` still declares `run_result: dict[str, Any]` on `AtlasObservabilityHooks.after_pipeline_run`, the exact parameter kedro-dagster omits, so the Dagster after-op still raises `HookCallError` there. (2) `conf/base/dagster.yml:18-19` still declares the `in_process` executor, and `:8` carries the inline warning '`in_process` IS LOAD-BEARING FOR RUN ADMISSION (Story 10.6, AD-23; DW-AD23-2)' — the coupling is documented at the point of change, as the resolution asked. (3) and (4) follow from the same unchanged structure. The load-bearing mitigation is intact: `admission.py` carries 9 `tryfirst` markers, which the entry records as what buys the ordering — not tuple position.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; cited paths 0/1 present (absent: tests/observability/); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-12-24 — still open for residuals (2), (3) and (4); residual (1) no longer stands (atlas Story 6.3). (1) `src/shared/packages/pyforge-atlas/src/pyforge/atlas/observability.py:319` declares no argument on `AtlasObservabilityHooks.after_pipeline_run`, so kedro-dagster's after-op no longer raises `HookCallError`: `src/shared/packages/pyforge-atlas/tests/unit/orchestration/test_pipeline_hook_ops.py` runs that op in one process, and it failed on `run_result` before the fix. Fourteen positional call sites followed, thirteen in `src/shared/packages/pyforge-atlas/tests/unit/observability/test_observability_fixtures.py` and one in `src/shared/packages/pyforge-atlas/tests/unit/pipelines/derived_artifacts/test_derived_artifacts_e2e.py`. Measured in the same Story: the before-op and the after-op that (2) and (4) describe are in the job kedro-dagster translates and in no job atlas defines, since `src/shared/packages/pyforge-atlas/src/pyforge/atlas/orchestration/definitions.py:815` selects node ops only. On a Dagster run of an atlas job admission therefore takes no lock today, and `DW-atlas-6-3` carries that. (2) and (4) describe what happens once the hook ops join a job; (3) is unchanged.

## DW-I5-1 — 10.6 also finalized on a spent review budget (LOW) — DEFERRED

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-post-audit-remediation-round-3-findings/tickets/story-make-run-admission-real-or-stop-claiming-it-plan.md` (Epic 10 / Story I5, AUD-ATLAS-046 / DW-AD23-1)
  origin: review-budget-followup (bmad-loop run `20260729-112237-3139`)
  summary: Identical shape to `DW-I4-1`, and that repetition is the finding. The story finalized `done` with gates green (kedro-test 901 passed, kedro-catalog-check 47) while the review pass was STILL recommending an independent follow-up and `limits.max_followup_reviews = 1` was spent. Two consecutive stories have now closed on a BUDGET CAP rather than on reviewer convergence — so the cap, not the reviewer, is deciding when atlas stories are done. D1-D6 were independently verified in the shipped code afterwards (filelock per output dataset in sorted order; `tryfirst` hook in settings.HOOKS releasing on both after_pipeline_run and on_pipeline_error; `RunAdmissionRejected` carrying holder_run_id + held_since; PID-based stale reclamation; AD-23 re-promoted WITH four stated boundaries), which is why this is LOW.
  resolution: (a) one independent fresh-context review of `admission.py` + `test_admission.py` against D1-D6; and (b) treat the repeat as a POLICY question for the retro — per the loop policy's own A4 rule, a deferral appearing a second time in a different story stops being story-level and becomes contract-level. Either raise `max_followup_reviews` or record that finalizing on a spent cap is accepted, deliberately.
  status: review PERFORMED 2026-07-29 — part (a) done, part (b) still open. The owed independent pass ran as adversarial MUTATION testing rather than a re-read: cross-process exclusion removed, stale-PID reclamation disabled, and the true acquisition order reversed were each injected into `admission.py` and each was CAUGHT by the suite (the two-process gate is NOT vacuous). One finding: `DW-AD23-3`. Caveat on record — the reviewer was not context-free, which is the whole point of an independent pass, so mutation evidence was used in place of a fresh reading. Part (b), the max_followup_reviews POLICY question, is untouched and belongs to the retro.
  promoted: 2026-07-29 from the gitignored Tier-3 `deferred-work.md` (recorded there as the
    generic `DW-2`); under a new name to match this ledger's `DW-<story>-<n>` convention.

  verified: 2026-07-30 — PART (b) IS NOW RESOLVED, in another project's code. The `max_followup_reviews` policy question was settled by seeding the value in Marshal's `DEFAULT_POLICY`: `pyforge-marshal/src/pyforge/marshal/core/policy.py:150` now declares `"max_followup_reviews": 2`, and the ten comment lines at `:141-150` name this exact incident as the reason — "A cap of 1 damped five still-recommended follow-up reviews across three projects (atlas 10.5/10.6, marshal 1.1, warden 6.3/5.1) into a GITIGNORED ledger". Those five damped stories are `DW-I4-1` + this entry + marshal's `DW-FU-1-1` + warden's `DW-FU-6-3`/`DW-FU-5-1`. The placement is also the one the review demanded (a repo-wide home, not a project layer): marshal's station layers restate it ZERO times. Part (a) stands as recorded — closed by mutation testing, with the not-context-free caveat on record.

  verified: 2026-09-02 — review — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to review; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-AD23-3 — the lock store's DEFAULT location is the hazardous one (MEDIUM) — CLOSED

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-post-audit-remediation-round-3-findings/tickets/story-make-run-admission-real-or-stop-claiming-it-plan.md` (Story I5, D1/D4)
  found_by: independent follow-up review of `admission.py`, 2026-07-29 (the pass `DW-I5-1` owed)
  summary: `admission.py` documents this itself, honestly, and then ships the unsafe default.
    The lock root resolves to `<data_root>/.locks`, i.e. INSIDE the tree the locks guard.
    `rm -rf data/` is a routine "force a rebuild" move, and deleting a lock file out from
    under a live holder does NOT free that holder's flock — it unlinks the inode the flock
    belongs to, so the next acquirer creates a FRESH file at the same path, flocks that, and
    **two writers proceed**. That is a direct violation of the AD-23 invariant this very story
    re-promoted, reachable by an ordinary operator action, with no guard and no test.
    The escape hatch exists (`PYFORGE_ATLAS_LOCK_ROOT` pointed outside the data tree) but the
    DEFAULT is the configuration that can break, and the only warning lives in a module
    docstring. The other three declared boundaries are correctly classified as AVAILABILITY
    limits (locks held to process exit → later runs are REJECTED, never admitted alongside);
    this one is the sole CORRECTNESS exposure among them.
  resolution: move the default lock root OUTSIDE `data_root` (a project-anchored sibling, not
    a child of the tree being cleared) so the safe configuration is the one you get by doing
    nothing; keep `PYFORGE_ATLAS_LOCK_ROOT` as the override. Add a regression test that
    unlinks a held lock file mid-hold and asserts a second acquirer is still refused. If the
    default is kept deliberately, the warning belongs somewhere an operator will actually read
    it (the pixi task, or a refusal when the lock root is a descendant of data_root), not only
    in a docstring.
  status: CLOSED 2026-07-30. Both branches of the resolution were taken, because the first
    alone leaves the defect reachable through the override door — the same reasoning that made
    a relative `lock_root=` a refusal rather than a warning.
    (1) **The default store is now the data tree's SIBLING**, `<data_root>.locks`, not its
    child `<data_root>/.locks`. `rm -rf data/` can no longer reach it, so the safe placement
    is the one an operator gets by doing nothing. It stays DERIVED FROM the data root rather
    than pinned to the project (`<project>/.locks` was considered and rejected): two checkouts
    sharing one `PYFORGE_ATLAS_DATA_ROOT` write the same Parquet and must contend, and a
    project-pinned store would have given them one store each — the same silent voiding of
    admission that CWD-anchoring caused, through a different door. Pinned by
    `test_one_shared_data_root_yields_one_store_across_two_project_roots`.
    (2) **`PYFORGE_ATLAS_LOCK_ROOT` is REFUSED when it resolves inside the data root**
    (`AdmissionConfigError`, raised before any lock is taken). Its `<value>/.locks` child
    placement is otherwise unchanged — the operator named that directory. The check is
    advisory-if-unresolvable by necessity: an installed layout with no `conf/base/catalog.yml`
    is exactly the case an absolute `PYFORGE_ATLAS_LOCK_ROOT` exists to serve, so a data root
    that cannot be resolved must not turn that escape hatch back off
    (`_data_root_if_resolvable`).
    What this does NOT fix, stated so it is not mistaken for closed: unlinking a lock file
    out from under its holder still admits a second writer. That is a property of `flock` —
    the lock belongs to the inode — and no placement can prevent it. The fix removes the
    ROUTINE way to trigger it, nothing more. Pinned as a characterization test
    (`test_unlinking_the_lock_file_itself_still_admits_a_second_writer`) so a future change
    claiming to have fixed it has to red that test first.
    Tests: 5 new functions / 8 cases in `tests/test_admission.py` under the `DW-AD23-3`
    section, including the operator-action regression the resolution asked for
    (`test_clearing_the_data_tree_leaves_a_held_lock_still_excluding` — acquire at the shipped
    default, `shutil.rmtree` the data root, assert a second acquirer is still refused). Nine
    existing `default_lock_root` expectations were restated for the sibling path; none were
    weakened. The member `.gitignore` gains `data.locks/`, since the `data/**` rule no longer
    covers the store. Gate: `kedro-test` **911 passed / 19 skipped** (was 903/19 — +8, exactly
    the new cases); `kedro-catalog-check` 47; `dagster-dryrun` 58.

  verified: 2026-08-26 — resolved — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to resolved

## 24. Sprint status

> **Tier:** Tier 3 · **Source:** `the Tier-3 sprint status feed of pyforge-atlas`

```yaml
# generated: 2026-07-17T02:37:36Z
# last_updated: 2026-07-17T15:10:00Z
# project: pyforge-atlas (BMAD project under local-recipes)
# project_key: NOKEY
# tracking_system: file-system
# story_location: _bmad-output/implementation-artifacts
#
# Source epics: _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/tickets.toml
#   (9 epics = spec § 9 waves 0 + A-H; 32 frozen-ID stories; tickets.toml D-2: spec IDs are
#   the primary story keys — the Epic.Story alias is informational only.)
# Binding spec: docs/specs/cfe-atlas-datapipeline-kedro-migration.md (v5.6 — §§ 2.5, 9, 11, 14)
# Regenerate: re-run the bmad-agent-po skill for project pyforge-atlas
#   (after the project switch script pyforge-atlas).
#
# UNATTENDED-RUN ASSUMPTIONS (recorded inline, 2026-07-17):
#   A-1: No pre-existing tickets.toml and no story files in implementation-artifacts,
#        so all epics/stories initialize at backlog; nothing to preserve or upgrade.
#   A-2: Story keys = kebab-case of "<spec-id>-<title>" (D-2). bmad-agent-po must name
#        story files "<story-key>.md" for auto-detection to upgrade status to ready-for-dev.
#   A-3: pixi unavailable in this environment — the verify-gate tasks referenced in story_meta
#        (kedro-test, kedro-catalog-check, parity-diff, dagster-dryrun, bsl-metric-check,
#        wasm-smoke, test-all, llms-full-check) are ENVIRONMENT-DEFERRED here: they are carried
#        as feed metadata only; execution belongs to the dev/loop sessions. Most gates do not
#        exist yet — they are built by the stories flagged builds_gate below.
#   A-4: F4 carried at LOOP-S per tickets.toml D-6 [ASSUMPTION]; if the § 13.4 drivability map
#        names a different 11th spec-approval story, update story_meta and re-note here.
#   A-5: Mode totals per tickets.toml D-7: 6 ATTENDED / 4 DEV-AUTO / 11 LOOP-S / 11 LOOP-E
#        (22 loop-drivable, within § 2.5 "~21" tolerance).
#
# STATUS DEFINITIONS:
# ==================
# Epic Status:
#   - backlog: Epic not yet started
#   - in-progress: Epic actively being worked on
#   - done: All stories in epic completed
#
# Epic Status Transitions:
#   - backlog → in-progress: Automatically when first story is created (via create-story)
#   - in-progress → done: Manually when all stories reach 'done' status
#
# Story Status:
#   - backlog: Story only exists in epic file
#   - ready-for-dev: Story file created in stories folder
#   - in-progress: Developer actively working on implementation
#   - review: Ready for code review (via Dev's code-review workflow)
#   - done: Story completed
#
# Retrospective Status:
#   - optional: Can be completed but not required
#   - done: Retrospective has been completed
#
# Action Item Status:
#   - open: Committed during a retrospective, not yet addressed
#   - in-progress: Actively being worked on
#   - done: Completed
#
# WORKFLOW NOTES:
# ===============
# - Epic transitions to 'in-progress' automatically when first story is created
# - Stories can be worked in parallel if team capacity allows — BUT this effort's loop
#   execution is sequential (max_parallel = 1, NFR-12); honor story_meta.depends_on
# - Developer typically creates next story after previous one is 'done' to incorporate learnings
# - Dev moves story to 'review', then runs code-review (fresh context, different LLM recommended)
# - Retrospective appends its action items to action_items; sprint-status surfaces open ones
# - Wave order is the delivery order: Epic 1 (W0) → 2 (A) → 3 (B) → 4 (C) → 5 (D) → 6 (E)
#   → 7 (F) → 8 (G) → 9 (H); each wave ends standalone-valuable with its own gate + PR (§ 14)
# - ATTENDED stories are wave-boundary events — never loop-driven; Q-gates in
#   story_meta.q_gate must be drained BEFORE the story starts (§ 11 defaults adopted, D-5)
# - Effort closeout: CFE Rule-2 retrospective (CLAUDE.md) after epic-9-retrospective

generated: 2026-07-17T02:37:36Z
last_updated: 2026-07-18T00:00:00Z
project: pyforge-atlas
project_key: NOKEY
tracking_system: file-system
story_location: _bmad-output/implementation-artifacts

development_status:
  # ---- Epic 1 / Wave 0 — Legacy Translation via Skill Forge ----
  epic-1: done  # story 0.1 signed off 2026-07-17 (attended) — Wave 0 complete
  0-1-generate-legacy-contextual-skill: done  # attended sign-off 2026-07-17; artifact: the conda_forge_atlas contextual skill 8.78.0 (commit 6658049)
  epic-1-retrospective: optional

  # ---- Epic 2 / Wave A — nebi Scaffold & Catalog ----
  epic-2: done  # Wave A complete 2026-07-17 (A1+A2+A3 signed off)
  a1-scaffold-the-kedro-pixi-project-via-nebi: done  # closed 2026-07-17 (owner); commit 188c6ef; lean-env re-lock = workstation TODO (deferred-work.md)
  a2-define-the-data-catalog-for-all-sources-outputs: done  # closed 2026-07-17 (owner); commits ba62959+8d180a5; lean-env re-lock = workstation TODO
  a3-implement-incrementalparquetdataset-for-ttl-gating: done  # closed 2026-07-17 (owner); commit 744492e; Wave A complete; worktree-smoke + lean-env re-lock = workstation TODO
  epic-2-retrospective: optional

  # ---- Epic 3 / Wave B — Pipeline Node Porting & MCP Integration ----
  # § 14 order: B1/B2 → B3 → B4 (parity, attended) → B5 (Q6 first) → B6 → B7
  # → B8 (Q7 first) → B9 → B10. B8/B9/B10 additive — NOT parity-gated (AD-14).
  # Autonomous run 2026-07-18 (user mandate "finish Wave D without stopping"): B3→D3
  # orchestrator-verified + self-merged. Each story: draft/impl agent → 2 in-loop
  # adversarial reviewers → an INDEPENDENT fresh-eyes review → closer verification →
  # commit → PR → self-merge → branch restart. PRs #76–#88.
  epic-3: done  # Wave B complete 2026-07-18 (B1–B10 all merged)
  b1-port-the-conda-side-backbone-phases-into-kedro-nodes: done  # closed 2026-07-17 (owner); commits c90a44e+8878ba4; parity-diff harness begun (B4 consumes); 3 mediums -> DW-B1-1/2/3
  b2-port-the-pypi-and-vulnerability-pipelines: done  # closed 2026-07-17 (owner); commits 2bee4cb+121b8e6; independent review SOUND; 5 defers -> DW-B2-1..5
  b3-re-expose-the-data-surface-as-kedro-api-native-mcp-tools: done  # autonomous run 2026-07-17; orchestrator-verified + self-merged (PR #76; read_dataset JSON-coercion HIGH fixed)
  b4-verify-dataset-parity-against-the-legacy-orchestrator: done  # PR #77; BUILD-NOW gated green; credentialed run + sign-off DEFERRED (DW-B4-*)
  b5-port-the-external-refresh-assets: done  # PR #78; 3 refresh assets single-writer + AD-13 keep-last-good; UnicodeDecodeError HIGH fixed (independent review); Dagster injection DEFERRED (DW-B5-2)
  b6-port-the-seed-gaps-pipeline: done  # PR #79; 4 read-only gap suggesters, byte-identical seeds
  b7-extend-the-universal-sbom-intake: done  # PR #80; resolver + §4.10 SbomIntakeDataset + universe BOM + six-bucket; _REQ_RE extras HIGH fixed (independent review); DW-B7-1/2/3
  b8-basilisk-conda-native-vulnerability-ingestion: done  # PR #81; 2 Basilisk nodes (AD-2/AD-13) + tri-state fix_available + match-by-name; AD-14 rename ->_advisories (EXCLUDED len==3); Q7=Kedro-nodes; AD-13 _persist serialize-fail MED fixed (independent review); DW-B8-1/2/3
  b9-release-to-availability-velocity-columns: done  # PR #82; release_lag_hours/_qualifies on vcs_health (AD-3); first-avail=MIN repodata ts (never latest_conda_upload) + 90d gate; malformed-ts qualifies=False + typed-empty fixed (Edge Case Hunter)
  b10-migration-readiness-datasets-classification-node: done  # PR #83; conda-forge-bot-data status/ datasets (partitioned, zero-code-change) + 4-way readiness split; not-in-tracker=inferred; version_status.v2.json excluded; conda_noarch derived from subdirs; inferred-label test hardened (F1)
  epic-3-retrospective: optional

  # ---- Epic 4 / Wave C — Orchestration & Visualization ----
  epic-4: done  # Wave C complete 2026-07-18
  c1-integrate-kedro-dagster-for-scheduling-execution: done  # PR #84; kedro-dagster glue + dagster-dryrun gate (per-op timeouts retire the 1800s monolith, Phase-P admin-only, cadence schedules, profiles). ATTENDED live bring-up DEFERRED (DW-C1-1/-2). AD-1 kedro_mcp-in-glue + fragile _hook_ infix fixed (reviewers)
  c2-integrate-kedro-viz-expose-a-pixi-task: done  # PR #85; `pixi run viz` + offline viz-loadable smoke (load_data: 8 pipelines/40 nodes/114 datasets); AD-1 kedro_viz test-only
  epic-4-retrospective: optional

  # ---- Epic 5 / Wave D — Semantic Layer & Dashboards ----
  epic-5: done  # Wave D complete 2026-07-18 — the autonomous mandate's finish line
  d1-define-the-boring-semantic-layer-bsl-models: done  # PR #86; BSL metrics as pure Ibis->DuckDB (AD-4) + maintainer ⋈ first-class (AC-2) + bsl-metric-check (independent legacy-formula anchors, DW-B1-1 trap excluded); 3 coverage NITs applied
  d2-build-the-vizro-dashboard-port-the-28-clis-to-pages: done  # PR #87; BSL-driven Vizro app (AD-8) + live-confirmed-first pages + factory-status (AD-17 stamp); full 28-page inventory CIS-two-spine DEFERRED (DW-D2); S1 (no fabricated "None" status) + S2 (untyped-Parquet degrade) fixed
  d3-integrate-vizro-ai-expose-the-nl-interface-as-an-mcp-tool: done  # PR #88; query_vizro_ai MCP tool (AD-7-thin) + backend routed through repo model-backend env config (Q3, never a hardcoded endpoint); live LLM backend DEFERRED (DW-D3); scheme-only-URL false-configured receipt fixed (Reviewer-B)
  epic-5-retrospective: optional

  # ---- Epic 6 / Wave E — A2A, Lineage & Observability (no new named gate, D-8) ----
  epic-6: backlog
  e1-implement-the-a2a-communication-interfaces: backlog
  e2-integrate-openlineage-opentelemetry: backlog
  epic-6-retrospective: optional

  # ---- Epic 7 / Wave F — The DuckDB Singularity ----
  epic-7: backlog
  f1-complete-the-duckdb-consolidation-prove-the-cold-start-claim: backlog
  f2-implement-the-data-validation-hook-and-inline-pandera-contracts: backlog
  f3-implement-vector-similarity-search-rag-via-duckdb-vss: backlog
  f4-dependency-hygiene-node-unified-ci-policy-gate: backlog
  epic-7-retrospective: optional

  # ---- Epic 8 / Wave G — WASM Portability & Sensors ----
  epic-8: done  # Wave G complete 2026-07-18 (PRs #96/#97/#98)
  g1-compile-the-intelligence-layer-to-pyodide-duckdb-wasm: done  # PR #96; real DuckDB-WASM offline smoke, loopback-only gate
  g2-emit-parquet-artifacts-to-a-static-web-host: done  # PR #97; host-agnostic chunked-Parquet emitter + manifest, path-traversal guard; live publish DEFERRED (DW-G2)
  g3-implement-dagster-sensors-for-near-real-time-ingestion: done  # PR #98; 2 sensors → existing incremental jobs (AD-23/AD-5), dagster-free event source; live daemon DEFERRED (DW-G3)
  epic-8-retrospective: optional

  # ---- Epic 9 / Wave H — AI Software Factory & Karpathy Wiki ----
  epic-9: in-progress
  h1-scaffold-the-karpathy-wiki-folder-structure-and-agent-personas: done  # PR #99; factory/ package: single-owner wiki layout + AD-22 traversal guard, 5 personas + customization-layer resolution, offline storage resolver; MinIO server DEFERRED (DW-H1)
  h2-implement-agno-compilation-linting-and-qa-crews: done  # PR pending; factory/crews.py compile/lint/Q&A crews, offline-first, staleness propagation (AD-13/AD-22); agno/LLM + F3-vss retriever DEFERRED (DW-H2); independent review MUST-FIX x2 (inline-staleness laundering, crash-on-malformed) + SHOULD-FIX x1 fixed
  h3-integrate-la-suite-docs-rest-api-sync: done  # PR pending; factory/lasuite.py LaSuiteClient + WikiSyncer, content-digest idempotency (unchanged re-push = 0 remote calls), injected transport (no HTTP client in pkg — AC-2), AD-22-safe mapping sidecar; live Wagtail server + httpx opener DEFERRED (DW-H3)
  h4-orchestrate-crews-via-dagster: done  # PR pending; crew assets (compiled_wiki/wiki_lint_report) + wiki_compile/lint asset-jobs + weekly wiki_lint_schedule + new-raw-file wiki_raw_file_sensor, all on C1's single Dagster plane (AD-6/AD-23); dagster-free wiki_events.py (AD-1); dagster definitions validate green; live daemon DEFERRED (DW-H4)
  epic-9-retrospective: required  # CFE Rule-2 retro — effort closeout (Wave H touched recipes/-adjacent tooling)

# ============================================================================
# story_meta — loop/dev-auto consumption feed (additive; bmad-agent-po
# readers that only understand development_status can ignore this section).
# Fields per story:
#   spec_id      — frozen spec § 9 ID (primary key, tickets.toml D-2)
#   epic / wave  — epic number and spec wave letter
#   mode         — ATTENDED | DEV-AUTO | LOOP-S | LOOP-E (spec § 2.5)
#   verify_gate  — gate(s) the story must pass; "builds:" = the story creates
#                  that gate as a deliverable; "consumes:" = pre-existing gate
#   q_gate       — open question that must be drained BEFORE the story runs
#                  (§ 11 default already adopted per tickets.toml D-5)
#   depends_on   — story keys that must be done first (§ 14 edges)
#   notes        — execution flags (keystone budget raises, attended events,
#                  additive/not-parity-gated, etc.)
# ============================================================================
story_meta:
  0-1-generate-legacy-contextual-skill:
    spec_id: "0.1"
    epic: 1
    wave: "0"
    mode: ATTENDED
    verify_gate: "none (pre-harness; acceptance = queryable SKF skill artifact)"
    q_gate: null
    depends_on: []
    notes: >-
      First story of the effort. Wave-0 preconditions run alongside: one-time
      hooks approval, live bmad-groundtruth re-check, worktree symlink
      bootstrap, heaviest-story budget review (AD-18). Re-check conditional
      Phase T (trendshift Track A) at execution start (D-15).

  a1-scaffold-the-kedro-pixi-project-via-nebi:
    spec_id: A1
    epic: 2
    wave: A
    mode: DEV-AUTO
    verify_gate: "builds: kedro-test"
    q_gate: null
    depends_on: [0-1-generate-legacy-contextual-skill]
    notes: >-
      nebi scaffold; physical naming resolves in this story's spec (Spine
      Deferred). llms-full-check must pass after dependency changes
      (environment-deferred here — pixi unavailable in the planning session).

  a2-define-the-data-catalog-for-all-sources-outputs:
    spec_id: A2
    epic: 2
    wave: A
    mode: DEV-AUTO
    verify_gate: "builds: kedro-catalog-check (incl. AD-1 import-direction meta-test)"
    q_gate: null
    depends_on: [a1-scaffold-the-kedro-pixi-project-via-nebi]
    notes: "Per-host credential scoping; all 20 resolve_*_urls override points survive."

  a3-implement-incrementalparquetdataset-for-ttl-gating:
    spec_id: A3
    epic: 2
    wave: A
    mode: LOOP-S
    verify_gate: "consumes: kedro-test"
    q_gate: null
    depends_on: [a1-scaffold-the-kedro-pixi-project-via-nebi, a2-define-the-data-catalog-for-all-sources-outputs]
    notes: >-
      Designated FIRST loop-driven story and worktree smoke (§ 2.5); validates
      the symlink bootstrap and measures worktree env-materialization cost.

  b1-port-the-conda-side-backbone-phases-into-kedro-nodes:
    spec_id: B1
    epic: 3
    wave: B
    mode: LOOP-S
    verify_gate: "consumes: kedro-test; builds: parity-diff (begins, B1-B3)"
    q_gate: null
    depends_on: [a1-scaffold-the-kedro-pixi-project-via-nebi, a2-define-the-data-catalog-for-all-sources-outputs, a3-implement-incrementalparquetdataset-for-ttl-gating]
    notes: "KEYSTONE — pre-flight budget raise (AD-18). TEA atdd red-phase fixtures."

  b2-port-the-pypi-and-vulnerability-pipelines:
    spec_id: B2
    epic: 3
    wave: B
    mode: LOOP-S
    verify_gate: "consumes: kedro-test; builds: parity-diff (building)"
    q_gate: null
    depends_on: [b1-port-the-conda-side-backbone-phases-into-kedro-nodes]
    notes: "KEYSTONE — pre-flight budget raise (AD-18)."

  b3-re-expose-the-data-surface-as-kedro-api-native-mcp-tools:
    spec_id: B3
    epic: 3
    wave: B
    mode: LOOP-S
    verify_gate: "consumes: kedro-test; builds: parity-diff (build completes at B3)"
    q_gate: null
    depends_on: [b1-port-the-conda-side-backbone-phases-into-kedro-nodes, b2-port-the-pypi-and-vulnerability-pipelines]
    notes: "kedro-mcp never load-bearing (AD-1); MCP bodies passthrough-only (AD-7)."

  b4-verify-dataset-parity-against-the-legacy-orchestrator:
    spec_id: B4
    epic: 3
    wave: B
    mode: ATTENDED
    verify_gate: "consumes: parity-diff (fixture mode in-loop; credentialed full run at the event)"
    q_gate: "Q1 — parity tolerance (default adopted: exact row-count + value parity on v_actionable_packages-family views; benign diffs documented). Drained at the B4 event."
    depends_on: [b1-port-the-conda-side-backbone-phases-into-kedro-nodes, b2-port-the-pypi-and-vulnerability-pipelines, b3-re-expose-the-data-surface-as-kedro-api-native-mcp-tools]
    notes: >-
      Attended parity boundary event; credentialed runs attended-only (AD-11).
      Human sign-off gates legacy-orchestrator retirement (AD-19). Compares
      legacy-surface outputs only — B8/B9/B10 out of parity scope (AD-14).

  b5-port-the-external-refresh-assets:
    spec_id: B5
    epic: 3
    wave: B
    mode: LOOP-S
    verify_gate: "consumes: kedro-test (+ dagster-dryrun once C1 exists; schedule assertions as fixtures here)"
    q_gate: "Q6 — mapping-source consolidation (default adopted: consolidate on migrated Phase C). MUST be recorded BEFORE this story's mapping-asset work."
    depends_on: [b4-verify-dataset-parity-against-the-legacy-orchestrator]
    notes: "§ 14 position after B4; substance depends only on B1/B2 + Q6 (D-10)."

  b6-port-the-seed-gaps-pipeline:
    spec_id: B6
    epic: 3
    wave: B
    mode: LOOP-S
    verify_gate: "consumes: kedro-test (byte-identical-seed fixture + report-node fixtures)"
    q_gate: null
    depends_on: [b5-port-the-external-refresh-assets]
    notes: "Read-only report nodes (AD-15); mapping-gap stays in PyPI Intelligence pipeline."

  b7-extend-the-universal-sbom-intake:
    spec_id: B7
    epic: 3
    wave: B
    mode: LOOP-S
    verify_gate: "consumes: kedro-test (format fixtures, six-bucket fixture, NBSP fixture)"
    q_gate: null
    depends_on: [b6-port-the-seed-gaps-pipeline]
    notes: "cfe:* namespace + ?channel=conda-forge qualifier never stripped (AD-10)."

  b8-basilisk-conda-native-vulnerability-ingestion:
    spec_id: B8
    epic: 3
    wave: B
    mode: LOOP-S
    verify_gate: "consumes: kedro-test (three binding-constraint fixtures + offline-skip fixture)"
    q_gate: "Q7 — Basilisk landing point (default adopted: build once as Kedro nodes in Wave B). Recorded BEFORE implementation."
    depends_on: [b2-port-the-pypi-and-vulnerability-pipelines]
    notes: "ADDITIVE rider — NOT gated on B4 parity (AD-14)."

  b9-release-to-availability-velocity-columns:
    spec_id: B9
    epic: 3
    wave: B
    mode: LOOP-S
    verify_gate: "consumes: kedro-test (both failure-mode fixtures)"
    q_gate: null
    depends_on: [b2-port-the-pypi-and-vulnerability-pipelines]
    notes: "ADDITIVE — NOT parity-gated (AD-14); never latest_conda_upload."

  b10-migration-readiness-datasets-classification-node:
    spec_id: B10
    epic: 3
    wave: B
    mode: LOOP-S
    verify_gate: "consumes: kedro-test (zero-code-change partitioning fixture + inferred-label fixture)"
    q_gate: null
    depends_on: [b1-port-the-conda-side-backbone-phases-into-kedro-nodes, b2-port-the-pypi-and-vulnerability-pipelines]
    notes: "ADDITIVE — NOT parity-gated (AD-14)."

  c1-integrate-kedro-dagster-for-scheduling-execution:
    spec_id: C1
    epic: 4
    wave: C
    mode: ATTENDED
    verify_gate: "builds: dagster-dryrun"
    q_gate: "Q2 — Dagster footprint/acquisition health (default adopted: on-demand/scheduled local, no persistent daemon). Re-verified at wave start."
    depends_on: [b10-migration-readiness-datasets-classification-node]  # Epic 3 complete (all B stories done)
    notes: >-
      Attended bring-up boundary event (D-9); the dagster-dryrun gate it ships
      is loop-consumable thereafter. Phase P stays admin-config-only (AD-6).

  c2-integrate-kedro-viz-expose-a-pixi-task:
    spec_id: C2
    epic: 4
    wave: C
    mode: LOOP-E
    verify_gate: "consumes: dagster-dryrun + kedro-test"
    q_gate: null
    depends_on: [c1-integrate-kedro-dagster-for-scheduling-execution]
    notes: "Q2 drained at C1."

  d1-define-the-boring-semantic-layer-bsl-models:
    spec_id: D1
    epic: 5
    wave: D
    mode: LOOP-E
    verify_gate: "builds: bsl-metric-check (metric-parity fixtures vs legacy CLI outputs)"
    q_gate: null
    depends_on: [c2-integrate-kedro-viz-expose-a-pixi-task, b4-verify-dataset-parity-against-the-legacy-orchestrator]  # Epic 4 complete + canonical Parquet store
    notes: "Ibis → DuckDB only (AD-8/AD-4)."

  d2-build-the-vizro-dashboard-port-the-28-clis-to-pages:
    spec_id: D2
    epic: 5
    wave: D
    mode: DEV-AUTO
    verify_gate: "consumes: bsl-metric-check + kedro-test"
    q_gate: null
    depends_on: [d1-define-the-boring-semantic-layer-bsl-models]
    notes: >-
      PRECONDITION: CIS two-spine specs (DESIGN.md + EXPERIENCE.md) before
      frontend work (§ 2.4, D-11). Visual judgment → DEV-AUTO (§ 9 preamble).
      Agent-legibility bar NFR-8.

  d3-integrate-vizro-ai-expose-the-nl-interface-as-an-mcp-tool:
    spec_id: D3
    epic: 5
    wave: D
    mode: ATTENDED
    verify_gate: "consumes: bsl-metric-check (NL path verified at the attended event)"
    q_gate: "Q3 — Vizro-AI LLM backend (default adopted: repo model-backend routing; no hardcoded endpoint; no litellm; llama.cpp/ollama/mlx-lm in-env). Drained at the D3 event."
    depends_on: [d1-define-the-boring-semantic-layer-bsl-models, d2-build-the-vizro-dashboard-port-the-28-clis-to-pages]
    notes: "Attended backend boundary event."

  e1-implement-the-a2a-communication-interfaces:
    spec_id: E1
    epic: 6
    wave: E
    mode: LOOP-E
    verify_gate: "consumes: existing gates + payload round-trip fixture in kedro-test"
    q_gate: null
    depends_on: [b3-re-expose-the-data-surface-as-kedro-api-native-mcp-tools, d3-integrate-vizro-ai-expose-the-nl-interface-as-an-mcp-tool]  # MCP surface + Epic 5 complete
    notes: "A2A transport resolves in this story's spec (Spine Deferred), not a Q-gate. Wave E has no new named gate (D-8)."

  e2-integrate-openlineage-opentelemetry:
    spec_id: E2
    epic: 6
    wave: E
    mode: LOOP-E
    verify_gate: "consumes: existing gates + emitted-event/span fixtures in kedro-test"
    q_gate: null
    depends_on: [c1-integrate-kedro-dagster-for-scheduling-execution, e1-implement-the-a2a-communication-interfaces]
    notes: "Hooks declared in run config — every entry point inherits (AD-23)."

  f1-complete-the-duckdb-consolidation-prove-the-cold-start-claim:
    spec_id: F1
    epic: 7
    wave: F
    mode: ATTENDED
    verify_gate: "consumes: grep gate (no sqlite3 outside retired legacy tree) + kedro-test; benchmark evidence at the event; wave-boundary test-all"
    q_gate: null
    depends_on: [b4-verify-dataset-parity-against-the-legacy-orchestrator, e2-integrate-openlineage-opentelemetry]  # retirement decided + Epics 4-6 complete
    notes: >-
      KEYSTONE — pre-flight budget raise + dev_stall_grace_s raise (AD-18).
      Attended benchmark boundary event; pass threshold fixed in the story
      spec BEFORE the benchmark runs (SM-3); do not chase cold-start (SM-C1).

  f2-implement-the-data-validation-hook-and-inline-pandera-contracts:
    spec_id: F2
    epic: 7
    wave: F
    mode: LOOP-E
    verify_gate: "consumes: kedro-test (halt fixture + stub-validator fixture)"
    q_gate: null
    depends_on: [e1-implement-the-a2a-communication-interfaces, c1-integrate-kedro-dagster-for-scheduling-execution]
    notes: "GX capped 1.18.2; kedro-great-expectations/kedro-pandera plugins banned (AD-9)."

  f3-implement-vector-similarity-search-rag-via-duckdb-vss:
    spec_id: F3
    epic: 7
    wave: F
    mode: LOOP-E
    verify_gate: "consumes: kedro-test (ranked-results fixture)"
    q_gate: null
    depends_on: [f1-complete-the-duckdb-consolidation-prove-the-cold-start-claim]
    notes: "Embedding model + offline vss provisioning resolve in this story's spec (Spine Deferred; AD-13 tension must resolve)."

  f4-dependency-hygiene-node-unified-ci-policy-gate:
    spec_id: F4
    epic: 7
    wave: F
    mode: LOOP-S
    verify_gate: "consumes: kedro-test (schema fixtures + exit-code fixtures + not-applicable fixture)"
    q_gate: null
    depends_on: [b7-extend-the-universal-sbom-intake, f2-implement-the-data-validation-hook-and-inline-pandera-contracts]
    notes: >-
      LOOP-S per D-6 [ASSUMPTION] — 11th spec-approval slot (frozen exit-code
      flip + ComplianceReport single producer, AD-12); § 13.4 drivability map
      is the reconciliation authority. INVENTORY_MATCH_LEGACY_EXIT=1 one-release
      window. Schema matches pyforge-warden.md ComplianceReport.

  g1-compile-the-intelligence-layer-to-pyodide-duckdb-wasm:
    spec_id: G1
    epic: 8
    wave: G
    mode: LOOP-E
    verify_gate: "builds: wasm-smoke (Playwright headless load-and-query)"
    q_gate: null
    depends_on: [d2-build-the-vizro-dashboard-port-the-28-clis-to-pages, f1-complete-the-duckdb-consolidation-prove-the-cold-start-claim]
    notes: "CIS two-spine precondition applies to G1 frontend work (D-11)."

  g2-emit-parquet-artifacts-to-a-static-web-host:
    spec_id: G2
    epic: 8
    wave: G
    mode: ATTENDED
    verify_gate: "consumes: wasm-smoke (published artifact at the event; fixture-hosted in-loop)"
    q_gate: "Q4 — WASM artifact host (default adopted: GitHub Pages; host-agnostic emitter). Drained at the G2 event."
    depends_on: [g1-compile-the-intelligence-layer-to-pyodide-duckdb-wasm]
    notes: "Attended publish boundary event (D-9 pattern)."

  g3-implement-dagster-sensors-for-near-real-time-ingestion:
    spec_id: G3
    epic: 8
    wave: G
    mode: LOOP-E
    verify_gate: "consumes: dagster-dryrun (sensors enumerate) + simulated-event fixture in kedro-test"
    q_gate: "Q2 revisit condition only (daemon footprint — resolves here if sensors require it; not blocking)."
    depends_on: [c1-integrate-kedro-dagster-for-scheduling-execution, g2-emit-parquet-artifacts-to-a-static-web-host]
    notes: "Event-source choice (webhooks vs RSS) resolves in this story's spec (Spine Deferred)."

  h1-scaffold-the-karpathy-wiki-folder-structure-and-agent-personas:
    spec_id: H1
    epic: 9
    wave: H
    mode: LOOP-E
    verify_gate: "consumes: kedro-test (scaffold-layout test + persona-resolution test)"
    q_gate: null
    depends_on: [g3-implement-dagster-sensors-for-near-real-time-ingestion]  # Epic 8 complete (wave order)
    notes: "MinIO server provisioning resolved as this story's precondition (Spine Deferred). Factory layer writes only wiki/CMS (AD-22)."

  h2-implement-agno-compilation-linting-and-qa-crews:
    spec_id: H2
    epic: 9
    wave: H
    mode: DEV-AUTO
    verify_gate: "consumes: kedro-test (crews-on-fixture-wiki tests)"
    q_gate: null
    depends_on: [h1-scaffold-the-karpathy-wiki-folder-structure-and-agent-personas]
    notes: "Spec-explicit DEV-AUTO (crew design needs judgment). Staleness markers carried forward (AD-13/AD-22)."

  h3-integrate-la-suite-docs-rest-api-sync:
    spec_id: H3
    epic: 9
    wave: H
    mode: LOOP-E
    verify_gate: "consumes: kedro-test (mock-Wagtail round-trip fixture: push, update, idempotent re-push)"
    q_gate: null
    depends_on: [h1-scaffold-the-karpathy-wiki-folder-structure-and-agent-personas, h2-implement-agno-compilation-linting-and-qa-crews]
    notes: null

  h4-orchestrate-crews-via-dagster:
    spec_id: H4
    epic: 9
    wave: H
    mode: LOOP-E
    verify_gate: "consumes: dagster-dryrun (crew assets enumerate) + simulated-trigger fixture"
    q_gate: null
    depends_on: [h1-scaffold-the-karpathy-wiki-folder-structure-and-agent-personas, h2-implement-agno-compilation-linting-and-qa-crews, h3-integrate-la-suite-docs-rest-api-sync, c1-integrate-kedro-dagster-for-scheduling-execution]
    notes: >-
      Final story. After epic-9 closes, run the CFE Rule-2 retrospective
      (CLAUDE.md — effort closeout requirement, AD-18 execution seam).
```

  verified: 2026-07-30 — CLOSURE HOLDS, and the fix is the sibling placement, not a child.
    `admission.py:133` defines `_STORE_NAME = ".locks"` and `:131-132` documents it being
    "appended to the data root's name to make the sibling `<data_root>.locks` (the default)".
    `default_lock_root` at `:210` carries the same contract at `:225-226`: "the store is the
    data root's SIBLING -- ``<data_root>.locks``, not ``<data_root>/.locks`` (``DW-AD23-3``)".
    `:84-89` narrates the correction and confirms `PYFORGE_ATLAS_LOCK_ROOT` is REFUSED when it
    would place the store back inside the data tree.

---

## Appendix — process artifacts (not inlined)

PRD/architecture review, validation, rubric, and `.memlog` files — process
evidence rather than specs. Listed here with paths; read them in place.

| Artifact | Path | Bytes |
|---|---|---|
| validation-report.md | `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/prd-pyforge-atlas-2026-07-17/validation-report.md` | 7,463 |
| review-adversarial-general.md | `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/prd-pyforge-atlas-2026-07-17/review-adversarial-general.md` | 16,429 |
| review-rubric.md | `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/prd-pyforge-atlas-2026-07-17/review-rubric.md` | 14,981 |
| .memlog.md | `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/prd-pyforge-atlas-2026-07-17/.memlog.md` | 2,878 |
| reconcile-inputs.md | `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/architecture-pyforge-atlas-2026-07-17/reviews/reconcile-inputs.md` | 11,980 |
| review-adversarial-two-units.md | `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/architecture-pyforge-atlas-2026-07-17/reviews/review-adversarial-two-units.md` | 22,683 |
| review-rubric-walker.md | `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/architecture-pyforge-atlas-2026-07-17/reviews/review-rubric-walker.md` | 19,720 |
| review-version-verification.md | `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/architecture-pyforge-atlas-2026-07-17/reviews/review-version-verification.md` | 14,668 |
| .memlog.md | `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/architecture-pyforge-atlas-2026-07-17/.memlog.md` | 10,262 |
Also excluded: `forge-data/` (Skill-Forge outputs for the `conda_forge_atlas` contextual skill) under the implementation-artifacts dir.

  verified: 2026-09-02 — closed — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; cited paths 9/11 present (absent: the Tier-3 sprint status feed of pyforge-atlas, tests/test_admission.py); ledger status mapped to closed; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-FU-13-3 — 13.3 finalized on a spent follow-up-review budget (LOW) — DEFERRED

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-upstream-discovery-what-to-package-next/tickets/story-trending-candidates-operator-surface-plan.md`
  found_by: bmad-loop's own damping output, run `20260809-184330-203b`, 2026-08-10
  summary: the follow-up-review damping cap (`limits.max_followup_reviews = 2`) was spent with
    the story finalized (status `done`, verify green) while the review pass still recommended
    an independent follow-up. The work was committed by that run; this entry preserves the
    lingering recommendation for a deliberate later review.
  context: 13.3 ran to the ceiling on both axes — dev attempt 2/2 and review cycle 3/3 — and
    cleared on its LAST cycle rather than escalating, which is the same profile doctor's 6.8
    showed earlier the same night. A story that finishes with zero budget left is exactly the
    one an independent pass is worth spending on.
  promoted: 2026-08-10 — promoted from Tier-3 `implementation-artifacts/deferred-work.md`
    (id `DW-3` there) under the repo-wide `DW-FU-<story>` convention already used by doctor
    (`DW-FU-6-5`/`6-6`/`6-8`), marshal (`DW-FU-1-1`) and warden (`DW-FU-6-3`/`5-1`), and
    already cross-referenced from this ledger. A generic `DW-3` would collide with the next
    damped story. Tier-3 is gitignored, so an entry only there does not survive a clone —
    Marshal FR-175 / Story 4.13 (in flight now) exists to make this promotion an obligation of
    the story rather than archaeology someone performs later.
  severity: low
  status: open

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-14-2-1: get_widget() and get_view() both raise a bare, unwrapped KeyError with a confusing repr-quoted message on lookup failure
- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-atlas-query-dashboards-hand-someone-a-link-views/tickets/story-pluggable-widget-registry-plan.md`
  summary: `views/widgets.py::get_widget` raises a bare `KeyError(f"unknown widget type {name!r}; known widget types: ...")`, which `KeyError.__str__` re-wraps in an extra layer of quotes on display, and which propagates uncaught with no domain-specific exception type even though the same module tree already has one precedent for that (`cli_bridge.py`'s `CfAtlasDbUnavailableError`).
  evidence: Flagged independently by both the Blind Hunter (message-quoting confusion) and the Edge Case Hunter (missing domain wrapper) reviewing Story 14.2's diff (2026-08-14). Not patched in that story because `get_widget` deliberately mirrors `views/registry.py::get_view`'s identical, already-shipped Story 14.1 pattern (`raise KeyError(f"unknown static view {name!r}; known views: ...")`) — fixing only the newer function would make the two nearly-identical lookup helpers inconsistent with each other. If ever addressed, both should change together in the same pass.
  status: closed
  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (id `DW-FU-14-2` there) during the pre-shutdown deferred-work audit.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/projects/pyforge-atlas/implementation-artifacts/spec-13-2-pluggable-widget-registry-cap-3.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-09-09 — **MOOT PENDING atlas Story 25.1.** Re-read against live code at `fe4025ea90`: the claim still holds exactly as written (`views/widgets.py::get_widget` and `views/registry.py::get_view` both raise a bare `KeyError`), but the operator decision batch § 2.3 **C1** RETIRES the whole `pyforge/atlas/views/` package and `tests/unit/views/` — the two functions this entry indicts are deleted by Story 25.1, so the entry closes with the module rather than being fixed. Do NOT spend a story on the paired-KeyError cleanup. Re-check after 25.1 lands and close citing it.

  verified: 2026-09-10 — **closed** (atlas Story 25.1): `views/` and `tests/unit/views/` deleted; entry closes with the module, not a fix.

### DW-14-3-1: tests/dashboard/test_dashboard_e2e.py's Playwright navigation races the Dash dev server's startup, reliably failing with net::ERR_CONNECTION_REFUSED
- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-atlas-query-dashboards-hand-someone-a-link-views/tickets/story-bokeh-websocket-interactivity-plan.md`
  summary: `test_dashboard_e2e_navigation_and_rendering`'s `page.goto(dashboard_server)` fires before the Dash dev server thread has finished binding its port, so the test reliably fails with `playwright._impl._errors.Error: Page.goto: net::ERR_CONNECTION_REFUSED` — pre-existing in `tests/dashboard/` (Story D2's Vizro/Dash module), surfaced incidentally while verifying this story's `kedro-test` acceptance criterion, and explicitly out of this story's scope to fix (Story 14.3's Boundaries & Constraints forbid touching `dashboard/`).
  evidence: Reproduced consistently across 5+ consecutive runs, including with every one of this story's changes fully `git stash`-ed out (i.e. against the exact commit Story 14.3's implementation subagent finished on, before any review-pass patch) — the failure is identical with or without this story's diff. The captured teardown output shows `"Dash is running on http://127.0.0.1:<port>/"` logged AFTER the navigation attempt already failed, confirming a startup-order race, not a port/config mismatch. Confirmed unrelated to this story's dependency changes: the `pixi.lock` diff this story produces touches only `pyforge-atlas`'s own `conda_source` metadata (host-package platform-variant list reordering caused by the new `tornado`/`starlette` run-deps) — zero version changes to `dash`/`flask`/`werkzeug`/`playwright` anywhere in the lock diff. Likely fix: the test needs to poll for server readiness (e.g. retry-connect or hit a health endpoint) before calling `page.goto`, rather than assuming the server thread is already accepting connections immediately after being started — a `dashboard/`-scoped fix, not a `views/` one.
  status: resolved
  resolution: 2026-11-29 — already fixed: the dashboard e2e fixture waits until the port is bound. (deferral burn-down, Story 56.1)
  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (id `DW-FU-14-3` there) during the pre-shutdown deferred-work audit.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/2 present (absent: _bmad-output/projects/pyforge-atlas/implementation-artifacts/spec-13-3-bokeh-websocket-interactivity-cap-2.md, tests/dashboard/); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-14-3-2: Bokeh 3.9.2's `patch_curdoc()` context manager has no exception safety — a callback that raises corrupts `curdoc()` for the rest of the pytest process
- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-atlas-query-dashboards-hand-someone-a-link-views/tickets/story-bokeh-websocket-interactivity-plan.md`
  summary: `bokeh/io/doc.py::patch_curdoc` pushes a `weakref.ref(doc)` onto the module-global `_PATCHED_CURDOCS` list, `yield`s with no `try/finally`, then pops — so any callback invoked while curdoc is patched that raises leaves the stale weakref on the stack permanently; once that `Document` is later garbage-collected, every subsequent `curdoc()` call in the SAME process raises `RuntimeError: Patched curdoc has been previously destroyed`, corrupting unrelated later tests.
  evidence: Reproduced directly while attempting to close a review-pass-2 finding (the "propagates on any later re-query" docstring claim was untested): a test that set a live session's maintainer `TextInput.value` after deleting the backing `conda_forge_atlas.db` (to assert `CfAtlasDbUnavailableError` propagates out of the `on_change` callback) reliably poisoned the process — `tests/views/test_widgets.py::test_get_widget_grid_static_renderer_produces_a_valid_static_fragment` (and, nondeterministically, several `tests/views/test_render.py` tests) started failing with `RuntimeError: Patched curdoc has been previously destroyed` from `bokeh/io/doc.py:59`, reproducibly across 5/5 runs with the offending test present and 0/5 without it (and 3/3 clean on the unpatched pre-review commit). Root-caused by reading `bokeh/io/doc.py`: `patch_curdoc()` is a bare `@contextmanager` — `_PATCHED_CURDOCS.append(weakref.ref(doc)); del doc; yield; _PATCHED_CURDOCS.pop()` — with no `try/finally`, so an exception during `yield` skips the `pop()` forever. The offending test was reverted rather than kept — this story's own `_grid_websocket_renderer`/`_on_maintainer_change` code has no try/except and does propagate the error correctly by direct code inspection; only the TEST's mechanism was unsafe, not the shipped code. This is a genuine upstream Bokeh hazard, not this story's problem to fix (Bokeh internals, not `pyforge` code), but load-bearing knowledge for whoever next tests a live-session error path in this package: raising inside a live `on_change` callback will poison the rest of the test process.
  status: closed
  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (id `DW-FU-14-3-2` there) during the pre-shutdown deferred-work audit.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/2 present (absent: _bmad-output/projects/pyforge-atlas/implementation-artifacts/spec-13-3-bokeh-websocket-interactivity-cap-2.md, tests/views/test_render.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-09-09 — **MOOT PENDING atlas Story 25.1, with one piece worth keeping.** The Bokeh `patch_curdoc()` exception-unsafety is a genuine upstream hazard and the analysis is sound, but its stated audience — "whoever next tests a live-session error path in this package" — disappears when § 2.3 **C1** retires `pyforge/atlas/views/` and its tests (Story 25.1); there is no other live-Bokeh-session test surface in the estate. Closes with the module. The upstream fact itself (raising inside a live `on_change` callback poisons `curdoc()` for the rest of the process) is preserved here as the record, in case Bokeh ever returns to this estate.

  verified: 2026-09-10 — **closed** (atlas Story 25.1): live-Bokeh test surface removed with `views/`; upstream hazard preserved in this ledger entry only.

### DW-A1-6: The registered `[verify]` command `pixi run --frozen -e pyforge-atlas kedro-test` cannot run until the workstation re-lo
- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-wave-a-nebi-scaffold-catalog/tickets/story-scaffold-the-kedro-pixi-project-via-nebi-plan.md`
  summary: The registered `[verify]` command `pixi run --frozen -e pyforge-atlas kedro-test` cannot run until the workstation re-lock lands pixi.lock entries for the pyforge-atlas env — until then EVERY bmad-loop story (including pyforge-warden ones) fails at the verify step.
  evidence: `pixi.lock` has zero `pyforge-atlas` occurrences; `--frozen` cannot materialize an env absent from the lock; container re-lock is blocked by the stubbed `build_artifacts` channel (bmad-ui/bmad-dashboard co-solve — see Story A1 Dev Agent Record). Workstation re-lock is the recorded precondition; do not weaken the gate (NFR-12).

  status: resolved
  resolution: 2026-11-29 — already fixed: pixi.lock has the pyforge-atlas environment and kedro-test is a task (deferral burn-down, Story 56.1)

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (previously un-headed / no id there, bmad-agent-dev step-04 defer append) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-A1-7: `.bmad-loop/policy.toml [scm] worktree_seed` still lists only pyforge-warden's implementation-artifacts path — an atlas 
- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-wave-a-nebi-scaffold-catalog/tickets/story-scaffold-the-kedro-pixi-project-via-nebi-plan.md`
  summary: `.bmad-loop/policy.toml [scm] worktree_seed` still lists only pyforge-warden's implementation-artifacts path — an atlas loop story's worktree (first: A3) would reproduce the documented missing-artifacts-dir crash until the seed adds `_bmad-output/projects/pyforge-atlas/implementation-artifacts`.
  evidence: policy.toml's `worktree_seed`, which lists warden's implementation-artifacts folder and the active-project marker, with the adjacent comment citing crash run 20260712-164312; A3 is the designated first loop story (sprint story_meta). A1's scope note: "the worktree bootstrap is A3's to validate, not A1's" (AD-18).

  status: closed
  resolution: 2026-11-29 — obsolete: .bmad-loop/policy.toml is gone. (deferral burn-down, Story 56.1)

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (previously un-headed / no id there, bmad-agent-dev step-04 defer append) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; cited paths 0/1 present (absent: _bmad-output/projects/pyforge-atlas/implementation-artifacts); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-A1-8: `[verify].commands` is a flat list — every loop story in either package now materializes BOTH the pyforge-warden and pyf
- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-wave-a-nebi-scaffold-catalog/tickets/story-scaffold-the-kedro-pixi-project-via-nebi-plan.md`
  summary: `[verify].commands` is a flat list — every loop story in either package now materializes BOTH the pyforge-warden and pyforge-atlas envs and runs both suites; a red test in one package blocks the other package's loop, and A3's worktree env-materialization cost measurement will include warden's env. Consider per-project/conditional gating when A3 measures.
  evidence: `.bmad-loop/policy.toml [verify]` runs all commands after every story review; both `pixi run --frozen -e pyforge-warden pyforge-warden-test` and `pixi run --frozen -e pyforge-atlas kedro-test` are now unconditionally listed.

  status: closed
  resolution: 2026-11-29 — obsolete: verify commands are per-project in marshal-policy.toml. (deferral burn-down, Story 56.1)

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (previously un-headed / no id there, bmad-agent-dev step-04 defer append) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-A1-9: kedro-test import provenance is mixed in the lean env — smokes import the INSTALLED conda build of pyforge-atlas while `
- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-wave-a-nebi-scaffold-catalog/tickets/story-scaffold-the-kedro-pixi-project-via-nebi-plan.md`
  summary: kedro-test import provenance is mixed in the lean env — smokes import the INSTALLED conda build of pyforge-atlas while `bootstrap_project()` injects the source tree; if a frozen run ever serves a stale built package for a changed source tree, the gate could go green on old code. Verify pixi-build path-dep rebuild semantics under `--frozen` when the lean env first materializes (A3).
  evidence: `tests/test_import_smoke.py` imports `pyforge.atlas` before `bootstrap_project(MEMBER_DIR)` prepends `MEMBER_DIR/src` to sys.path; pixi-build rebuild-on-change behavior under `--frozen` is undocumented for sibling path deps (same ambiguity the warden policy comment records).

  status: resolved
  resolution: 2026-11-29 — already fixed: the atlas test tasks set PYTHONPATH to the live source tree (deferral burn-down, Story 56.1)

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (previously un-headed / no id there, bmad-agent-dev step-04 defer append) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; cited paths 0/1 present (absent: tests/test_import_smoke.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-A2-1: Dynamic per-host JFrog credential attachment does NOT exist — credential references are static per-entry catalog config,
- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-wave-a-nebi-scaffold-catalog/tickets/story-define-the-data-catalog-for-all-sources-outputs-plan.md`
  summary: Dynamic per-host JFrog credential attachment does NOT exist — credential references are static per-entry catalog config, and overriding a `*_BASE_URL` to an Artifactory mirror yields UNauthenticated requests until `credentials: jfrog` is hand-added to each mirrored entry. The dynamic attachment mechanism (attach the jfrog key iff the entry's resolved hostname suffix-matches an Artifactory host) is assigned to **Story B5** (external-refresh assets / enterprise store routing). Owner rationale per spine AD-2: credentials are catalog/dataset-level per-host config, not a global hook — so the mechanism belongs with the first story that lands a JFrog-routable dataset surface (B5), not a generic A3 hook. The member README was rewritten in the review pass to describe the static reality and name this OPEN item.
  evidence: member README § 3 claimed, until then, that jfrog attaches to "datasets whose endpoint-base actually resolves to an Artifactory host" — no code implements that; `tests/catalog/test_credential_scoping.py` enforces the static allowlist + suffix-matched hostnames (the guard the future mechanism must satisfy).

  status: resolved
  resolution: 2026-11-29 — duplicate of DW-B5-3: the JFrog attachment still has no live surface on DW-B5-3 (deferral burn-down, Story 56.1)

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (previously un-headed / no id there, bmad-agent-dev step-04 defer append) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; cited paths 0/1 present (absent: tests/catalog/test_credential_scoping.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-A3-1: No epoch-seconds-vs-milliseconds magnitude guard on the `fetched_at` stamp/read in `IncrementalParquetDataset`. If a fut
- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-wave-a-nebi-scaffold-catalog/tickets/story-implement-incrementalparquetdataset-for-ttl-gati-plan.md` (review-pass P10, 2026-07-17)
  summary: No epoch-seconds-vs-milliseconds magnitude guard on the `fetched_at` stamp/read in `IncrementalParquetDataset`. If a future producer ever wrote ms-epoch timestamps, `stale_mask` (`fetched_at < now - ttl_seconds`, both in seconds) would silently treat every ms row as far-future-fresh. Deferred as SPECULATIVE — no ms producer exists today; the B1 node contract owns the `fetched_at` unit (Spine timestamp convention = epoch SECONDS). Revisit iff a node is authored that could emit ms.
  evidence: `stale_mask`/`save` operate purely in `int(time.time())` seconds; there is no order-of-magnitude assertion. No B-wave node yet writes these datasets (B1 is the first). Simplicity First — a guard now would be dead code.

  status: resolved
  resolution: 2026-11-29 — already fixed: millisecond epoch values are normalised at the dataset boundary. (deferral burn-down, Story 56.1)

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (previously un-headed / no id there, bmad-agent-dev step-04 defer append) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-A3-2: `IncrementalParquetDataset` reaches into the composed dataset's PRIVATE internals — `self._inner._describe()` and `self
- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-wave-a-nebi-scaffold-catalog/tickets/story-implement-incrementalparquetdataset-for-ttl-gati-plan.md` (review-pass P11, 2026-07-17)
  summary: `IncrementalParquetDataset` reaches into the composed dataset's PRIVATE internals — `self._inner._describe()` and `self._inner._exists()` — which are not part of the kedro_datasets public API and could break on a `kedro_datasets` bump. Deferred: verified against **kedro_datasets 9.5.0** (the in-env version); both methods present with the used signatures. Revisit on the next `kedro_datasets` version bump (add a compatibility check or switch to a public accessor if one lands).
  evidence: `incremental_parquet.py` `_describe`/`_exists` delegate to `self._inner._describe()` / `self._inner._exists()`; kedro_datasets exposes no documented public equivalent for the composed-dataset describe/exists at 9.5.0.

  status: resolved
  resolution: 2026-11-29 — already fixed: _inner_exists prefers the public exists() (deferral burn-down, Story 56.1)

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (previously un-headed / no id there, bmad-agent-dev step-04 defer append) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-A3-3: One-tick TTL boundary parity is UNVERIFIED against the legacy gate. Legacy `atlas_phase` treated a row as stale when `ag
- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-wave-a-nebi-scaffold-catalog/tickets/story-implement-incrementalparquetdataset-for-ttl-gati-plan.md`
  summary: One-tick TTL boundary parity is UNVERIFIED against the legacy gate. Legacy `atlas_phase` treated a row as stale when `age >= ttl` (stale at EXACTLY ttl); the new `stale_mask` uses `fetched_at < now - ttl_seconds`, i.e. a row stamped exactly `now - ttl` is FRESH (the current unit test pins boundary=fresh). Whether the off-by-one-tick difference matters is a B1 verification item — B1 (first phase-port that writes these datasets) should confirm the intended edge against legacy parity evidence and adjust the comparison (`<=` vs `<`) if parity requires it.
  evidence: `test_stale_mask_gates_old_stale_recent_fresh` asserts `now - ttl` → fresh; `_TTL_GATED` semantics in conda-forge-expert's pipeline (its `write-paths-and-checkpoints.md`) gate on `>= ttl`. Non-blocking for A3 (the dataset owns a self-consistent, tested boundary); flagged so B1 makes the parity call deliberately.

  status: resolved
  resolution: 2026-11-29 — already fixed: stale_mask keeps the strict less-than from the legacy SQL (deferral burn-down, Story 56.1)

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (previously un-headed / no id there, bmad-agent-dev step-04 defer append) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-10-4-1: A future pandera `Column(str)` contract registered in `DEFAULT_CONTRACTS` (`validation.py`) will spuriously halt on a le
- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-post-audit-remediation-round-3-findings/tickets/story-preserve-null-identity-under-pandas-3-0-plan.md`
  summary: A future pandera `Column(str)` contract registered in `DEFAULT_CONTRACTS` (`validation.py`) will spuriously halt on a legitimately EMPTY, naturally-`object`-dtype DataFrame — pandera dtype-checks an empty column's literal declared dtype (no values to infer from), and it always expects `string[pyarrow]` there, independent of this package's `future.infer_string` pin.
  evidence: reproduced directly in this worktree's pinned pandas 3.0.3 / pandera env — `PYPI_SCHEMA.validate(pd.DataFrame({"name": pd.Series([], dtype=str)}))` raises `WRONG_DATATYPE: expected string[pyarrow], got object` under the pin, while an identically-constructed NON-empty frame (`pd.DataFrame({"name": ["numpy"]})`, also `object` dtype) validates fine. Confirmed independently by both the Blind Hunter and Edge Case Hunter review passes on this story's diff. Dormant today only because `DEFAULT_CONTRACTS` ships empty; the first real `Column(str)` contract that can see an empty result set will hit this.

  status: resolved
  resolution: 2026-11-29 — fixed: `string_column()` (`validation.py:76-93`) declares no dtype and checks every non-null value is a str, so object, str and string[pyarrow] columns pass, empty or filled, and ints fail; `tests/unit/validation/test_validation_hook.py::test_a_string_column_contract_*`. (deferral burn-down, Story 56.2)

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (previously un-headed / no id there, bmad-agent-dev step-04 defer append) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/implementation-artifacts/spec-10-4-preserve-null-identity-under-pandas-3-0.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-10-4-2: `pyforge.atlas/__init__.py`'s `future.infer_string` pin is process-wide mutable pandas state, not scoped to this package
- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-post-audit-remediation-round-3-findings/tickets/story-preserve-null-identity-under-pandas-3-0-plan.md`
  summary: `pyforge.atlas/__init__.py`'s `future.infer_string` pin is process-wide mutable pandas state, not scoped to this package — any OTHER package sharing the same Python process (e.g. a future shared Dagster/MCP deployment importing multiple `pyforge-*` packages together) inherits the pin the moment `pyforge.atlas` is imported first, with no opt-out; conversely, if some OTHER package's own DataFrame construction runs before `pyforge.atlas` is ever imported in that process, it is NOT covered by the pin.
  evidence: `pd.set_option` mutates global `pandas.options` state with no per-caller scoping; verified the `pyforge-atlas` `kedro-test` task only collects `src/shared/packages/pyforge-atlas/tests` today so this is not currently exercised, but it is a real cross-package coupling risk for the monorepo's future shared-process deployments. Flagged by the Blind Hunter and Edge Case Hunter review passes on this story's diff; worth a scoped (`pd.option_context`) redesign in a future consistency pass if/when `pyforge-*` packages start sharing a process.

  status: open

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (previously un-headed / no id there, bmad-agent-dev step-04 defer append) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 1/2 present (absent: _bmad-output/implementation-artifacts/spec-10-4-preserve-null-identity-under-pandas-3-0.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-10-4-3: `ci_red`'s business logic is duplicated as raw SQL outside the declared-once `semantic/metrics.py` definition — `wasm/in
- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-post-audit-remediation-round-3-findings/tickets/story-preserve-null-identity-under-pandas-3-0-plan.md`
  summary: `ci_red`'s business logic is duplicated as raw SQL outside the declared-once `semantic/metrics.py` definition — `wasm/index.html` projects `(ci_status IN ('failure','error')) AS ci_red` and `tests/publish/test_emit_range.py` re-encodes it as a `FILTER (WHERE ...)` — and the AUD-ATLAS-012 NULL-coalesce (`.fill_null(False)`) now exists only in the metrics.py copy, so the surfaces agree on a NULL `ci_status` only through downstream accidents.
  evidence: `semantic/metrics.py`'s module discipline (AD-8) says business logic "is declared ONCE here"; the WASM projected column yields SQL NULL for a NULL `ci_status` (rendered not-red only because the row renderer checks `=== true || === 1`), and the publish test's raw FILTER relies on SQL's NULL-excludes behavior. No behavioral divergence today, but the next consumer of the projected `ci_red` column (or an edit to the WASM row-rendering) silently inherits the un-coalesced semantics. Found by the Blind Hunter review pass on story 10-4's diff (2026-07-28, review pass 2).

  status: resolved
  resolution: 2026-11-29 — fixed: `wasm/index.html:77` projects `COALESCE(ci_status IN ('failure','error'), false) AS ci_red`; `tests/unit/test_wasm_index_sql.py::test_the_page_projects_a_null_ci_status_as_not_red` runs the page's SQL in DuckDB. (deferral burn-down, Story 56.2)

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (previously un-headed / no id there, bmad-agent-dev step-04 defer append) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/2 present (absent: _bmad-output/implementation-artifacts/spec-10-4-preserve-null-identity-under-pandas-3-0.md, tests/publish/test_emit_range.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-10-5-1: The dashboard's per-page AD-17 provenance is resolved once at `build_dashboard()` time while each page's grid data is a 
- source_spec: `_bmad-output/implementation-artifacts/spec-10-5-stamp-advisory-data-with-its-build-provenance-2.md`
  summary: The dashboard's per-page AD-17 provenance is resolved once at `build_dashboard()` time while each page's grid data is a lazily-registered `data_manager` loader re-invoked per render — in a long-running server, the Card's stated provenance can drift out of sync with the (independently, live-reloaded) grid data it describes.
  evidence: `dashboard/app.py::build_dashboard` calls `_provenance.resolve_for_file(...)` synchronously before constructing the page list, while `_data_page`'s `loader` closure genuinely re-reads the backing Parquet on each `data_manager` invocation. This mirrors the SAME pre-existing pattern `factory-status`'s own `build_stamp` already uses (out of scope to change per this story's Never boundary) — this story's own prior (reverted) attempt already triaged the identical finding as `[low][defer]` ("pre-existing, extended by this story"). Independently re-surfaced by both Blind Hunter and Edge Case Hunter on review pass 2.

  status: open

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (previously un-headed / no id there, bmad-agent-dev step-04 defer append) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/implementation-artifacts/spec-10-5-stamp-advisory-data-with-its-build-provenance-2.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-10-5-2: `provenance.py`'s `resolve_for_catalog_dataset` reaches into kedro's underscore-prefixed `_describe()` (`"filepath"`, `"
- source_spec: `_bmad-output/implementation-artifacts/spec-10-5-stamp-advisory-data-with-its-build-provenance-2.md`
  summary: `provenance.py`'s `resolve_for_catalog_dataset` reaches into kedro's underscore-prefixed `_describe()` (`"filepath"`, `"fetched_at_column"`) with no fallback if a future `kedro_datasets`/`IncrementalParquetDataset` change restructures that dict, and does not isolate provenance-dispatch failures from an already-successful `catalog.load(name)` — a `_describe()` KeyError or similar would crash the whole `read_dataset` call even though the data load itself succeeded.
  evidence: `_describe()` is a protected, non-semver-guaranteed introspection hook on third-party dataset classes; verified stable under the currently-installed `kedro_datasets` version but with no defensive fallback. Flagged by the Blind Hunter review pass on story 10-5's diff (2026-07-28, review pass 2).

  status: resolved
  resolution: 2026-11-29 — already fixed: load_with_provenance degrades a resolution failure to unavailable (deferral burn-down, Story 56.1)

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (previously un-headed / no id there, bmad-agent-dev step-04 defer append) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/implementation-artifacts/spec-10-5-stamp-advisory-data-with-its-build-provenance-2.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-10-5-3: `resolve_for_catalog_dataset`'s `ParquetDataset` branch uses `dataset._describe()["filepath"]` unconditionally, which fo
- source_spec: `_bmad-output/implementation-artifacts/spec-10-5-stamp-advisory-data-with-its-build-provenance-2.md`
  summary: `resolve_for_catalog_dataset`'s `ParquetDataset` branch uses `dataset._describe()["filepath"]` unconditionally, which for a Kedro-versioned dataset (`versioned: true`) is the un-versioned base path, not the actually-loaded version's file — the reported mtime could describe the wrong file. No current `catalog.yml` entry sets `versioned: true` on a `pandas.ParquetDataset`, so this is latent.
  evidence: Flagged by the Edge Case Hunter review pass on story 10-5's diff (2026-07-28, review pass 2); not reproducible against the live catalog today.

  status: resolved
  resolution: 2026-11-29 — fixed: a versioned parquet dataset has no local file provenance (`provenance.py:268`); `tests/unit/mcp/test_read_surface.py::test_resolve_for_catalog_dataset_versioned_parquet_has_no_local_file_provenance`. (deferral burn-down, Story 56.2)

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (previously un-headed / no id there, bmad-agent-dev step-04 defer append) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/implementation-artifacts/spec-10-5-stamp-advisory-data-with-its-build-provenance-2.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-10-5-4: The dashboard's `_provenance_line` never renders `ProvenanceInfo.build_stamp_newest`, so a future dashboard page wired t
- source_spec: `_bmad-output/implementation-artifacts/spec-10-5-stamp-advisory-data-with-its-build-provenance-2.md`
  summary: The dashboard's `_provenance_line` never renders `ProvenanceInfo.build_stamp_newest`, so a future dashboard page wired to a `row-fetched-at`-kind dataset (none exist today — all 3 grounded/bsl-shell pages resolve via `resolve_for_file`, never `resolve_for_catalog_dataset`) would silently drop the "newest recorded" half of its provenance range from the rendered Card.
  evidence: `app.py::_provenance_line` only formats `provenance.build_stamp`; confirmed no dashboard page currently reaches the `row-fetched-at` kind. Independently flagged by both Blind Hunter and Edge Case Hunter on review pass 2.

  status: resolved
  resolution: 2026-11-29 — fixed: the dashboard stamp line shows oldest .. newest when both exist (`dashboard/app.py:600-609`); `tests/unit/test_dashboard_app.py::test_provenance_line_shows_the_whole_stamp_range_when_the_newest_is_recorded`. (deferral burn-down, Story 56.2)

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (previously un-headed / no id there, bmad-agent-dev step-04 defer append) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/implementation-artifacts/spec-10-5-stamp-advisory-data-with-its-build-provenance-2.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-10-5-5: `resolve_for_catalog_dataset`'s kind dispatch covers 61 of the catalog's 86 entries; 8 of the remaining 25 (7 `json.JSON
- source_spec: `_bmad-output/implementation-artifacts/spec-10-5-stamp-advisory-data-with-its-build-provenance-2.md`
  summary: `resolve_for_catalog_dataset`'s kind dispatch covers 61 of the catalog's 86 entries; 8 of the remaining 25 (7 `json.JSONDataset` + 1 `yaml.YAMLDataset`) expose a `filepath` + `protocol` pair in `_describe()` that is byte-identical in shape to what the existing `ParquetDataset` branch already consumes, so genuine file-mtime provenance is available for them and is reported as `unavailable` instead.
  evidence: live type census of `conf/base/catalog.yml` — 24 `api.APIDataset`, 22 `pandas.ParquetDataset`, 15 `IncrementalParquetDataset`, 7 `json.JSONDataset`, 5 `MigrationCategoryDataset`, 1 `yaml.YAMLDataset`, 1 `partitions.PartitionedDataset`, 10 other custom types; `JSONDataset(filepath=...)._describe()` returns `{'filepath': PurePosixPath(...), 'protocol': 'file', 'save_args': ..., 'version': None}`. NOT a defect against the frozen contract — the intent-contract's I/O matrix explicitly specifies `json.JSONDataset` -> `unavailable` — so this is a coverage EXTENSION for a later pass, not a deviation. Flagged by the Blind Hunter review pass on story 10-5's diff (2026-07-29, review pass 4).

  status: open

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (previously un-headed / no id there, bmad-agent-dev step-04 defer append) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/implementation-artifacts/spec-10-5-stamp-advisory-data-with-its-build-provenance-2.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-10-5-6: Three catalog entries (`AnacondaDownloadsDataset`, `GitHubRequestDataset`, `PyPIJsonRequestDataset`) perform a real live
- source_spec: `_bmad-output/implementation-artifacts/spec-10-5-stamp-advisory-data-with-its-build-provenance-2.md`
  summary: Three catalog entries (`AnacondaDownloadsDataset`, `GitHubRequestDataset`, `PyPIJsonRequestDataset`) perform a real live HTTP fetch on read but report `provenance_kind="unavailable"`, because they COMPOSE `kedro_datasets.api.APIDataset` rather than subclass it, so the `isinstance(dataset, APIDataset)` live-fetch branch never matches — the one case where "now" is provably correct provenance by this module's own rule.
  evidence: `src/pyforge/atlas/datasets/request_datasets.py` — `_RequestParameterizedAPIDataset(AbstractDataset)` holds `self._inner` (an `APIDataset`) and its `load()` is `self.scheduler.acquire(); return self._inner.load()`. The module already recognises this exact compose-not-subclass shape for `IncrementalParquetDataset` (which likewise composes `ParquetDataset`); the reasoning was simply not carried to the API branch. Contract-valid today (C4 makes `unavailable` + a reason a REQUIRED valid response), so this is a coverage EXTENSION, not a deviation. Flagged by the Blind Hunter review pass on story 10-5's diff (2026-07-29, review pass 4).

  status: resolved
  resolution: 2026-11-29 — fixed: a request dataset composing an API dataset is a live fetch (`provenance.py:310-312`); `tests/unit/mcp/test_read_surface.py::test_resolve_for_catalog_dataset_request_dataset_composing_an_api_dataset_is_a_live_fetch`. (deferral burn-down, Story 56.2)

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (previously un-headed / no id there, bmad-agent-dev step-04 defer append) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/2 present (absent: _bmad-output/implementation-artifacts/spec-10-5-stamp-advisory-data-with-its-build-provenance-2.md, src/pyforge/atlas/datasets/request_datasets.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-10-5-7: The dashboard and the MCP read surface resolve the SAME logical dataset's backing file through two independent path mech
- source_spec: `_bmad-output/implementation-artifacts/spec-10-5-stamp-advisory-data-with-its-build-provenance-2.md`
  summary: The dashboard and the MCP read surface resolve the SAME logical dataset's backing file through two independent path mechanisms — the dashboard via `dashboard/data.py`'s hand-maintained relpath constants anchored on `default_data_root()` (which walks up to `.git`), the MCP surface via the catalog's bare relative `filepath:` (resolved against the process CWD) — so the two surfaces can stamp different files, or one can report a real mtime while the other reports "backing file not found".
  evidence: `dashboard/data.py:27` already labels its constants a hand-maintained MIRROR of the catalog `filepath`s, and `default_data_root()`'s own docstring records the CWD-relative catalog default (review-pass P9); `conf/base/catalog.yml:157` declares `filepath: data/primary/core_feedstock_health/core_feedstock_health.parquet` with no `${globals:...}` templating. Each surface is INTERNALLY consistent (each stamps the same file it loads), so nothing is wrong today when both run from the repo root — this is the pre-existing mirror divergence made newly VISIBLE by stamping, not a defect introduced by this story. Worth collapsing onto one catalog-driven resolver in a later consistency pass. Flagged by the Blind Hunter review pass on story 10-5's diff (2026-07-29, review pass 4).

  status: open

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (previously un-headed / no id there, bmad-agent-dev step-04 defer append) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/implementation-artifacts/spec-10-5-stamp-advisory-data-with-its-build-provenance-2.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-10-21 — still-open — premise changed by atlas Story 37.1 (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/dashboard/data.py::default_data_root`): it no longer walks up to `.git`; it returns the Kedro member's `data/` (a relative `PYFORGE_ATLAS_DATA_ROOT` anchored at the member), the root the catalog's `${globals:paths.data_root}/...` filepaths resolve to, so the dashboard and the MCP read surface now default to the same files. Still open: the dashboard's path constants remain a hand-maintained mirror of the catalog `filepath`s rather than one catalog-driven resolver.

### DW-10-5-8: Reusing `IncrementalParquetDataset._to_epoch_seconds` on the READ path makes its `logger.warning` ("normalizing N ms-mag
- source_spec: `_bmad-output/implementation-artifacts/spec-10-5-stamp-advisory-data-with-its-build-provenance-2.md`
  summary: Reusing `IncrementalParquetDataset._to_epoch_seconds` on the READ path makes its `logger.warning` ("normalizing N ms-magnitude fetched_at value(s) …", written for the once-per-`save()` write boundary) fire on EVERY `read_dataset` of a ms-magnitude dataset — log noise proportional to read volume on datasets as large as `core_downloads`.
  evidence: `datasets/incremental_parquet.py:202-209` — the warning is unconditional inside `_to_epoch_seconds`, which has no `warn=` parameter; `provenance.py::_resolve_row_fetched_at` calls it per read. Observed firing during review-pass-4 verification runs. Deliberately NOT patched in-pass: the spec's Design Notes mandate reusing `_to_epoch_seconds` DIRECTLY ("not reimplemented, so the two stay in lockstep by construction"), so the only clean fix adds a `warn: bool = True` parameter to a shared dataset classmethod — a wider blast radius than a review patch should take unilaterally. Flagged by the Blind Hunter review pass on story 10-5's diff (2026-07-29, review pass 4).

  status: resolved
  resolution: 2026-11-29 — fixed: a provenance read normalises milliseconds without the write-boundary warning (`incremental_parquet.py:196`, `provenance.py:214`); `tests/unit/mcp/test_read_surface.py::test_resolve_row_fetched_at_normalises_milliseconds_without_the_write_boundary_warning`. The `stale_mask` freshness check keeps its warning (the DW-A3-P10 signal). (deferral burn-down, Story 56.2)

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (previously un-headed / no id there, bmad-agent-dev step-04 defer append) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/implementation-artifacts/spec-10-5-stamp-advisory-data-with-its-build-provenance-2.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-10-6-1: `AtlasObservabilityHooks.__deepcopy__` (and any hook copying this pattern) hand-copies a fixed list of attributes via `c
- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-post-audit-remediation-round-3-findings/tickets/story-make-run-admission-real-or-stop-claiming-it-plan.md`
  summary: `AtlasObservabilityHooks.__deepcopy__` (and any hook copying this pattern) hand-copies a fixed list of attributes via `cls.__new__`, so a future `__init__` field silently vanishes from the Dagster-plane clone and surfaces as an `AttributeError` at run time rather than at build time.
  evidence: `observability.py:210-229` copies exactly `_provider` / `_ol` / `_namespace` / `_tracer_cache` / `_pipelines` / `_nodes`; nothing asserts the copied attribute set matches `__init__`'s. Surfaced while reviewing Story I5's new hook, which necessarily mirrors the same pattern. A single test comparing `vars(hook).keys()` before and after `copy.deepcopy` would cover every hook at once.

  status: resolved
  resolution: 2026-11-29 — fixed: deepcopy of the three hook classes keeps the same attribute names (deferral burn-down, Story 56.2)

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (previously un-headed / no id there, bmad-agent-dev step-04 defer append) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/implementation-artifacts/spec-10-6-make-run-admission-real-or-stop-claiming-it.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-10-6-2: Run admission is writer-writer exclusion only, and the concurrency it deliberately PERMITS is reader-writer unsafe: `pan
- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-post-audit-remediation-round-3-findings/tickets/story-make-run-admission-real-or-stop-claiming-it-plan.md`
  summary: Run admission is writer-writer exclusion only, and the concurrency it deliberately PERMITS is reader-writer unsafe: `pandas.ParquetDataset.save` truncates its target in place (no temp+rename), so a pipeline admitted concurrently because its OUTPUT set is disjoint can read a half-written Parquet another admitted run is rewriting. Not a defect in Story 10.6 — the hazard predates it and the story strictly reduces interleaving — but AD-23's per-dataset-set granularity is now documented as a feature ("genuinely disjoint pipelines still run concurrently"), which makes the reader-writer gap the natural next thing a reader will over-assume.
  evidence: measured against the live registry — the 7 pipelines share no output name (so the granularity claim is literally true) but carry 12 cross-pipeline write→read edges: `core` writes `core_downloads` / `core_packages_enumerated` / `core_version_download_history` which `vcs_health` and `vulnerability` read; `pypi_intelligence` writes `pypi_conda_mapping` / `pypi_intelligence_enriched` which `seed_gaps` reads; `vulnerability`→`seed_gaps`; `derived_artifacts`→`universal_sbom`. `core_packages_enumerated` is a `pandas.ParquetDataset`, whose `save` is `with self._fs.open(save_path, "wb"): data.to_parquet(...)`. Closing it means either atomic writes (temp + rename) at the dataset layer or extending admission to lock a pipeline's INPUT set as a shared/read lock — both wider than an admission story. Flagged by the Blind Hunter review pass on story 10-6's diff (2026-07-29, review pass 3).

  status: open

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (previously un-headed / no id there, bmad-agent-dev step-04 defer append) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/implementation-artifacts/spec-10-6-make-run-admission-real-or-stop-claiming-it.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-10-6-3: `observability.py` states, in three places, that "C1's `KedroProjectTranslator` deep-copies the settings hooks at `to_da
- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-post-audit-remediation-round-3-findings/tickets/story-make-run-admission-real-or-stop-claiming-it-plan.md`
  summary: `observability.py` states, in three places, that "C1's `KedroProjectTranslator` deep-copies the settings hooks at `to_dagster()` build time" — and the installed kedro-dagster does not. The lazy-`TracerProvider` design at `observability.py:188-195` exists specifically to make the instance deepcopy-able for that build, so its stated justification is unfounded (the design is harmless, but it is carried as a measured constraint when it is not one).
  evidence: measured against the installed `kedro_dagster` 0.7.x in the `pyforge-atlas` env — `translator.py:253,262` pass `hook_manager=self._context._hook_manager` BY REFERENCE, and the only `deepcopy` anywhere in the package is in `datasets/partitioned_dataset.py` (`grep -rn deepcopy` over the installed tree). Pre-existing and untouched by Story 10.6; surfaced because the new `RunAdmissionHooks.__deepcopy__` copied the same claim verbatim (corrected there in review pass 4). Not patched here: `observability.py` is E2-owned and out of this story's scope, and the lazy-tracer construction should not be re-litigated on a review pass. Flagged by the Blind Hunter review pass on story 10-6's diff (2026-07-29, review pass 4).

  status: resolved
  resolution: 2026-11-29 — fixed: the observability comments describe a defensive copy, not a measured translator copy. (deferral burn-down, Story 56.2)

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (previously un-headed / no id there, bmad-agent-dev step-04 defer append) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/implementation-artifacts/spec-10-6-make-run-admission-real-or-stop-claiming-it.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-12-1-1: Unconfirmed whether `src/shared/packages/pyforge-atlas/.claude/skills/catalog-config/` — the first nested, directory-sco
- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-org-tooling-audit-publish-decide/tickets/story-kedro-skills-audit-then-adopt-plan.md`
  summary: Unconfirmed whether `src/shared/packages/pyforge-atlas/.claude/skills/catalog-config/` — the first nested, directory-scoped `.claude/skills/` tree anywhere in this repo — is actually discovered by a live Claude Code session working inside that subtree, versus this repo's established single-root `.claude/skills/` convention being the only path Claude Code reliably surfaces.
  evidence: `kedro skills install` has no `--target-dir` (confirmed by reading `kedro_skills/utils.py::find_project_root`, which always resolves the nearest Kedro project root) so this is the tool's only possible output location; the Skill tool's own description documents directory-scoped resolution (`apps/web:deploy`-style path prefixes) as a real capability, but this review session's own available-skills listing (generated from the repo root, same worktree) does not surface `catalog-config`, which is at minimum consistent with (though not proof of) the mechanism not statically preloading nested skill trees. Flagged by the Blind Hunter review pass on story 12-1's diff (2026-08-09, review pass 1); re-raised independently by the Blind Hunter pass on review pass 2 with the same evidence.

  status: open

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (previously un-headed / no id there, bmad-agent-dev step-04 defer append) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; cited paths 2/2 present; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-12-1-2: The two upstream-issue texts drafted in `kedro-skills-audit-report.md` (layer-tag nesting; the numbered 8-layer director
- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-org-tooling-audit-publish-decide/tickets/story-kedro-skills-audit-then-adopt-plan.md`
  summary: The two upstream-issue texts drafted in `kedro-skills-audit-report.md` (layer-tag nesting; the numbered 8-layer directory table) have no tracked follow-up forcing a human to actually decide whether to file them against `kedro-org/kedro-skills` — they exist only as prose inside the report and could go unnoticed once nobody is actively reading it.
  evidence: The story's own Never clause correctly forbids filing them unattended (verified: `gh api repos/kedro-org/kedro-skills/issues` shows only the 3 pre-existing issues, none from this story), but nothing else tracks the pending human decision. Converged finding — raised independently by both Blind Hunter and Edge Case Hunter on review pass 1, and again by both on review pass 2, with no new counter-evidence either time.

  status: open

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (previously un-headed / no id there, bmad-agent-dev step-04 defer append) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-12-1-3: The live `tickets.toml`'s `story_meta.depends_on` lists still reference the retired `d1-`/`d2-` key spelling for E
- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-org-tooling-audit-publish-decide/tickets/story-kedro-skills-audit-then-adopt-plan.md`
  summary: The live `tickets.toml`'s `story_meta.depends_on` lists still reference the retired `d1-`/`d2-` key spelling for Epic 5's stories (lines ~381, ~394, ~471), even though PR #322 (2026-08-08) renamed the corresponding `development_status` keys to the current `5-1-`/`5-2-` Epic.Story convention — so any future code resolving `depends_on` entries against `development_status` keys would silently fail to match.
  evidence: `grep -n "depends_on:.*d[12]-"` over the Tier-3 sprint status feed of pyforge-atlas hits 3 lines still spelling `d1-define-the-boring-semantic-layer-bsl-models` / `d2-build-the-vizro-dashboard-port-the-28-clis-to-pages`, while `development_status` itself now keys the same two stories `5-1-...`/`5-2-...` (confirmed identical between this worktree and the canonical repo checkout). No shipped code currently reads `depends_on` from this file (`grep -rn depends_on src/shared/packages/pyforge-atlas/src/` is empty) so nothing is broken today — inert but drift-prone. Surfaced by the Blind Hunter review pass repairing story 12-1's `kedro-test` verification failure (2026-08-09); out of that repair's scope since `tickets.toml` is a generated, gitignored artifact PR #322 didn't fully sweep.

  status: resolved
  resolution: 2026-11-29 — already fixed: the retired d1/d2 spellings are gone from the sprint feed (deferral burn-down, Story 56.1)

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (previously un-headed / no id there, bmad-agent-dev step-04 defer append) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-12-2-1: `kedro-viz-publish.yml`'s trigger path filter (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/**` only, 
- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-org-tooling-audit-publish-decide/tickets/story-publish-the-real-dag-continuously-plan.md`
  summary: `kedro-viz-publish.yml`'s trigger path filter (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/**` only, matching the upstream epic-level Spec's literal wording) won't catch a real DAG-shape change made via `pipeline_registry.py`, `settings.py`, or `conf/base/catalog.yml`/`parameters.yml` — none of which live under `pipelines/`, so a change to any of them lands on `main` without triggering a republish.
  evidence: Verified these files exist outside the triggering path glob (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipeline_registry.py`, `.../settings.py`, `.../conf/base/catalog.yml`, `.../conf/base/parameters.yml`) and each can independently change what `kedro viz build` renders (registry controls which pipelines exist; catalog controls dataset/layer metadata). Not fixed in this story: the path is a faithful, literal implementation of the upstream `SPEC-kedro-org-tooling-adoption` kernel's own named trigger path (`_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md`), so widening it unilaterally would be a scope decision belonging to that Spec, not this story. Flagged by the Blind Hunter review pass on story 12-2's diff (2026-08-09, review pass 1).

  status: resolved
  resolution: 2026-11-29 — fixed: kedro-viz publish also watches the registry, settings and parameters. (deferral burn-down, Story 56.2)

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (previously un-headed / no id there, bmad-agent-dev step-04 defer append) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; cited paths 2/3 present (absent: src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/**); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-12-2-2: `kedro-viz-publish.yml` pushes directly to `main` with the default `GITHUB_TOKEN` and no PR; if branch protection is eve
- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-org-tooling-audit-publish-decide/tickets/story-publish-the-real-dag-continuously-plan.md`
  summary: `kedro-viz-publish.yml` pushes directly to `main` with the default `GITHUB_TOKEN` and no PR; if branch protection is ever added to `main` (none exists today), the workflow will start failing silently (a red run, no code change needed to explain it) with nothing in this diff anticipating that dependency.
  evidence: Verified via `gh api repos/rxm7706/local-recipes/branches/main/protection` → 404 (not protected) at spec time. The workflow's own design (mirrors `steward deploy dashboard`'s CLI, built for direct-push use) has no fallback path if that changes. Flagged by the Blind Hunter review pass on story 12-2's diff (2026-08-09, review pass 1).

  status: resolved
  resolution: 2026-11-29 — obsolete: kedro-viz-publish uploads an artifact and does not push (deferral burn-down, Story 56.1)

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (previously un-headed / no id there, bmad-agent-dev step-04 defer append) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-12-2-3: A narrow non-fast-forward race exists in `kedro-viz-publish.yml`: if two pipeline-touching pushes to `main` land in quic
- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-org-tooling-audit-publish-decide/tickets/story-publish-the-real-dag-continuously-plan.md`
  summary: A narrow non-fast-forward race exists in `kedro-viz-publish.yml`: if two pipeline-touching pushes to `main` land in quick succession, the second (queued, `cancel-in-progress: false`) run's `actions/checkout` pins the SHA from its own (now-stale) trigger, so its later `git push` could be rejected as non-fast-forward against a `main` the first run already advanced.
  evidence: `commit_and_push_dashboard` (`pyforge-steward/src/pyforge/steward/deploy.py`) does a plain `git push origin <branch>` with no rebase/retry; a rejected push surfaces as a `DutyResult(ok=False, ...)` (a failed CI run), not a silent loss, and the SAME run's *next* invocation would pick up the still-uncommitted local diff via `_push_pending_commit_if_ahead`'s stuck-push retry — but only if that run is re-triggered, which a failed push alone does not do. Low-probability (requires two pipeline-touching pushes within the same CI run's duration) and partially self-healing, not fixed in this story. Flagged by the Blind Hunter review pass on story 12-2's diff (2026-08-09, review pass 1).

  status: resolved
  resolution: 2026-11-29 — obsolete: the publish workflow has contents: read and no git push (deferral burn-down, Story 56.1)

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (previously un-headed / no id there, bmad-agent-dev step-04 defer append) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-12-2-4: No end-to-end GitHub Actions execution of `kedro-viz-publish.yml` was exercised before this story's PR — only the underl
- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-org-tooling-audit-publish-decide/tickets/story-publish-the-real-dag-continuously-plan.md`
  summary: No end-to-end GitHub Actions execution of `kedro-viz-publish.yml` was exercised before this story's PR — only the underlying pixi tasks (`viz-build`, `viz-publish-stage`) and the Steward CLI's `--dry-run` path were verified locally/in this sandboxed environment, which cannot run a real `push` event through an actual GitHub Actions runner.
  evidence: This environment has no live GitHub Actions execution capability; the workflow YAML was validated for syntax (`yaml.safe_load`) and its constituent commands were verified to work when run manually in sequence, but the composed CI-specific behavior (real ubuntu-latest runner, real `actions/checkout` detached-HEAD state, real `GITHUB_TOKEN` push) is unverified until the first real run after merge. Flagged by the Blind Hunter review pass on story 12-2's diff (2026-08-09, review pass 1).

  status: resolved
  resolution: 2026-11-29 — already fixed: the publish job is artifact-only and pages.yml consumes it (deferral burn-down, Story 56.1)

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (previously un-headed / no id there, bmad-agent-dev step-04 defer append) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-12-2-5: `normalize_viz_build.py`'s `_iter_text_files` silently skips any file under `build/` that isn't valid UTF-8 (via a bare 
- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-org-tooling-audit-publish-decide/tickets/story-publish-the-real-dag-continuously-plan.md`
  summary: `normalize_viz_build.py`'s `_iter_text_files` silently skips any file under `build/` that isn't valid UTF-8 (via a bare `except UnicodeDecodeError: continue`) in BOTH the strip pass and the verifying re-scan — a future kedro-viz version that embeds the checkout-anchored path inside a non-UTF-8 file (e.g. a binary source-map or compiled asset) would be invisible to this script's "zero anchor occurrences remain" guarantee.
  evidence: Verified every file under `build/` in this repo's real DAG is UTF-8 JSON/text today (`file` reports "JSON text data" or similar on every `build/api/*` entry; `build/assets/*.js`/`*.css` are plain text) — currently inert, not a live leak, but the code doesn't enforce or check for this property going forward. Flagged by the Edge Case Hunter review pass on story 12-2's diff (2026-08-09, review pass 3).

  status: open
  note: 2026-11-30 — reopened by the audit of 2026-11-29: MAJOR finding 4 (`tools/normalize_viz_build.py:108`) in the Tier-3 `AUDIT-FINDINGS.md` under pyforge-steward's `implementation-artifacts/deferral-triage-2026-11-29/`, provenance only; the row stays open until its fix lands with a test that failed first (scribe Story 42.2)

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (previously un-headed / no id there, bmad-agent-dev step-04 defer append) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-12-2-6: `normalize_viz_build.py`'s anchor-strip uses a literal `str.replace()` substring match with no path-boundary check — a f
- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-org-tooling-audit-publish-decide/tickets/story-publish-the-real-dag-continuously-plan.md`
  summary: `normalize_viz_build.py`'s anchor-strip uses a literal `str.replace()` substring match with no path-boundary check — a future sibling directory under `src/shared/packages/` whose name shares the `pyforge-atlas` prefix (e.g. a hypothetical `pyforge-atlas-legacy`) would have its own unrelated absolute paths partially mangled into `<PYFORGE_ATLAS_ROOT>-legacy/...` if it were ever built by the same mechanism.
  evidence: Verified no such sibling exists today (`ls src/shared/packages/ | grep pyforge-atlas` returns only `pyforge-atlas` itself) — currently inert. A boundary-safe fix would need a regex (e.g. `re.escape(anchor) + r'(?=[/"])'`), which reintroduces the exact path-escaping fragility `str.replace()` was deliberately chosen over `sed`/regex to avoid for arbitrary filesystem paths — not fixed here as a result. Flagged by the Blind Hunter review pass on story 12-2's diff (2026-08-09, review pass 3).

  status: open
  note: 2026-11-30 — reopened by the audit of 2026-11-29: MAJOR finding 4 (`tools/normalize_viz_build.py:108`) in the Tier-3 `AUDIT-FINDINGS.md` under pyforge-steward's `implementation-artifacts/deferral-triage-2026-11-29/`, provenance only; the row stays open until its fix lands with a test that failed first (scribe Story 42.2)

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (previously un-headed / no id there, bmad-agent-dev step-04 defer append) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; cited paths 1/1 present; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-12-2-7: The live `tickets.toml`'s `story_meta.depends_on` lists still reference the retired `d1-`/`d2-` key spelling for E
- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-org-tooling-audit-publish-decide/tickets/story-publish-the-real-dag-continuously-plan.md`
  summary: The live `tickets.toml`'s `story_meta.depends_on` lists still reference the retired `d1-`/`d2-` key spelling for Epic 5's stories, even though PR #322 (2026-08-08) renamed the corresponding `development_status` keys to the current `5-1-`/`5-2-` Epic.Story convention — so any future code resolving `depends_on` entries against `development_status` keys would silently fail to match.
  evidence: Re-confirmed live in this worktree (`grep -n "depends_on:.*d[12]-"` over that Tier-3 feed still hits 3 lines); no shipped code currently reads `depends_on` (`grep -rn depends_on src/shared/packages/pyforge-atlas/src/` is empty), so nothing is broken today — inert but drift-prone. Same underlying issue already deferred on story 12-1's behalf (2026-08-09); re-flagged here because story 12-2 independently hit and repaired the same `kedro-test` failure this drift was surfaced during, and `tickets.toml` is a generated, gitignored artifact outside both stories' Code Maps — PR #322's sweep is what missed it, not either repair pass. Flagged by the Blind Hunter review pass repairing story 12-2's `kedro-test` verification failure (2026-08-09, review pass 4).

  status: resolved
  resolution: 2026-11-29 — already fixed: the retired spellings are gone from the sprint feed (deferral burn-down, Story 56.1)

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (previously un-headed / no id there, bmad-agent-dev step-04 defer append) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-13-1-1: The GitHub Search API fallback query (`sort=stars&order=desc`, no date/activity filter) doesn't represent "trending" at 
- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-upstream-discovery-what-to-package-next/tickets/story-trending-ingest-plan.md`
  summary: The GitHub Search API fallback query (`sort=stars&order=desc`, no date/activity filter) doesn't represent "trending" at all — it's an effectively static top-N all-time-most-starred Python list, so exactly when the primary scrape degrades (the fallback's whole reason to exist), `trending_candidates` silently fills with near-constant "most starred" data under the same dataset name, giving CAP-1's discovery purpose little real signal for that batch.
  evidence: `conf/base/catalog.yml`'s `search_api_url` has no `created:`/`pushed:` window; GitHub's Search API has no "trending" concept, only point-in-time sort. Fixing this requires a product decision on what date-window semantics approximate "trending" for a fallback corroboration source — beyond a trivial patch, and CAP-1's own success criteria (a non-empty snapshot, graceful degradation) still hold regardless. Flagged by the Blind Hunter review pass on story 13.1's diff (2026-08-09, review pass 1).

  status: open

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (previously un-headed / no id there, bmad-agent-dev step-04 defer append) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-13-1-2: `TrendingSnapshotDataset.STORE_FILENAME` is a single fixed filename, so each refresh fully overwrites the prior snapshot
- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-upstream-discovery-what-to-package-next/tickets/story-trending-ingest-plan.md`
  summary: `TrendingSnapshotDataset.STORE_FILENAME` is a single fixed filename, so each refresh fully overwrites the prior snapshot — no historical retention. If Story 13.2's tier classification ever wants a multi-day trend signal (streak length, day-over-day delta), that signal has already been discarded at the raw layer by CAP-1 as built.
  evidence: `_write` always atomic-writes to the same `trending_candidates.parquet` path; no date-partitioned or append-only variant exists. Deliberately out of CAP-1's stated scope (a "fresh snapshot" is the whole contract) — worth a look at Story 13.2 planning time, not a defect in this story. Flagged by the Blind Hunter review pass on story 13.1's diff (2026-08-09, review pass 1).

  status: open

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (previously un-headed / no id there, bmad-agent-dev step-04 defer append) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-13-1-3: `parse_trending_html`'s `article.find("h2")`/`article.find("p")` grab the FIRST matching tag anywhere in a repo card's s
- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-upstream-discovery-what-to-package-next/tickets/story-trending-ingest-plan.md`
  summary: `parse_trending_html`'s `article.find("h2")`/`article.find("p")` grab the FIRST matching tag anywhere in a repo card's subtree rather than a scoped selector — an unrelated heading/paragraph earlier in the card (e.g. a future sponsored-listing badge GitHub might add) would silently misattribute `repo_full_name`/`description` rather than failing loudly.
  evidence: No live GitHub markup was fetched to verify current card structure exhaustively (offline dev environment); the risk is real but low-probability given GitHub's trending page has used a stable `article.Box-row` > `h2` > `a` structure for years. Flagged by the Blind Hunter review pass on story 13.1's diff (2026-08-09, review pass 1).

  status: resolved
  resolution: 2026-11-29 — fixed: trending cards read the title link and the description paragraph (`upstream_discovery.py:144-157`); `tests/unit/datasets/test_upstream_discovery.py::test_a_card_reads_its_title_link_and_description_not_the_first_heading_or_paragraph`. (deferral burn-down, Story 56.2)

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (previously un-headed / no id there, bmad-agent-dev step-04 defer append) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-13-1-4: Row dicts mix Python `int` and `None` for `stars_total`/`stars_today`/`forks_total`; `pd.DataFrame(rows)` upcasts any su
- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-upstream-discovery-what-to-package-next/tickets/story-trending-ingest-plan.md`
  summary: Row dicts mix Python `int` and `None` for `stars_total`/`stars_today`/`forks_total`; `pd.DataFrame(rows)` upcasts any such column to `float64` the moment one `None` appears in a batch, so the persisted Parquet schema for these count columns can flip between `int64` and `float64` day to day depending on whether every row happened to parse cleanly that run — a downstream consumer (Story 13.2's classifier) reading this column across multiple days could hit an unexpected dtype.
  evidence: `TrendingSnapshotDataset._write` does not coerce dtypes before `frame.to_parquet(...)`; pandas' well-documented int-with-NaN-upcasts-to-float64 behavior applies directly to the `stars_total`/`stars_today`/`forks_total` columns as constructed. A fix (pandas nullable `Int64` extension dtype) is a real but non-trivial design call, not a one-line patch. Flagged by the Blind Hunter review pass on story 13.1's diff (2026-08-09, review pass 1).

  status: resolved
  resolution: 2026-11-29 — fixed: `TrendingSnapshotDataset._write` (`upstream_discovery.py:373-392`) stores the counts as nullable integers on a copy of the frame and turns a fractional count into a ValueError; three tests in `tests/unit/datasets/test_upstream_discovery.py` (dtype, caller's frame untouched, fractional count). (deferral burn-down, Story 56.2)

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (previously un-headed / no id there, bmad-agent-dev step-04 defer append) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-13-1-5: `parse_trending_html`'s `repo_full_name` is built by stripping slashes off the scraped `href`, assuming it is always a r
- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-upstream-discovery-what-to-package-next/tickets/story-trending-ingest-plan.md`
  summary: `parse_trending_html`'s `repo_full_name` is built by stripping slashes off the scraped `href`, assuming it is always a relative path (`/owner/repo`); an absolute href (`https://github.com/owner/repo`) would double-prefix into a broken `repo_url` (`https://github.com/https://github.com/owner/repo`) with no detection.
  evidence: `repo_full_name = (link.get("href") or "").strip("/").strip()` then `repo_url = f"https://github.com/{repo_full_name}"` unconditionally prepends the host with no absolute-URL guard. Low-probability (GitHub's trending page has used relative hrefs consistently) but undetected if it ever changes. Flagged by the Edge Case Hunter review pass on story 13.1's diff (2026-08-09, review pass 2).

  status: resolved
  resolution: 2026-11-29 — already fixed: an absolute trending href is dropped instead of prefixed. (deferral burn-down, Story 56.1)

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (previously un-headed / no id there, bmad-agent-dev step-04 defer append) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-13-1-6: `pipelines/upstream_discovery/nodes.py::_coerce_cadence` (post-patch) and the precedent it mirrors, `pipelines/vulnerabi
- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-upstream-discovery-what-to-package-next/tickets/story-trending-ingest-plan.md`
  summary: `pipelines/upstream_discovery/nodes.py::_coerce_cadence` (post-patch) and the precedent it mirrors, `pipelines/vulnerability/nodes.py::_coerce_cadence`, both accept a config-authored `0` or negative cadence without validation — a `ttls.trending_candidates: 0` typo in `parameters.yml` would make every `save()` call treat a refresh as always-due, defeating the daily-cadence contract, silently.
  evidence: Both functions do `int(raw)` with only `(TypeError, ValueError)` guarded; no positivity check exists anywhere in this codebase's cadence-coercion helpers. Not fixed here: this story's own `_coerce_cadence` faithfully mirrors the established precedent (per the spec's explicit instruction to mirror `refresh_vdb_store`), and fixing only the new copy while leaving the precedent unguarded would be an inconsistent, story-local patch to a codebase-wide pattern. Flagged by the Edge Case Hunter review pass on story 13.1's diff (2026-08-09, review pass 2).

  status: resolved
  resolution: 2026-11-29 — fixed: a cadence of zero or less falls back to the default; `tests/unit/pipelines/upstream_discovery/test_nodes.py::test_coerce_cadence_zero_or_negative_falls_back_to_the_default` and the vulnerability twin. (deferral burn-down, Story 56.2)

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (previously un-headed / no id there, bmad-agent-dev step-04 defer append) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-13-1-7: `_STARS_DELTA_RE` searches the WHOLE card's concatenated text (`article.get_text(" ", strip=True)`), not a scoped stars-
- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-upstream-discovery-what-to-package-next/tickets/story-trending-ingest-plan.md`
  summary: `_STARS_DELTA_RE` searches the WHOLE card's concatenated text (`article.get_text(" ", strip=True)`), not a scoped stars-delta element — if a repo's description text ever happens to contain a phrase matching "N stars this week/month/today", `stars_today` would be misattributed from the description rather than the actual stats row.
  evidence: `article_text = article.get_text(" ", strip=True)` then `_STARS_DELTA_RE.search(article_text)` has no element-scoping guard (unlike `stars_tag`/`forks_tag`, which use `article.select_one('a[href$="/stargazers"]')`-style scoped selectors). No fixture in the test suite exercises a description containing that exact phrase shape, so the risk is real but unverified either way. Distinct from the already-deferred first-`<h2>`/first-`<p>` mismatch (that one misattributes `repo_full_name`/`description`; this one misattributes `stars_today`). Flagged by the Edge Case Hunter follow-up review pass on story 13.1's diff (2026-08-09, review pass 3).

  status: resolved
  resolution: 2026-11-29 — fixed: the stars delta is read from the stats span, not the description (deferral burn-down, Story 56.2)

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (previously un-headed / no id there, bmad-agent-dev step-04 defer append) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-13-1-8: `_parse_count`'s `_DIGITS_RE = re.compile(r"[\d,]+")` only captures digit/comma runs — an abbreviated count like "1.2k s
- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-upstream-discovery-what-to-package-next/tickets/story-trending-ingest-plan.md`
  summary: `_parse_count`'s `_DIGITS_RE = re.compile(r"[\d,]+")` only captures digit/comma runs — an abbreviated count like "1.2k stars" (if GitHub's markup ever renders one on the trending page, as it does elsewhere in its UI) would parse as `1` instead of `1200`, silently truncating rather than failing.
  evidence: No live GitHub HTML was fetched to confirm whether the trending page ever renders abbreviated counts (offline dev environment, no live fetcher wired in this story by design); GitHub's own UI does use abbreviated forms elsewhere (e.g. the repo header star badge), so the risk is plausible but unconfirmed for this specific page. Flagged by the Edge Case Hunter follow-up review pass on story 13.1's diff (2026-08-09, review pass 3).

  status: resolved
  resolution: 2026-11-29 — fixed: `_parse_count` (`datasets/upstream_discovery.py:88-111`) reads the whole number token, so an abbreviated count (1.2k, 2.5m, 12k) is unparsed, not truncated; `tests/unit/datasets/test_upstream_discovery.py::test_an_abbreviated_count_is_unparsed_not_truncated`. (deferral burn-down, Story 56.2)

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (previously un-headed / no id there, bmad-agent-dev step-04 defer append) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-13-1-9: `TrendingSnapshotDataset._write`'s malformed-frame guard checks only that `_REQUIRED_COLUMNS` are PRESENT, not that they
- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-upstream-discovery-what-to-package-next/tickets/story-trending-ingest-plan.md`
  summary: `TrendingSnapshotDataset._write`'s malformed-frame guard checks only that `_REQUIRED_COLUMNS` are PRESENT, not that they contain non-null values row by row — a future refactor that bypassed the parser's own `if not repo_full_name: continue` guards could persist rows with blank identifiers and this check would not catch it.
  evidence: `missing = [c for c in self._REQUIRED_COLUMNS if c not in frame.columns]` is a columns-only check. This exactly mirrors `VDBStoreDataset._write`'s identical column-presence-only pattern in the same module (`refresh.py`) — an established, deliberate precedent this story's `_write` was told to mirror, not a gap unique to this story. Fixing it here alone would leave the sibling class inconsistently guarded; fixing both is a `refresh.py`-wide design decision, not a one-file patch. Flagged by the Blind Hunter follow-up review pass on story 13.1's diff (2026-08-09, review pass 3).

  status: resolved
  resolution: 2026-11-29 — fixed: a blank repo name is refused (deferral burn-down, Story 56.2)

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (previously un-headed / no id there, bmad-agent-dev step-04 defer append) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-13-2-1: `_resolve_pypi_name` is fully implemented and tested but unused in `classify_trending_candidates`'s hot path, which inli
- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-upstream-discovery-what-to-package-next/tickets/story-tier-classification-plan.md`
  summary: `_resolve_pypi_name` is fully implemented and tested but unused in `classify_trending_candidates`'s hot path, which inlines the same normalize-and-lookup logic against a pre-built index for performance; a future refactor that naively swapped the inline logic for a per-row call to `_resolve_pypi_name` would silently reintroduce an O(rows × universe) index rebuild on every call, since `_resolve_pypi_name` rebuilds the full `pypi_universe` index from scratch each invocation.
  evidence: `_resolve_pypi_name(repo_full_name, pypi_universe)` calls `_normalized_pypi_index(pypi_universe)` internally — correct for a single lookup, but `classify_trending_candidates`'s loop deliberately builds the index ONCE outside the loop instead of calling `_resolve_pypi_name` per row. No current call site exercises the O(n²) path, so this is a latent maintenance risk, not a live bug. Flagged by the Blind Hunter review pass on story 13.2's diff (2026-08-09, review pass 1).

  status: resolved
  resolution: 2026-11-29 — already fixed: _resolve_pypi_name takes one shared index (deferral burn-down, Story 56.1)

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (previously un-headed / no id there, bmad-agent-dev step-04 defer append) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-13-2-2: `trending_candidates_classified` re-materializes only in the WEEKLY `bootstrap_data` job while its own source `trending_
- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-upstream-discovery-what-to-package-next/tickets/story-tier-classification-plan.md`
  summary: `trending_candidates_classified` re-materializes only in the WEEKLY `bootstrap_data` job while its own source `trending_candidates` refreshes DAILY, so the classification trails the snapshot it describes by up to 6 days; CAP-3 (Story 13.3, the first consumer) must decide the cadence deliberately.
  evidence: `orchestration/definitions.py` SCHEDULED_JOBS entry `("upstream_discovery_trending", ["refresh_trending_candidates"], "0 5 * * *", "daily", ...)` selects the refresh op ALONE; the classifier reaches Dagster only via `bootstrap_ops = sorted(node_ops - set(PHASE_P_OPS))` at `BOOTSTRAP_CRON = "0 2 * * 0"`. Not patched here: the story's intent contract explicitly scoped scheduling ("it only needs a `NODE_TIMEOUTS` entry, not a `SCHEDULED_JOBS` row"), and adding the classifier to the daily job would couple a currently self-contained, uncredentialed daily job to three other pipelines' materialized outputs — a design call, not a one-line patch. The catalog comment that overclaimed "re-materialized whenever trending_candidates or its join signals change" WAS corrected in this pass. Flagged independently by both the Blind Hunter and Edge Case Hunter review passes on story 13.2's diff (2026-08-09, follow-up review pass).

  status: resolved
  resolution: 2026-11-29 — already fixed: catalog.yml records the weekly cadence as a decision (deferral burn-down, Story 56.1)

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (previously un-headed / no id there, bmad-agent-dev step-04 defer append) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-13-2-3: The license gate emits the affirmative reason `not-osi-license` for two states that are actually "signal unavailable" — 
- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-upstream-discovery-what-to-package-next/tickets/story-tier-classification-plan.md`
  summary: The license gate emits the affirmative reason `not-osi-license` for two states that are actually "signal unavailable" — a NULL/unmapped `license_spdx`, and a valid OSI license expressed in a form the 24-entry exact-match allowlist cannot represent (PEP 639 expressions like `MIT OR Apache-2.0`, `Apache-2.0 WITH LLVM-exception`, or OSI IDs outside the curated set such as `Python-2.0`, `Artistic-2.0`, `EUPL-1.2`). Genuinely OSI-licensed candidates are therefore dropped with a factually wrong reason and never escalated to a human.
  evidence: `_classify_row` does `if not isinstance(license_spdx, str) or license_spdx not in _OSI_APPROVED_SPDX_IDS: return "skip", "not-osi-license"`. `tier-taxonomy.md` defines `unclassified-needs-human` as exactly "the classifier's safety valve when a joined signal is unavailable", which fits both states better. NULL `license_spdx` is a known-common state in this codebase — `seed_gaps/nodes.py::report_license_map_gap` exists solely to report "rows the in-code `_LICENSE_TO_SPDX` map missed — i.e. `license_spdx` is NULL"; and `phase_r_fetch_one` carries `license_spdx` through verbatim from the upstream record, so PEP 639 expressions arrive unnormalized. Not patched here: the story's intent contract's I/O matrix explicitly specifies "`license_spdx` absent or not in the OSI allowlist -> `not-osi-license`", so changing it is a contract amendment, not a patch. Flagged independently by both the Blind Hunter and Edge Case Hunter review passes on story 13.2's diff (2026-08-09, follow-up review pass).

  status: open

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (previously un-headed / no id there, bmad-agent-dev step-04 defer append) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-13-2-4: The repo-name -> PyPI-name heuristic has an undocumented FALSE-POSITIVE direction: an unrelated repo whose name collides
- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-upstream-discovery-what-to-package-next/tickets/story-tier-classification-plan.md`
  summary: The repo-name -> PyPI-name heuristic has an undocumented FALSE-POSITIVE direction: an unrelated repo whose name collides with a popular PyPI package (e.g. any `someorg/requests`) resolves to that package and inherits ITS `license_spdx`/`packaging_shape`, so a confident tier-1/tier-2 recommendation can be issued for the wrong project entirely. The spec's Design Notes document only the false-NEGATIVE direction (a package published under a name different from its repo).
  evidence: `_resolve_pypi_name` matches the PEP-503-normalized repo segment against `pypi_universe` with nothing corroborating that the resolved package and the repo are the same project. No zero-new-fetch corroboration signal exists today: `pypi_intelligence_enriched`'s columns are `pypi_name, packaging_shape, license_spdx, license_raw, notes` — it carries no `project_urls`/repository field to cross-check the trending row's `repo_url` against, so this cannot be patched inside CAP-2's stated zero-new-fetch constraint. Flagged by the Edge Case Hunter review pass on story 13.2's diff (2026-08-09, follow-up review pass).

  status: open

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (previously un-headed / no id there, bmad-agent-dev step-04 defer append) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-13-2-5: `pypi_intelligence_enriched` is a bounded top-N enrichment slice, which structurally excludes freshly-trending packages 
- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-upstream-discovery-what-to-package-next/tickets/story-tier-classification-plan.md`
  summary: `pypi_intelligence_enriched` is a bounded top-N enrichment slice, which structurally excludes freshly-trending packages — exactly CAP-2's input population — so in production the tier-1/tier-2 branches will rarely fire and most resolved rows will degrade to `unclassified-needs-human`. Nothing records the unmatched names as an enrichment backlog, so the gap never closes on its own.
  evidence: `conf/base/catalog.yml` describes `pypi_intelligence_enriched` as the "Phase R top-N enrichment slice" and `pypi_intelligence/nodes.py::enrich_pypi_intelligence` states "Enrich the top-N candidate slice (bounded at dataset level)"; `_classify_row` returns `"skip", "unclassified-needs-human"` whenever `intel is None`. Every tier-1/tier-2 test in `tests/pipelines/upstream_discovery/test_nodes.py` hand-builds an intel row for the exact package under test, so no gate measures the real-world yield. Not a defect of this story's code (it behaves per contract, and the taxonomy's safety valve is the correct degradation) — but the capability's practical yield is unverified and likely low until an enrichment-request path exists. Flagged by the Blind Hunter review pass on story 13.2's diff (2026-08-09, follow-up review pass).

  status: open

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (previously un-headed / no id there, bmad-agent-dev step-04 defer append) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; cited paths 0/1 present (absent: tests/pipelines/upstream_discovery/test_nodes.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-13-2-6: A repo trending in more than one window appears up to 3x in `trending_candidates` (once per `daily`/`weekly`/`monthly` p
- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-upstream-discovery-what-to-package-next/tickets/story-tier-classification-plan.md`
  summary: A repo trending in more than one window appears up to 3x in `trending_candidates` (once per `daily`/`weekly`/`monthly` page), so it is classified and emitted up to 3x in `trending_candidates_classified` — inflating any "how many tier-1 candidates" count and making CAP-3/CAP-5 propose the same package repeatedly.
  evidence: `datasets/upstream_discovery.py::_do_refresh` loops the 3 period URLs doing `rows.extend(period_rows)` with no dedup, and `_write` validates columns only; `tests/datasets/test_upstream_discovery.py` asserts `set(out["period"]) == {"daily", "weekly", "monthly"}`, confirming the multi-period shape is intended. Originates in CAP-1's dataset (Story 13.1), not in this story's classifier, and cannot be fixed inside the classifier without violating its explicit "every input row produces exactly one output row" invariant — the dedup belongs either in the dataset or in CAP-3's read path. Flagged by the Edge Case Hunter review pass on story 13.2's diff (2026-08-09, follow-up review pass).
  resolved_by: Story 13.5 (CAP-5, FR-68, 2026-08-10) — `trending_candidates/handoff.py::_select_candidate_row` dedupes a multi-window duplicate to exactly ONE handoff record at the point a candidate actually leaves the dataflow for a human/downstream consumer, via the same deterministic sort `query_trending_candidates` already uses (`stars_total` desc / `repo_full_name` asc / `period` asc, first row wins). This resolves the concrete harm named above (CAP-5 proposing the same package repeatedly) WITHOUT touching CAP-1's dataset or CAP-3's own read path — `query_trending_candidates`/`trending-candidates` still returns every window's row un-deduped by design (`--period all`'s documented purpose is to surface those duplicates), so this is a handoff-time resolution, not a dataset-level or CAP-3-display-level fix. See `tier-taxonomy.md`'s "Downstream handoff (CAP-5)" As-built note.

  status: resolved
  resolution: 2026-11-29 — already fixed: _select_candidate_row returns one handoff row (deferral burn-down, Story 56.1)

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (previously un-headed / no id there, bmad-agent-dev step-04 defer append) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; cited paths 0/1 present (absent: tests/datasets/test_upstream_discovery.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-13-3-1: `query_trending_candidates`'s `with _session.bootstrapped_session(...) as s: catalog = _session.loaded_catalog(s)` is NO
- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-upstream-discovery-what-to-package-next/tickets/story-trending-candidates-operator-surface-plan.md`
  summary: `query_trending_candidates`'s `with _session.bootstrapped_session(...) as s: catalog = _session.loaded_catalog(s)` is NOT guarded against a session-bootstrap-time failure (e.g. a missing/incomplete `conf/local/credentials.yml` — `KeyError` from `CatalogConfigResolver` eagerly resolving every catalog entry's credentials at bootstrap) — only the subsequent `load_with_provenance` call is guarded, against `DatasetError`. A bootstrap failure crashes uncaught: the CLI's broadened `except Exception` (added this same story, patch) turns it into a clean stderr message + exit 1 instead of a raw traceback, but the MCP tool still propagates it raw, and neither degrades to the documented `count: 0` "missing dataset" shape.
  evidence: Confirmed live during this story's own implementation — a fresh worktree with no `conf/local/credentials.yml` makes ANY real (non-mocked) `bootstrapped_session` call, for ANY dataset, fail with `KeyError: 'bigquery_adc'`. This is a PRE-EXISTING gap in the shared `_session` seam, not introduced by this story: `mcp/tools.py::read_dataset` has the identical unguarded `with _session.bootstrapped_session(...) as s: catalog = _session.loaded_catalog(s)` shape with no try/except around it either, and `query_trending_candidates` deliberately mirrors that exact seam usage (Design Notes: "the exact seam `mcp/tools.py::read_dataset` already uses"). Fixing it here alone would leave `read_dataset`/`list_datasets` inconsistently guarded — a `_session`-seam-wide design decision, not a one-file patch. Flagged by the Edge Case Hunter review pass on story 13.3's diff (2026-08-09, review pass 1).

  status: open

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (previously un-headed / no id there, bmad-agent-dev step-04 defer append) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-13-3-2: CAP-3's literal success signal in the `spec-upstream-discovery` Spec is "JSON output validates against a documented schem
- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-upstream-discovery-what-to-package-next/tickets/story-trending-candidates-operator-surface-plan.md`
  summary: CAP-3's literal success signal in the `spec-upstream-discovery` Spec is "JSON output validates against a documented schema", but no schema artifact for the `query_trending_candidates` envelope exists anywhere in the repo — and the envelope's own `schema_version` is borrowed from `_provenance.SCHEMA_VERSION` (the PROVENANCE envelope's version), so a breaking change to the candidate payload cannot be signalled to a consumer at all.
  evidence: A repo-wide search finds the sentence in the initiative ticket and no corresponding JSON-Schema/pydantic artifact. The `candidates` array is whatever columns `trending_candidates_classified` happens to carry at read time, so its shape changes silently whenever CAP-2's classifier adds or renames a column — with `schema_version` pinned to an unrelated module's constant, nothing moves when it does. The follow-up review pass DID make the output strictly RFC-8259-valid (the `NaN` leak is fixed and pinned by a `parse_constant`-rejecting test), so "valid JSON" now holds; "validates against a documented schema" still does not. Authoring that schema is a new deliverable beyond this story's Code Map and touches CAP-5's consumer contract, so it belongs to whichever story owns the Mason handoff. Flagged independently by both the Blind Hunter and the Edge Case Hunter on story 13.3's diff (2026-08-09, follow-up review pass).
  resolved_by: Story 13.5 (CAP-5, FR-68, 2026-08-10) — landed the repo's first documented candidate-envelope schema, `trending_candidates/handoff.py::HANDOFF_ENVELOPE_SCHEMA` (a plain dict, JSON-Schema-draft-2020-12 vocabulary; no new `jsonschema` pixi dependency), versioned independently via `HANDOFF_SCHEMA_VERSION` (an int, deliberately NOT `_provenance.SCHEMA_VERSION` — the exact borrowed-constant gap this entry names). PARTIAL, scoped honestly: this documents the CAP-5 HANDOFF envelope (`hand_off_candidate`'s single-record output), not CAP-3's own `query_trending_candidates` envelope (the `candidates` array's shape) — that surface's `schema_version` is still borrowed from `_provenance.SCHEMA_VERSION`, and its shape still changes silently whenever CAP-2's classifier adds/renames a column. The two envelopes overlap heavily (the handoff record IS a selected `query_trending_candidates` row plus the handoff-specific fields), and this story establishes the schema-artifact PRECEDENT + pattern (a plain dict, hand-rolled structural conformance test, no external validator) a future CAP-3 story can apply directly to close the remaining half.

  status: open

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (previously un-headed / no id there, bmad-agent-dev step-04 defer append) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-13-3-3: `build_stamp_newest` is `null` in every real `query_trending_candidates` response, because `provenance.py` populates it 
- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-upstream-discovery-what-to-package-next/tickets/story-trending-candidates-operator-surface-plan.md`
  summary: `build_stamp_newest` is `null` in every real `query_trending_candidates` response, because `provenance.py` populates it only on the `row-fetched-at` code path and `trending_candidates_classified` is a plain `ParquetDataset` (which resolves to `file-mtime`) — so the AD-17 staleness envelope this surface advertises is half-populated by construction, not by circumstance.
  evidence: Confirmed live — a real `ParquetDataset`-backed query returns `provenance_kind: "file-mtime"`, a correct `build_stamp`, and `build_stamp_newest: null`. This is pre-existing behaviour in the shared `pyforge.atlas.provenance` seam that `mcp/tools.py::read_dataset` has had since AD-17 landed, not something story 13.3 introduced; 13.3 only surfaces the field. The catalog.yml cadence comment and the CLI's new table header both name `build_stamp`/`build_stamp_newest` together, so either provenance should derive a newest-row stamp for file-backed datasets or the pairing should stop being advertised for dataset types that cannot produce it. A `provenance`-seam-wide decision, not a one-file patch in this story. Flagged by the Blind Hunter on story 13.3's diff (2026-08-09, follow-up review pass).

  status: open

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (previously un-headed / no id there, bmad-agent-dev step-04 defer append) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-13-3-4: The default `--not-on-cf` filter excludes only the exact reason `already-on-conda-forge`, but CAP-2 also emits `unclassi
- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-upstream-discovery-what-to-package-next/tickets/story-trending-candidates-operator-surface-plan.md`
  summary: The default `--not-on-cf` filter excludes only the exact reason `already-on-conda-forge`, but CAP-2 also emits `unclassified-needs-human` for the state "the conda-forge mapping was unusable, so on-cf could NOT be determined" — so a repo that IS on conda-forge can be returned as a not-yet-on-conda-forge candidate whenever `--tier all`/`--tier skip` is used.
  evidence: Confirmed live — running the real `classify_trending_candidates` with an empty `pypi_conda_mapping` (the fresh-atlas state) classified `psf/requests` as `reason="unclassified-needs-human"`, and `query_trending_candidates(tier="all")` then returned it with `filters.not_on_cf: true`. `nodes.py::_classify_row` returns that reason from `if not mapping_usable:` — i.e. BEFORE the `if on_cf:` branch is even reachable — so the reason genuinely means "unknown", not "not on cf". NOT patched here: the story's `<intent-contract>` states the rule explicitly ("`--not-on-cf` filters out `reason == \"already-on-conda-forge\"` ... ALWAYS derived from `reason`"), so widening the exclusion set is a contract amendment, not a patch. It is also unreachable under the DEFAULT `--tier 1,2` (every `unclassified-needs-human` row is tier `skip`), and both surfaces display the `reason` column, so today's operator sees the ambiguity rather than being misled silently. The exposure becomes real when CAP-5's Mason handoff (Story 13.5) consumes this surface programmatically on `not_on_cf` alone — that story should decide whether "unknown" belongs in a not-on-cf result set. Flagged independently by both the Blind Hunter and the Edge Case Hunter on story 13.3's diff (2026-08-09, second follow-up review pass).
  resolved_by: Story 13.5 (CAP-5, FR-68, 2026-08-10) — answered the question this entry left open ("that story should decide whether 'unknown' belongs in a not-on-cf result set") by NOT consuming `query_trending_candidates`'s `not_on_cf` filter programmatically at all. `hand_off_candidate` gates eligibility on the candidate row's `tier` directly (`tier in {"1","2"}`), never on a `not_on_cf`/`--not-on-cf` boolean — `_classify_row` (nodes.py) only ever pairs tier `"1"`/`"2"` with a resolved OSI-license reason, so `"already-on-conda-forge"` AND `"unclassified-needs-human"` are BOTH always tier `"skip"` and BOTH excluded by construction. This closes the exposure this entry named at the exact seam it named it against (CAP-5's Mason handoff) without widening `--not-on-cf`'s own reason-based exclusion set inside `query_trending_candidates` — the contract-amendment concern the original finding also flagged as out of scope for a patch. `query_trending_candidates`'s own `--not-on-cf`/`--tier all` combination still has the documented ambiguity for any OTHER programmatic consumer; only CAP-5's handoff path is closed. See `tier-taxonomy.md`'s "Downstream handoff (CAP-5)" As-built note.

  status: resolved
  resolution: 2026-11-29 — already fixed: unclassified and already-on-conda-forge pair with tier skip (deferral burn-down, Story 56.1)

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (previously un-headed / no id there, bmad-agent-dev step-04 defer append) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-13-3-5: Every MCP tool that bootstraps a Kedro session (`read_dataset`, `list_datasets`, and now `query_trending_candidates`) in
- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-upstream-discovery-what-to-package-next/tickets/story-trending-candidates-operator-surface-plan.md`
  summary: Every MCP tool that bootstraps a Kedro session (`read_dataset`, `list_datasets`, and now `query_trending_candidates`) inherits kedro's rich logging handler, which sits on the ROOT logger and writes to STDOUT — the same channel FastMCP's default stdio transport uses for JSON-RPC, so a stdio-launched server would interleave kedro log lines into the protocol stream.
  evidence: That the handler is on the root logger and writes to stdout was established live during this story (it is exactly why `__main__.py`'s `--json` path needs a process-global `logging.disable` floor at CRITICAL: an INFO-only floor let kedro's own "Credentials not found in your Kedro project config." WARNING print into the envelope and `json.loads(stdout)` fail). The CLI half is fixed and pinned by a test; the MCP half has no equivalent. Marked plausible rather than confirmed: `build_server()` is only a factory and no stdio launcher exists in-repo, so the exposure depends on a deployment that does not exist yet. Pre-existing and seam-wide — `read_dataset`/`list_datasets` have carried it since B3, and it is fixed once at the server-construction seam (redirect root handlers to stderr when serving over stdio), not per tool. Flagged by the Blind Hunter on story 13.3's diff (2026-08-09, second follow-up review pass).

  status: closed
  resolution: 2026-11-29 — obsolete: atlas has no stdio MCP transport. (deferral burn-down, Story 56.1)

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (previously un-headed / no id there, bmad-agent-dev step-04 defer append) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-13-3-6: `mcp/tools.py::read_dataset` — the seam `query_trending_candidates` was modelled on — returns `result.to_dict(orient="re
- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-upstream-discovery-what-to-package-next/tickets/story-trending-candidates-operator-surface-plan.md`
  summary: `mcp/tools.py::read_dataset` — the seam `query_trending_candidates` was modelled on — returns `result.to_dict(orient="records")` with NO NaN/±inf masking, so every MCP read of a Parquet-backed dataset carrying a null in a numeric column emits the bare, non-RFC-8259 `NaN`/`Infinity` tokens that two separate review passes classed as `high` defects when story 13.3's own path had them.
  evidence: Confirmed by construction and live — `pd.DataFrame({'a':[1.0,None]}).to_dict(orient='records')` yields `{'a': nan}` and `json.dumps` renders it `{"a": NaN}` (run in the pyforge-atlas env, pandas 3.0.5); `tools.py`'s coercion block duck-types DataFrame/Series/ndarray/set into JSON-native SHAPES but never touches cell VALUES. Nulls in numeric columns are the norm across the atlas catalog, not an edge case. NOT patched here: `read_dataset` is deliberately pandas-free to satisfy the AD-7 no-business-logic AST gate, so the fix belongs either in `provenance.py` (a shared json-safe coercion the whole read surface calls) or in an equivalent duck-typed masking step — a seam-wide decision touching every MCP read tool, not a one-file patch in this story. Pre-existing since B3; 13.3's own surface is already immune (its `query.py` masks both NaN and ±inf and pins it with a `parse_constant`-rejecting round-trip). Flagged during the third follow-up review pass on story 13.3's diff (2026-08-10).

  status: open

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (previously un-headed / no id there, bmad-agent-dev step-04 defer append) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-13-4-1: `classify_trending_candidates` can only ever reach a tier via a resolved PyPI name, so a genuinely PyPI-less candidate (
- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-upstream-discovery-what-to-package-next/tickets/story-fixed-source-audit-track-plan.md`
  summary: `classify_trending_candidates` can only ever reach a tier via a resolved PyPI name, so a genuinely PyPI-less candidate (a pure Rust/Go CLI, or a C++ library with no Python bindings) can never reach the Tier-2 outcome `tier-taxonomy.md`'s own definition allows for ("Rust/Go CLI, native/compiled" is listed as Tier-2-eligible with no PyPI-published precondition, unlike Tier-1's explicit "PyPI-published AND" requirement) — it permanently classifies as `no-pypi-artifact`/`unclassified-needs-human` instead.
  evidence: `_classify_row`'s decision tree (Story 13.2) gates every branch on a resolved `pypi_name`; step 1 returns `skip`/`no-pypi-artifact` (or `unclassified-needs-human`) whenever `_resolve_pypi_name` returns `None`, with no path to tier `"2"` from an unresolved name regardless of shape. Two of this story's own nine seeded org-audit candidates (`microsoft/edit`, a Rust CLI; `microsoft/SEAL`, C++/CMake) are plausibly this exact shape. Pre-existing in the Story 13.2 classifier — CAP-4 reuses it unchanged (`<intent-contract>` Never: "No change to classify_trending_candidates's signature, decision tree, helpers") — but newly consequential because a fixed-source org audit is precisely the kind of batch where compiled/no-PyPI candidates are common, unlike the trending feed CAP-2 was originally tuned against. Flagged by the Blind Hunter on story 13.4's diff (2026-08-10, review pass 1).

  status: open

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (previously un-headed / no id there, bmad-agent-dev step-04 defer append) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-13-4-2: The exact-normalized-repo-segment PyPI-name resolution heuristic (`_resolve_pypi_name`, Story 13.2, already an accepted 
- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-upstream-discovery-what-to-package-next/tickets/story-fixed-source-audit-track-plan.md`
  summary: The exact-normalized-repo-segment PyPI-name resolution heuristic (`_resolve_pypi_name`, Story 13.2, already an accepted v1 limitation) false-negatives whenever a repo's real PyPI package name differs from its own repo name — `org-audit-precedent.md`'s own data demonstrates this directly: `agent-framework-core` is listed as already shipped at audit time under the "Already shipped" bucket, while `microsoft/agent-framework` (the repo this story seeds) sits in "Material gaps" as a distinct, separately-tracked entry.
  evidence: `_resolve_pypi_name` normalizes only the bare repo segment (`agent-framework`) and exact-matches it against `pypi_universe.pypi_name` — it has no mechanism to associate a repo with a differently-named PyPI package such as `agent-framework-core`. If the real not-yet-packaged PyPI artifact for `microsoft/agent-framework` is named anything other than exactly `agent-framework`, this story's seeded candidate false-negatives to `no-pypi-artifact` regardless of actual packaging readiness. Pre-existing in the Story 13.2 classifier (its own Design Notes already accepted this v1 limitation and explicitly named "Story 13.4 (org-audit, reusing this classifier)" as a story that might need to revisit it); not introduced by this diff, but the first case where the precedent doc's own evidence demonstrates it concretely rather than hypothetically. Flagged by the Blind Hunter on story 13.4's diff (2026-08-10, review pass 1).

  status: open

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (previously un-headed / no id there, bmad-agent-dev step-04 defer append) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-13-5-1: The two CLI entrypoints now living in `trending_candidates/` enforce incompatible exit-code contracts for the same failu
- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-upstream-discovery-what-to-package-next/tickets/story-downstream-handoff-to-mason-plan.md`
  summary: The two CLI entrypoints now living in `trending_candidates/` enforce incompatible exit-code contracts for the same failure classes — `__main__.py` (Story 13.3, untouched by this diff) maps EVERY failure (a bad filter, `BrokenPipeError`, any other exception) to exit 1 with no distinct "unexpected error" code and no explicit 130 for `KeyboardInterrupt`, while `handoff_main.py` (this story) introduces the NFR-6 0/1/2/130 scheme and specifically maps `BrokenPipeError` to 2 where `__main__.py` maps the identical condition to 1.
  evidence: Confirmed by direct comparison of the two files' `except` blocks. `handoff_main.py` is the MORE correct of the two against `project-context.md`'s own binding NFR-6 convention ("Exit code 1 = policy fail... 2 = error... 130 = interrupted... never use other exit codes"); `__main__.py` predates that convention's application here and was out of this story's scope to change (Never list: no touches to `query.py`/`__main__.py`'s own filter/exit semantics). A consumer (Mason, or any script) gating uniformly on `pyforge.atlas.trending_candidates`'s CLI exit codes across BOTH entrypoints would get different answers from the two for the same failure class today. Flagged by the Blind Hunter on story 13.5's diff (2026-08-10, review pass 1).

  status: open
  note: 2026-11-30 — reopened by the audit of 2026-11-29: MAJOR finding 6 (`trending_candidates/__main__.py:232`) and MINOR finding 6 in the Tier-3 `AUDIT-FINDINGS.md` under pyforge-steward's `implementation-artifacts/deferral-triage-2026-11-29/`, provenance only; the row stays open until its fix lands with a test that failed first (scribe Story 42.2)

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (previously un-headed / no id there, bmad-agent-dev step-04 defer append) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-13-5-2: `scripts/spec_surface_check.py`'s `--write-baseline` has no structural safeguard against stamping a stale or incomplete 
- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-upstream-discovery-what-to-package-next/tickets/story-downstream-handoff-to-mason-plan.md` (repair pass, 2026-08-10)
  summary: `scripts/spec_surface_check.py`'s `--write-baseline` has no structural safeguard against stamping a stale or incomplete baseline — it hashes working-tree bytes rather than the committed git blob, never asserts every currently-governed file for the target spec is actually captured, never cross-checks that the spec's `.memlog.md` names the files being newly baselined, and (per a multi-owner surface) only refreshes the ONE named `--spec`'s entry even when a file is also governed by another spec's glob — and no test pins any of this. This exact failure class (code committed, baseline never re-stamped because the write happened before the new files were `git add`-ed) is what broke this story's deterministic verification and can recur on any future story.
  evidence: Reproduced directly on this story: the previous session's `.memlog.md` entry already documented the 3 new files, but `scripts/.spec-surface-baseline.json`'s `pyforge-atlas/spec-pyforge-atlas` entry never captured their hashes, producing 3 hard `[drift]` findings this repair pass had to fix with a bare re-run of `--write-baseline --spec pyforge-atlas/spec-pyforge-atlas`. Flagged independently by both the Blind Hunter and the Edge Case Hunter reviewing this repair pass's diff (2026-08-10) — Blind Hunter: "the root cause... has no structural preventer... nothing... stops the identical failure from recurring on the very next story"; Edge Case Hunter: sha1 should read `git show HEAD:<path>` not working-tree bytes, and the write path never checks the memlog names the files it is about to baseline. Both empirically checked and NOT live today (a full pre-fix run showed exactly the 3 expected findings and nothing else; a full post-fix run showed 0 findings across all 54 specs) — this defers the missing guardrail, not a live defect.

  status: resolved
  resolution: 2026-11-29 — already fixed: the spec-surface stamp is flocked and names every drifted path. (deferral burn-down, Story 56.1)

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (previously un-headed / no id there, bmad-agent-dev step-04 defer append) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; cited paths 2/2 present; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-13-5-3: `scripts/spec_surface_check.py --write-baseline` does an unlocked read-modify-write of `scripts/.spec-surface-baseline.j
- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-upstream-discovery-what-to-package-next/tickets/story-downstream-handoff-to-mason-plan.md`
  summary: `scripts/spec_surface_check.py --write-baseline` does an unlocked read-modify-write of `scripts/.spec-surface-baseline.json` — two concurrent invocations for different `--spec` targets (plausible under this repo's own documented parallel-BMAD-agent pattern) can race, and the second writer's read (based on the pre-first-writer file) silently drops the first writer's just-stamped entry.
  evidence: `main()`'s `--write-baseline` path (`scripts/spec_surface_check.py` merge block) reads `BASELINE.read_text()` into `merged`, mutates only `args.spec`'s key(s), then does one `BASELINE.write_text(...)` with no file lock or compare-and-swap — a classic last-writer-wins race. Flagged by the Edge Case Hunter reviewing this repair pass's diff (2026-08-10). Not exercised by this repair (single sequential invocation) but plausible given `CLAUDE.md`'s own documented incidents of concurrent BMAD/loop agents mutating shared per-worktree state (e.g. the symlink race of the project switch script on 2026-07-25).

  status: resolved
  resolution: 2026-11-29 — already fixed: the same flock closes the concurrent-stamp race. (deferral burn-down, Story 56.1)

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (previously un-headed / no id there, bmad-agent-dev step-04 defer append) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; cited paths 2/2 present; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-10-5-9: Follow-up review still recommended for 10-5-stamp-advisory-data-with-its-build-provenance-ad-17 after the damping cap was spent
  origin: review-budget-followup
  source_spec: `spec-10-5-stamp-advisory-data-with-its-build-provenance-2.md`
  severity: low
  reason: The follow-up-review damping cap (limits.max_followup_reviews = 1) was spent with the story finalized (status: done, verify green) while the review pass still recommended an independent follow-up. The work was committed by bmad-loop run 20260728-201438-15bd; this entry preserves the lingering recommendation for a deliberate later review.
  status: open
  note: 2026-11-30 — reopened by the audit of 2026-11-29: MINOR finding 3 (the review-budget closures) in the Tier-3 `AUDIT-FINDINGS.md` under pyforge-steward's `implementation-artifacts/deferral-triage-2026-11-29/`, provenance only; the row stays open until its fix lands with a test that failed first (scribe Story 42.2)

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (id `DW-1` there, review-budget-followup) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-10-6-4: Follow-up review still recommended for 10-6-make-run-admission-real-or-stop-claiming-it after the damping cap was spent
  origin: review-budget-followup
  source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-post-audit-remediation-round-3-findings/tickets/story-make-run-admission-real-or-stop-claiming-it-plan.md`
  severity: low
  reason: The follow-up-review damping cap (limits.max_followup_reviews = 1) was spent with the story finalized (status: done, verify green) while the review pass still recommended an independent follow-up. The work was committed by bmad-loop run 20260729-112237-3139; this entry preserves the lingering recommendation for a deliberate later review.
  status: open
  note: 2026-11-30 — reopened by the audit of 2026-11-29: MINOR finding 3 (the review-budget closures) in the Tier-3 `AUDIT-FINDINGS.md` under pyforge-steward's `implementation-artifacts/deferral-triage-2026-11-29/`, provenance only; the row stays open until its fix lands with a test that failed first (scribe Story 42.2)

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (id `DW-2` there, review-budget-followup) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-13-3-7: Follow-up review still recommended for 12-3-trending-candidates-operator-surface-fr-66 after the damping cap was spent
  origin: review-budget-followup
  source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-upstream-discovery-what-to-package-next/tickets/story-trending-candidates-operator-surface-plan.md`
  severity: low
  reason: The follow-up-review damping cap (limits.max_followup_reviews = 2) was spent with the story finalized (status: done, verify green) while the review pass still recommended an independent follow-up. The work was committed by bmad-loop run 20260809-184330-203b; this entry preserves the lingering recommendation for a deliberate later review.
  status: open
  note: 2026-11-30 — reopened by the audit of 2026-11-29: MINOR finding 3 (the review-budget closures) in the Tier-3 `AUDIT-FINDINGS.md` under pyforge-steward's `implementation-artifacts/deferral-triage-2026-11-29/`, provenance only; the row stays open until its fix lands with a test that failed first (scribe Story 42.2)

  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (id `DW-3` there, review-budget-followup) during the pre-shutdown deferred-work audit, pass 2.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-17-1: CAP-1's "a clean run reproduces the inventory" success bar is not freshly re-verified by this story — no quartet runtime code was executed end to end during this change.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-packaging-inventory-intake-engine-governed/tickets/story-the-from-scratch-run-is-a-chartered-capability-plan.md`
  summary: CAP-1's "a clean run reproduces the inventory" success bar is not freshly re-verified by this story — no quartet runtime code was executed end to end during this change.
  evidence: This diff touches zero lines in the quartet's four scripts; no cached external sources (/tmp/ext-src/*) or live OT_IDENTITY_GIST_ID credentials exist in this environment to run a from-scratch pass unattended. The claim is evidenced by the pre-existing identity-2026-08-20 dated tab (2 days old at story time), produced by this same toolchain before this story began — not by fresh execution in this diff. Flagged by the intent-alignment review pass: tickets.toml's Given/Then for 16.1 is compound (a behavioral regeneration clause plus a governance clause), and only the governance clause is built and verified here.
  location: scripts/conda-forge-packaging-inventory-operations_metrics.py
  origin: spec-deferred 1254df4e850a — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-08-23 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-03
  closed_by: Story 27.1
  resolution: Story 27.1

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-10-03 — closed — Story 27.1 (final landing review; re-cited at the fixer's final HEAD); verified: scripts/tests/test_inventory_from_scratch_fixture.py:47 — the derived_artifacts nodes over the fixture Parquet, then the metrics actuator with --live-catalog, CSV and Markdown compared to committed sha256 snapshots (non-zero floors)

### DW-FU-17-2: No rate-limiting/backoff for bulk gh issue create / gh project item-add calls when --create-issues runs live against many missing names.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-packaging-inventory-intake-engine-governed/tickets/story-handoffs-are-execution-ready-plan.md`
  summary: No rate-limiting/backoff for bulk gh issue create / gh project item-add calls when --create-issues runs live against many missing names.
  evidence: This repo has already hit GitHub secondary rate limits under lighter concurrent load (Phase K, 8 workers -> 15% 403s). create_missing_issues fires one issue-create + one project item-add per missing name in a tight loop with no backoff. Gated behind an opt-in flag that requires deliberate attended execution with real credentials -- defer to the first real attended --create-issues run.
  location: scripts/conda-forge-packaging-inventory-operations_ot_identity.py:create_missing_issues
  origin: spec-deferred a416fa142f5f — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-08-23 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-03
  closed_by: Story 27.1
  resolution: Story 27.1

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-10-03 — closed — Story 27.1 (final landing review; re-cited at the fixer's final HEAD); verified: scripts/conda-forge-packaging-inventory-operations_ot_identity.py:236-271 — `_run_gh` paces each gh call (0.25 s) and retries a secondary rate limit with exponential backoff (2 s doubling, at most five retries); pinned by tests/packaging/test_ot_handoffs.py:939 (the exact sleep sequence through two rate-limited answers), tests/packaging/test_ot_handoffs.py:976 (a rate limit that never clears: exactly six calls, backoff 2-32 s, the name reported in not_filed) and tests/packaging/test_ot_handoffs.py:1038 (rate-limit text in stderr, exit 1)

### DW-FU-17-2-2: CANVAS_DIR is a hardcoded absolute path under the operator's home directory, so the canvas writers only work on this machine/account.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-packaging-inventory-intake-engine-governed/tickets/story-handoffs-are-execution-ready-plan.md`
  summary: CANVAS_DIR is a hardcoded absolute path under the operator's home directory, so the canvas writers only work on this machine/account.
  evidence: Pre-existing convention, not introduced by this story: priority.py's own --canvas argparse default already hardcodes the identical "/home/rxm7706/.cursor/projects/.../canvases" path for the Catalog canvas. This story's two new canvas writers follow that same established (if machine-specific) pattern rather than inventing a new one.
  location: scripts/ot_identity_dashboards.py:CANVAS_DIR
  origin: spec-deferred 5ceaa51ab915 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-08-23 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-03
  closed_by: Story 27.1
  resolution: Story 27.1

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-10-03 — closed — Story 27.1 (final landing review; re-cited at the fixer's final HEAD); verified: scripts/conda-forge-packaging-inventory-operations_priority.py:113-130 — the canvas directory resolves from PYFORGE_INVENTORY_CANVAS_DIR (environment, else the local env file); unset skips with a message at scripts/conda-forge-packaging-inventory-operations_priority.py:735-740 and scripts/conda-forge-packaging-inventory-operations_ot_identity.py:704-722

### DW-FU-17-2-3: write_ops_canvas: records whose P/Work falls back to the "?" sentinel are counted in the total but invisible in every per-bucket breakdown table; build_by_type silently drops recipe types outside the fixed RECIPE_TYPE_ORDER list.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-packaging-inventory-intake-engine-governed/tickets/story-handoffs-are-execution-ready-plan.md`
  summary: write_ops_canvas: records whose P/Work falls back to the "?" sentinel are counted in the total but invisible in every per-bucket breakdown table; build_by_type silently drops recipe types outside the fixed RECIPE_TYPE_ORDER list.
  evidence: Mirrors a pre-existing pattern already present in this same file's render() function (verified against the live file, not just the diff). Cosmetic, dashboard-only impact; neither this canvas nor its sibling has any live-rendering verification yet in this environment.
  location: scripts/ot_identity_dashboards.py:write_ops_canvas
  origin: spec-deferred 5682282eafff — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-08-23 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-03
  closed_by: Story 27.1
  resolution: Story 27.1

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-10-03 — closed — Story 27.1 (final landing review; re-cited at the fixer's final HEAD); verified: scripts/ot_identity_dashboards.py:998-1010 — `?` priority/work records get visible buckets and unknown recipe types follow the known ones (scripts/ot_identity_dashboards.py:1021); the dashboards markdown tables keep them too (scripts/ot_identity_dashboards.py:551-552 and src/shared/packages/pyforge-atlas/src/pyforge/atlas/dashboard/identity_gist.py:852), pinned by tests/packaging/test_ot_handoffs.py:1319, tests/packaging/test_ot_handoffs.py:1355 and src/shared/packages/pyforge-atlas/tests/unit/test_dashboard_identity_gist.py:488

### DW-FU-17-2-4: write_workbook_canvas: a pep503-name dict collision keeps only the last matching record, and jfrog_by.setdefault drops duplicate JFrog rows without counting them toward the skip total.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-packaging-inventory-intake-engine-governed/tickets/story-handoffs-are-execution-ready-plan.md`
  summary: write_workbook_canvas: a pep503-name dict collision keeps only the last matching record, and jfrog_by.setdefault drops duplicate JFrog rows without counting them toward the skip total.
  evidence: Same pre-existing-pattern, cosmetic-dashboard rationale as the write_ops_canvas sentinel/order-filtering item above.
  location: scripts/ot_identity_dashboards.py:write_workbook_canvas
  origin: spec-deferred fbab2ab4966a — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-08-23 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-09-01
  closed_by: Story 23.9 (`spec-22-9-quartet-workbook-retirement-thin-actuators-no-openpyxl-in-scripts.md`) — `write_workbook_canvas` rewritten to read `enterprise_jfrog_consumption.parquet` via `load_jfrog_by()`; the openpyxl/`load_workbook`/`jfrog_by.setdefault` collision path deleted (`scripts/ot_identity_dashboards.py`).

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — closed — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; cited paths 1/1 present; ledger status mapped to closed; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-17-2-5: write_workbook_canvas's "Needs a staged-recipes PR" bucket excludes JFrog names with no identity match at all, inconsistent with the neither_rows bucket in the same function which does include them.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-packaging-inventory-intake-engine-governed/tickets/story-handoffs-are-execution-ready-plan.md`
  summary: write_workbook_canvas's "Needs a staged-recipes PR" bucket excludes JFrog names with no identity match at all, inconsistent with the neither_rows bucket in the same function which does include them.
  evidence: `if ident_row and not on_cf and not has_pr` requires a truthy ident_row, so a JFrog name with zero identity-tab match -- arguably the strongest "needs packaging" signal -- never appears in need_pr, while neither_rows counts exactly that case.
  location: scripts/ot_identity_dashboards.py:write_workbook_canvas
  origin: spec-deferred 8597dceacf93 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-08-23 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-09-01
  closed_by: Story 23.9 — function deleted and replaced; the staged-recipes gap logic now lives only in the export-driven `load_jfrog_by` + identity join path shared with `render()` (`scripts/ot_identity_dashboards.py`).

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — closed — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; cited paths 1/1 present; ledger status mapped to closed; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-17-2-6: No try/finally around the second load_workbook() call in write_workbook_canvas -- a mid-loop exception skips wb.close() and leaks the file handle.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-packaging-inventory-intake-engine-governed/tickets/story-handoffs-are-execution-ready-plan.md`
  summary: No try/finally around the second load_workbook() call in write_workbook_canvas -- a mid-loop exception skips wb.close() and leaks the file handle.
  evidence: Minor resource leak in a short-lived CLI process; real but low real-world impact.
  location: scripts/ot_identity_dashboards.py:write_workbook_canvas
  origin: spec-deferred 7e75cc105aef — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-08-23 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-09-01
  closed_by: Story 23.9 — `load_workbook` removed from `write_workbook_canvas`; catalog source counts read from `inventory_universe.parquet` instead (`scripts/ot_identity_dashboards.py`).

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — closed — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; cited paths 1/1 present; ledger status mapped to closed; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-17-2-7: _CANVAS_PREFIX is duplicated as a separate string literal in ot_identity_dashboards.py instead of being imported from priority.py, where the original copy lives.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-packaging-inventory-intake-engine-governed/tickets/story-handoffs-are-execution-ready-plan.md`
  summary: _CANVAS_PREFIX is duplicated as a separate string literal in ot_identity_dashboards.py instead of being imported from priority.py, where the original copy lives.
  evidence: Drift risk between the two copies; mitigated but not eliminated by a new test (test_write_ops_canvas_empty_records_is_valid_and_schema_shaped) that asserts the two are byte-identical.
  location: scripts/ot_identity_dashboards.py:_CANVAS_PREFIX
  origin: spec-deferred 8b4c28559f93 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-08-23 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-03
  closed_by: Story 27.1
  resolution: Story 27.1

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-10-03 — closed — Story 27.1 (final landing review; re-cited at the fixer's final HEAD); verified: scripts/ot_identity_dashboards.py:742 — `_CANVAS_PREFIX` is the priority script's own definition, imported

## DW-CANOPY-2026-08-24 — Phase 5 Canopy obligations recorded (atlas station); `lane1-serves-dw-h3` answered no (2026-08-25)

- source_spec: `docs/dreams/pyforge-unifying-strategy.md` Phase 5; `sprint-change-proposal-2026-08-24-canopy.md`
  summary: Headless/express `bmad-agent-po` for station **pyforge-atlas** records how atlas
    relates to the Platform Canopy (`src/platform/`) without re-scoping steward Epics 18–30. Atlas
    Epics 1–17 stand; **no atlas Epic 18** copies steward work. Five obligations are bound in
    `tickets.toml` § *Canopy obligations (2026-08-24)* and summarized here.
  obligations:
    - mcp: atlas `build_server()` is mounted by steward Story 21.2 — atlas does not build a second server
    - cap7-boards: host boards use `pyforge.steward.dashboard` only; Vizro CLI boards stay outside the host (non-goal)
    - bs5-duckdb: single-writer + `read_only=True` is atlas-local; steward Story 25.2 owns the absence-test — cooperate, do not duplicate
    - five-tier: CLI exists; steward Epics 19/21/29 supply portal `/stations/atlas/`, MCP face, SKF skill, persona — no second chrome or extra public port in atlas
  joint_open_question:
    id: lane1-serves-dw-h3
    status: answered-no
    answered: 2026-08-25
    parties: [pyforge-steward, pyforge-atlas]
    question: Whether Canopy Lane 1 (Guildhall Wagtail) serves, replaces, or merely coexists with
      the Epic 16 / `spec-wagtail-corporate-brain` narrow DW-H3 contract (`LaSuiteClient` frozen REST —
      `POST /api/v1/documents/` etc.).
    answer: **No.** Host Wagtail is `/cms/` (admin, documents, images, pages). Those routes are not
      the La Suite Docs REST client. Lane 1 does not satisfy DW-H3. Constraint unchanged: Canopy
      Lane 1 must **not** absorb or re-mint `spec-wagtail-corporate-brain`.
  dw_h3: DW-H3 (live server that speaks `LaSuiteClient` REST + credential + httpx opener bring-up)
    remains **open** — unchanged by this answer; closes only when the attended bring-up runs and
    passes per Epic 16 / DW-H3.
  evidence: steward `spec-pyforge-unifying-strategy` Open Questions 2026-08-25;
    `src/shared/packages/pyforge-atlas/src/pyforge/atlas/factory/lasuite.py`
  status: open
  verified: 2026-08-25 — `lane1-serves-dw-h3` answered **no**; DW-H3 still open; canopy MCP/board/DuckDB
    obligations unchanged.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec present; cited paths 3/3 present; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-OM-2026-08-24 — Operating-model obligations (all eight stations)

- source_spec: cross-cutting (pyforge-unifying-strategy Grounding Q1–Q8; steward SCP operating-model, §6 revisited)
  summary: Estate OM + CAP-18: shared hook-spec in pyforge-core; Warden Epic 9 is the PR-gate retrofit; this station extracts one process hook spec (today's backend = default plugin).
  owner: station planning (this file) + steward (Canopy FRs) + warden (PR-gate hook specs)
  status: open
  recorded: 2026-08-24
  close_when: steward S-32.1 done; atlas S-18.1 done (Kedro hooks mapped to shared contract; no pipeline PR-gate); no competing CI verdict

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-19-2: Host chrome does not load an HTMX runtime, so hx-* poll attributes are markup-only.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-atlas-owns-its-skill-persona-and-one-portal-job/tickets/story-first-portal-slice-one-inventory-run-row-plan.md`
  summary: Host chrome does not load an HTMX runtime, so hx-* poll attributes are markup-only.
  evidence: django_pyforge/base.html is read-only for this story and has no htmx script. First paint is server-rendered and satisfies the GET AC without JS.
  location: src/shared/packages/django-pyforge/src/django_pyforge/templates/django_pyforge/base.html
  origin: spec-deferred 039beea183ee — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-08-28 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.3 (spec-27-3-the-read-surfaces-render-what-design-specifies-on-real-data)
  resolution: Story 27.3 vendored the runtime into the host chrome.
    `src/shared/packages/django-pyforge/src/django_pyforge/templates/django_pyforge/base.html`
    now loads htmx 2.0.9 with a deferred `{% static 'django_pyforge/vendor/htmx.min.js' %}`
    script tag, served from this package's own static dir -- never a CDN: the portal must render
    and poll on a host with no egress, and a third-party script tag in the chrome is a
    supply-chain surface on every page. The file is byte-identical to the copy `src/platform`
    already serves, so the portal behaves the same standalone and inside the platform host; the
    gate asserts both that and the absence of any remote asset URL in the chrome. The portal's
    `hx-*` poll attributes are no longer markup-only.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-10-04 — closed — Story 27.3 vendored the runtime into the host chrome. Verified: src/shared/packages/django-pyforge/src/django_pyforge/templates/django_pyforge/base.html:17; src/shared/packages/django-pyforge/src/django_pyforge/static/django_pyforge/vendor/htmx.min.js (51332 bytes, htmx version 2.0.9); gate src/shared/packages/pyforge-atlas/tests/meta/test_portal_inventory_row.py:109 (5 passed).

### DW-FU-20-1: Stack-up PlaneBoot.library is a lock token whose query methods raise raw duckdb closed-connection errors once the connection yields to the HTTP face; consider a typed yielded-state guard, and/or the server-on-:memory: + exec-API ATTACH-read-only design (with autoinstall/autoload_known_extensions=false) as a route to two concurrently usable faces.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-query-plane-meets-the-query-surfaces/tickets/story-one-boot-script-raises-both-plane-faces-plan.md`
  summary: Stack-up PlaneBoot.library is a lock token whose query methods raise raw duckdb closed-connection errors once the connection yields to the HTTP face; consider a typed yielded-state guard, and/or the server-on-:memory: + exec-API ATTACH-read-only design (with autoinstall/autoload_known_extensions=false) as a route to two concurrently usable faces.
  evidence: duckdb 1.5.5 refuses any second cross-process open while a read-write connection is held (verified live 2026-08-27), so the boot yields the in-process connection before launching duckdb-server (recorded handling, Design Notes); a caller using boot.library after the yield gets an untyped closed-connection error, and connect_reader from other processes also fails while the HTTP face lives. Surfaced by the 2026-08-27 review pass (intent-alignment + edge-case reviewers); concurrent-usability proof is Story 20.2's face-parity scope per the intent's Never clause.
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/query_plane_boot.py
  origin: spec-deferred b1c23c7b7c85 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-08-28 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.3 (spec-27-3-the-read-surfaces-render-what-design-specifies-on-real-data)
  resolution: Story 27.3 took the typed-guard route the entry's first option names (not the
    server-on-:memory: + ATTACH redesign). `duckdb_writer.ConnectionYielded` is a new typed
    error; `LockedDuckDB.yield_connection(to=...)` records WHERE the connection went before
    closing it, and `__getattr__` then raises `ConnectionYielded` naming the attribute and the
    HTTP endpoint to query instead -- in place of duckdb's bare "Connection already closed".
    `boot_query_plane` calls it with the live endpoint string. The lock is still held (a second
    cross-process writer is still refused) and `close()` still releases it.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-10-04 — closed — Story 27.3 took the typed-guard route the entry's first option names (not the server-on-:memory: + ATTACH redesign). Verified: src/shared/packages/pyforge-atlas/src/pyforge/atlas/duckdb_writer.py:27 (ConnectionYielded), :87 (yield_connection); src/shared/packages/pyforge-atlas/src/pyforge/atlas/query_plane_boot.py:222; gate src/shared/packages/pyforge-atlas/tests/unit/test_query_plane_boot.py:126 (23 passed).

### DW-FU-20-2: tickets.toml still shows Story 20.2 (and 20.1) as "Status: backlog" even though the spec/ledger have progressed past that.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-query-plane-meets-the-query-surfaces/tickets/story-face-parity-is-part-of-done-plan.md`
  summary: tickets.toml still shows Story 20.2 (and 20.1) as "Status: backlog" even though the spec/ledger have progressed past that.
  evidence: Confirmed by grep: tickets.toml:1801 reads "Status: backlog" for Story 20.2, and 20.1's entry (tickets.toml:1791) shows the same staleness despite 20.1 being fully done (the tracked ledger + its spec file both say done). This story's own commits don't touch tickets.toml's Status field either -- that field is evidently synced on a separate, coarser cadence than per-story implementation work.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/tickets.toml:1791,1801
  origin: spec-deferred fbbbda30d131 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-08-28 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.4
  resolution: Story 27.4

  verified: 2026-10-04 — closed — Story 27.4; verified: src/shared/packages/pyforge-atlas/tests/meta/test_planning_record.py:108

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-20-2-2: The parity fixture only exercises INTEGER/VARCHAR/DOUBLE columns, not the data types most prone to silently diverging across the HTTP face's JSON wire format (NULL, DATE/TIMESTAMP, DECIMAL, BLOB).

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-query-plane-meets-the-query-surfaces/tickets/story-face-parity-is-part-of-done-plan.md`
  summary: The parity fixture only exercises INTEGER/VARCHAR/DOUBLE columns, not the data types most prone to silently diverging across the HTTP face's JSON wire format (NULL, DATE/TIMESTAMP, DECIMAL, BLOB).
  evidence: FIXTURE_TABLE in tests/query_plane/test_face_parity.py is `(id INTEGER, label VARCHAR, amount DOUBLE)` with three non-null rows. The story's own Problem statement is specifically about the HTTP face silently diverging from the library face without anyone noticing -- NULL/date/decimal round-tripping through JSON is a classic source of exactly that kind of silent divergence, and the current fixture can't exercise it. The gate's core mechanism (seeded-divergence detection) is still proven correct via the DOUBLE column, so this is a thoroughness gap, not a correctness defect.
  location: src/shared/packages/pyforge-atlas/tests/query_plane/test_face_parity.py:49-67
  origin: spec-deferred 960735f131e6 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-08-28 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.3 (spec-27-3-the-read-surfaces-render-what-design-specifies-on-real-data)
  resolution: Story 27.3 widened the fixture to `(id INTEGER, label VARCHAR, amount DOUBLE,
    released DATE, observed TIMESTAMP, price DECIMAL(12,3), digest BLOB)` with an all-NULL row,
    and added a query per type. Doing so showed the entry's suspicion was right and then some:
    over the JSON wire format a BLOB arrives as `{}` and dates/decimals are lossily re-encoded,
    so a parity gate on JSON could not have compared these types at all. The gate therefore asks
    the face for `type: "arrow"` and reads the Arrow IPC stream with pyarrow -- the lossless
    transport the server already ships -- and the two faces then agree value-for-value. A seeded
    divergence in EACH typed column is driven as its own case, so the gate is proven able to
    fail per type, not just to pass.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-10-04 — closed — Story 27.3 widened the fixture to `(id INTEGER, label VARCHAR, amount DOUBLE, released DATE, observed TIMESTAMP, price DECIMAL(12,3), digest BLOB)` with an all-NULL row, and added a query per type. Verified: src/shared/packages/pyforge-atlas/tests/unit/query_plane/test_face_parity.py:133 (TYPED_DIVERGENCES), :398 (5 parametrized divergence cases); 8 passed in 6.89s.

### DW-FU-20-2-3: A TOCTOU race exists between `_port_is_free(DEFAULT_PORT)` and `boot_query_plane`'s actual bind of that same hard-coded port.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-query-plane-meets-the-query-surfaces/tickets/story-face-parity-is-part-of-done-plan.md`
  summary: A TOCTOU race exists between `_port_is_free(DEFAULT_PORT)` and `boot_query_plane`'s actual bind of that same hard-coded port.
  evidence: If something else grabs port 3000 in the window between the pre-check and the real duckdb-server launch, the failure surfaces as an opaque `pytest.fail("duckdb-server exited at startup...")` rather than a clear "port was stolen" diagnostic. This mirrors the same pre-existing pattern already accepted in tests/test_query_plane_boot.py (Story 20.1) -- not introduced uniquely by this diff, and low-probability given tests run against ephemeral tmp_path DBs.
  location: src/shared/packages/pyforge-atlas/tests/query_plane/test_face_parity.py:228-229
  origin: spec-deferred 47b29c1a278d — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-08-28 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.3 (spec-27-3-the-read-surfaces-render-what-design-specifies-on-real-data)
  resolution: Story 27.3 removed the race by removing the shared port from the gate. The parity
    gate no longer probes and then binds `DEFAULT_PORT`: it takes an EPHEMERAL port from the
    kernel (bind to :0, read the number back) and passes it to an injected launcher that runs
    the shipped `pkg.server.server` with `socketify.App.listen` bound to that port --
    `duckdb-server` exposes no port flag, so this is how its own server is reused rather than
    reimplemented. `_port_is_free` is gone from the gate. The one test that deliberately
    exercises the REAL hard-coded-port launch site keeps its guard, because that port is what it
    is testing.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-10-04 — closed — Story 27.3 removed the race by removing the shared port from the gate. Verified: src/shared/packages/pyforge-atlas/tests/unit/query_plane/test_face_parity.py:348 (test_the_gate_runs_on_an_ephemeral_port_never_the_hard_coded_default); 8 passed.

### DW-FU-20-3: dashboard/app.py's PAGE_INVENTORY notes, dashboard/__init__.py's module docstring, and a provenance comment at app.py:243 still describe the packages-backed pages as "renders empty until the composed store lands (DW-D2)", now stale relative to DW-D2-2's closure by this story.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-query-plane-meets-the-query-surfaces/tickets/story-named-pipeline-derivation-of-the-dashboard-store-plan.md`
  summary: dashboard/app.py's PAGE_INVENTORY notes, dashboard/__init__.py's module docstring, and a provenance comment at app.py:243 still describe the packages-backed pages as "renders empty until the composed store lands (DW-D2)", now stale relative to DW-D2-2's closure by this story.
  evidence: This story's spec explicitly forbids modifying dashboard/app.py's page set or PAGE_INVENTORY ("Never" clause) -- that is reserved for Story 20.5, which is explicitly gated on this story. dashboard/__init__.py's docstring carries the same "BSL-wired SHELL" framing but is not covered by an explicit Never clause; left unchanged here for consistency with the same page-inventory documentation set Story 20.5 will touch. Purely comment/docstring text, no functional impact.
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/dashboard/app.py:13-19,68-90,243; src/shared/packages/pyforge-atlas/src/pyforge/atlas/dashboard/__init__.py:10-13
  origin: spec-deferred fff73eb6b482 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-08-28 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.3 (spec-27-3-the-read-surfaces-render-what-design-specifies-on-real-data)
  resolution: Story 27.3 de-staled all three. `PAGE_INVENTORY`'s notes no longer say "renders
    empty until the composed store lands (DW-D2)"; each now states what its page actually reads
    and, where a DESIGN control has no backing column, names that gap instead.
    `dashboard/__init__.py`'s module docstring records the declared controls, the live-scan
    submit path and the landmark chrome. The provenance comment block now points at the gate
    that pins the one-page-one-constant rule. `data.py`'s `load_scan_project` /
    `load_env_inspect` docstrings, which asserted that no in-dashboard submit was wired, now
    describe the submit that is.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-10-04 — closed — Story 27.3 de-staled all three. Verified: src/shared/packages/pyforge-atlas/src/pyforge/atlas/dashboard/__init__.py:15; src/shared/packages/pyforge-atlas/src/pyforge/atlas/dashboard/data.py:294 (load_scan_project), :316 (load_env_inspect); src/shared/packages/pyforge-atlas/src/pyforge/atlas/dashboard/app.py:120 (PAGE_INVENTORY notes).

### DW-FU-20-3-2: README.md's "Status" line ("8 Kedro pipelines live") already omitted the pre-existing artifactory_downloads and query_plane_cache pipelines before this story; this story adds a 9th/10th pipeline (semantic_packages) without correcting that inventory.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-query-plane-meets-the-query-surfaces/tickets/story-named-pipeline-derivation-of-the-dashboard-store-plan.md`
  summary: README.md's "Status" line ("8 Kedro pipelines live") already omitted the pre-existing artifactory_downloads and query_plane_cache pipelines before this story; this story adds a 9th/10th pipeline (semantic_packages) without correcting that inventory.
  evidence: Pre-existing drift, not introduced by this story -- confirmed the README already undercounted by 2 before this diff. Worsened by one more omission. No functional impact; a documentation-completeness item best fixed as one pass across all undercounted pipelines rather than piecemeal per-story.
  location: src/shared/packages/pyforge-atlas/README.md:14-17
  origin: spec-deferred d245c8cb57f9 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-08-28 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.3 (spec-27-3-the-read-surfaces-render-what-design-specifies-on-real-data)
  resolution: Story 27.3 corrected the count and gated it. README's Status line read "8 Kedro
    pipelines live" and named eight while eleven were registered -- `artifactory_downloads`,
    `query_plane_cache` and `semantic_packages` had each been added with no doc edit. It now
    names all eleven, and a new test parses that line and compares it against
    `find_pipelines()`'s own discovery, in both directions, with the count cross-checked against
    the names it lists. The bootstrap section's separate "eight" is correct (that task
    deliberately excludes the entry-scoped `universal_sbom` and the two downstream
    composition/cache pipelines) and is pinned so it cannot be mistaken for drift.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-10-04 — closed — Story 27.3 corrected the count and gated it. Verified: src/shared/packages/pyforge-atlas/README.md:16; gate src/shared/packages/pyforge-atlas/tests/unit/test_pipeline_inventory.py:38 (3 passed).

### DW-FU-20-3-3: test_nodes.py's duplicate-key test (test_duplicate_conda_name_across_joined_inputs_does_not_fan_out_the_population) only exercises duplicate keys in core_packages_enumerated/core_latest_status, not in core_downloads, core_feedstock_attribution, or vcs_archived_feedstocks.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-query-plane-meets-the-query-surfaces/tickets/story-named-pipeline-derivation-of-the-dashboard-store-plan.md`
  summary: test_nodes.py's duplicate-key test (test_duplicate_conda_name_across_joined_inputs_does_not_fan_out_the_population) only exercises duplicate keys in core_packages_enumerated/core_latest_status, not in core_downloads, core_feedstock_attribution, or vcs_archived_feedstocks.
  evidence: A thoroughness gap, not a correctness defect: nodes.py already calls .drop_duplicates("conda_name") on every one of those three inputs before merging, so the fan-out guard exists in code: the gap is only in explicit test coverage proving it for the other three inputs.
  location: src/shared/packages/pyforge-atlas/tests/pipelines/semantic_packages/test_nodes.py
  origin: spec-deferred 867782247fa3 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-08-28 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.3 (spec-27-3-the-read-surfaces-render-what-design-specifies-on-real-data)
  resolution: Story 27.3 closed the coverage gap the entry describes (the fan-out guard already
    existed in code; only the proof was missing). Two cases were added: one exercising duplicate
    keys in each of the three remaining joined inputs -- `core_feedstock_attribution`,
    `vcs_archived_feedstocks` (read as a membership set) and `core_downloads` -- and one with
    duplicates in every input at once. Both use CONFLICTING duplicates, so `drop_duplicates`'s
    first-wins resolution is pinned rather than left looking coincidental: a would-be fan-out
    shows up as both an extra row and an ambiguous value.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-10-04 — closed — Story 27.3 closed the coverage gap the entry describes (the fan-out guard already existed in code; only the proof was missing). Verified: src/shared/packages/pyforge-atlas/tests/unit/pipelines/semantic_packages/test_nodes.py:115 (and the all-inputs case below it); 8 passed.

### DW-FU-20-4: tickets.toml still shows Story 20.4 (and 20.5) as "Status: backlog" even though the spec/ledger have progressed past that -- the same known tickets.toml-staleness pattern recorded by Stories 20.2/20.3's own specs.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-query-plane-meets-the-query-surfaces/tickets/story-the-cis-two-spine-specs-exist-plan.md`
  summary: tickets.toml still shows Story 20.4 (and 20.5) as "Status: backlog" even though the spec/ledger have progressed past that -- the same known tickets.toml-staleness pattern recorded by Stories 20.2/20.3's own specs.
  evidence: tickets.toml's own convention (per Stories 20.2/20.3) is that per-story "Status:" lines are regenerated by bmad-agent-po, not hand-edited by a single-story dispatch; this story follows the same precedent rather than hand-patching tickets.toml.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/tickets.toml:1821,1830
  origin: spec-deferred a2d10372b67b — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-08-28 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.4
  resolution: Story 27.4

  verified: 2026-10-04 — closed — Story 27.4; verified: src/shared/packages/pyforge-atlas/tests/meta/test_planning_record.py:108

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-20-4-2: The "19 unshipped pages" enumeration required deriving which of the 28 legacy CLI questions are still unaddressed and reconciling that against the literal tickets.toml arithmetic (28 minus PAGE_INVENTORY's length of 9) -- the two numbers do not trivially agree because 2 of PAGE_INVENTORY's 9 entries (estate-cache, factory-status) are not CLI ports, leaving 21 genuinely-unaddressed CLI questions, not 19. DESIGN.md documents the derivation and the one consolidation (platform-breakdown + pyver-breakdow

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-query-plane-meets-the-query-surfaces/tickets/story-the-cis-two-spine-specs-exist-plan.md`
  summary: The "19 unshipped pages" enumeration required deriving which of the 28 legacy CLI questions are still unaddressed and reconciling that against the literal tickets.toml arithmetic (28 minus PAGE_INVENTORY's length of 9) -- the two numbers do not trivially agree because 2 of PAGE_INVENTORY's 9 entries (estate-cache, factory-status) are not CLI ports, leaving 21 genuinely-unaddressed CLI questions, not 19. DESIGN.md documents the derivation and the one consolidation (platform-breakdown + pyver-breakdow
  evidence: See DESIGN.md § 0 and § 6 (page-count reconciliation table) for the full derivation and citations (canonical script list, mcp-tools.md, atlas-phases-overview.md § 3.3).
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/DESIGN.md#0-how-carson-and-maya-derived-19
  origin: spec-deferred 3ef01fe75c87 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-08-28 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.4
  resolution: Story 27.4

  verified: 2026-10-04 — closed — Story 27.4; verified: src/shared/packages/pyforge-atlas/tests/meta/test_planning_record.py:66

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-20-4-3: The vendored `bmad-creative-agent-director/template.md` (copied into `.claude/skills/` by `bmad-creative-agent-director`, part of the `bmad-creative-intelligence-suite` v0.3.1 conda package) renders a `{{project_name}}` title placeholder that no step of the skill's own SKILL.md ever resolves -- Step 4 "Load Config" only resolves `output_folder`/`user_name`/ `communication_language`/`date`, unlike the sibling CIS workflows (`innovation-strategy`'s `{{company_name}}`, `problem-solving`'s `{{problem_title}}`) whic

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-query-plane-meets-the-query-surfaces/tickets/story-the-cis-two-spine-specs-exist-plan.md`
  summary: The vendored `bmad-creative-agent-director/template.md` (copied into `.claude/skills/` by `bmad-creative-agent-director`, part of the `bmad-creative-intelligence-suite` v0.3.1 conda package) renders a `{{project_name}}` title placeholder that no step of the skill's own SKILL.md ever resolves -- Step 4 "Load Config" only resolves `output_folder`/`user_name`/ `communication_language`/`date`, unlike the sibling CIS workflows (`innovation-strategy`'s `{{company_name}}`, `problem-solving`'s `{{problem_title}}`) whic
  evidence: `.claude/skills/bmad-creative-agent-director/template.md` line 1 (`{{project_name}}`) against `.claude/skills/bmad-creative-agent-director/SKILL.md` Step 4 "Load Config", which never resolves that key; confirmed the skill files are byte-identical to `.pixi/envs/local-recipes/share/bmad-creative-intelligence-suite/skills/bmad-creative-agent-director/`, i.e. the bug is upstream in the conda package, not introduced by this story's install step.
  location: .claude/skills/bmad-creative-agent-director/template.md:1
  origin: spec-deferred 9ac040d8d84d — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-08-28 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.4
  resolution: Story 27.4

  verified: 2026-10-04 — closed — Story 27.4; verified: _bmad/custom/bmad-creative-agent-director.toml:7

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; cited paths 3/3 present; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-09-06 — still-open — semantic re-read against live code at HEAD d7faf964fb, post-refresh (Story 46.8's `steward provision --module cis --json` re-run, which refreshed all 10 installed CIS skills from the packaged revision -- the conda package is now pinned `>=0.3.2`, up from the entry's original v0.3.1 citation): `.claude/skills/bmad-creative-agent-director/template.md:1` still renders `{{project_name}}`, and `.claude/skills/bmad-creative-agent-director/SKILL.md` Step 4 "Load Config" still resolves only `output_folder`/`user_name`/`communication_language`/`date` -- no step resolves `project_name`. The v0.3.2 bump (which added the `resolve_customization.py --project-root` flag) did not touch this unrelated placeholder bug. Confirmed still upstream in the packaged `bmad-creative-intelligence-suite` skill, not introduced by the refresh. Stays open.

### DW-FU-20-4-4: No automated check in this repo verifies that a Story's `done` status or a `deferred-work-ledger.md` `resolution:` closure claim is actually backed by the artifact it cites -- a future single-story dispatch could mark a planning story "done" and close its DW entry on a false self-report (e.g. claiming N pages covered when fewer actually landed) and nothing in `pyforge-doctor`'s ledger source or `fleet_scan.py`'s `scan_deferred`/`parse_sprint_status` would catch it; both only c

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-query-plane-meets-the-query-surfaces/tickets/story-the-cis-two-spine-specs-exist-plan.md`
  summary: No automated check in this repo verifies that a Story's `done` status or a `deferred-work-ledger.md` `resolution:` closure claim is actually backed by the artifact it cites -- a future single-story dispatch could mark a planning story "done" and close its DW entry on a false self-report (e.g. claiming N pages covered when fewer actually landed) and nothing in `pyforge-doctor`'s ledger source or `fleet_scan.py`'s `scan_deferred`/`parse_sprint_status` would catch it; both only c
  evidence: `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ledger.py::gather` (lines 149-261) only flags a key that was `TERMINAL` at baseline and drops out of `TERMINAL` at head; a `backlog -> done` transition never enters that check. `scripts/fleet_scan.py`'s `scan_deferred` only requires a `resolution:`/`verified:` line to exist to count an entry `triaged`/`closed` -- it never greps the cited artifact paths for matching content.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ledger.py:149
  origin: spec-deferred 130f6c75a3c1 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-08-28 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.4
  resolution: Story 27.4

  verified: 2026-10-04 — closed — Story 27.4; verified: src/shared/packages/pyforge-atlas/tests/meta/test_planning_record.py:188

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; cited paths 1/1 present; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-20-5: All 19 new pages use the SAME minimal Card+AgGrid shape as the original 9 pages (`_data_page`/`_shell_page`, per the Code Map's "the exact pattern every new page must follow"), not DESIGN.md/EXPERIENCE.md's richer per-page interactive layouts (visible Filter rows, Graph charts, a distribution-breakdown dimension-selector radio control, click-to-filter chart segments, expand-in-place per-signal breakdowns, staged upload/submit controls). This is the single largest scope judgment call in this stor

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-query-plane-meets-the-query-surfaces/tickets/story-port-the-remaining-nineteen-vizro-pages-plan.md`
  summary: All 19 new pages use the SAME minimal Card+AgGrid shape as the original 9 pages (`_data_page`/`_shell_page`, per the Code Map's "the exact pattern every new page must follow"), not DESIGN.md/EXPERIENCE.md's richer per-page interactive layouts (visible Filter rows, Graph charts, a distribution-breakdown dimension-selector radio control, click-to-filter chart segments, expand-in-place per-signal breakdowns, staged upload/submit controls). This is the single largest scope judgment call in this stor
  evidence: dashboard/app.py's docstring + Code Map § "the exact pattern every new page must follow"; every new PageDef's `note` cites its DESIGN.md section for the deferred richer layout (e.g. distribution-breakdown's dimension-selector, universe-sbom's pagination, scan-project/env-inspect's upload controls).
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/dashboard/app.py (all 19 new `_data_page` calls)
  origin: spec-deferred 17aab2c827dd — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-08-28 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.3 (spec-27-3-the-read-surfaces-render-what-design-specifies-on-real-data)
  resolution: Story 27.3 gave `PageDef` the two declarations DESIGN.md's Layout bullets specify
    -- `filters` (one `vm.Filter` per loader column) and `chart` (one `vm.Graph` via the new
    `ChartDef`) -- and `_data_page` now renders both. Seven pages declare a control
    (cve-watcher, version-downloads, release-cadence, find-alternative, adoption-stage,
    distribution-breakdown, universe-sbom); `_declared_filters` refuses a declared column the
    loader does not project, and skips one with no non-null values because vizro 0.1.60's
    `Filter.pre_build` cannot build over an empty frame (its own `TODO: Enable empty data_frame
    handling`) -- an honest-empty page carries no Filter exactly as it carries no rows. The gate
    parses DESIGN.md itself rather than restating it, so drift reds from either side. A DESIGN
    control with no backing loader column stays NAMED in that page's `note`, not silently
    dropped (cve-watcher's maintainer filter, release-cadence's long `window` dimension).

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-10-04 — closed — Story 27.3 gave `PageDef` the two declarations DESIGN.md's Layout bullets specify -- `filters` (one `vm.Filter` per loader column) and `chart` (one `vm.Graph` via the new `ChartDef`) -- and `_data_page` now renders both. Verified: src/shared/packages/pyforge-atlas/src/pyforge/atlas/dashboard/app.py:88 (ChartDef), :117 (PageDef.filters), :437 (_declared_chart), :445 (_declared_filters); gate src/shared/packages/pyforge-atlas/tests/integration/dashboard/test_dashboard_controls.py:82,93 (41 passed); rendered against real rows at src/shared/packages/pyforge-atlas/tests/integration/dashboard/test_dashboard_e2e.py:216.

### DW-FU-20-5-2: The 2 live-scan-artifact pages (scan-project, env-inspect) read the LATEST cached per-invocation result via the same honest-empty BSL seam as every other shell page, but do NOT wire an actual in-dashboard submit control that triggers a new scan (a Dash callback invoking scan_project.py/env_inspect.py as a subprocess). DESIGN.md / EXPERIENCE.md describe an upload/path input as the primary interaction; building that live-invocation wiring is a materially larger, separate engineering effort (a new

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-query-plane-meets-the-query-surfaces/tickets/story-port-the-remaining-nineteen-vizro-pages-plan.md`
  summary: The 2 live-scan-artifact pages (scan-project, env-inspect) read the LATEST cached per-invocation result via the same honest-empty BSL seam as every other shell page, but do NOT wire an actual in-dashboard submit control that triggers a new scan (a Dash callback invoking scan_project.py/env_inspect.py as a subprocess). DESIGN.md / EXPERIENCE.md describe an upload/path input as the primary interaction; building that live-invocation wiring is a materially larger, separate engineering effort (a new
  evidence: dashboard/data.py::load_scan_project / load_env_inspect docstrings state this explicitly; PageDef notes for both pages in app.py carry the same "forward-looking work, not wired here" language, mirroring DESIGN.md's own precedent for add-handoff / library-futures' deferred multi-agent claim/lock coordination.
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/dashboard/data.py (load_scan_project, load_env_inspect); dashboard/app.py PAGE_INVENTORY notes for scan-project/env-inspect
  origin: spec-deferred d17a66db7038 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-08-28 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.3 (spec-27-3-the-read-surfaces-render-what-design-specifies-on-real-data)
  resolution: Story 27.3 wired the submit. `dashboard/scan_submit.py` is the new module: a path
    field (`vm.UserInput`) + Run button (`vm.Button` -> `vm.Action`) per live-scan page, running
    the CLI through `pyforge.core.process.PosixProcess` -- the ONE sanctioned subprocess seam,
    so the atlas package still imports `subprocess` nowhere outside `query_plane_boot.py`'s
    exempted launch site (AD-4). Each CLI's `--json` payload is reshaped by a PURE normalizer
    into exactly the columns that page's BSL loader declares, then written to the page's own
    cached Parquet via a staging file + `os.replace`. `env-inspect` runs both of its declared
    modes (`--licenses`, `--security`) and joins them on the package name. A refusal (unknown
    page, empty path, absent path) starts nothing; a non-zero exit or an unreadable payload is a
    `failed` submission that leaves the previous cached result in place -- never a fabricated
    row.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-10-04 — closed — Story 27.3 wired the submit. Verified: src/shared/packages/pyforge-atlas/src/pyforge/atlas/dashboard/scan_submit.py:191 (submit_scan); src/shared/packages/pyforge-atlas/src/pyforge/atlas/dashboard/app.py:508 (_scan_action), :536 (_scan_page); gates src/shared/packages/pyforge-atlas/tests/unit/test_scan_submit.py:69,130 (18 passed) and src/shared/packages/pyforge-atlas/tests/integration/dashboard/test_dashboard_e2e.py:237.

### DW-FU-20-5-3: The §2.1 semantic-HTML/ARIA browser-agent navigation check found a REAL, pre-existing accessibility gap while driving the actual rendered DOM: Vizro's shipped page-select control is a `<div>`-based accordion, not a native `<nav>`/`role="navigation"` landmark (the one literal `<nav>` tag on the page is an empty, hidden top navbar Vizro doesn't use), and page content sits in a plain `<div>`, not a `<main>`/`role="main"` landmark. Native `<a href>` links + heading elements remain genuinely, indepen

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-query-plane-meets-the-query-surfaces/tickets/story-port-the-remaining-nineteen-vizro-pages-plan.md`
  summary: The §2.1 semantic-HTML/ARIA browser-agent navigation check found a REAL, pre-existing accessibility gap while driving the actual rendered DOM: Vizro's shipped page-select control is a `<div>`-based accordion, not a native `<nav>`/`role="navigation"` landmark (the one literal `<nav>` tag on the page is an empty, hidden top navbar Vizro doesn't use), and page content sits in a plain `<div>`, not a `<main>`/`role="main"` landmark. Native `<a href>` links + heading elements remain genuinely, indepen
  evidence: tests/dashboard/test_dashboard_e2e.py::test_dashboard_28_pages_semantic_nav_and_aria docstring records exactly this; confirmed by hand against Playwright-captured DOM dumps of the rendered dashboard (`page.locator("nav").count()` == 1, matching only the empty top navbar; `role="navigation"`/`role="main"` counts == 0).
  location: src/shared/packages/pyforge-atlas/tests/dashboard/test_dashboard_e2e.py; deferred-work-ledger.md DW-D2-3 resolution
  origin: spec-deferred c4988094d094 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-08-28 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.3 (spec-27-3-the-read-surfaces-render-what-design-specifies-on-real-data)
  resolution: Story 27.3 added the landmarks Vizro 0.1.60 does not ship. `app.LandmarkDashboard`
    subclasses `vm.Dashboard` and re-tags its own two containers in `_arrange_page`:
    `right-side` (the page header + components) becomes `role="main"`, and the
    `nav-control-panel` children are wrapped in an `html.Nav(role="navigation",
    aria-label="Dashboard pages")`, so the page select really sits INSIDE the navigation
    landmark. Asserted in the browser, on the home page and on every one of the 34 pages -- the
    e2e docstring's "deliberately does NOT assert" paragraph is gone, replaced by the
    assertions.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-10-04 — closed — Story 27.3 added the landmarks Vizro 0.1.60 does not ship. Verified: src/shared/packages/pyforge-atlas/src/pyforge/atlas/dashboard/app.py:713 (LandmarkDashboard); gate src/shared/packages/pyforge-atlas/tests/integration/dashboard/test_dashboard_e2e.py:292 (per-page re-check in the same test's page loop); 5 passed.

### DW-FU-20-5-4: DW-D2-3 STAYS OPEN, not closed -- corrected after review. Only the §2.1 ARIA navigation-check residual is genuinely done; the "data-present visual pass" residual DW-D2-3's own 2026-08-26 evidence-update named is NOT done. The visual pass actually run in this story (`pixi run -e local-recipes dashboard-serve`, headless-Chrome screenshots) was against a FRESH, EMPTY data root -- it re-proves the already-known honest-empty behavior, not a post-pipeline-run, data-present state. Materializing real da

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-query-plane-meets-the-query-surfaces/tickets/story-port-the-remaining-nineteen-vizro-pages-plan.md`
  summary: DW-D2-3 STAYS OPEN, not closed -- corrected after review. Only the §2.1 ARIA navigation-check residual is genuinely done; the "data-present visual pass" residual DW-D2-3's own 2026-08-26 evidence-update named is NOT done. The visual pass actually run in this story (`pixi run -e local-recipes dashboard-serve`, headless-Chrome screenshots) was against a FRESH, EMPTY data root -- it re-proves the already-known honest-empty behavior, not a post-pipeline-run, data-present state. Materializing real da
  evidence: deferred-work-ledger.md DW-D2-3's `status: open` (not closed) + its 2026-08-28 evidence-update spells out exactly this split; `ls data/` in this worktree shows no `data/` tree exists at all (nothing was or could have been materialized without a live, credentialed pipeline run).
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/deferred-work-ledger.md (DW-D2-3)
  origin: spec-deferred 787059d3db2f — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-08-28 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.3 (spec-27-3-the-read-surfaces-render-what-design-specifies-on-real-data)
  resolution: Story 27.3 built the data-present pass a gate can run. `tests/fixtures/data/` is a
    new STATIC fixture Parquet tree mirroring the catalog's own `data/` layout (the home atlas
    AGENTS.md already declares for "static Parquet for offline gate runs"), with a tracked
    builder documenting every row; the e2e fixture materializes its data root by copying that
    tree instead of hand-placing three tmp files. Every `grounded-data` page is then driven in
    the browser and asserted to render its rows, and `distribution-breakdown` -- the one page
    declaring both a filter and a chart -- is asserted to build both over real rows. This is a
    headless-browser assertion, not a human looking at a screenshot: the residual DW-D2-3 named
    is now mechanically checked.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-10-04 — closed — Story 27.3 built the data-present pass a gate can run. Verified: src/shared/packages/pyforge-atlas/tests/fixtures/data/build_fixture_data.py (6 datasets); src/shared/packages/pyforge-atlas/tests/integration/dashboard/test_dashboard_e2e.py:66 (FIXTURE_DATA_ROOT), :193 (grounded rows), :216 (declared controls on real rows); 5 passed.

### DW-FU-20-5-5: A handful of DESIGN.md's per-page measures are genuinely multi-signal composite scores computed by algorithms that need row-to-row comparison or set operations over the full catalog (e.g. find-alternative's similarity_score is find_alternative.py's own weighted-Jaccard composite across keyword/summary/dependent/maintainer overlap x recency x downloads) -- not expressible as a per-row Ibis/DuckDB expression without reimplementing a substantial search algorithm in SQL. These are modeled as PRE-COM

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-query-plane-meets-the-query-surfaces/tickets/story-port-the-remaining-nineteen-vizro-pages-plan.md`
  summary: A handful of DESIGN.md's per-page measures are genuinely multi-signal composite scores computed by algorithms that need row-to-row comparison or set operations over the full catalog (e.g. find-alternative's similarity_score is find_alternative.py's own weighted-Jaccard composite across keyword/summary/dependent/maintainer overlap x recency x downloads) -- not expressible as a per-row Ibis/DuckDB expression without reimplementing a substantial search algorithm in SQL. These are modeled as PRE-COM
  evidence: semantic/models.py::build_alternative_candidates_model docstring states this explicitly; semantic/metrics.py's 2 new provenance entries (release_trend_label, python_min_bump_status) cite their legacy_source verbatim.
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/semantic/models.py (build_alternative_candidates_model and the other "BSL model (NEW)" composite-score pages: mapping-gap match_confidence, universe
  origin: spec-deferred 94f216576c1e — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-08-28 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.3 (spec-27-3-the-read-surfaces-render-what-design-specifies-on-real-data)
  resolution: Story 27.3 turned the docstring claim into a gate. The composite-score columns
    (`similarity_score`, `match_confidence`, `freshness_percentile`, `futures_score`,
    `futures_tier`, `py314_readiness`) are each pinned by an AST check to a BARE pass-through
    declaration (`lambda t: t.<col>` for a Dimension, `lambda t: t.<col>.mean()` for a Measure)
    and asserted absent from `metrics.METRIC_PROVENANCE` -- the registry of columns the BSL
    layer DERIVES -- and absent from `metrics.py`'s function names. Re-implementing any of these
    algorithms as an Ibis expression would previously have passed every test; now it reds. The
    entry's judgment stands: these stay pre-computed upstream outputs read as ordinary columns
    (AD-8).

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-10-04 — closed — Story 27.3 turned the docstring claim into a gate. Verified: src/shared/packages/pyforge-atlas/tests/unit/semantic/test_composite_scores.py:87 (20 passed); pass-throughs at src/shared/packages/pyforge-atlas/src/pyforge/atlas/semantic/models.py:290,392,424,457,458,461.

### DW-FU-20-5-6: test_dashboard_dryrun.py::test_factory_status_reads_the_real_sprint_status fails in THIS worktree, verified pre-existing (identical failure on baseline main HEAD via `git stash`) and unrelated to this story's diff: it reads the real, gitignored Tier-3 sprint status feed of pyforge-atlas, which is absent in a fresh worktree/checkout (only the main checkout's local runtime state has it, from a prior session's bmad-loop/marshal run). Not a PR-CI gate: g

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-query-plane-meets-the-query-surfaces/tickets/story-port-the-remaining-nineteen-vizro-pages-plan.md`
  summary: test_dashboard_dryrun.py::test_factory_status_reads_the_real_sprint_status fails in THIS worktree, verified pre-existing (identical failure on baseline main HEAD via `git stash`) and unrelated to this story's diff: it reads the real, gitignored Tier-3 sprint status feed of pyforge-atlas, which is absent in a fresh worktree/checkout (only the main checkout's local runtime state has it, from a prior session's bmad-loop/marshal run). Not a PR-CI gate: g
  evidence: `git stash` + re-running the single test reproduces the identical AssertionError on unmodified main HEAD; `ls _bmad-output/projects/pyforge-atlas/implementation-artifacts/` in this worktree shows only `epic-20-context.md`, no sprint status feed, while the sibling main checkout has one (dated 2026-08-26, from prior session state never synced to this worktree, by design -- gitignored Tier-3).
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/dashboard/factory_status.py (_default_paths); tests/dashboard/test_dashboard_dryrun.py::test_factory_status_reads_the_real_sprint_status
  origin: spec-deferred 865b12049f93 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-08-28 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.3 (spec-27-3-the-read-surfaces-render-what-design-specifies-on-real-data)
  resolution: Story 27.3 removed the dependence on the gitignored Tier-3 file.
    `test_factory_status_reads_the_real_sprint_status` is now
    `test_factory_status_reads_the_sprint_status_it_is_pointed_at`: it drives
    `build_factory_status_frame` through its already-injectable `sprint_status_path` /
    `epics_path` / `specs_dir` parameters against the `bmad_fixture` file and asserts the WHOLE
    key->status map, so it runs (and can fail) in a fresh worktree and in CI where it previously
    skipped itself. Two companions keep that from being a loophole: one pins the parameters'
    defaults to the real repo artifact paths, and one proves an absent feed renders no sprint
    rows rather than a guess.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; cited paths 0/1 present (absent: the Tier-3 sprint status feed of pyforge-atlas); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-10-04 — closed — Story 27.3 removed the dependence on the gitignored Tier-3 file. Verified: src/shared/packages/pyforge-atlas/tests/integration/dashboard/test_dashboard_dryrun.py:277 (plus the defaults pin and the absent-feed case immediately below); 8 passed.

### DW-FU-20-5-7: No test verifies that a given page's `_provenance.resolve_for_file(...)` call in `build_dashboard()` is paired to THAT SAME page's own Parquet path constant -- only the generic "backing file not found" substring is checked (by `test_shell_pages_state_unavailable_provenance_honestly`), never that e.g. `cve_watcher_provenance` is actually built from `VULN_HISTORY_PARQUET` and not some other page's constant. A future edit swapping two of the 18 near-identical per-page provenance declarations would

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-query-plane-meets-the-query-surfaces/tickets/story-port-the-remaining-nineteen-vizro-pages-plan.md`
  summary: No test verifies that a given page's `_provenance.resolve_for_file(...)` call in `build_dashboard()` is paired to THAT SAME page's own Parquet path constant -- only the generic "backing file not found" substring is checked (by `test_shell_pages_state_unavailable_provenance_honestly`), never that e.g. `cve_watcher_provenance` is actually built from `VULN_HISTORY_PARQUET` and not some other page's constant. A future edit swapping two of the 18 near-identical per-page provenance declarations would
  evidence: Reviewer (2026-08-28 pass) Blind Hunter finding, `[low]` `[defer]`; manually cross-checked `build_dashboard()`'s 18 new `_provenance.resolve_for_file(root / _data.X_PARQUET)` lines against their paired `_data_page(...)` loader calls -- all 18 pairings are correct as shipped.
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/dashboard/app.py (build_dashboard, the provenance-resolution block)
  origin: spec-deferred 90563d160b78 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-08-28 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.3 (spec-27-3-the-read-surfaces-render-what-design-specifies-on-real-data)
  resolution: Story 27.3 pinned the pairing. The new gate hand-declares page id ->
    Parquet-relpath constant for all 34 pages (that declaration IS the pin, not a readback),
    writes every constant with a DISTINCT mtime, builds the dashboard, and reads each page's own
    legibility Card back: a page wired to the wrong constant renders another page's ISO stamp
    and reds. The two-file `identity-workbook` page and the two no-dataset shells are covered on
    their own terms, a coverage case reds a page added without a row, and a final case proves
    the stamps really are distinct -- otherwise every other case would pass against any pairing.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-10-04 — closed — Story 27.3 pinned the pairing. Verified: src/shared/packages/pyforge-atlas/tests/integration/dashboard/test_dashboard_provenance.py:33 (PAGE_PARQUET_CONSTANT), :128 (per-page stamp); 35 passed.

### DW-FU-15-1: Epic 15's spec-artifactory-download-intelligence the initiative ticket declares a `surface:` glob that matches zero real tracked files, leaving the whole epic invisible to the repo's spec-surface drift/coverage gate.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-artifactory-download-intelligence-mock-first-aql/tickets/story-injectable-aql-adapter-plan.md`
  summary: Epic 15's spec-artifactory-download-intelligence the initiative ticket declares a `surface:` glob that matches zero real tracked files, leaving the whole epic invisible to the repo's spec-surface drift/coverage gate.
  evidence: the initiative ticket's frontmatter declares `surface: - src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/` — a bare directory path with a trailing slash and no `*`/`**`. `scripts/spec_surface_check.py::glob_to_re` (verified directly, lines 56-72) only expands wildcards on literal `*`/`**` characters; every other character is `re.escape`d and the whole pattern is anchored `^...$`. A pattern with no wildcard therefore compiles to a regex that can only match the exact literal string `".../pipelines/"` itself — never a real file path (`git ls-files` never lists a bare directory), so this spec's surface currently governs nothing, unlike every sibling spec checked for comparison (`spec-wagtail-corporate-brain`, `spec-pyforge-atlas`), which use either exact file paths or a trailing `/**`. Compounding this: even a corrected glob would need to account for this story's deliberate choice to place Story 15.1's code at `pyforge/atlas/artifactory/` (a new top-level sibling package, not under `pipelines/`) — a documented, load-bearing decision (see this story's own spec Boundaries & Constraints: placing it under `pipelines/<name>/` would have broken Kedro's `find_pipelines(raise_errors=True)`), so a future fix to this initiative ticket's surface should reflect the code's real location, not just widen the existing glob. Neither the glob-anchoring behavior in `spec_surface_check.py` nor the initiative ticket's `surface:` field was touched by this story's diff — both pre-exist it. Flagged by the Blind Hunter reviewing this story's diff (2026-08-15); the `glob_to_re` behavior was independently confirmed by reading the script directly rather than trusting the reviewer's claim.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (already-identified identified-bulleted entry, never previously copied to the tracked ledger)
  status: resolved
  resolution: 2026-11-29 — obsolete: the artifactory spec is absorbed into spec-pyforge-atlas (deferral burn-down, Story 56.1)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-15-3: `tests/catalog/conftest.py::PREFIX_TO_PIPELINE` attributes the `derived_purl_exports` catalog entry to the `derived_artifacts` pipeline by naming-prefix convention, but this story's `format_artifactory_purl_export` is that entry's first-ever real producer node, and it lives in the unrelated `artifactory_downloads` pipeline — nothing enforces that the prefix-derived "owning pipeline" bucket matches the real Kedro DAG wiring, so this can silently diverge further with each future story that adds another partition producer to the same shared catalog entry.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-artifactory-download-intelligence-mock-first-aql/tickets/story-kedro-pipeline-surfacing-plan.md`
  summary: `tests/catalog/conftest.py::PREFIX_TO_PIPELINE` attributes the `derived_purl_exports` catalog entry to the `derived_artifacts` pipeline by naming-prefix convention, but this story's `format_artifactory_purl_export` is that entry's first-ever real producer node, and it lives in the unrelated `artifactory_downloads` pipeline — nothing enforces that the prefix-derived "owning pipeline" bucket matches the real Kedro DAG wiring, so this can silently diverge further with each future story that adds another partition producer to the same shared catalog entry.
  evidence: Confirmed directly: `derived_artifacts/pipeline.py` only ever produces `derived_universe_sbom` (its sole node, `build_universe_sbom`); `derived_purl_exports` has never had a real producer before this story (its own package docstring: "the catalog entry stays declared-but-unproduced"), yet `PREFIX_TO_PIPELINE`'s `"derived": "derived_artifacts"` rule already counted it toward `derived_artifacts`'s `EXPECTED_PIPELINE_COUNTS` bucket before this diff touched anything. This story does not fix that pre-existing mis-bucketing (out of scope — the mapping is a naming-prefix heuristic across the whole catalog, not something this story's own entries need to correct), but it is the first case where the divergence between "who the naming convention says owns this entry" and "who the DAG actually shows produces it" becomes concretely observable rather than latent. Flagged by the Blind Hunter reviewing this story's diff (2026-08-15); verified directly against `derived_artifacts/pipeline.py` and `derived_artifacts/__init__.py` rather than trusting the reviewer's claim.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (already-identified identified-bulleted entry, never previously copied to the tracked ledger)
  status: resolved
  resolution: 2026-11-29 — already fixed: the prefix-bucketing exceptions are annotated in conftest.py (deferral burn-down, Story 56.1)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-16-1: The `spec-wagtail-corporate-brain` Spec's `open_questions` (frontmatter comment + prose) and the `deferred-work-ledger.md` DW-H3 entry both now cite `spec-15-1-instance-deploy-definition-cap-1.md` by relative path, but that file exists only in this run's gitignored `implementation-artifacts/` (Tier-3 scratch) — until it is promoted into the tracked `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/` subdir and committed per this repo's own "story specs are durable" convention, both citations resolve to a file that does not exist in any fresh clone or other worktree.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-wagtail-corporate-brain-the-narrow-dw-h3-contrac/tickets/story-instance-deploy-definition-plan.md`
  summary: The `spec-wagtail-corporate-brain` Spec's `open_questions` (frontmatter comment + prose) and the `deferred-work-ledger.md` DW-H3 entry both now cite `spec-15-1-instance-deploy-definition-cap-1.md` by relative path, but that file exists only in this run's gitignored `implementation-artifacts/` (Tier-3 scratch) — until it is promoted into the tracked `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/` subdir and committed per this repo's own "story specs are durable" convention, both citations resolve to a file that does not exist in any fresh clone or other worktree.
  evidence: Flagged independently by both the Blind Hunter and the Edge Case Hunter reviewing this story's diff (2026-08-15); the Edge Case Hunter additionally cited `docs/dashboard/generate.py`'s own docstring precedent and CLAUDE.md's documented incident history (13/31 pyforge-warden specs and 30/32 pyforge-atlas specs lost this exact way before the "story specs are durable" convention existed) as evidence this is a real, recurring failure mode, not a one-off. Not fixable within this story: CLAUDE.md's own convention states promotion happens "after the story merges" — i.e. after this bmad-loop run's branch lands, which is outside this workflow's scope. Whoever lands Story 16.1 must promote `spec-15-1-instance-deploy-definition-cap-1.md` into `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-wagtail-corporate-brain-the-narrow-dw-h3-contrac/tickets/story-instance-deploy-definition-plan.md` and commit it in the same PR (or immediately after merge) so these two cross-references resolve.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (already-identified identified-bulleted entry, never previously copied to the tracked ledger)
  status: resolved
  resolution: 2026-11-29 — already fixed: spec-15-1 is tracked. (deferral burn-down, Story 56.1)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; cited paths 0/1 present (absent: docs/dashboard/generate.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-16-2: The injected opener seam cannot convey response headers, so header-dependent failures are undiagnosable by any caller.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-wagtail-corporate-brain-the-narrow-dw-h3-contrac/tickets/story-httpx-opener-and-rehearsal-plan.md`
  summary: The injected opener seam cannot convey response headers, so header-dependent failures are undiagnosable by any caller.
  evidence: `factory/lasuite.py:79-81` defines `Response` as exactly `status_code: int` + `body: Any` — no headers field. Every opener therefore discards the response headers before `LaSuiteClient` sees them, so a 3xx surfaces as `HTTP 301: ''` with `Location` already gone, a 429 loses `Retry-After`, a 401 loses `WWW-Authenticate`, and non-JSON bodies cannot be distinguished by `Content-Type`. Pre-existing since Story 9.3 (the seam's original shape), independent of any particular opener — Story 16.2 only made it visible by building the first real HTTP opener against it. Not fixable in 16.2: that story's intent contract freezes `factory/lasuite.py` at zero diff. Story 16.2 works around the redirect case with `follow_redirects=True`, which does not help the other three. Widening `Response` with an optional `headers` mapping is source-compatible (a defaulted field) but touches the frozen seam and its mock, so it needs its own story.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (already-identified identified-bulleted entry, never previously copied to the tracked ledger)
  status: open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/projects/pyforge-atlas/implementation-artifacts/spec-15-2-httpx-opener-and-rehearsal-cap-2-cap-3.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-16-2-2: Two independent mock Wagtails now encode the same four-route contract with no shared source, so they can drift apart silently.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-wagtail-corporate-brain-the-narrow-dw-h3-contrac/tickets/story-httpx-opener-and-rehearsal-plan.md`
  summary: Two independent mock Wagtails now encode the same four-route contract with no shared source, so they can drift apart silently.
  evidence: `tests/factory/test_lasuite.py`'s in-memory `MockWagtail` and `tests/factory/test_lasuite_live_rehearsal.py`'s loopback stub both implement the same four routes (create/get/list/patch under Bearer auth), independently. They already match differently — `MockWagtail` routes on `request.url.split("/api/v1")[-1]`, the stub prefix-matches full paths — so a future route change in `factory/lasuite.py` can leave one green and the other red, or leave both green against subtly different contracts. This is real duplication rather than churn (the earlier review pass rejected only the narrower suggestion to restyle the stub's matching to look like the mock's, which changes no behavior). Story 16.2 could not consolidate them: its intent contract makes `tests/factory/test_lasuite.py` read-only at zero diff, so extracting a shared route table is structurally out of reach there and needs its own story.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (already-identified identified-bulleted entry, never previously copied to the tracked ledger)
  status: open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/3 present (absent: _bmad-output/projects/pyforge-atlas/implementation-artifacts/spec-15-2-httpx-opener-and-rehearsal-cap-2-cap-3.md, tests/factory/test_lasuite.py, tests/factory/test_lasuite_live_rehearsal.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-21-2: pyforge-atlas-bootstrap pixi task fails on seed_gaps: seed_root resolves relative to the Kedro member dir (src/shared/packages/pyforge-atlas) instead of REPO_ROOT, so cwe_categories_seed.json is not found.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-remove-conda-forge-atlas-db-seeds-from-production-dataset-plan.md`
  summary: pyforge-atlas-bootstrap pixi task fails on seed_gaps: seed_root resolves relative to the Kedro member dir (src/shared/packages/pyforge-atlas) instead of REPO_ROOT, so cwe_categories_seed.json is not found.
  evidence: Reproduces identically on baseline_revision f71b388ab783f9b584f9e90f2d6d6c67d96c2ba8 with none of this story's changes applied -- pre-existing, unrelated to the 3 target files (core_sources.py, request_datasets.py, vcs_sources.py).
  location: src/shared/packages/pyforge-atlas (seed_gaps pipeline / kedro-catalog-check path-containment assertion, likely a Story 21.1 gap)
  origin: spec-deferred 6706c5adfb66 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-08-30 — ingested from spec frontmatter by scripts/deferred_work_intake.py

  resolution: **CLOSED 2026-08-31 by Story 21.8** (`spec-20-8-end-to-end-verification-gate.md`).
    Root cause was narrower than "REPO_ROOT vs. member-dir CWD": Kedro's own
    `_convert_paths_to_absolute_posix` absolutizes every relative `filepath:`/`path`
    catalog value against `project_path` (the Kedro member dir) regardless of process
    CWD — never an assumed repo-root CWD, which `globals.yml`'s P9 comment incorrectly
    claimed. Fixed by changing `globals.yml`'s `seed_root` default from the repo-root-
    relative `.claude/skills/conda-forge-expert/data` to the member-dir-relative escape
    `../../../../.claude/skills/conda-forge-expert/data` (four levels: pyforge-atlas ->
    packages -> shared -> src -> repo root), and correcting the one pre-existing test
    (`tests/catalog/test_override_points.py::test_path_defaults_resolve_inside_the_repo_root`)
    that encoded the same wrong REPO_ROOT-anchored premise, to anchor on `MEMBER_DIR`
    instead (the real Kedro resolution point) while still requiring containment within
    `REPO_ROOT` overall. Verified: `kedro-catalog-check` (61 passed) and full `kedro-test`
    (1595 passed, 24 skipped, 0 failures) green after the fix; a live end-to-end
    `pyforge-atlas-bootstrap` run on a genuinely empty `PYFORGE_ATLAS_DATA_ROOT` with no
    `CONDA_FORGE_ATLAS_DB` completed all 62/62 tasks, exit 0, in ~199s (previously failed at task
    42/62 on this exact bug, reproduced first to confirm the diagnosis before patching).

  status: closed

  verified: 2026-09-02 — closed — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; cited paths 1/1 present; ledger status mapped to closed; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-21-2-2: 11 of 13 new catalog entries (GitHub, GitLab, Codeberg, 8 registries) have their refresh- trigger nodes wired into the DAG correctly, but call their fetch methods with an empty identifier batch by design -- no real data flows until a conda_name -> upstream-identity mapping is wired in.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-remove-conda-forge-atlas-db-seeds-from-production-dataset-plan.md`
  summary: 11 of 13 new catalog entries (GitHub, GitLab, Codeberg, 8 registries) have their refresh- trigger nodes wired into the DAG correctly, but call their fetch methods with an empty identifier batch by design -- no real data flows until a conda_name -> upstream-identity mapping is wired in.
  evidence: Confirmed by the Intent Alignment auditor (pass 2): `enrich_maintainers(core_cf_graph_raw)` in the same pipelines/vcs_health/nodes.py already reads identifier-bearing data one node up, but none of the 3 new trigger nodes take it as input. Explicitly out of THIS story's scope per the verbatim intent ("Checklist in identity-contract.md not in scope") -- identifier resolution is Story 21.6's ("upstream_discovery identity join") territory.
  location: src/pyforge/atlas/pipelines/vcs_health/nodes.py (refresh_vcs_github_store, refresh_vcs_host_stores, refresh_vcs_registry_stores); owning follow-up: Story 21.6
  origin: spec-deferred 6cd9ca77f8dd — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-08-30 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.2
  resolution: Story 27.2

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic
  verified: 2026-10-04 — closed — Story 27.2; verified: src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/vcs_health/vcs_refresh_identifiers.py:41

### DW-FU-21-2-3: _ttl_cadence has no validation/clamping for a zero or negative configured cadence value in params:ttls, which could cause excessive live-fetch frequency once real identifiers are wired (Story 21.6).

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-remove-conda-forge-atlas-db-seeds-from-production-dataset-plan.md`
  summary: _ttl_cadence has no validation/clamping for a zero or negative configured cadence value in params:ttls, which could cause excessive live-fetch frequency once real identifiers are wired (Story 21.6).
  evidence: Not exercised today since every current trigger call uses an empty identifier batch (see the identifier-source-gap entry above); becomes live risk only once that gap is closed.
  location: src/pyforge/atlas/pipelines/vcs_health/nodes.py (_ttl_cadence)
  origin: spec-deferred 4930f71255e3 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-08-30 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.2
  resolution: Story 27.2

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic
  verified: 2026-10-04 — closed — Story 27.2; verified: src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/refresh.py:673

### DW-FU-21-2-4: A batch containing at least one fetch success overwrites the ENTIRE persisted store with only that batch's rows, rather than merging onto existing rows for names/identifiers outside the batch -- a latent data-loss gap in the AD-13 persistence model this story introduced.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-remove-conda-forge-atlas-db-seeds-from-production-dataset-plan.md`
  summary: A batch containing at least one fetch success overwrites the ENTIRE persisted store with only that batch's rows, rather than merging onto existing rows for names/identifiers outside the batch -- a latent data-loss gap in the AD-13 persistence model this story introduced.
  evidence: Not reachable today (every current caller passes an empty batch), but will matter as soon as Story 21.6 wires a real, possibly-partial identifier batch per refresh cycle.
  location: src/pyforge/atlas/datasets/vcs_sources.py (_ParquetRefreshStore._persist), src/pyforge/atlas/datasets/request_datasets.py (GitHubRequestDataset.fetch_repo_health persistence)
  origin: spec-deferred 0d2251687650 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-08-30 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.2
  resolution: Story 27.2

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic
  verified: 2026-10-04 — closed — Story 27.2; verified: src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/refresh.py:804

### DW-FU-21-2-5: fetch_one's retry-with-scheduler-and-backoff logic is still duplicated near-verbatim between VcsHostSeedDataset and RegistryUpstreamDataset -- only the persistence/staleness plumbing was hoisted into the shared _ParquetRefreshStore mixin.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-remove-conda-forge-atlas-db-seeds-from-production-dataset-plan.md`
  summary: fetch_one's retry-with-scheduler-and-backoff logic is still duplicated near-verbatim between VcsHostSeedDataset and RegistryUpstreamDataset -- only the persistence/staleness plumbing was hoisted into the shared _ParquetRefreshStore mixin.
  evidence: Confirmed by 2 independent reviewers on the pass-2 diff; non-blocking code-organization nit, not a correctness issue.
  location: src/pyforge/atlas/datasets/vcs_sources.py
  origin: spec-deferred 8308c3e7cd86 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-08-30 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.2
  resolution: Story 27.2

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic
  verified: 2026-10-04 — closed — Story 27.2; verified: src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/refresh.py:691

### DW-FU-21-2-6: _ParquetRefreshStore (the shared AD-13 persistence mixin) is defined in vcs_sources.py but imported cross-module into request_datasets.py -- arguably belongs in refresh.py alongside StalenessMarker/RefreshRequest instead.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-remove-conda-forge-atlas-db-seeds-from-production-dataset-plan.md`
  summary: _ParquetRefreshStore (the shared AD-13 persistence mixin) is defined in vcs_sources.py but imported cross-module into request_datasets.py -- arguably belongs in refresh.py alongside StalenessMarker/RefreshRequest instead.
  evidence: Code-organization suggestion from the Blind Hunter review; not a correctness issue.
  location: src/pyforge/atlas/datasets/vcs_sources.py, src/pyforge/atlas/datasets/request_datasets.py
  origin: spec-deferred 113618547533 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-08-30 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.2
  resolution: Story 27.2

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic
  verified: 2026-10-04 — closed — Story 27.2; verified: src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/refresh.py:711

### DW-FU-21-2-7: No credentials: wired for GitLab/Codeberg/registries in catalog.yml -- for registries with meaningful anonymous rate limits (npm, crates.io, RubyGems, NuGet) there is no path to raise the ceiling via an API token without further catalog changes.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-remove-conda-forge-atlas-db-seeds-from-production-dataset-plan.md`
  summary: No credentials: wired for GitLab/Codeberg/registries in catalog.yml -- for registries with meaningful anonymous rate limits (npm, crates.io, RubyGems, NuGet) there is no path to raise the ceiling via an API token without further catalog changes.
  evidence: Reviewer itself notes this may be deliberate for a v1; flagging so it is a documented choice, not a silent gap.
  location: src/shared/packages/pyforge-atlas/conf/base/catalog.yml (vcs_gitlab_api_raw, vcs_codeberg_api_raw, vcs_registry_*_raw)
  origin: spec-deferred 17952db39aec — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-08-30 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.2
  resolution: Story 27.2

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic
  verified: 2026-10-04 — closed — Story 27.2; verified: src/shared/packages/pyforge-atlas/conf/base/catalog.yml:586

### DW-FU-21-2-8: PyPIJsonFanOutDataset's candidate selection is sorted(names)[:limit] every run -- with a bounded default limit against a ~20k-package universe, packages later in the alphabet are never live-fetched, indefinitely, with no rotation/offset state between refresh cycles.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-remove-conda-forge-atlas-db-seeds-from-production-dataset-plan.md`
  summary: PyPIJsonFanOutDataset's candidate selection is sorted(names)[:limit] every run -- with a bounded default limit against a ~20k-package universe, packages later in the alphabet are never live-fetched, indefinitely, with no rotation/offset state between refresh cycles.
  evidence: Real data-quality concern flagged by Blind Hunter; not required by this story's AC (no conda_forge_atlas.db default, safe degrade) and adds meaningful stateful-rotation complexity beyond this story's scope.
  location: src/pyforge/atlas/datasets/request_datasets.py (PyPIJsonFanOutDataset.load)
  origin: spec-deferred 1b65e2207963 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-08-30 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.2
  resolution: Story 27.2

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic
  verified: 2026-10-04 — closed — Story 27.2; verified: src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:711

### DW-FU-21-3: pypi_conda_mapping.parquet's conda_name restriction to enumerated conda packages (map_pypi_conda) is not re-applied by match_source_urls()'s recipe_source_url tier, so "conda_name is a subset of cf_packages" is not strictly true for every row of the final persisted dataset.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-tier-0-harden-and-live-catalog-contract-plan.md`
  summary: pypi_conda_mapping.parquet's conda_name restriction to enumerated conda packages (map_pypi_conda) is not re-applied by match_source_urls()'s recipe_source_url tier, so "conda_name is a subset of cf_packages" is not strictly true for every row of the final persisted dataset.
  evidence: Read src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/pypi_intelligence/nodes.py L96-136 (match_source_urls): recipe_source_url-tier rows are appended from pypi_json_raw without re-checking core_packages_enumerated membership. Doesn't change the pypi_name-column decision (independently justified by load_parselmouth_pypi_names' pre-existing semantics and the intent's own downstream-unchanged-shape requirement), but the code comment justifying that decision should not overclaim the subset property universally.
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/pypi_intelligence/nodes.py:96-136
  origin: spec-deferred d6cf8714558a — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-08-31 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.2
  resolution: Story 27.2

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic
  verified: 2026-10-04 — closed — Story 27.2; verified: src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/pypi_intelligence/nodes.py:160

### DW-FU-21-3-2: When --live-catalog degrades pypi_index to empty (no -only) and --verify-mode strict is set, main() falls through to the pre-existing per-package pypi_exists() live-HTTP path, in tension with --live-catalog's "no duplicate HTTP clients" framing; cf_packages' degrade path has no equivalent live-HTTP fallback, so the I/O matrix's "mirrors the conda-forge row exactly" claim doesn't fully hold at the downstream-consumption level.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-tier-0-harden-and-live-catalog-contract-plan.md`
  summary: When --live-catalog degrades pypi_index to empty (no -only) and --verify-mode strict is set, main() falls through to the pre-existing per-package pypi_exists() live-HTTP path, in tension with --live-catalog's "no duplicate HTTP clients" framing; cf_packages' degrade path has no equivalent live-HTTP fallback, so the I/O matrix's "mirrors the conda-forge row exactly" claim doesn't fully hold at the downstream-consumption level.
  evidence: Pre-existing mechanism (scripts/conda-forge-packaging-inventory-operations_metrics.py, the `if pypi_index: ... elif args.verify_mode == "strict": pypi_exists(...)` block), not modified by this story, but --live-catalog is a new way to reach it. Confirmed independently by three review layers (blind hunter, edge case hunter, intent-alignment auditor).
  location: scripts/conda-forge-packaging-inventory-operations_metrics.py (pypi_verified loop)
  origin: spec-deferred d80d9dd10d68 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-08-31 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-03
  closed_by: Story 27.1
  resolution: Story 27.1

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-10-03 — closed — Story 27.1 (final landing review; re-cited at the fixer's final HEAD); verified: src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/derived_artifacts/inventory_verification.py:69-72 — an empty or sub-floor normalized PyPI set raises HollowVerificationSetError

### DW-FU-21-3-3: --strict-fetch has no effect on the three --live-catalog-acquired sets (they bypass try_source entirely); --live-catalog-only is the intentional analog for this path, but the interaction is undocumented.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-tier-0-harden-and-live-catalog-contract-plan.md`
  summary: --strict-fetch has no effect on the three --live-catalog-acquired sets (they bypass try_source entirely); --live-catalog-only is the intentional analog for this path, but the interaction is undocumented.
  evidence: Confirmed --strict-fetch exists (argparse) and is checked inside try_source() and one other call site, but load_live_catalog()'s three acquisitions never call try_source and never check args.strict_fetch.
  location: scripts/conda-forge-packaging-inventory-operations_metrics.py (main(), live_catalog branch)
  origin: spec-deferred 96602f1588ca — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-08-31 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-03
  closed_by: Story 27.1
  resolution: Story 27.1

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-10-03 — closed — Story 27.1 (final landing review; re-cited at the fixer's final HEAD); verified: scripts/conda-forge-packaging-inventory-operations_metrics.py:269-324 — `build_parser` carries no --strict-fetch and no accepted-and-ignored flag; the flag set is pinned by scripts/tests/test_conda_forge_packaging_inventory_operations_metrics.py:388

### DW-FU-21-3-4: load_live_catalog()'s except Exception blocks store only str(exc), no traceback -- a genuine bug (e.g. a future Kedro column rename) would look identical in the printed warning to an expected degrade (missing file / sub-floor count).

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-tier-0-harden-and-live-catalog-contract-plan.md`
  summary: load_live_catalog()'s except Exception blocks store only str(exc), no traceback -- a genuine bug (e.g. a future Kedro column rename) would look identical in the printed warning to an expected degrade (missing file / sub-floor count).
  evidence: Direct read of the (reverted, to-be-re-derived) loader's exception handling shape; applies to whatever the re-derived equivalent looks like.
  location: scripts/conda-forge-packaging-inventory-operations_metrics.py (load_live_catalog)
  origin: spec-deferred e630c7349d75 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-08-31 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-03
  closed_by: Story 27.1
  resolution: Story 27.1

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-10-03 — closed — Story 27.1 (final landing review; re-cited at the fixer's final HEAD); verified: scripts/conda-forge-packaging-inventory-operations_metrics.py:145-150 — a failed export read records the exception type ({type(exc).__name__}) in the named warning

### DW-FU-21-3-5: --help/replay wording says "missing, unreadable, or below its scale floor" applies uniformly to "the three required datasets," but pypi_conda_mapping has no floor -- could mislead debugging of a --live-catalog-only failure on that dataset.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-tier-0-harden-and-live-catalog-contract-plan.md`
  summary: --help/replay wording says "missing, unreadable, or below its scale floor" applies uniformly to "the three required datasets," but pypi_conda_mapping has no floor -- could mislead debugging of a --live-catalog-only failure on that dataset.
  evidence: Boundaries & Constraints (this spec) explicitly documents no floor for pypi_conda_mapping; the planned --help/replay phrasing doesn't distinguish it from the two floored datasets.
  location: scripts/conda-forge-packaging-inventory-operations_metrics.py (--help text)
  origin: spec-deferred 0e99ca6ac1f8 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-08-31 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-03
  closed_by: Story 27.1
  resolution: Story 27.1

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-10-03 — closed — Story 27.1 (final landing review; re-cited at the fixer's final HEAD); verified: scripts/conda-forge-packaging-inventory-operations_metrics.py:258-266 — the --help epilog names which sets carry a floor (core_packages_enumerated, pypi_universe) and that the mapping table has none

### DW-FU-21-3-6: --live-catalog's --help text names internal Python variables (cf_packages/pypi_index/parselmouth_pypi) rather than the user-facing concepts (conda-forge names / PyPI names / Parselmouth mapping) used elsewhere in the CLI's own output columns.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-tier-0-harden-and-live-catalog-contract-plan.md`
  summary: --live-catalog's --help text names internal Python variables (cf_packages/pypi_index/parselmouth_pypi) rather than the user-facing concepts (conda-forge names / PyPI names / Parselmouth mapping) used elsewhere in the CLI's own output columns.
  evidence: Direct read of the planned --help description text vs. the CSV's PyPI_Verified/CondaForge_Verified column names. Note (review pass 2): the re-derived --help text already uses user-facing concepts, not internal variable names -- this item appears already resolved as a side effect of the re-derivation, left here as historical record rather than pruned (no un-defer mechanism in this workflow).
  location: scripts/conda-forge-packaging-inventory-operations_metrics.py (--help text)
  origin: spec-deferred 943cb282fe78 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-08-31 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-03
  closed_by: Story 27.1
  resolution: Story 27.1

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-10-03 — closed — Story 27.1 (final landing review; re-cited at the fixer's final HEAD); verified: scripts/tests/test_conda_forge_packaging_inventory_operations_metrics.py:368 — `--help` (run as a subprocess) carries no internal variable names

### DW-FU-21-3-7: --live-catalog degrading cf_packages to empty (missing/sub-floor core_packages_enumerated.parquet, run without --live-catalog-only) makes every already-on-conda-forge AOSS package look "not on conda-forge" (cf_or_pm membership test), which poisons the AOSS-Free Mason-facing queue output (write_aoss_free_queue) -- documented elsewhere as a live/irreversible signal. Not a new code path (the aoss_free_candidates gate is pre-existing and unmodified by this story) and matches the story's own explicit […truncated at 500 chars by the pre-fix `_flatten_deferred_scalar`; full text is in the source spec's `deferred:` frontmatter]

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-tier-0-harden-and-live-catalog-contract-plan.md`
  summary: --live-catalog degrading cf_packages to empty (missing/sub-floor core_packages_enumerated.parquet, run without --live-catalog-only) makes every already-on-conda-forge AOSS package look "not on conda-forge" (cf_or_pm membership test), which poisons the AOSS-Free Mason-facing queue output (write_aoss_free_queue) -- documented elsewhere as a live/irreversible signal. Not a new code path (the aoss_free_candidates gate is pre-existing and unmodified by this story) and matches the story's own explicit
  evidence: Read scripts/conda-forge-packaging-inventory-operations_metrics.py's aoss_free_candidates construction (gated on `pkg not in cf_or_pm`) and write_aoss_free_queue's own "live and irreversible" framing. Confirmed independently by one review layer (blind hunter, pass 2); not corroborated by other layers, but the underlying mechanism (cf_or_pm membership) is directly verifiable in the diff.
  location: scripts/conda-forge-packaging-inventory-operations_metrics.py (aoss_free_candidates / write_aoss_free_queue)
  origin: spec-deferred f0a48ab7d22e — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-08-31 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-03
  closed_by: Story 27.1
  resolution: Story 27.1

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-10-03 — closed — Story 27.1 (final landing review; re-cited at the fixer's final HEAD); verified: src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/derived_artifacts/inventory_verification.py:73-77 — an empty or sub-floor normalized core_packages_enumerated set raises before any AOSS-free queue is built

### DW-FU-21-3-8: load_live_catalog()'s scale-floor check counts distinct raw pre-normalization values (non_null.nunique()), while the set actually returned and consumed downstream is deduplicated post-norm_pkg() -- a column with many raw variants collapsing to the same normalized name could theoretically pass the floor with a materially smaller final set. Low real-world likelihood: conda-forge/PyPI catalog names are already close to normalized in the source Parquet.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-tier-0-harden-and-live-catalog-contract-plan.md`
  summary: load_live_catalog()'s scale-floor check counts distinct raw pre-normalization values (non_null.nunique()), while the set actually returned and consumed downstream is deduplicated post-norm_pkg() -- a column with many raw variants collapsing to the same normalized name could theoretically pass the floor with a materially smaller final set. Low real-world likelihood: conda-forge/PyPI catalog names are already close to normalized in the source Parquet.
  evidence: Direct read of load_live_catalog(): `distinct = non_null.nunique()` computed before `values = {norm_pkg(str(v)) for v in non_null}`. Corroborated by two independent review layers (blind hunter and intent-alignment auditor, pass 2), both rating it low-severity/likely inert.
  location: scripts/conda-forge-packaging-inventory-operations_metrics.py (load_live_catalog)
  origin: spec-deferred 6bac90fa7f5f — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-08-31 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-03
  closed_by: Story 27.1
  resolution: Story 27.1

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-10-03 — closed — Story 27.1 (final landing review; re-cited at the fixer's final HEAD); verified: src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/derived_artifacts/inventory_verification.py:60-61 — the floors count the sets after norm_pkg, checked at src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/derived_artifacts/inventory_verification.py:69-77; a non-mapping params:verification_sets block or a null or non-integer floor is a named ValueError (src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/derived_artifacts/inventory_verification.py:29-33 and src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/derived_artifacts/inventory_verification.py:43-48)

### DW-FU-21-3-9: The `subdirs = [s.strip() for s in args.repodata_subdirs.split(",") ...]` line was relocated (not behaviorally changed) by this story's diff and appears unused elsewhere in the file -- pre-existing dead/unused code unrelated to this story's purpose, surfaced incidentally by touching nearby lines.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-tier-0-harden-and-live-catalog-contract-plan.md`
  summary: The `subdirs = [s.strip() for s in args.repodata_subdirs.split(",") ...]` line was relocated (not behaviorally changed) by this story's diff and appears unused elsewhere in the file -- pre-existing dead/unused code unrelated to this story's purpose, surfaced incidentally by touching nearby lines.
  evidence: Blind hunter (review pass 2) noted the line is directly touched (moved) by this diff but never referenced elsewhere in the file; not independently re-verified beyond that report.
  location: scripts/conda-forge-packaging-inventory-operations_metrics.py (main(), subdirs)
  origin: spec-deferred 7224f5e3c707 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-08-31 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-03
  closed_by: Story 27.1
  resolution: Story 27.1

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-10-03 — closed — Story 27.1 (final landing review; re-cited at the fixer's final HEAD); verified: scripts/conda-forge-packaging-inventory-operations_metrics.py:327 — `main` builds no subdirs list (the live-catalog acquisition left with Story 23.9)

### DW-FU-21-3-10: Nothing validates or warns when --live-catalog is set without --cf-channeldata, even though replay.md documents --cf-channeldata as still required (it independently drives has_src/the 10k-tab-drop filter). A user following only --help, not the replay doc, gets no signal that --cf-channeldata's default (`/tmp/ext-src/cf-channeldata.json`, almost certainly absent) silently changes which 10k-tab rows are kept.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-tier-0-harden-and-live-catalog-contract-plan.md`
  summary: Nothing validates or warns when --live-catalog is set without --cf-channeldata, even though replay.md documents --cf-channeldata as still required (it independently drives has_src/the 10k-tab-drop filter). A user following only --help, not the replay doc, gets no signal that --cf-channeldata's default (`/tmp/ext-src/cf-channeldata.json`, almost certainly absent) silently changes which 10k-tab rows are kept.
  evidence: Confirmed no code path checks args.cf_channeldata when args.live_catalog is set; args.cf_channeldata's default-path fallback behavior itself pre-dates this story and is unchanged by it. Found by review pass 3's blind hunter.
  location: scripts/conda-forge-packaging-inventory-operations_metrics.py (main(), has_src)
  origin: spec-deferred f9ec9c3d62cf — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-08-31 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-03
  closed_by: Story 27.1
  resolution: Story 27.1

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-10-03 — closed — Story 27.1 (final landing review; re-cited at the fixer's final HEAD); verified: src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/derived_artifacts/nodes.py:234-236 — 10kOpen/10kClosed are not reproduced by construction in build_inventory_universe, so no has_src/channeldata filter remains to degrade

### DW-FU-21-3-11: load_live_catalog()'s pd.read_parquet call has no timeout guard, unlike every HTTP-based acquisition path elsewhere in this file (which all take an explicit timeout argument) -- a read against a slow/unresponsive network-mounted PYFORGE_ATLAS_DATA_ROOT would hang indefinitely.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-tier-0-harden-and-live-catalog-contract-plan.md`
  summary: load_live_catalog()'s pd.read_parquet call has no timeout guard, unlike every HTTP-based acquisition path elsewhere in this file (which all take an explicit timeout argument) -- a read against a slow/unresponsive network-mounted PYFORGE_ATLAS_DATA_ROOT would hang indefinitely.
  evidence: Direct read of load_live_catalog(): the try/except wraps path.exists() and pd.read_parquet() but neither is time-bounded. Low real-world likelihood given the documented usage pattern (a local post-bootstrap data root). Found by review pass 3's edge case hunter.
  location: scripts/conda-forge-packaging-inventory-operations_metrics.py (load_live_catalog)
  origin: spec-deferred 0a9f7d8344c9 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-08-31 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-03
  closed_by: Story 27.1
  resolution: Story 27.1

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-10-03 — closed — Story 27.1 (final landing review; re-cited at the fixer's final HEAD); verified: scripts/conda-forge-packaging-inventory-operations_metrics.py:84-113 — each Parquet read runs on a daemon thread under a deadline and fails named when it expires

### DW-FU-21-4: An offline `kedro run --pipelines core,…` cannot complete with no network because `CondaChanneldataDataset.load()` (reused UNCHANGED per the contract) lets the composed APIDataset's transport error propagate — the pre-existing Tier-0 live contract that also governs `core_channeldata_raw`; Story 21.3's axis, not fixable here without touching a Tier-0 class the Never bullet fences off.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-tier-1-catalog-sources-plan.md`
  summary: An offline `kedro run --pipelines core,…` cannot complete with no network because `CondaChanneldataDataset.load()` (reused UNCHANGED per the contract) lets the composed APIDataset's transport error propagate — the pre-existing Tier-0 live contract that also governs `core_channeldata_raw`; Story 21.3's axis, not fixable here without touching a Tier-0 class the Never bullet fences off.
  evidence: Reproduced 2026-08-30: `ANACONDA_CHANNEL_BASE_URL=http://127.0.0.1:9 kedro run --nodes enumerate_anaconda_main_packages` -> ConnectionRefusedError, exit 1. The story's second AC therefore holds only for the upstream_discovery half (3 `.staleness.json` markers, exit 0) and the zero-network seed load (1,474 rows); the `core` half was verified LIVE instead (5,401 rows).
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/core_sources.py:393
  origin: spec-deferred c432a3b3f1e9 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-08-31 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.2
  resolution: Story 27.2

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic
  verified: 2026-10-04 — closed — Story 27.2; verified: src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/core_sources.py:398

### DW-FU-21-4-2: `tests/pipelines/test_refresh_single_writer.py` (the declared home of the single-writer invariant) omits the `upstream_discovery` pipeline from `_all_nodes()` and its store map lacks `trending_candidates` (pre-existing) and the three Tier-1 stores; the invariant is pinned for them only by `test_tier_1_external_refresh_stores_have_exactly_one_writer_each` in `test_dag_resolves.py`.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-tier-1-catalog-sources-plan.md`
  summary: `tests/pipelines/test_refresh_single_writer.py` (the declared home of the single-writer invariant) omits the `upstream_discovery` pipeline from `_all_nodes()` and its store map lacks `trending_candidates` (pre-existing) and the three Tier-1 stores; the invariant is pinned for them only by `test_tier_1_external_refresh_stores_have_exactly_one_writer_each` in `test_dag_resolves.py`.
  evidence: Verification-gap + blind reviewers both read `_STORE_TO_REFRESH_ASSET` and `_all_nodes()` in that module; `trending_candidates` (Story 13.1) was already missing before this story, so this is a pre-existing coverage gap the story extended rather than caused.
  location: src/shared/packages/pyforge-atlas/tests/pipelines/test_refresh_single_writer.py
  origin: spec-deferred dc248b290195 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-08-31 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.2
  resolution: Story 27.2

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; cited paths 0/1 present (absent: tests/pipelines/test_refresh_single_writer.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic
  verified: 2026-10-04 — closed — Story 27.2; verified: src/shared/packages/pyforge-atlas/tests/unit/pipelines/test_refresh_single_writer.py:55

### DW-FU-21-4-3: `_fetch_channel_repodata`'s worst case when hosts black-hole (timeouts, not 404s) is now 5 channels x 2 subdirs x 2 filenames x 2 mirrors = 40 sequential timeout-bound attempts (was 16) against `flag_cross_channel`'s 300 s NODE_TIMEOUTS budget; `_fetch_repodata_at_url` folds every exception into `None`, so a connection-level failure cannot short-circuit a dead mirror.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-tier-1-catalog-sources-plan.md`
  summary: `_fetch_channel_repodata`'s worst case when hosts black-hole (timeouts, not 404s) is now 5 channels x 2 subdirs x 2 filenames x 2 mirrors = 40 sequential timeout-bound attempts (was 16) against `flag_cross_channel`'s 300 s NODE_TIMEOUTS budget; `_fetch_repodata_at_url` folds every exception into `None`, so a connection-level failure cannot short-circuit a dead mirror.
  evidence: Edge-case reviewer, from the loop at core_sources.py::_fetch_channel_repodata and the `except Exception -> None` in `_fetch_repodata_at_url`. Pre-existing loop shape; the hardening doubled the combo count. Offline runs fail fast (refused/DNS) so the practical impact is limited to black-holed networks.
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/core_sources.py:556
  origin: spec-deferred 14293eb46cc4 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-08-31 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.2
  resolution: Story 27.2

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic
  verified: 2026-10-04 — closed — Story 27.2; verified: src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/core_sources.py:539

### DW-FU-21-4-4: `NODE_TIMEOUTS` has no completeness assertion — `test_every_op_has_its_own_timeout` only checks that a tag exists, and the fallback always supplies one — so an unmapped op silently gets `DEFAULT_TIMEOUT=600`; five pre-existing nodes are already unmapped (assemble_and_gate, compose_semantic_packages, extract_estate_to_cache, refresh_pypi_json_store, run_dependency_hygiene).

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-tier-1-catalog-sources-plan.md`
  summary: `NODE_TIMEOUTS` has no completeness assertion — `test_every_op_has_its_own_timeout` only checks that a tag exists, and the fallback always supplies one — so an unmapped op silently gets `DEFAULT_TIMEOUT=600`; five pre-existing nodes are already unmapped (assemble_and_gate, compose_semantic_packages, extract_estate_to_cache, refresh_pypi_json_store, run_dependency_hygiene).
  evidence: Checked 2026-08-30 via register_pipelines() vs D.NODE_TIMEOUTS: 59 nodes, 54 mapped, 5 missing (all pre-existing). The 4 Story 21.4 nodes ARE mapped. Adding the completeness test now would fail on the pre-existing five, so it is deferred rather than patched.
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/orchestration/definitions.py:219
  origin: spec-deferred 17a48e05262b — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-08-31 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.2
  resolution: Story 27.2

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic
  verified: 2026-10-04 — closed — Story 27.2; verified: src/shared/packages/pyforge-atlas/src/pyforge/atlas/orchestration/definitions.py:233

### DW-FU-21-5: A malformed conf/base/curated_groups.json (invalid JSON) raises a DatasetError at the Kedro catalog layer and aborts the whole upstream_discovery pipeline run, rather than degrading to zero rows as the Boundaries text promises for "a malformed/missing seed file."

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-tier-2-sources-plan.md`
  summary: A malformed conf/base/curated_groups.json (invalid JSON) raises a DatasetError at the Kedro catalog layer and aborts the whole upstream_discovery pipeline run, rather than degrading to zero rows as the Boundaries text promises for "a malformed/missing seed file."
  evidence: Confirmed empirically: writing invalid JSON to the file and loading the discovery_curated_groups_seed catalog entry through pyforge.atlas.mcp.session.bootstrapped_session() raised `DatasetError: discovery_curated_groups_seed: ... Failed while loading data from dataset ... JSONDataset`. This happens before load_org_audit_candidates's own never-raise/degrade logic ever runs, so that node-level contract can't help. However this exact exposure (bare `type: json.JSONDataset` for a git-tracked, hand-curated seed, with no degrade wrapper) already exists for the pre-existing `seed_cwe_categories` and `seed_spdx_schema` catalog entries — this story faithfully follows established precedent rather than introducing a new pattern, so it is fleet-wide pre-existing debt, not a regression unique to this story.
  location: src/shared/packages/pyforge-atlas/conf/base/catalog.yml (discovery_curated_groups_seed entry)
  origin: spec-deferred ed4e6c98baf8 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-08-31 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.2
  resolution: Story 27.2

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic
  verified: 2026-10-04 — closed — Story 27.2; verified: src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/degraded_json.py:19

### DW-FU-21-5-2: catalog-sources.md's Tier 2 table (the planning doc the Problem statement cites as establishing this story's requirement) names a different catalog entry/pipeline ("artifactory_downloads_raw" under artifactory_downloads) for the Artifactory/CDO-names row than what was actually built (enterprise_jfrog_names, bucketed under upstream_discovery in PREFIX_TO_PIPELINE) — the intent-contract's own Approach section directed the as-built naming, but the companion planning doc was never reconciled to matc […truncated at 500 chars by the pre-fix `_flatten_deferred_scalar`; full text is in the source spec's `deferred:` frontmatter]

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-tier-2-sources-plan.md`
  summary: catalog-sources.md's Tier 2 table (the planning doc the Problem statement cites as establishing this story's requirement) names a different catalog entry/pipeline ("artifactory_downloads_raw" under artifactory_downloads) for the Artifactory/CDO-names row than what was actually built (enterprise_jfrog_names, bucketed under upstream_discovery in PREFIX_TO_PIPELINE) — the intent-contract's own Approach section directed the as-built naming, but the companion planning doc was never reconciled to matc
  evidence: Confirmed by direct comparison of catalog-sources.md's Tier 2 table against this story's own intent-contract Approach/Code Map text and the actual catalog.yml/conftest.py changes. Not a code defect — the diff correctly implements the intent-contract's explicit direction — but the companion doc is now stale relative to what shipped.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/catalog-sources.md
  origin: spec-deferred 13d230071bb9 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-08-31 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.4
  resolution: Story 27.4

  verified: 2026-10-04 — closed — Story 27.4; verified: _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/catalog-sources.md:39

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-21-5-3: spec-21-5's own Verification section claims "kedro run --pipelines upstream_discovery,artifactory_downloads on a fresh data root" exits 0, but join_enterprise_conda_maintainers's new dependency on core_feedstock_attribution (produced by the separate `core` pipeline, not included in that --pipelines list) makes a genuinely fresh data root raise a DatasetError (file not found) before the node ever runs.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-tier-2-sources-plan.md`
  summary: spec-21-5's own Verification section claims "kedro run --pipelines upstream_discovery,artifactory_downloads on a fresh data root" exits 0, but join_enterprise_conda_maintainers's new dependency on core_feedstock_attribution (produced by the separate `core` pipeline, not included in that --pipelines list) makes a genuinely fresh data root raise a DatasetError (file not found) before the node ever runs.
  evidence: Confirmed empirically: moving core_feedstock_attribution.parquet aside and re-running `kedro run --pipelines upstream_discovery,artifactory_downloads` raised `DatasetError: core_feedstock_attribution: ... No such file or directory`. However this is a pre-existing, fleet-wide pattern, not a regression this story introduces: classify_trending_candidates (Story 13.2, already shipped) has the identical characteristic — a plain pandas.ParquetDataset input produced by a different pipeline (pypi_conda_mapping), with no missing-file tolerance. This story's own unit tests DO correctly verify join_enterprise_conda_maintainers's behavior when given None/empty input directly (the function-level contract in the I/O matrix), which is a different, narrower claim than "the full kedro run survives a truly empty data root" — the latter has never actually been true for any cross-pipeline dependency in this codebase, this story included.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-tier-2-sources-plan.md (## Verification section)
  origin: spec-deferred 7db7e06d1eb3 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-08-31 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.2
  resolution: Story 27.2

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic
  verified: 2026-10-04 — closed — Story 27.2; verified: src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/degrading_parquet.py:20

### DW-FU-21-7: Verification_Timestamp_UTC diverges between the persisted xlsx tab/CSV and the published gist on every non-`--skip-gist` run.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-quartet-thin-out-and-gist-wrapper-plan.md`
  summary: Verification_Timestamp_UTC diverges between the persisted xlsx tab/CSV and the published gist on every non-`--skip-gist` run.
  evidence: write_gist_markdown has always unconditionally re-stamped Verification_Timestamp_UTC to a fresh datetime.now(...) for the gist -- confirmed unchanged at baseline commit 07da273ba7, so this pre-dates Story 21.7 and is not caused by it. main()/write_xlsx_tab/write_csv persist whatever the Parquet (or, before this story, the single per-run construction-time timestamp) carried instead.
  location: scripts/conda-forge-packaging-inventory-operations_ot_identity.py:672-674
  origin: spec-deferred 7dc984b08114 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-08-31 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-03
  closed_by: Story 27.1
  resolution: Story 27.1

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-10-03 — closed — Story 27.1 (final landing review; re-cited at the fixer's final HEAD); verified: src/shared/packages/pyforge-atlas/src/pyforge/atlas/dashboard/identity_gist.py:459-464 and src/shared/packages/pyforge-atlas/src/pyforge/atlas/dashboard/identity_gist.py:594-599 — the gist and its dashboards companion carry the export's Verification_Timestamp_UTC and refuse a blank one; compared with the CSV and the export by tests/packaging/test_ot_handoffs.py:1423

### DW-FU-21-7-2: read_identity_export_records() has no try/except around pd.read_parquet, so a corrupt or unreadable Parquet crashes uncaught instead of producing a hard, named error.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-quartet-thin-out-and-gist-wrapper-plan.md`
  summary: read_identity_export_records() has no try/except around pd.read_parquet, so a corrupt or unreadable Parquet crashes uncaught instead of producing a hard, named error.
  evidence: The I/O & Edge-Case Matrix only enumerates "Parquet present" and "Parquet missing"; a present-but-corrupt Parquet is an unstated edge case. The missing-file path already returns a clean, named stderr error + None -- a malformed-but-present file should plausibly follow the same pattern, but that's an inference, not something the matrix states.
  location: scripts/conda-forge-packaging-inventory-operations_ot_identity.py:read_identity_export_records
  origin: spec-deferred 9c5773f6f416 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-08-31 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-03
  closed_by: Story 27.1
  resolution: Story 27.1

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-10-03 — closed — Story 27.1 (final landing review; re-cited at the fixer's final HEAD); verified: scripts/conda-forge-packaging-inventory-operations_ot_identity.py:581-585 — a failed pd.read_parquet returns the named 'unreadable' stderr error

### DW-FU-21-7-3: RANKING_MERGE_COLUMNS (this script) and the Atlas-side gist-export column list are two independently hand-maintained copies of the same GIST_SCHEMA contract, with no test enforcing they stay aligned.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-quartet-thin-out-and-gist-wrapper-plan.md`
  summary: RANKING_MERGE_COLUMNS (this script) and the Atlas-side gist-export column list are two independently hand-maintained copies of the same GIST_SCHEMA contract, with no test enforcing they stay aligned.
  evidence: RANKING_MERGE_COLUMNS is derived from GIST_COLUMNS, so it self-updates on this side when GIST_SCHEMA changes -- but the pyforge-atlas upstream_discovery pipeline that produces identity_export_parquet lists its own export columns separately. Touching that file is out of this story's scope (Never: "Implement identity_export_parquet or the Atlas Phase D node").
  location: scripts/conda-forge-packaging-inventory-operations_ot_identity.py:132 vs. src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/upstream_discovery/nodes.py
  origin: spec-deferred 56173593f2cd — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-08-31 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-03
  closed_by: Story 27.1
  resolution: Story 27.1

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-10-03 — closed — Story 27.1 (final landing review; re-cited at the fixer's final HEAD); verified: src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/derived_artifacts/identity_export_contract.py:80-178 — GIST_SCHEMA/GIST_COLUMNS have one definition the identity script loads at scripts/conda-forge-packaging-inventory-operations_ot_identity.py:108-110; pinned by tests/packaging/test_ot_handoffs.py:1072

### DW-FU-21-7-4: No test exercises the real, Atlas-pipeline-produced identity_export_parquet -- every test builds its own hand-authored, already-conforming fixture.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-quartet-thin-out-and-gist-wrapper-plan.md`
  summary: No test exercises the real, Atlas-pipeline-produced identity_export_parquet -- every test builds its own hand-authored, already-conforming fixture.
  evidence: A genuine schema-parity check between this script's COLUMNS/GIST_SCHEMA expectations and what the real Story 21.6 Phase D join actually emits doesn't exist on either side of the contract. This is a cross-cutting testing-strategy gap, not something one story should absorb -- a fixture captured from a real pipeline run (matching pyforge-atlas's own Wave B parity-diff pattern) would be the natural shape for it.
  location: tests/packaging/test_ot_handoffs.py
  origin: spec-deferred d22114b0f077 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-08-31 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-03
  closed_by: Story 27.1
  resolution: Story 27.1

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-10-03 — closed — Story 27.1 (final landing review; re-cited at the fixer's final HEAD); verified: tests/packaging/test_ot_handoffs.py:1118 — the quartet reader reads an identity_complete_export Parquet produced by the pipeline node over the fixture corpus

### DW-FU-21-7-5: merge_ranking_columns merges ~12 secondary ranking/JFROG columns with a bare membership check and no warning if one is absent from the ranked tab.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-quartet-thin-out-and-gist-wrapper-plan.md`
  summary: merge_ranking_columns merges ~12 secondary ranking/JFROG columns with a bare membership check and no warning if one is absent from the ranked tab.
  evidence: Only the primary P/Rank/Score/Work columns get an explicit missing-columns error in publish_gist_from_tab; the remaining RANKING_MERGE_COLUMNS entries (Platforms, Downloads, JFROG fields, etc.) are copied with `if col in ranking_row`, so an older or hand-edited ranked tab missing one silently produces a blank cell with no observability.
  location: scripts/conda-forge-packaging-inventory-operations_ot_identity.py:merge_ranking_columns
  origin: spec-deferred 385d1badefdd — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-08-31 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-03
  closed_by: Story 27.1
  resolution: Story 27.1

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-10-03 — closed — Story 27.1 (final landing review; re-cited at the fixer's final HEAD); verified: src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/derived_artifacts/nodes.py:1177-1215 — every absent ranked-input or JFROG-consumption column is a named warning; the reader warns on absent ranking/secondary columns at scripts/conda-forge-packaging-inventory-operations_ot_identity.py:592-595

### DW-FU-21-7-6: A Parquet column holding a list/array value crashes pd.isna() in read_identity_export_records with an ambiguous-truth-value ValueError.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-quartet-thin-out-and-gist-wrapper-plan.md`
  summary: A Parquet column holding a list/array value crashes pd.isna() in read_identity_export_records with an ambiguous-truth-value ValueError.
  evidence: read_identity_export_records's per-cell stringify does `"" if pd.isna(v) else str(v).strip()` without first checking for a non-scalar value; pandas raises ValueError on pd.isna() for an array/list input rather than returning a scalar boolean.
  location: scripts/conda-forge-packaging-inventory-operations_ot_identity.py:read_identity_export_records
  origin: spec-deferred 78432b3f020b — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-08-31 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-03
  closed_by: Story 27.1
  resolution: Story 27.1

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-10-03 — closed — Story 27.1 (final landing review; re-cited at the fixer's final HEAD); verified: src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/derived_artifacts/identity_export_contract.py:200-215 — `stringify_export_cell` joins list/array cells and skips their NA items (the reader binds it at scripts/conda-forge-packaging-inventory-operations_ot_identity.py:111)

### DW-FU-21-7-7: Two ranked-tab rows normalizing to the same pep503 name silently discard the earlier row in merge_ranking_columns, with no warning (unlike the miss case).

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-quartet-thin-out-and-gist-wrapper-plan.md`
  summary: Two ranked-tab rows normalizing to the same pep503 name silently discard the earlier row in merge_ranking_columns, with no warning (unlike the miss case).
  evidence: ranking_by_name is built as a dict keyed by pep503_name(Core_Python_Package_Name); a later duplicate overwrites an earlier one with no diagnostic, asymmetric with the explicit stderr warning merge_ranking_columns emits on a no-match miss.
  location: scripts/conda-forge-packaging-inventory-operations_ot_identity.py:merge_ranking_columns
  origin: spec-deferred e851d68d42a5 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-08-31 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-03
  closed_by: Story 27.1
  resolution: Story 27.1

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-10-03 — closed — Story 27.1 (final landing review; re-cited at the fixer's final HEAD); verified: src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/derived_artifacts/nodes.py:1223-1237 — rows are counted per pep503 key and every duplicate row is named; the reader does the same at scripts/conda-forge-packaging-inventory-operations_ot_identity.py:597-605

### DW-FU-21-7-8: PYFORGE_ATLAS_DATA_ROOT="" (empty string) is falsy and silently resolves to the default path instead of being treated as an explicit-but-invalid override.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-quartet-thin-out-and-gist-wrapper-plan.md`
  summary: PYFORGE_ATLAS_DATA_ROOT="" (empty string) is falsy and silently resolves to the default path instead of being treated as an explicit-but-invalid override.
  evidence: identity_export_parquet_path() does `os.environ.get(PYFORGE_ATLAS_DATA_ROOT_ENV, "data")`, so an explicitly-set-but-empty env var (as opposed to unset) is indistinguishable from the unset default -- a narrow operator-error edge case, not currently triggered by any documented invocation.
  location: scripts/conda-forge-packaging-inventory-operations_ot_identity.py:identity_export_parquet_path
  origin: spec-deferred 30c6310fb55b — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-08-31 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-03
  closed_by: Story 27.1
  resolution: Story 27.1

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-10-03 — closed — Story 27.1 (final landing review; re-cited at the fixer's final HEAD); verified: scripts/conda-forge-packaging-inventory-operations_ot_identity.py:540-549 — an explicitly empty PYFORGE_ATLAS_DATA_ROOT is a named refusal, never the default

### DW-FU-21-8: PYFORGE_ATLAS_LOCAL_RECIPES_DIR's default (`recipes`) is repo-root-relative like seed_root's pre-fix default, but pyforge-atlas-bootstrap's `kedro run` resolves it against the Kedro member dir -- the identity join's `discovery_local_recipes_raw` silently scans an empty/non-existent directory on a default bootstrap run instead of the repo's real `recipes/` tree.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-end-to-end-verification-gate-plan.md`
  summary: PYFORGE_ATLAS_LOCAL_RECIPES_DIR's default (`recipes`) is repo-root-relative like seed_root's pre-fix default, but pyforge-atlas-bootstrap's `kedro run` resolves it against the Kedro member dir -- the identity join's `discovery_local_recipes_raw` silently scans an empty/non-existent directory on a default bootstrap run instead of the repo's real `recipes/` tree.
  evidence: Confirmed by static read of `LocalRecipesOverlayDataset.load()` (`datasets/identity_sources.py`): degrades to an empty frame when `recipes_dir.is_dir()` is False rather than raising, so the bootstrap AC's exit-0 requirement is unaffected, but `Local_Recipes_URL`/`Local_Build_Status` stay empty on a real bootstrap unless `PYFORGE_ATLAS_LOCAL_RECIPES_DIR` is set to an absolute (or correctly member-dir-escaped) path. Same root cause as DW-FU-21-2 (globals.yml's now-corrected repo-root-CWD premise), fixed there for `seed_root` only per this story's narrow authorization ("that one bug only"); not fixed here (Story 21.6 territory, done per the tracked sprint-status ledger, though its own spec frontmatter still reads `in-review`).
  location: src/shared/packages/pyforge-atlas/conf/base/globals.yml paths.local_recipes_dir; src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/identity_sources.py LocalRecipesOverlayDataset
  origin: spec-deferred bf8cf6e650c6 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-08-31 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.2
  resolution: Story 27.2

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic
  verified: 2026-10-04 — closed — Story 27.2; verified: src/shared/packages/pyforge-atlas/conf/base/globals.yml:177

### DW-FU-21-8-2: PYFORGE_ATLAS_DATA_ROOT does not control the majority of pipeline outputs -- 53 of 96 `catalog.yml` `filepath:` entries (every intermediate/primary/derived-layer entry, e.g. `core_packages_enumerated`, `pypi_universe`, `pypi_conda_mapping`, `inventory_universe`, `identity_export_parquet`) hardcode a literal `data/...` string instead of `${globals:paths.data_root}/...`, so Kedro always resolves them under the member dir (`src/shared/packages/pyforge-atlas/data/`) regardless of the env override; only the 3 legacy external-refresh stores plus ~27 raw-layer entries (mostly Story 21.3-21.6 additions) actually honor it.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-end-to-end-verification-gate-plan.md`
  summary: PYFORGE_ATLAS_DATA_ROOT does not control the majority of pipeline outputs -- 53 of 96 `catalog.yml` `filepath:` entries (every intermediate/primary/derived-layer entry, e.g. `core_packages_enumerated`, `pypi_universe`, `pypi_conda_mapping`, `inventory_universe`, `identity_export_parquet`) hardcode a literal `data/...` string instead of `${globals:paths.data_root}/...`, so Kedro always resolves them under the member dir (`src/shared/packages/pyforge-atlas/data/`) regardless of the env override; only the 3 legacy external-refresh stores plus ~27 raw-layer entries (mostly Story 21.3-21.6 additions) actually honor it.
  evidence: `git blame` on `catalog.yml`'s `core_packages_enumerated` filepath line dates the hardcoded pattern to commit `9ce95912dc5` (2026-07-17, Wave A1/A2 scaffold), predating Epic 21 by six weeks -- pre-existing and unrelated. Reproduced live: a Story 21.8 end-to-end bootstrap run with `PYFORGE_ATLAS_DATA_ROOT=/tmp/atlas-e2e-verify-21.8` (a genuinely empty dir, `CONDA_FORGE_ATLAS_DB` unset) exited 0, but `core_packages_enumerated.parquet` / `pypi_universe.parquet` / `pypi_conda_mapping.parquet` / `inventory_universe.parquet` / `identity_export_parquet` all landed under `src/shared/packages/pyforge-atlas/data/` instead of the override root -- confirmed by `grep -c '^\s*filepath:\s*\${globals:paths\.data_root}'` (27) vs. `grep -cE '^\s*filepath:\s*data/'` (53) over `catalog.yml`, and by direct `find` over both directories after the run. Does not block this story's bootstrap-exit-0 AC (both locations start empty on a genuinely fresh clone), but materially contradicts the README/globals.yml claim that "every store/output path resolves under" `PYFORGE_ATLAS_DATA_ROOT` for an operator who explicitly relies on the override to relocate ALL data (e.g. a CI job with a scratch data root, or two concurrent local runs). Not fixed here -- 53 catalog `filepath:` edits is far beyond a narrow surgical fix and CAP-1 is proven read-only by this story, not extended.
  location: src/shared/packages/pyforge-atlas/conf/base/catalog.yml (53 filepath: entries, layer: intermediate|primary|derived)
  origin: spec-deferred b48252c51686 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-08-31 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.2
  resolution: Story 27.2

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; cited paths 0/1 present (absent: src/shared/packages/pyforge-atlas/data/); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic
  verified: 2026-10-04 — closed — Story 27.2; verified: src/shared/packages/pyforge-atlas/tests/unit/catalog/test_conventions.py:39

### DW-FU-21-8-3: `discovery_basilisk_packages_raw` / `discovery_aoss_premium_python_raw` / `discovery_anaconda_dist_2026x_raw` never populate real data through the plain `kedro run` the literal `pyforge-atlas-bootstrap` pixi task executes -- their dataset classes default `fetcher=None` by design, so even though their refresh-trigger nodes fire, `save()` always degrades to "refresh due but no refresher wired (offline / unattended run)" and the store never gets its first real write. `discovery_aoss_free_python_raw` (`TrackedSeedDataset`, no refresh trigger needed) is unaffected.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-end-to-end-verification-gate-plan.md`
  summary: `discovery_basilisk_packages_raw` / `discovery_aoss_premium_python_raw` / `discovery_anaconda_dist_2026x_raw` never populate real data through the plain `kedro run` the literal `pyforge-atlas-bootstrap` pixi task executes -- their dataset classes default `fetcher=None` by design, so even though their refresh-trigger nodes fire, `save()` always degrades to "refresh due but no refresher wired (offline / unattended run)" and the store never gets its first real write. `discovery_aoss_free_python_raw` (`TrackedSeedDataset`, no refresh trigger needed) is unaffected.
  evidence: Reproduced live on this story's full end-to-end bootstrap run: all three staleness markers under the bootstrapped root read `{"stale": true, "reason": "refresh due but no refresher wired (offline / unattended run)", "last_good_exists": false}` with no `.parquet` ever written, while sibling Anaconda-Main (`core_anaconda_main_channeldata_raw`, an always-fetch dataset) and GAOSS-Free populated correctly (5,386 and 1,474 packages respectively, per the `--live-catalog` MD report's Per-Worksheet-Tab matrix). Confirmed by source read: `BasiliskPackagesDataset`/`AossPremiumPythonDataset`/`AnacondaDist2026Dataset` all bind `refresher=self._do_refresh if fetcher is not None else None` in `__init__`, and their shipped `catalog.yml` entries supply no `fetcher:` key -- `BasiliskPackagesDataset`'s own docstring documents this as intentional: "Injected IO (None == offline) -- NEVER imported here; supplied by the Dagster resource / an attended run (DW-B8-1)". This is the documented, intentional degrade path, not a code defect -- but the `pyforge-atlas-bootstrap` pixi task's own description names only "live GitHub/BigQuery fan-out" as its credentialed-only degrade category; this third category (Dagster-resource-only fetchers, dating to Story 21.4) is real but undocumented there. This story's AC #2 (verification-matrix.md field parity) is still satisfied for these three fields via the dedicated offline fixture test (`scripts/tests/test_conda_forge_packaging_inventory_operations_metrics.py::test_parity_workbook_vs_live_catalog_universe`), which proves field-level reproduction given the data exists -- independent of whether a live, unattended bootstrap run can populate that data today.
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/basilisk.py BasiliskPackagesDataset; src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/upstream_discovery.py AossPremiumPythonDataset, AnacondaDist2026Dataset
  origin: spec-deferred 7ee5f76414ad — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-08-31 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.2
  resolution: Story 27.2

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic
  verified: 2026-10-04 — closed — Story 27.2; verified: src/shared/packages/pyforge-atlas/tools/bootstrap.py:108

### DW-FU-21-8-4: PYFORGE_ATLAS_LOCAL_RECIPES_DIR's default (`recipes`) is repo-root-relative like seed_root's pre-fix default, but pyforge-atlas-bootstrap's `kedro run` resolves it against the Kedro member dir -- the identity join's `discovery_local_recipes_raw` silently scans an empty/non-existent directory on a default bootstrap run instead of the repo's real `recipes/` tree.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-end-to-end-verification-gate-plan.md`
  summary: PYFORGE_ATLAS_LOCAL_RECIPES_DIR's default (`recipes`) is repo-root-relative like seed_root's pre-fix default, but pyforge-atlas-bootstrap's `kedro run` resolves it against the Kedro member dir -- the identity join's `discovery_local_recipes_raw` silently scans an empty/non-existent directory on a default bootstrap run instead of the repo's real `recipes/` tree.
  evidence: Confirmed by static read of `LocalRecipesOverlayDataset.load()` (`datasets/identity_sources.py`): degrades to an empty frame when `recipes_dir.is_dir()` is False rather than raising, so the bootstrap AC's exit-0 requirement is unaffected, but `Local_Recipes_URL`/`Local_Build_Status` stay empty on a real bootstrap unless `PYFORGE_ATLAS_LOCAL_RECIPES_DIR` is set to an absolute (or correctly member-dir-escaped) path. Same root cause as DW-FU-21-2 (globals.yml's now-corrected repo-root-CWD premise), fixed there for `seed_root` only per this story's narrow authorization ("that one bug only"); not fixed here (Story 21.6 territory, done per the tracked sprint-status ledger, though its own spec frontmatter still reads `in-review`).
  location: src/shared/packages/pyforge-atlas/conf/base/globals.yml paths.local_recipes_dir; src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/identity_sources.py LocalRecipesOverlayDataset
  origin: spec-deferred e6fc2da0fe6c — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-08-31 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.2
  resolution: Story 27.2

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic
  verified: 2026-10-04 — closed — Story 27.2; verified: src/shared/packages/pyforge-atlas/conf/base/globals.yml:177

### DW-FU-21-8-5: `discovery_basilisk_packages_raw` / `discovery_aoss_premium_python_raw` / `discovery_anaconda_dist_2026x_raw` never populate real data through the plain `kedro run` the literal `pyforge-atlas-bootstrap` pixi task executes -- their dataset classes default `fetcher=None` by design, so even though their refresh-trigger nodes fire, `save()` always degrades to "refresh due but no refresher wired (offline / unattended run)" and the store never gets its first real write. `discovery_aoss_free_python_raw

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-end-to-end-verification-gate-plan.md`
  summary: `discovery_basilisk_packages_raw` / `discovery_aoss_premium_python_raw` / `discovery_anaconda_dist_2026x_raw` never populate real data through the plain `kedro run` the literal `pyforge-atlas-bootstrap` pixi task executes -- their dataset classes default `fetcher=None` by design, so even though their refresh-trigger nodes fire, `save()` always degrades to "refresh due but no refresher wired (offline / unattended run)" and the store never gets its first real write. `discovery_aoss_free_python_raw
  evidence: Reproduced live on this story's full end-to-end bootstrap run: all three staleness markers under the bootstrapped root read `{"stale": true, "reason": "refresh due but no refresher wired (offline / unattended run)", "last_good_exists": false}` with no `.parquet` ever written, while sibling Anaconda-Main (`core_anaconda_main_channeldata_raw`, an always-fetch dataset) and GAOSS-Free populated correctly (5,386 and 1,474 packages respectively, per the `--live-catalog` MD report's Per-Worksheet-Tab matrix). Confirmed by source read: `BasiliskPackagesDataset`/`AossPremiumPythonDataset`/`AnacondaDist2026Dataset` all bind `refresher=self._do_refresh if fetcher is not None else None` in `__init__`, and their shipped `catalog.yml` entries supply no `fetcher:` key -- `BasiliskPackagesDataset`'s own docstring documents this as intentional: "Injected IO (None == offline) -- NEVER imported here; supplied by the Dagster resource / an attended run (DW-B8-1)". This is the documented, intentional degrade path, not a code defect -- but the `pyforge-atlas-bootstrap` pixi task's own description names only "live GitHub/BigQuery fan-out" as its credentialed-only degrade category; this third category (Dagster-resource-only fetchers, dating to Story 21.4) is real but undocumented there. This story's AC #2 (verification-matrix.md field parity) is still satisfied for these three fields via the dedicated offline fixture test (`scripts/tests/test_conda_forge_packaging_inventory_operations_metrics.py::test_parity_workbook_vs_live_catalog_universe`), which proves field-level reproduction given the data exists -- independent of whether a live, unattended bootstrap run can populate that data today.
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/basilisk.py BasiliskPackagesDataset; src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/upstream_discovery.py AossPremiumPythonDa
  origin: spec-deferred 7f6b777274fa — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-08-31 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.2
  resolution: Story 27.2

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic
  verified: 2026-10-04 — closed — Story 27.2; verified: src/shared/packages/pyforge-atlas/tools/bootstrap.py:108

### DW-FU-21-8-6: `_flatten_deferred_scalar()` in pyforge-doctor's intake tool silently hard-truncates any `summary`/heading text at exactly 500 characters with no ellipsis or marker, corrupting mid-sentence rather than degrading gracefully -- found and hand-fixed for this story's own two affected entries (`DW-FU-21-8-2`, `DW-FU-21-8-3`) during review, but the same defect still affects other already-promoted ledger entries from the caught-up backlog (e.g. `DW-FU-21-3-7`, `DW-FU-21-5-2`) and will keep corrupting f

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-end-to-end-verification-gate-plan.md`
  summary: `_flatten_deferred_scalar()` in pyforge-doctor's intake tool silently hard-truncates any `summary`/heading text at exactly 500 characters with no ellipsis or marker, corrupting mid-sentence rather than degrading gracefully -- found and hand-fixed for this story's own two affected entries (`DW-FU-21-8-2`, `DW-FU-21-8-3`) during review, but the same defect still affects other already-promoted ledger entries from the caught-up backlog (e.g. `DW-FU-21-3-7`, `DW-FU-21-5-2`) and will keep corrupting f
  evidence: Confirmed via review pass 1 (blind hunter): `DW-FU-21-8-2`/`DW-FU-21-8-3`'s ledger heading + `summary:` were both cut off at exactly 500 chars mid-word/mid-sentence, while the untruncated source text was intact in this spec's own frontmatter `deferred:` block -- confirmed by direct length/content comparison and by reading `_SUMMARY_LIMIT = 500` and the blind `[:limit]` slice in `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:2615,2647-2650`. Hand-corrected this story's own two entries in both the spec frontmatter and the ledger (review pass 1 patch); did not touch the tool itself (out of this narrow story's authorized surface) or re-derive the other backlog entries' full text (would require locating each source spec's own frontmatter individually).
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:2615,2647-2650 (_flatten_deferred_scalar, _SUMMARY_LIMIT)
  origin: spec-deferred 31528b66d9fc — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-08-31 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.4
  resolution: Story 27.4

  verified: 2026-10-04 — closed — Story 27.4; verified: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:4852

  verified: 2026-09-07 — resolved — `_flatten_deferred_scalar()` (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py`, the same pure helper `scripts/deferred_work_intake.py` imports) no longer silently hard-slices: when a scalar exceeds its limit it still caps the surviving head at the same budget (bounded ledger growth, unchanged), but now appends `... [truncated, N chars total]`, so the cut is visible and the original untruncated length is recoverable instead of guessed at. Short values (under the limit) are returned byte-for-byte unchanged, unmarked. Applies uniformly to `summary`/`evidence`/`location` since all three route through the one helper. New regression tests: `test_flatten_deferred_scalar_marks_truncation_and_records_original_length` + `test_flatten_deferred_scalar_short_value_is_returned_unmarked` + `test_spec_frontmatter_deferral_long_summary_is_marked_not_silently_corrupted` (`src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_deferred_work.py`, 95 passed / 1 skipped for the full file) and an end-to-end `test_intake_marks_long_summary_truncation_instead_of_silently_corrupting` in `tests/scripts/test_deferred_work_intake.py` (`pixi run -e pyforge-ci pyforge-doctor-scripts-test`: 280 passed, 8 skipped). Did NOT retroactively re-derive the other already-corrupted backlog entries this item names (`DW-FU-21-3-7`, `DW-FU-21-5-2`) — that requires locating each source spec's own frontmatter individually and is out of scope for this fix (same narrow-surface reasoning the original evidence recorded).

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-21-8-7: `deferred-work-ledger.md`'s own "Why this file exists"/Provenance narrative prose (near the top, "All 52 real deferrals...") is now several generations stale after this story's ledger-wide catch-up run (`## DW-` heading count unchanged at 60, but `### DW-` sub-entry count jumped from 104 to 133 in one pass) -- the frontmatter `entries:` line was corrected (review pass 1 patch) but the prose describing a much smaller, "52 real deferrals" ledger was not reconciled to the current size.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-end-to-end-verification-gate-plan.md`
  summary: `deferred-work-ledger.md`'s own "Why this file exists"/Provenance narrative prose (near the top, "All 52 real deferrals...") is now several generations stale after this story's ledger-wide catch-up run (`## DW-` heading count unchanged at 60, but `### DW-` sub-entry count jumped from 104 to 133 in one pass) -- the frontmatter `entries:` line was corrected (review pass 1 patch) but the prose describing a much smaller, "52 real deferrals" ledger was not reconciled to the current size.
  evidence: Confirmed via review pass 1 (blind hunter): the ledger's own Provenance section still narrates "All 52 real deferrals recorded during the Kedro migration... the ledger is complete" while `grep -c "^### DW-"` = 133 after this story's catch-up run (up from 104 at baseline). The file's own text elsewhere acknowledges this is a recurring pattern ("Stale counts in a file that declares its own counting rule are exactly what [periodic verification campaigns catch]"), so this is consistent with existing practice, not a new failure mode -- but reconciling the full narrative prose is a larger rewrite than this narrow verification-gate story's authorized surface.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/deferred-work-ledger.md (Provenance section, near top)
  origin: spec-deferred a50918118a82 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-08-31 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.4
  resolution: Story 27.4

  verified: 2026-10-04 — closed — Story 27.4; verified: src/shared/packages/pyforge-atlas/tests/meta/test_planning_record.py:149

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-21-8-8: No GitHub Actions workflow runs `kedro-catalog-check` or `kedro-test` for `pyforge-atlas` on PRs, so this story's own `seed_root` regression fix (DW-FU-21-2) has no CI safety net -- a future PR that reintroduces the bug would show fully green CI, since nothing in `.github/workflows/` touches the affected code path.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-end-to-end-verification-gate-plan.md`
  summary: No GitHub Actions workflow runs `kedro-catalog-check` or `kedro-test` for `pyforge-atlas` on PRs, so this story's own `seed_root` regression fix (DW-FU-21-2) has no CI safety net -- a future PR that reintroduces the bug would show fully green CI, since nothing in `.github/workflows/` touches the affected code path.
  evidence: Confirmed via review pass 1 (verification-gap reviewer): `grep -rl "pyforge-atlas" .github/workflows/` matches only `kedro-viz-publish.yml`, which triggers on `push` to `main` only (never `pull_request`), path-filters on `pipelines/**` only (would not fire on a `conf/base/globals.yml` or `catalog.yml` change), and runs `kedro viz build` (DAG introspection only, no dataset `.load()`, no pytest). No `.github/workflows/pyforge-atlas.yml` exists, unlike sibling stations (`pyforge-core.yml`, `pyforge-steward-five-tier.yml`, `pyforge-steward-fresh-clone.yml`). This is a pre-existing, project-wide CI gap (predates this story), not something a narrow verification-gate story should take on -- flagged here since this story's own fix is exactly the kind of regression it would have silently let back in.
  location: .github/workflows/ (missing pyforge-atlas.yml)
  origin: spec-deferred 2778753746de — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-08-31 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.2
  resolution: Story 27.2

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; cited paths 1/2 present (absent: .github/workflows/pyforge-atlas.yml); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic
  verified: 2026-10-04 — closed — Story 27.2; verified: .github/workflows/pyforge-station-tests.yml:211

### DW-FU-21-6: No Atlas dataset yet carries a per-package source_repository_url, so from_inventory's git-purl fallback branch never fires against real production data (only against synthetic parity-fixture values).

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-upstream-discovery-identity-join-and-export-parq-plan.md`
  summary: No Atlas dataset yet carries a per-package source_repository_url, so from_inventory's git-purl fallback branch never fires against real production data (only against synthetic parity-fixture values).
  evidence: _id_universe_frame (nodes.py) hardcodes source_repository_url="" for every row because no catalog entry supplies it today; the git-purl transform logic (_id_git_purl, _id_from_inventory) is ported and unit-tested but structurally unreachable through the real build_identity_packages_primary entry point until a future story adds that column to some Atlas source.
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/upstream_discovery/nodes.py:_id_universe_frame
  origin: spec-deferred a74f6192c65d — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-08-31 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.2
  resolution: Story 27.2

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic
  verified: 2026-10-04 — closed — Story 27.2; verified: src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/upstream_discovery/nodes.py:1294

### DW-FU-21-6-2: StagedRecipesPRDataset's per-open-PR files() fetch only reads the first 100 changed files per PR, so the file-path ranking tier is incomplete for PRs with more than 100 files.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-upstream-discovery-identity-join-and-export-parq-plan.md`
  summary: StagedRecipesPRDataset's per-open-PR files() fetch only reads the first 100 changed files per PR, so the file-path ranking tier is incomplete for PRs with more than 100 files.
  evidence: _do_refresh's files-fanout loop issues one GET per open PR (`.../pulls/{number}/files?per_page=100`) with no pagination loop, unlike the PR-listing fetch above it which does paginate. Most single-recipe PRs have far fewer than 100 files, so this is a narrow, currently-cold edge (bulk/mass staged-recipes PRs), not a general regression.
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/identity_sources.py:StagedRecipesPRDataset._do_refresh
  origin: spec-deferred ff96931ad5a2 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-08-31 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.2
  resolution: Story 27.2

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic
  verified: 2026-10-04 — closed — Story 27.2; verified: src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/identity_sources.py:662

### DW-FU-21-6-3: discovery_local_recipes_raw's Local_Recipes_URL always points at github.com/rxm7706/local-recipes regardless of the new PYFORGE_ATLAS_LOCAL_RECIPES_DIR override, so pointing the override at a different checkout would still generate URLs into this repo.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-upstream-discovery-identity-join-and-export-parq-plan.md`
  summary: discovery_local_recipes_raw's Local_Recipes_URL always points at github.com/rxm7706/local-recipes regardless of the new PYFORGE_ATLAS_LOCAL_RECIPES_DIR override, so pointing the override at a different checkout would still generate URLs into this repo.
  evidence: _LOCAL_RECIPES_TREE_URL_TEMPLATE is a module-level constant hardcoding the repo slug; only the scanned filesystem path is configurable. Narrow in practice — the override is documented for pointing at an alternate path within this same repo (e.g. test fixtures), not a different GitHub repo.
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/identity_sources.py:_LOCAL_RECIPES_TREE_URL_TEMPLATE
  origin: spec-deferred e78c546ea659 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-08-31 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.2
  resolution: Story 27.2

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic
  verified: 2026-10-04 — closed — Story 27.2; verified: src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/identity_sources.py:731

### DW-FU-21-6-4: spec Code Map's instruction to update tests/parity/test_parity_complete.py node counts does not apply — that file's _PIPELINES tuple never included upstream_discovery to begin with, in this story or any prior one.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-upstream-discovery-identity-join-and-export-parq-plan.md`
  summary: spec Code Map's instruction to update tests/parity/test_parity_complete.py node counts does not apply — that file's _PIPELINES tuple never included upstream_discovery to begin with, in this story or any prior one.
  evidence: Verified by reading tests/parity/test_parity_complete.py: _PIPELINES = ("core", "vcs_health", "pypi_intelligence", "vulnerability"). This is a pre-existing inaccuracy in the spec's own Code Map, not something this story's diff broke or needs to fix.
  location: src/shared/packages/pyforge-atlas/tests/parity/test_parity_complete.py
  origin: spec-deferred e0b18322d3d6 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-08-31 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.2
  resolution: Story 27.2

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic
  verified: 2026-10-04 — closed — Story 27.2; verified: _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-upstream-discovery-identity-join-and-export-parq-plan.md:53

### DW-FU-23-5: End-to-end kedro run of derived_artifacts with materialized upstream Parquet not exercised in CI unit tests.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-complete-inventory-export-zero-deferred/tickets/story-identity-complete-export-parquet-plan.md`
  summary: End-to-end kedro run of derived_artifacts with materialized upstream Parquet not exercised in CI unit tests.
  evidence: Spec Verification lists `kedro run --pipelines derived_artifacts` as a manual gate; test_identity_complete_export.py covers the node in isolation only.
  location: src/shared/packages/pyforge-atlas/tests/pipelines/derived_artifacts/test_identity_complete_export.py
  origin: spec-deferred 968c973f0396 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-09-01 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-03
  closed_by: Story 27.1
  resolution: Story 27.1

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-09-09 — **still-open, and it now has a vessel.** The claim holds: `kedro run --pipelines derived_artifacts` remains a manual gate and `test_identity_complete_export.py` covers the node in isolation only. Atlas **Story 25.2** ("Materialize CAP-8's canonical Parquets — one recorded run", new Epic 25, ledger `blocked`) is the story that closes it: it is the recorded end-to-end run that materializes `identity_complete_export.parquet` and `enterprise_jfrog_consumption.parquet` and is the gate on `docs/dreams/atlas-kedro-catalog-expansion.md` moving `specified` → `realized` (operator batch § 2.2 row atlas-B5 + § 2.3 C6). It is `blocked` because it needs the attended, credentialed Artifactory path that `spec-conda-forge-packaging-inventory-operations` also waits on (that Spec holds itself `in-progress` for the same event: "CAP-2 (17.2) code landed, live-execution verification deferred"). Close this entry citing 25.1's sibling 25.2 when that run is recorded.

  verified: 2026-10-03 — closed — Story 27.1 (final landing review; re-cited at the fixer's final HEAD); verified: src/shared/packages/pyforge-atlas/tests/unit/pipelines/derived_artifacts/test_derived_artifacts_e2e.py:243 — the six inventory/export nodes run through a KedroSession over materialized fixture Parquet in a tmp_path project, with pyforge.atlas loaded from the real tree

### DW-FU-24-1: test_adoption_register.py's persona-mention check only verifies the skill name substring appears in a persona SKILL.md, never that the routing line's stated grammar constraint text is present.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-atlas-builds-its-mcp-face-with-mcp-builder/tickets/story-mcp-builder-is-atlas-wielded-for-the-mcp-face-plan.md`
  summary: test_adoption_register.py's persona-mention check only verifies the skill name substring appears in a persona SKILL.md, never that the routing line's stated grammar constraint text is present.
  evidence: _persona_mentions (test_adoption_register.py:145-151) does `name in path.read_text(...)` -- a bare substring match. A future edit could delete the "pyforge atlas ... verbs only" constraint sentence while leaving a stray mention of `mcp-builder` elsewhere in bmad-agent-atlas/SKILL.md and this test would still pass. Pre-existing design from Story 46.1, unchanged by this diff -- not this story's surface to fix.
  location: src/shared/packages/pyforge-steward/tests/meta/test_adoption_register.py:145
  origin: spec-deferred 814a39b21f4d — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-09-07 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.4
  resolution: Story 27.4

  verified: 2026-10-04 — closed — Story 27.4; verified: src/shared/packages/pyforge-steward/tests/meta/test_adoption_register.py:175

  verified: 2026-09-08 — still-open — PARTIALLY ADDRESSED, and the remaining half is named. The shared helper this entry and steward/DW-FU-46-1-2 both indict was fixed 2026-09-08: `_persona_mentions` gained word-boundary matching and a widened scan (README.md + reference/*.md). But THIS entry's own claim is the other half -- that the check verifies only that the skill NAME appears, never that the routing line's stated grammar-constraint text is present -- and that is still true: `_mention_re` matches the name alone. Asserting constraint text needs a per-skill expected-constraint source that does not exist yet, so it stays open rather than being closed on a fix that did not do it.

### DW-FU-24-1-2: The eventual integration PR for this branch needs the `maintenance` label (none of this diff's three changed files are under recipes/).

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-atlas-builds-its-mcp-face-with-mcp-builder/tickets/story-mcp-builder-is-atlas-wielded-for-the-mcp-face-plan.md`
  summary: The eventual integration PR for this branch needs the `maintenance` label (none of this diff's three changed files are under recipes/).
  evidence: CLAUDE.md's always-on PR-gate rule: any change outside recipes/ requires `gh pr edit <n> --repo rxm7706/local-recipes --add-label maintenance` at PR open/update time. This task run does not open a PR -- the orchestrating session merges this branch -- so the labeling step belongs to whichever later PR wraps it.
  location: .claude/skills/bmad-agent-atlas/SKILL.md, src/shared/packages/pyforge-steward/tests/meta/test_adoption_register.py, the sprint ledger file
  origin: spec-deferred 2dd4de723657 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-09-07 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.4
  resolution: Story 27.4

  verified: 2026-10-04 — closed — Story 27.4; verified: .github/workflows/pyforge-station-tests.yml:1

  verified: 2026-09-08 — resolved — RESOLVED by the PR that wrapped this branch. `gh pr view 1079` reports `state=MERGED labels=["maintenance"]` -- the label this entry said belonged to 'whichever later PR wraps it' was applied, and the staged-recipes linter gate it protects against did not fire. Nothing further owed.

### DW-FU-20-4-5: The "19 unshipped pages" enumeration required deriving which of the 28 legacy CLI questions are still unaddressed and reconciling that against the literal tickets.toml arithmetic (28 minus PAGE_INVENTORY's length of 9) -- the two numbers do not trivially agree because 2 of PAGE_INVENTORY's 9 entries (estate-cache, factory-status) are not CLI ports, leaving 21 genuinely-unaddressed CLI questions, not 19. DESIGN.md documents the derivation and the one consolidation (platform-breakdown + pyver-breakdow... [truncated, 796 chars total]

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-query-plane-meets-the-query-surfaces/tickets/story-the-cis-two-spine-specs-exist-plan.md`
  summary: The "19 unshipped pages" enumeration required deriving which of the 28 legacy CLI questions are still unaddressed and reconciling that against the literal tickets.toml arithmetic (28 minus PAGE_INVENTORY's length of 9) -- the two numbers do not trivially agree because 2 of PAGE_INVENTORY's 9 entries (estate-cache, factory-status) are not CLI ports, leaving 21 genuinely-unaddressed CLI questions, not 19. DESIGN.md documents the derivation and the one consolidation (platform-breakdown + pyver-breakdow... [truncated, 796 chars total]
  evidence: See DESIGN.md § 0 and § 6 (page-count reconciliation table) for the full derivation and citations (canonical script list, mcp-tools.md, atlas-phases-overview.md § 3.3).
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/DESIGN.md#0-how-carson-and-maya-derived-19
  origin: spec-deferred a00502e376f8 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-09-07 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.4
  resolution: Story 27.4

  verified: 2026-10-04 — closed — Story 27.4; verified: src/shared/packages/pyforge-atlas/tests/meta/test_planning_record.py:66

  verified: 2026-09-08 — resolved — RESOLVED as a documentation obligation: the derivation this entry says must be recorded IS recorded. `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/DESIGN.md:20` carries `## 0. How Carson and Maya derived "19"` and `:387` carries `## 6. Page count reconciliation`, exactly the two sections the entry cites. The 19-vs-21 discrepancy is therefore documented rather than latent. Residual noted, not hidden: `tickets.toml:1826` and `:1830` still use the literal '19 unshipped pages' / 'nineteen' wording, so a reader who never opens DESIGN.md still meets the unreconciled numeral.

### DW-FU-20-4-6: The vendored `bmad-creative-agent-director/template.md` (copied into `.claude/skills/` by `bmad-creative-agent-director`, part of the `bmad-creative-intelligence-suite` v0.3.1 conda package) renders a `{{project_name}}` title placeholder that no step of the skill's own SKILL.md ever resolves -- Step 4 "Load Config" only resolves `output_folder`/`user_name`/ `communication_language`/`date`, unlike the sibling CIS workflows (`innovation-strategy`'s `{{company_name}}`, `problem-solving`'s `{{problem_title}}`) whic... [truncated, 909 chars total]

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-query-plane-meets-the-query-surfaces/tickets/story-the-cis-two-spine-specs-exist-plan.md`
  summary: The vendored `bmad-creative-agent-director/template.md` (copied into `.claude/skills/` by `bmad-creative-agent-director`, part of the `bmad-creative-intelligence-suite` v0.3.1 conda package) renders a `{{project_name}}` title placeholder that no step of the skill's own SKILL.md ever resolves -- Step 4 "Load Config" only resolves `output_folder`/`user_name`/ `communication_language`/`date`, unlike the sibling CIS workflows (`innovation-strategy`'s `{{company_name}}`, `problem-solving`'s `{{problem_title}}`) whic... [truncated, 909 chars total]
  evidence: `.claude/skills/bmad-creative-agent-director/template.md` line 1 (`{{project_name}}`) against `.claude/skills/bmad-creative-agent-director/SKILL.md` Step 4 "Load Config", which never resolves that key; confirmed the skill files are byte-identical to `.pixi/envs/local-recipes/share/bmad-creative-intelligence-suite/skills/bmad-creative-agent-director/`, i.e. the bug is upstream in the conda package, not introduced by this story's install step.
  location: .claude/skills/bmad-creative-agent-director/template.md:1
  origin: spec-deferred 9cc41339e37b — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-09-07 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.4
  resolution: Story 27.4

  verified: 2026-10-04 — closed — Story 27.4; verified: _bmad/custom/bmad-creative-agent-director.toml:7

  verified: 2026-09-08 — still-open — CONFIRMED in the vendored skill. `.claude/skills/bmad-creative-agent-director/template.md` line 1 is `# Design Thinking Session: {{project_name}}`, and `grep -c project_name` against that skill's own `SKILL.md` returns **0** -- no step resolves the key, so the placeholder renders literally. Unchanged since authoring; this is upstream `bmad-creative-intelligence-suite` surface, not repo-local, so it stays open pending an upstream fix or a local override.

### DW-FU-20-4-7: No automated check in this repo verifies that a Story's `done` status or a `deferred-work-ledger.md` `resolution:` closure claim is actually backed by the artifact it cites -- a future single-story dispatch could mark a planning story "done" and close its DW entry on a false self-report (e.g. claiming N pages covered when fewer actually landed) and nothing in `pyforge-doctor`'s ledger source or `fleet_scan.py`'s `scan_deferred`/`parse_sprint_status` would catch it; both only c... [truncated, 804 chars total]

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-query-plane-meets-the-query-surfaces/tickets/story-the-cis-two-spine-specs-exist-plan.md`
  summary: No automated check in this repo verifies that a Story's `done` status or a `deferred-work-ledger.md` `resolution:` closure claim is actually backed by the artifact it cites -- a future single-story dispatch could mark a planning story "done" and close its DW entry on a false self-report (e.g. claiming N pages covered when fewer actually landed) and nothing in `pyforge-doctor`'s ledger source or `fleet_scan.py`'s `scan_deferred`/`parse_sprint_status` would catch it; both only c... [truncated, 804 chars total]
  evidence: `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ledger.py::gather` (lines 149-261) only flags a key that was `TERMINAL` at baseline and drops out of `TERMINAL` at head; a `backlog -> done` transition never enters that check. `scripts/fleet_scan.py`'s `scan_deferred` only requires a `resolution:`/`verified:` line to exist to count an entry `triaged`/`closed` -- it never greps the cited artifact paths for matching content.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ledger.py:149
  origin: spec-deferred c176d4c172af — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-09-07 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.4
  resolution: Story 27.4

  verified: 2026-10-04 — closed — Story 27.4; verified: src/shared/packages/pyforge-atlas/tests/meta/test_planning_record.py:188

  verified: 2026-09-08 — still-open — CONFIRMED against live code. `pyforge/doctor/sources/ledger.py` defines `TERMINAL = frozenset({"done"})` at `:64` and its regression logic only compares baseline-vs-head membership (`:218` collects keys `in TERMINAL` at baseline; `:238`/`:245` branch on `old not in TERMINAL` / `new not in TERMINAL`). A `backlog -> done` transition never enters that check, so nothing verifies a `done` value against the artifact it cites. The false-self-report gap this entry describes is intact.

### DW-FU-20-5-8: All 19 new pages use the SAME minimal Card+AgGrid shape as the original 9 pages (`_data_page`/`_shell_page`, per the Code Map's "the exact pattern every new page must follow"), not DESIGN.md/EXPERIENCE.md's richer per-page interactive layouts (visible Filter rows, Graph charts, a distribution-breakdown dimension-selector radio control, click-to-filter chart segments, expand-in-place per-signal breakdowns, staged upload/submit controls). This is the single largest scope judgment call in this stor... [truncated, 1090 chars total]

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-query-plane-meets-the-query-surfaces/tickets/story-port-the-remaining-nineteen-vizro-pages-plan.md`
  summary: All 19 new pages use the SAME minimal Card+AgGrid shape as the original 9 pages (`_data_page`/`_shell_page`, per the Code Map's "the exact pattern every new page must follow"), not DESIGN.md/EXPERIENCE.md's richer per-page interactive layouts (visible Filter rows, Graph charts, a distribution-breakdown dimension-selector radio control, click-to-filter chart segments, expand-in-place per-signal breakdowns, staged upload/submit controls). This is the single largest scope judgment call in this stor... [truncated, 1090 chars total]
  evidence: dashboard/app.py's docstring + Code Map § "the exact pattern every new page must follow"; every new PageDef's `note` cites its DESIGN.md section for the deferred richer layout (e.g. distribution-breakdown's dimension-selector, universe-sbom's pagination, scan-project/env-inspect's upload controls).
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/dashboard/app.py (all 19 new `_data_page` calls)
  origin: spec-deferred 8413b1068844 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-09-07 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.3 (spec-27-3-the-read-surfaces-render-what-design-specifies-on-real-data)
  resolution: Story 27.3 gave `PageDef` the two declarations DESIGN.md's Layout bullets specify
    -- `filters` (one `vm.Filter` per loader column) and `chart` (one `vm.Graph` via the new
    `ChartDef`) -- and `_data_page` now renders both. Seven pages declare a control
    (cve-watcher, version-downloads, release-cadence, find-alternative, adoption-stage,
    distribution-breakdown, universe-sbom); `_declared_filters` refuses a declared column the
    loader does not project, and skips one with no non-null values because vizro 0.1.60's
    `Filter.pre_build` cannot build over an empty frame (its own `TODO: Enable empty data_frame
    handling`) -- an honest-empty page carries no Filter exactly as it carries no rows. The gate
    parses DESIGN.md itself rather than restating it, so drift reds from either side. A DESIGN
    control with no backing loader column stays NAMED in that page's `note`, not silently
    dropped (cve-watcher's maintainer filter, release-cadence's long `window` dimension).
    (DW-FU-20-5-8 is the same finding as DW-FU-20-5, ingested twice.)

  verified: 2026-09-08 — still-open — CONFIRMED as shipped. `dashboard/app.py` still builds every page through the minimal `_data_page`/`_shell_page` helpers -- 33 references in that one module -- with no per-page Filter rows, Graph charts, dimension-selector radio, or click-to-filter segments. The richer DESIGN.md/EXPERIENCE.md layouts remain deferred exactly as the entry's scope judgment recorded.

  verified: 2026-10-04 — closed — Story 27.3 gave `PageDef` the two declarations DESIGN.md's Layout bullets specify -- `filters` (one `vm.Filter` per loader column) and `chart` (one `vm.Graph` via the new `ChartDef`) -- and `_data_page` now renders both. Verified: src/shared/packages/pyforge-atlas/src/pyforge/atlas/dashboard/app.py:88 (ChartDef), :117 (PageDef.filters), :437 (_declared_chart), :445 (_declared_filters); gate src/shared/packages/pyforge-atlas/tests/integration/dashboard/test_dashboard_controls.py:82,93 (41 passed); rendered against real rows at src/shared/packages/pyforge-atlas/tests/integration/dashboard/test_dashboard_e2e.py:216.

### DW-FU-20-5-9: The 2 live-scan-artifact pages (scan-project, env-inspect) read the LATEST cached per-invocation result via the same honest-empty BSL seam as every other shell page, but do NOT wire an actual in-dashboard submit control that triggers a new scan (a Dash callback invoking scan_project.py/env_inspect.py as a subprocess). DESIGN.md / EXPERIENCE.md describe an upload/path input as the primary interaction; building that live-invocation wiring is a materially larger, separate engineering effort (a new... [truncated, 686 chars total]

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-query-plane-meets-the-query-surfaces/tickets/story-port-the-remaining-nineteen-vizro-pages-plan.md`
  summary: The 2 live-scan-artifact pages (scan-project, env-inspect) read the LATEST cached per-invocation result via the same honest-empty BSL seam as every other shell page, but do NOT wire an actual in-dashboard submit control that triggers a new scan (a Dash callback invoking scan_project.py/env_inspect.py as a subprocess). DESIGN.md / EXPERIENCE.md describe an upload/path input as the primary interaction; building that live-invocation wiring is a materially larger, separate engineering effort (a new... [truncated, 686 chars total]
  evidence: dashboard/data.py::load_scan_project / load_env_inspect docstrings state this explicitly; PageDef notes for both pages in app.py carry the same "forward-looking work, not wired here" language, mirroring DESIGN.md's own precedent for add-handoff / library-futures' deferred multi-agent claim/lock coordination.
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/dashboard/data.py (load_scan_project, load_env_inspect); dashboard/app.py PAGE_INVENTORY notes for scan-project/env-inspect
  origin: spec-deferred c71697e59038 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-09-07 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.3 (spec-27-3-the-read-surfaces-render-what-design-specifies-on-real-data)
  resolution: Story 27.3 wired the submit. `dashboard/scan_submit.py` is the new module: a path
    field (`vm.UserInput`) + Run button (`vm.Button` -> `vm.Action`) per live-scan page, running
    the CLI through `pyforge.core.process.PosixProcess` -- the ONE sanctioned subprocess seam,
    so the atlas package still imports `subprocess` nowhere outside `query_plane_boot.py`'s
    exempted launch site (AD-4). Each CLI's `--json` payload is reshaped by a PURE normalizer
    into exactly the columns that page's BSL loader declares, then written to the page's own
    cached Parquet via a staging file + `os.replace`. `env-inspect` runs both of its declared
    modes (`--licenses`, `--security`) and joins them on the package name. A refusal (unknown
    page, empty path, absent path) starts nothing; a non-zero exit or an unreadable payload is a
    `failed` submission that leaves the previous cached result in place -- never a fabricated
    row. (DW-FU-20-5-9 is the same finding as DW-FU-20-5-2, ingested twice.)

  verified: 2026-09-08 — still-open — CONFIRMED. No in-dashboard submit control exists for the two live-scan pages; the pages still read the latest cached artifact through the honest-empty seam and no Dash callback invokes `scan_project.py`/`env_inspect.py` as a subprocess. The forward-looking wiring the entry describes is unbuilt.

  verified: 2026-10-04 — closed — Story 27.3 wired the submit. Verified: src/shared/packages/pyforge-atlas/src/pyforge/atlas/dashboard/scan_submit.py:191 (submit_scan); src/shared/packages/pyforge-atlas/src/pyforge/atlas/dashboard/app.py:508 (_scan_action), :536 (_scan_page); gates src/shared/packages/pyforge-atlas/tests/unit/test_scan_submit.py:69,130 (18 passed) and src/shared/packages/pyforge-atlas/tests/integration/dashboard/test_dashboard_e2e.py:237.

### DW-FU-20-5-10: The §2.1 semantic-HTML/ARIA browser-agent navigation check found a REAL, pre-existing accessibility gap while driving the actual rendered DOM: Vizro's shipped page-select control is a `<div>`-based accordion, not a native `<nav>`/`role="navigation"` landmark (the one literal `<nav>` tag on the page is an empty, hidden top navbar Vizro doesn't use), and page content sits in a plain `<div>`, not a `<main>`/`role="main"` landmark. Native `<a href>` links + heading elements remain genuinely, indepen... [truncated, 626 chars total]

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-query-plane-meets-the-query-surfaces/tickets/story-port-the-remaining-nineteen-vizro-pages-plan.md`
  summary: The §2.1 semantic-HTML/ARIA browser-agent navigation check found a REAL, pre-existing accessibility gap while driving the actual rendered DOM: Vizro's shipped page-select control is a `<div>`-based accordion, not a native `<nav>`/`role="navigation"` landmark (the one literal `<nav>` tag on the page is an empty, hidden top navbar Vizro doesn't use), and page content sits in a plain `<div>`, not a `<main>`/`role="main"` landmark. Native `<a href>` links + heading elements remain genuinely, indepen... [truncated, 626 chars total]
  evidence: tests/dashboard/test_dashboard_e2e.py::test_dashboard_28_pages_semantic_nav_and_aria docstring records exactly this; confirmed by hand against Playwright-captured DOM dumps of the rendered dashboard (`page.locator("nav").count()` == 1, matching only the empty top navbar; `role="navigation"`/`role="main"` counts == 0).
  location: src/shared/packages/pyforge-atlas/tests/dashboard/test_dashboard_e2e.py; deferred-work-ledger.md DW-D2-3 resolution
  origin: spec-deferred 4b12adaeb6ab — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-09-07 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.3 (spec-27-3-the-read-surfaces-render-what-design-specifies-on-real-data)
  resolution: Story 27.3 added the landmarks Vizro 0.1.60 does not ship. `app.LandmarkDashboard`
    subclasses `vm.Dashboard` and re-tags its own two containers in `_arrange_page`:
    `right-side` (the page header + components) becomes `role="main"`, and the
    `nav-control-panel` children are wrapped in an `html.Nav(role="navigation",
    aria-label="Dashboard pages")`, so the page select really sits INSIDE the navigation
    landmark. Asserted in the browser, on the home page and on every one of the 34 pages -- the
    e2e docstring's "deliberately does NOT assert" paragraph is gone, replaced by the
    assertions. (DW-FU-20-5-10 is the same finding as DW-FU-20-5-3, ingested twice.)

  verified: 2026-09-08 — still-open — CONFIRMED, and the gap is unchanged. `grep -rn 'role="navigation"|role="main"'` across `pyforge/atlas/dashboard/*.py` returns **nothing** -- no landmark role is emitted anywhere in the dashboard source, so Vizro's `<div>`-based accordion still stands in for a `<nav>` and page content still sits in a plain `<div>`. This is upstream Vizro DOM, not repo-local markup, so it remains a real accessibility gap the fleet cannot close alone.

  verified: 2026-10-04 — closed — Story 27.3 added the landmarks Vizro 0.1.60 does not ship. Verified: src/shared/packages/pyforge-atlas/src/pyforge/atlas/dashboard/app.py:713 (LandmarkDashboard); gate src/shared/packages/pyforge-atlas/tests/integration/dashboard/test_dashboard_e2e.py:292 (per-page re-check in the same test's page loop); 5 passed.

### DW-FU-20-5-11: DW-D2-3 STAYS OPEN, not closed -- corrected after review. Only the §2.1 ARIA navigation-check residual is genuinely done; the "data-present visual pass" residual DW-D2-3's own 2026-08-26 evidence-update named is NOT done. The visual pass actually run in this story (`pixi run -e local-recipes dashboard-serve`, headless-Chrome screenshots) was against a FRESH, EMPTY data root -- it re-proves the already-known honest-empty behavior, not a post-pipeline-run, data-present state. Materializing real da... [truncated, 1381 chars total]

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-query-plane-meets-the-query-surfaces/tickets/story-port-the-remaining-nineteen-vizro-pages-plan.md`
  summary: DW-D2-3 STAYS OPEN, not closed -- corrected after review. Only the §2.1 ARIA navigation-check residual is genuinely done; the "data-present visual pass" residual DW-D2-3's own 2026-08-26 evidence-update named is NOT done. The visual pass actually run in this story (`pixi run -e local-recipes dashboard-serve`, headless-Chrome screenshots) was against a FRESH, EMPTY data root -- it re-proves the already-known honest-empty behavior, not a post-pipeline-run, data-present state. Materializing real da... [truncated, 1381 chars total]
  evidence: deferred-work-ledger.md DW-D2-3's `status: open` (not closed) + its 2026-08-28 evidence-update spells out exactly this split; `ls data/` in this worktree shows no `data/` tree exists at all (nothing was or could have been materialized without a live, credentialed pipeline run).
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/deferred-work-ledger.md (DW-D2-3)
  origin: spec-deferred c66c425a3322 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-09-07 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.3 (spec-27-3-the-read-surfaces-render-what-design-specifies-on-real-data)
  resolution: Story 27.3 built the data-present pass a gate can run. `tests/fixtures/data/` is a
    new STATIC fixture Parquet tree mirroring the catalog's own `data/` layout (the home atlas
    AGENTS.md already declares for "static Parquet for offline gate runs"), with a tracked
    builder documenting every row; the e2e fixture materializes its data root by copying that
    tree instead of hand-placing three tmp files. Every `grounded-data` page is then driven in
    the browser and asserted to render its rows, and `distribution-breakdown` -- the one page
    declaring both a filter and a chart -- is asserted to build both over real rows. This is a
    headless-browser assertion, not a human looking at a screenshot: the residual DW-D2-3 named
    is now mechanically checked. (DW-FU-20-5-11 is the same finding as DW-FU-20-5-4, ingested
    twice.)

  verified: 2026-09-08 — still-open — CONFIRMED, and its premise re-checked at source: `DW-D2-3` (this same ledger, `:507`) is still open, and its own `verified: 2026-07-30` line independently states the visual pass 'remains unverified by anything'. So this entry's correction -- that only the ARIA residual is done and the data-present visual pass is not -- still holds. CAP-6 NOTE: `DW-FU-20-5-4` in this same ledger is a near-duplicate of this entry (same DW-D2-3-stays-open claim, near-identical summary text); they are one defect class, not two independent findings.

  verified: 2026-10-04 — closed — Story 27.3 built the data-present pass a gate can run. Verified: src/shared/packages/pyforge-atlas/tests/fixtures/data/build_fixture_data.py (6 datasets); src/shared/packages/pyforge-atlas/tests/integration/dashboard/test_dashboard_e2e.py:66 (FIXTURE_DATA_ROOT), :193 (grounded rows), :216 (declared controls on real rows); 5 passed.

### DW-FU-20-5-12: A handful of DESIGN.md's per-page measures are genuinely multi-signal composite scores computed by algorithms that need row-to-row comparison or set operations over the full catalog (e.g. find-alternative's similarity_score is find_alternative.py's own weighted-Jaccard composite across keyword/summary/dependent/maintainer overlap x recency x downloads) -- not expressible as a per-row Ibis/DuckDB expression without reimplementing a substantial search algorithm in SQL. These are modeled as PRE-COM... [truncated, 1149 chars total]

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-query-plane-meets-the-query-surfaces/tickets/story-port-the-remaining-nineteen-vizro-pages-plan.md`
  summary: A handful of DESIGN.md's per-page measures are genuinely multi-signal composite scores computed by algorithms that need row-to-row comparison or set operations over the full catalog (e.g. find-alternative's similarity_score is find_alternative.py's own weighted-Jaccard composite across keyword/summary/dependent/maintainer overlap x recency x downloads) -- not expressible as a per-row Ibis/DuckDB expression without reimplementing a substantial search algorithm in SQL. These are modeled as PRE-COM... [truncated, 1149 chars total]
  evidence: semantic/models.py::build_alternative_candidates_model docstring states this explicitly; semantic/metrics.py's 2 new provenance entries (release_trend_label, python_min_bump_status) cite their legacy_source verbatim.
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/semantic/models.py (build_alternative_candidates_model and the other "BSL model (NEW)" composite-score pages: mapping-gap match_confidence, universe... [truncated, 312 chars total]
  origin: spec-deferred f4a014e9ca52 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-09-07 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.3 (spec-27-3-the-read-surfaces-render-what-design-specifies-on-real-data)
  resolution: Story 27.3 turned the docstring claim into a gate. The composite-score columns
    (`similarity_score`, `match_confidence`, `freshness_percentile`, `futures_score`,
    `futures_tier`, `py314_readiness`) are each pinned by an AST check to a BARE pass-through
    declaration (`lambda t: t.<col>` for a Dimension, `lambda t: t.<col>.mean()` for a Measure)
    and asserted absent from `metrics.METRIC_PROVENANCE` -- the registry of columns the BSL
    layer DERIVES -- and absent from `metrics.py`'s function names. Re-implementing any of these
    algorithms as an Ibis expression would previously have passed every test; now it reds. The
    entry's judgment stands: these stay pre-computed upstream outputs read as ordinary columns
    (AD-8). (DW-FU-20-5-12 is the same finding as DW-FU-20-5-5, ingested twice.)

  verified: 2026-09-08 — still-open — CONFIRMED as an accepted modelling decision rather than a defect. The composite measures remain pre-computed rather than expressed as per-row Ibis/DuckDB expressions, as `semantic/models.py`'s own docstring records. Nothing has changed that would make a SQL reimplementation of the weighted-Jaccard similarity tractable, so the deferral stands on its original reasoning.

  verified: 2026-10-04 — closed — Story 27.3 turned the docstring claim into a gate. Verified: src/shared/packages/pyforge-atlas/tests/unit/semantic/test_composite_scores.py:87 (20 passed); pass-throughs at src/shared/packages/pyforge-atlas/src/pyforge/atlas/semantic/models.py:290,392,424,457,458,461.

### DW-FU-20-5-13: test_dashboard_dryrun.py::test_factory_status_reads_the_real_sprint_status fails in THIS worktree, verified pre-existing (identical failure on baseline main HEAD via `git stash`) and unrelated to this story's diff: it reads the real, gitignored Tier-3 sprint status feed of pyforge-atlas, which is absent in a fresh worktree/checkout (only the main checkout's local runtime state has it, from a prior session's bmad-loop/marshal run). Not a PR-CI gate: g... [truncated, 579 chars total]

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-query-plane-meets-the-query-surfaces/tickets/story-port-the-remaining-nineteen-vizro-pages-plan.md`
  summary: test_dashboard_dryrun.py::test_factory_status_reads_the_real_sprint_status fails in THIS worktree, verified pre-existing (identical failure on baseline main HEAD via `git stash`) and unrelated to this story's diff: it reads the real, gitignored Tier-3 sprint status feed of pyforge-atlas, which is absent in a fresh worktree/checkout (only the main checkout's local runtime state has it, from a prior session's bmad-loop/marshal run). Not a PR-CI gate: g... [truncated, 579 chars total]
  evidence: `git stash` + re-running the single test reproduces the identical AssertionError on unmodified main HEAD; `ls _bmad-output/projects/pyforge-atlas/implementation-artifacts/` in this worktree shows only `epic-20-context.md`, no sprint status feed, while the sibling main checkout has one (dated 2026-08-26, from prior session state never synced to this worktree, by design -- gitignored Tier-3).
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/dashboard/factory_status.py (_default_paths); tests/dashboard/test_dashboard_dryrun.py::test_factory_status_reads_the_real_sprint_status
  origin: spec-deferred 9c87e8586e2e — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-09-07 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.3 (spec-27-3-the-read-surfaces-render-what-design-specifies-on-real-data)
  resolution: Story 27.3 removed the dependence on the gitignored Tier-3 file.
    `test_factory_status_reads_the_real_sprint_status` is now
    `test_factory_status_reads_the_sprint_status_it_is_pointed_at`: it drives
    `build_factory_status_frame` through its already-injectable `sprint_status_path` /
    `epics_path` / `specs_dir` parameters against the `bmad_fixture` file and asserts the WHOLE
    key->status map, so it runs (and can fail) in a fresh worktree and in CI where it previously
    skipped itself. Two companions keep that from being a loophole: one pins the parameters'
    defaults to the real repo artifact paths, and one proves an absent feed renders no sprint
    rows rather than a guess. (DW-FU-20-5-13 is the same finding as DW-FU-20-5-6, ingested
    twice.)

  verified: 2026-09-08 — still-open — CONFIRMED structurally, and the mechanism verified rather than the symptom. `git check-ignore -v` resolves the path of that feed to `.gitignore:775` (`_bmad-output/projects/*/implementation-artifacts`), so the Tier-3 file this test reads is absent from every fresh clone and worktree by design -- the failure is reproducible anywhere the local runtime state does not exist. It passes in a long-lived checkout only because a prior run left the file behind. PATH UPDATE: the test moved to `tests/integration/dashboard/test_dashboard_dryrun.py` in marshal Story 32.5 (dashboard is integration weight -- it needs a provisioned Chromium).

  verified: 2026-10-04 — closed — Story 27.3 removed the dependence on the gitignored Tier-3 file. Verified: src/shared/packages/pyforge-atlas/tests/integration/dashboard/test_dashboard_dryrun.py:277 (plus the defaults pin and the absent-feed case immediately below); 8 passed.

### DW-FU-20-5-14: No test verifies that a given page's `_provenance.resolve_for_file(...)` call in `build_dashboard()` is paired to THAT SAME page's own Parquet path constant -- only the generic "backing file not found" substring is checked (by `test_shell_pages_state_unavailable_provenance_honestly`), never that e.g. `cve_watcher_provenance` is actually built from `VULN_HISTORY_PARQUET` and not some other page's constant. A future edit swapping two of the 18 near-identical per-page provenance declarations would... [truncated, 724 chars total]

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-query-plane-meets-the-query-surfaces/tickets/story-port-the-remaining-nineteen-vizro-pages-plan.md`
  summary: No test verifies that a given page's `_provenance.resolve_for_file(...)` call in `build_dashboard()` is paired to THAT SAME page's own Parquet path constant -- only the generic "backing file not found" substring is checked (by `test_shell_pages_state_unavailable_provenance_honestly`), never that e.g. `cve_watcher_provenance` is actually built from `VULN_HISTORY_PARQUET` and not some other page's constant. A future edit swapping two of the 18 near-identical per-page provenance declarations would... [truncated, 724 chars total]
  evidence: Reviewer (2026-08-28 pass) Blind Hunter finding, `[low]` `[defer]`; manually cross-checked `build_dashboard()`'s 18 new `_provenance.resolve_for_file(root / _data.X_PARQUET)` lines against their paired `_data_page(...)` loader calls -- all 18 pairings are correct as shipped.
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/dashboard/app.py (build_dashboard, the provenance-resolution block)
  origin: spec-deferred 8aaf871b33bc — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-09-07 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.3 (spec-27-3-the-read-surfaces-render-what-design-specifies-on-real-data)
  resolution: Story 27.3 pinned the pairing. The new gate hand-declares page id ->
    Parquet-relpath constant for all 34 pages (that declaration IS the pin, not a readback),
    writes every constant with a DISTINCT mtime, builds the dashboard, and reads each page's own
    legibility Card back: a page wired to the wrong constant renders another page's ISO stamp
    and reds. The two-file `identity-workbook` page and the two no-dataset shells are covered on
    their own terms, a coverage case reds a page added without a row, and a final case proves
    the stamps really are distinct -- otherwise every other case would pass against any pairing.
    (DW-FU-20-5-14 is the same finding as DW-FU-20-5-7, ingested twice.)

  verified: 2026-09-08 — still-open — CONFIRMED. The only `resolve_for_file` assertions in atlas's suite are `tests/unit/mcp/test_read_surface.py:527-533` (`test_resolve_for_file_refuses_a_directory_mtime`) -- a behaviour test of the helper itself, not a pairing test. Nothing verifies that a given page's provenance call uses THAT page's own Parquet constant, so the swap-two-declarations defect the entry describes would still pass the suite.

  verified: 2026-10-04 — closed — Story 27.3 pinned the pairing. Verified: src/shared/packages/pyforge-atlas/tests/integration/dashboard/test_dashboard_provenance.py:33 (PAGE_PARQUET_CONSTANT), :128 (per-page stamp); 35 passed.

### DW-FU-21-3-12: --live-catalog degrading cf_packages to empty (missing/sub-floor core_packages_enumerated.parquet, run without --live-catalog-only) makes every already-on-conda-forge AOSS package look "not on conda-forge" (cf_or_pm membership test), which poisons the AOSS-Free Mason-facing queue output (write_aoss_free_queue) -- documented elsewhere as a live/irreversible signal. Not a new code path (the aoss_free_candidates gate is pre-existing and unmodified by this story) and matches the story's own explicit... [truncated, 678 chars total]

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-tier-0-harden-and-live-catalog-contract-plan.md`
  summary: --live-catalog degrading cf_packages to empty (missing/sub-floor core_packages_enumerated.parquet, run without --live-catalog-only) makes every already-on-conda-forge AOSS package look "not on conda-forge" (cf_or_pm membership test), which poisons the AOSS-Free Mason-facing queue output (write_aoss_free_queue) -- documented elsewhere as a live/irreversible signal. Not a new code path (the aoss_free_candidates gate is pre-existing and unmodified by this story) and matches the story's own explicit... [truncated, 678 chars total]
  evidence: Read scripts/conda-forge-packaging-inventory-operations_metrics.py's aoss_free_candidates construction (gated on `pkg not in cf_or_pm`) and write_aoss_free_queue's own "live and irreversible" framing. Confirmed independently by one review layer (blind hunter, pass 2); not corroborated by other layers, but the underlying mechanism (cf_or_pm membership) is directly verifiable in the diff.
  location: scripts/conda-forge-packaging-inventory-operations_metrics.py (aoss_free_candidates / write_aoss_free_queue)
  origin: spec-deferred 5f8248719a32 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-09-07 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-03
  closed_by: Story 27.1
  resolution: Story 27.1

  verified: 2026-09-08 — still-open — CONFIRMED as unchanged. The `aoss_free_candidates` gate still keys on `pkg not in cf_or_pm`, so an empty `cf_packages` degrade still makes every already-on-conda-forge package look unpackaged and still poisons the Mason-facing queue. Corroboration status is unchanged too -- one review layer, not independently reproduced -- which the entry itself recorded honestly.

  verified: 2026-10-03 — closed — Story 27.1 (final landing review; re-cited at the fixer's final HEAD); verified: src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/derived_artifacts/inventory_verification.py:73-77 — same fix as DW-FU-21-3-7 (re-ingested twin)

### DW-FU-21-5-4: catalog-sources.md's Tier 2 table (the planning doc the Problem statement cites as establishing this story's requirement) names a different catalog entry/pipeline ("artifactory_downloads_raw" under artifactory_downloads) for the Artifactory/CDO-names row than what was actually built (enterprise_jfrog_names, bucketed under upstream_discovery in PREFIX_TO_PIPELINE) — the intent-contract's own Approach section directed the as-built naming, but the companion planning doc was never reconciled to matc... [truncated, 502 chars total]

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-tier-2-sources-plan.md`
  summary: catalog-sources.md's Tier 2 table (the planning doc the Problem statement cites as establishing this story's requirement) names a different catalog entry/pipeline ("artifactory_downloads_raw" under artifactory_downloads) for the Artifactory/CDO-names row than what was actually built (enterprise_jfrog_names, bucketed under upstream_discovery in PREFIX_TO_PIPELINE) — the intent-contract's own Approach section directed the as-built naming, but the companion planning doc was never reconciled to matc... [truncated, 502 chars total]
  evidence: Confirmed by direct comparison of catalog-sources.md's Tier 2 table against this story's own intent-contract Approach/Code Map text and the actual catalog.yml/conftest.py changes. Not a code defect — the diff correctly implements the intent-contract's explicit direction — but the companion doc is now stale relative to what shipped.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/catalog-sources.md
  origin: spec-deferred 12c8434756b5 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-09-07 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.4
  resolution: Story 27.4

  verified: 2026-10-04 — closed — Story 27.4; verified: _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/catalog-sources.md:39

  verified: 2026-09-08 — still-open — CONFIRMED as a doc-vs-code divergence, with the code side being correct. `catalog-sources.md`'s Tier 2 table still names `artifactory_downloads_raw` under `artifactory_downloads`, while what shipped is `enterprise_jfrog_names` bucketed under `upstream_discovery` in `PREFIX_TO_PIPELINE`. The diff correctly implements the intent-contract; the companion planning doc was never reconciled and remains stale.

### DW-FU-21-8-9: PYFORGE_ATLAS_DATA_ROOT does not control the majority of pipeline outputs -- 53 of 96 `catalog.yml` `filepath:` entries (every intermediate/primary/derived-layer entry, e.g. `core_packages_enumerated`, `pypi_universe`, `pypi_conda_mapping`, `inventory_universe`, `identity_export_parquet`) hardcode a literal `data/...` string instead of `${globals:paths.data_root}/...`, so Kedro always resolves them under the member dir (`src/shared/packages/pyforge-atlas/data/`) regardless of the env override; o... [truncated, 621 chars total]

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-end-to-end-verification-gate-plan.md`
  summary: PYFORGE_ATLAS_DATA_ROOT does not control the majority of pipeline outputs -- 53 of 96 `catalog.yml` `filepath:` entries (every intermediate/primary/derived-layer entry, e.g. `core_packages_enumerated`, `pypi_universe`, `pypi_conda_mapping`, `inventory_universe`, `identity_export_parquet`) hardcode a literal `data/...` string instead of `${globals:paths.data_root}/...`, so Kedro always resolves them under the member dir (`src/shared/packages/pyforge-atlas/data/`) regardless of the env override; o... [truncated, 621 chars total]
  evidence: `git blame` on `catalog.yml`'s `core_packages_enumerated` filepath line dates the hardcoded pattern to commit `9ce95912dc5` (2026-07-17, Wave A1/A2 scaffold), predating Epic 21 by six weeks -- pre-existing and unrelated. Reproduced live: a Story 21.8 end-to-end bootstrap run with `PYFORGE_ATLAS_DATA_ROOT=/tmp/atlas-e2e-verify-21.8` (a genuinely empty dir, `CONDA_FORGE_ATLAS_DB` unset) exited 0, but `core_packages_enumerated.parquet` / `pypi_universe.parquet` / `pypi_conda_mapping.parquet` / `inventory_universe.parquet` / `identity_export_parquet` all landed under `src/shared/packages/pyforge-atlas/data/` instead of the override root -- confirmed by `grep -c '^\s*filepath:\s*\${globals:paths\.data_root}'` (27) vs. `grep -cE '^\s*filepath:\s*data/'` (53) over `catalog.yml`, and by direct `find` over both directories after the run. Does not block this story's bootstrap-exit-0 AC (both locations start empty on a genuinely fresh clone), but materially contradicts the README/globals.yml claim that "every store/output path resolves under" `PYFORGE_ATLAS_DATA_ROOT` for an operator who explicitly relies on the override to relocate ALL data (e.g. a CI job with a scratch data root, or two concurrent local runs). Not fixed here -- 53 catalog `filepath:` edits is far beyond a narrow surgical fix and CAP-1 is proven read-only by this story, not extended.
  location: src/shared/packages/pyforge-atlas/conf/base/catalog.yml (53 filepath: entries, layer: intermediate|primary|derived)
  origin: spec-deferred de771c22f707 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-09-07 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.2
  resolution: Story 27.2

  verified: 2026-09-08 — still-open — CONFIRMED **and MEASURABLY WORSE** -- a scope correction, recorded as the corrected number per CAP-4. The entry recorded 53 of 96 `filepath:` entries hardcoding a literal `data/...`. Re-counted live against `conf/base/catalog.yml` today: **115** `filepath:` entries, of which **66** hardcode `data/` and only **27** use `${globals:paths.data_root}`. So both the total and the hardcoded count have grown since authoring (96->115, 53->66); `PYFORGE_ATLAS_DATA_ROOT` controls an even smaller share of outputs than when this was written.
  verified: 2026-10-04 — closed — Story 27.2; verified: src/shared/packages/pyforge-atlas/tests/unit/catalog/test_conventions.py:39

### DW-FU-21-8-10: `discovery_basilisk_packages_raw` / `discovery_aoss_premium_python_raw` / `discovery_anaconda_dist_2026x_raw` never populate real data through the plain `kedro run` the literal `pyforge-atlas-bootstrap` pixi task executes -- their dataset classes default `fetcher=None` by design, so even though their refresh-trigger nodes fire, `save()` always degrades to "refresh due but no refresher wired (offline / unattended run)" and the store never gets its first real write. `discovery_aoss_free_python_raw... [truncated, 566 chars total]

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-end-to-end-verification-gate-plan.md`
  summary: `discovery_basilisk_packages_raw` / `discovery_aoss_premium_python_raw` / `discovery_anaconda_dist_2026x_raw` never populate real data through the plain `kedro run` the literal `pyforge-atlas-bootstrap` pixi task executes -- their dataset classes default `fetcher=None` by design, so even though their refresh-trigger nodes fire, `save()` always degrades to "refresh due but no refresher wired (offline / unattended run)" and the store never gets its first real write. `discovery_aoss_free_python_raw... [truncated, 566 chars total]
  evidence: Reproduced live on this story's full end-to-end bootstrap run: all three staleness markers under the bootstrapped root read `{"stale": true, "reason": "refresh due but no refresher wired (offline / unattended run)", "last_good_exists": false}` with no `.parquet` ever written, while sibling Anaconda-Main (`core_anaconda_main_channeldata_raw`, an always-fetch dataset) and GAOSS-Free populated correctly (5,386 and 1,474 packages respectively, per the `--live-catalog` MD report's Per-Worksheet-Tab matrix). Confirmed by source read: `BasiliskPackagesDataset`/`AossPremiumPythonDataset`/`AnacondaDist2026Dataset` all bind `refresher=self._do_refresh if fetcher is not None else None` in `__init__`, and their shipped `catalog.yml` entries supply no `fetcher:` key -- `BasiliskPackagesDataset`'s own docstring documents this as intentional: "Injected IO (None == offline) -- NEVER imported here; supplied by the Dagster resource / an attended run (DW-B8-1)". This is the documented, intentional degrade path, not a code defect -- but the `pyforge-atlas-bootstrap` pixi task's own description names only "live GitHub/BigQuery fan-out" as its credentialed-only degrade category; this third category (Dagster-resource-only fetchers, dating to Story 21.4) is real but undocumented there. This story's AC #2 (verification-matrix.md field parity) is still satisfied for these three fields via the dedicated offline fixture test (`scripts/tests/test_conda_forge_packaging_inventory_operations_metrics.py::test_parity_workbook_vs_live_catalog_universe`), which proves field-level reproduction given the data exists -- independent of whether a live, unattended bootstrap run can populate that data today.
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/basilisk.py BasiliskPackagesDataset; src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/upstream_discovery.py AossPremiumPythonDa... [truncated, 230 chars total]
  origin: spec-deferred d41556f8b104 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-09-07 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.2
  resolution: Story 27.2

  verified: 2026-09-08 — still-open — CONFIRMED against live code. All three discovery datasets are still declared in `conf/base/catalog.yml`, and the degrade path they fall into is intact at `pyforge/atlas/datasets/refresh.py:310`, which emits exactly the marker the entry quotes: `refresh due but no refresher wired (offline / unattended run)`. A plain `kedro run` still never writes their first real parquet.
  verified: 2026-10-04 — closed — Story 27.2; verified: src/shared/packages/pyforge-atlas/README.md:102

### DW-FU-21-8-11: `_flatten_deferred_scalar()` in pyforge-doctor's intake tool silently hard-truncates any `summary`/heading text at exactly 500 characters with no ellipsis or marker, corrupting mid-sentence rather than degrading gracefully -- found and hand-fixed for this story's own two affected entries (`DW-FU-21-8-2`, `DW-FU-21-8-3`) during review, but the same defect still affects other already-promoted ledger entries from the caught-up backlog (e.g. `DW-FU-21-3-7`, `DW-FU-21-5-2`) and will keep corrupting f... [truncated, 548 chars total]

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-end-to-end-verification-gate-plan.md`
  summary: `_flatten_deferred_scalar()` in pyforge-doctor's intake tool silently hard-truncates any `summary`/heading text at exactly 500 characters with no ellipsis or marker, corrupting mid-sentence rather than degrading gracefully -- found and hand-fixed for this story's own two affected entries (`DW-FU-21-8-2`, `DW-FU-21-8-3`) during review, but the same defect still affects other already-promoted ledger entries from the caught-up backlog (e.g. `DW-FU-21-3-7`, `DW-FU-21-5-2`) and will keep corrupting f... [truncated, 548 chars total]
  evidence: Confirmed via review pass 1 (blind hunter): `DW-FU-21-8-2`/`DW-FU-21-8-3`'s ledger heading + `summary:` were both cut off at exactly 500 chars mid-word/mid-sentence, while the untruncated source text was intact in this spec's own frontmatter `deferred:` block -- confirmed by direct length/content comparison and by reading `_SUMMARY_LIMIT = 500` and the blind `[:limit]` slice in `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:2615,2647-2650`. Hand-corrected this story's own two entries in both the spec frontmatter and the ledger (review pass 1 patch); did not touch the tool itself (out of this narrow story's authorized surface) or re-derive the other backlog entries' full text (would require locating each source spec's own frontmatter individually).
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:2615,2647-2650 (_flatten_deferred_scalar, _SUMMARY_LIMIT)
  origin: spec-deferred fb74ecd35929 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-09-07 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  closed: 2026-10-04
  closed_by: Story 27.4
  resolution: Story 27.4

  verified: 2026-10-04 — closed — Story 27.4; verified: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:4852

  verified: 2026-09-08 — resolved — CODE DEFECT RESOLVED; data residual repaired here. `pyforge/doctor/sources/chain.py:2692-2698` now documents the fix in `_flatten_deferred_scalar`'s own docstring -- 'DW-FU-21-8-6 fix: a scalar longer than `limit` used to be hard-sliced with no marker, silently corrupting mid-sentence/mid-word' -- and the head is still capped at `limit` but now carries a marker, so no NEW entry can be corrupted this way. The residual the entry predicted was real and is fixed in this sweep: `DW-FU-21-3-7` and `DW-FU-21-5-2` still had 518-char headings ending mid-sentence ('...matches the story's own explicit', '...was never reconciled to matc'); both now carry an explicit truncation marker so they no longer read as complete sentences. `DW-FU-21-8-2` (639 chars, ends '...actually honor it.') was already hand-repaired during the original review and was left alone.

### DW-ATLAS-CLI-STARTUP-1: every atlas entry point pays a pandas+numpy import, making `pyforge-atlas --help` ~10x slower than its peers

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md`
  summary: `pyforge/atlas/__init__.py:9` does `import pandas as _pd` at module scope in order to pin `future.infer_string` off (AUD-ATLAS-011 — pandas 3.0's `str` dtype uses `NaN` as its missing-value sentinel, which corrupts atlas's own DuckDB→pandas conversion). Because the pin lives in the package `__init__`, **every** atlas entry point pays the full pandas + numpy import — including `--help`, which needs neither. Measured 2026-09-14 as direct console scripts (no `pixi run`, no `docker run`, warm page cache): **`pyforge-atlas --help` 2.26s vs `warden --help` 0.23s**. `python -X importtime` attributes 290ms of a 290ms `pyforge.atlas.cli` import to pandas alone.
  evidence: Surfaced as a CI failure, not a benchmark: `guild-container (docker)` on PR #1355 reported `container-gates: cli-smoke: pyforge-atlas: timed out (> 10s)` while the other seven CLIs passed, and the same job had passed on the immediately preceding run — the 10s budget had become a coin-flip rather than a bound. `scripts/container-gates`'s own constant comment had reserved the right to per-station tuning *"absent evidence any one is structurally slower"*; this is that evidence, so the budget was raised 10 → 30 with the measurement recorded inline.
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/__init__.py
  severity: low
  status: accepted-risk
  raised: 2026-09-14 — Owner: atlas. **The pin must not simply be deleted or deferred carelessly.** The package docstring guarantees to every importer that *"importing this package (or any of its submodules) pins pandas' process-wide"* option — that is a correctness contract, and moving the pin behind lazy initialisation reintroduces AUD-ATLAS-011 for any caller that imports pandas and uses it before atlas's first real operation. A real fix keeps the guarantee while letting `--help` avoid pandas: candidates are a console-script entry point that does not import the `pyforge.atlas` package at all for argument parsing, a PEP 562 module `__getattr__` combined with an explicit pin at every genuine entry, or narrowing the guarantee in the docstring after establishing no caller depends on it. Raising the timeout bounds the CI symptom; it does not address the 10x startup cost.

  corrected: 2026-09-14 — **This entry's diagnosis was wrong, and would have sent someone to optimise the wrong thing.** It blamed the module-scope pandas import for `pyforge-atlas --help` being ~10x its peers. Re-measured properly as direct console scripts in atlas's own env, warm cache:
    - bare interpreter `0.03s` · `import pandas` `0.62s` · `import pyforge.atlas.__main__` **`0.36s`** (pandas ≈ 0.28s of it, 77% of the *import*)
    - **`pyforge-atlas --version` `0.34s`** — fast, because Story 7.1 already intercepts `--version` *before* the Kedro imports
    - **`pyforge-atlas --help` `2.29s`**
    So imports are ~0.36s of a 2.29s run and pandas is ~0.28s — **about 12% of the cost, not the cause.** The remaining ~1.95s is **Kedro framework bootstrap**: `main()` calls `configure_project()` and hands off to Kedro's Click group, which loads `kedro.framework.project` (installing its rich-logging config — the INFO banner naming `rich_logging.yml` is visible on any `--help`) and `kedro.framework.cli`. The original `python -X importtime` reading was taken inside an already-running interpreter, so it measured only the import half and attributed the whole gap to it.
  raised-correction: the proposed remedies were therefore also aimed wrong — a console entry point that skips the package, PEP 562 `__getattr__`, or narrowing the pandas guarantee would each save ~0.28s of a 2.29s problem while risking AUD-ATLAS-011. **The pandas pin should be left alone.**
  accepted: 2026-09-14 — Re-classified as accepted risk rather than an open defect, because the cost is **inherent to the architecture, not a repair**: atlas deliberately delegates its CLI to Kedro's own Click group, and you cannot render Kedro's help without building Kedro's CLI. Story 7.1's `--version` intercept works precisely because that output is atlas's own; `--help`'s is not, so the same trick cannot apply without atlas hand-authoring a help surface that would then drift from the commands Kedro actually exposes. The CI symptom — `guild-container` flaking on a 10s `cli-smoke` budget — is fixed and stays fixed by the 10→30 raise, which is now justified by the *right* reason: this is a Kedro bootstrap inherent to the station, not a fixable import. Anyone who later wants a sub-second `pyforge-atlas --help` is proposing that atlas stop delegating its CLI to Kedro, which is an architecture decision needing its own Dream — not a startup micro-optimisation.

### DW-FRR-11-2: Follow-up review still recommended for story 11.2

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-org-tooling-audit-publish-decide/tickets/story-publish-the-real-dag-continuously-plan.md`
  summary: Story 11.2 landed with `followup_review_recommended: true`; the recommended independent follow-up review has not run and nothing else carries the recommendation.
  evidence: bmad-loop wave landing — the loop's own follow-up budget governed the recommendation.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-org-tooling-audit-publish-decide/tickets/story-publish-the-real-dag-continuously-plan.md
  origin: dispatch-followup-review
  severity: low
  promoted: 2026-10-03 — Story 66.2 backfill
  reason: bmad-loop wave landing — the loop's own follow-up budget governed the recommendation.
  status: closed

### DW-FRR-18-2: Follow-up review still recommended for story 18.2

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-atlas-owns-its-skill-persona-and-one-portal-job/tickets/story-first-portal-slice-one-inventory-run-row-plan.md`
  summary: Story 18.2 landed with `followup_review_recommended: true`; the recommended independent follow-up review has not run and nothing else carries the recommendation.
  evidence: bmad-loop wave landing — the loop's own follow-up budget governed the recommendation.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-atlas-owns-its-skill-persona-and-one-portal-job/tickets/story-first-portal-slice-one-inventory-run-row-plan.md
  origin: dispatch-followup-review
  severity: low
  promoted: 2026-10-03 — Story 66.2 backfill
  reason: bmad-loop wave landing — the loop's own follow-up budget governed the recommendation.
  status: closed

### DW-FRR-15-2: Follow-up review still recommended for story 15.2

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-wagtail-corporate-brain-the-narrow-dw-h3-contrac/tickets/story-httpx-opener-and-rehearsal-plan.md`
  summary: Story 15.2 landed with `followup_review_recommended: true`; the recommended independent follow-up review has not run and nothing else carries the recommendation.
  evidence: bmad-loop wave landing — the loop's own follow-up budget governed the recommendation.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-wagtail-corporate-brain-the-narrow-dw-h3-contrac/tickets/story-httpx-opener-and-rehearsal-plan.md
  origin: dispatch-followup-review
  severity: low
  promoted: 2026-10-03 — Story 66.2 backfill
  reason: bmad-loop wave landing — the loop's own follow-up budget governed the recommendation.
  status: closed

### DW-FRR-16-1: Follow-up review still recommended for story 16.1

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-packaging-inventory-intake-engine-governed/tickets/story-the-from-scratch-run-is-a-chartered-capability-plan.md`
  summary: Story 16.1 landed with `followup_review_recommended: true`; the recommended independent follow-up review has not run and nothing else carries the recommendation.
  evidence: Story 16.1 landed on origin/main (Merge <slug>/<key> into main); Story 66.2 backfill carried the recommended follow-up review.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-packaging-inventory-intake-engine-governed/tickets/story-the-from-scratch-run-is-a-chartered-capability-plan.md
  origin: dispatch-followup-review
  severity: low
  promoted: 2026-10-03 — Story 66.2 backfill
  status: open

### DW-FRR-16-2: Follow-up review still recommended for story 16.2

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-packaging-inventory-intake-engine-governed/tickets/story-handoffs-are-execution-ready-plan.md`
  summary: Story 16.2 landed with `followup_review_recommended: true`; the recommended independent follow-up review has not run and nothing else carries the recommendation.
  evidence: bmad-loop wave landing — the loop's own follow-up budget governed the recommendation.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-packaging-inventory-intake-engine-governed/tickets/story-handoffs-are-execution-ready-plan.md
  origin: dispatch-followup-review
  severity: low
  promoted: 2026-10-03 — Story 66.2 backfill
  reason: bmad-loop wave landing — the loop's own follow-up budget governed the recommendation.
  status: closed

### DW-FRR-17-1: Follow-up review still recommended for story 17.1

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-hooks-on-the-shared-contract/tickets/story-map-existing-kedro-hooks-to-cap-18-plan.md`
  summary: Story 17.1 landed with `followup_review_recommended: true`; the recommended independent follow-up review has not run and nothing else carries the recommendation.
  evidence: bmad-loop wave landing — the loop's own follow-up budget governed the recommendation.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-hooks-on-the-shared-contract/tickets/story-map-existing-kedro-hooks-to-cap-18-plan.md
  origin: dispatch-followup-review
  severity: low
  promoted: 2026-10-03 — Story 66.2 backfill
  reason: bmad-loop wave landing — the loop's own follow-up budget governed the recommendation.
  status: closed

### DW-FRR-19-1: Follow-up review still recommended for story 19.1

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-query-plane-meets-the-query-surfaces/tickets/story-one-boot-script-raises-both-plane-faces-plan.md`
  summary: Story 19.1 landed with `followup_review_recommended: true`; the recommended independent follow-up review has not run and nothing else carries the recommendation.
  evidence: Story 19.1 landed on origin/main (Merge <slug>/<key> into main); Story 66.2 backfill carried the recommended follow-up review.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-query-plane-meets-the-query-surfaces/tickets/story-one-boot-script-raises-both-plane-faces-plan.md
  origin: dispatch-followup-review
  severity: low
  promoted: 2026-10-03 — Story 66.2 backfill
  status: open

### DW-FRR-19-4: Follow-up review still recommended for story 19.4

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-query-plane-meets-the-query-surfaces/tickets/story-the-cis-two-spine-specs-exist-plan.md`
  summary: Story 19.4 landed with `followup_review_recommended: true`; the recommended independent follow-up review has not run and nothing else carries the recommendation.
  evidence: bmad-loop wave landing — the loop's own follow-up budget governed the recommendation.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-query-plane-meets-the-query-surfaces/tickets/story-the-cis-two-spine-specs-exist-plan.md
  origin: dispatch-followup-review
  severity: low
  promoted: 2026-10-03 — Story 66.2 backfill
  reason: bmad-loop wave landing — the loop's own follow-up budget governed the recommendation.
  status: closed

### DW-FRR-19-5: Follow-up review still recommended for story 19.5

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-query-plane-meets-the-query-surfaces/tickets/story-port-the-remaining-nineteen-vizro-pages-plan.md`
  summary: Story 19.5 landed with `followup_review_recommended: true`; the recommended independent follow-up review has not run and nothing else carries the recommendation.
  evidence: bmad-loop wave landing — the loop's own follow-up budget governed the recommendation.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-query-plane-meets-the-query-surfaces/tickets/story-port-the-remaining-nineteen-vizro-pages-plan.md
  origin: dispatch-followup-review
  severity: low
  promoted: 2026-10-03 — Story 66.2 backfill
  reason: bmad-loop wave landing — the loop's own follow-up budget governed the recommendation.
  status: closed

### DW-FRR-20-2: Follow-up review still recommended for story 20.2

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-remove-conda-forge-atlas-db-seeds-from-production-dataset-plan.md`
  summary: Story 20.2 landed with `followup_review_recommended: true`; the recommended independent follow-up review has not run and nothing else carries the recommendation.
  evidence: Story 20.2 landed on origin/main (pull request #929); Story 66.2 backfill carried the recommended follow-up review.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-remove-conda-forge-atlas-db-seeds-from-production-dataset-plan.md
  origin: dispatch-followup-review
  severity: low
  promoted: 2026-10-03 — Story 66.2 backfill
  status: open

### DW-FRR-20-3: Follow-up review still recommended for story 20.3

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-tier-0-harden-and-live-catalog-contract-plan.md`
  summary: Story 20.3 landed with `followup_review_recommended: true`; the recommended independent follow-up review has not run and nothing else carries the recommendation.
  evidence: Story 20.3 landed on origin/main (Merge pull request #1300 from rxm7706/herald/20-3-pyforge-atlas-poster); Story 66.2 backfill carried the recommended follow-up review.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-tier-0-harden-and-live-catalog-contract-plan.md
  origin: dispatch-followup-review
  severity: low
  promoted: 2026-10-03 — Story 66.2 backfill
  status: open

### DW-FRR-20-4: Follow-up review still recommended for story 20.4

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-tier-1-catalog-sources-plan.md`
  summary: Story 20.4 landed with `followup_review_recommended: true`; the recommended independent follow-up review has not run and nothing else carries the recommendation.
  evidence: Story 20.4 landed on origin/main (Merge <slug>/<key> into main); Story 66.2 backfill carried the recommended follow-up review.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-tier-1-catalog-sources-plan.md
  origin: dispatch-followup-review
  severity: low
  promoted: 2026-10-03 — Story 66.2 backfill
  resolved: 2026-10-08 (bmad-agent-dev follow-up review on dispatch/pyforge-atlas/20.4)
  status: closed

### DW-FRR-20-7: Follow-up review still recommended for story 20.7

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-quartet-thin-out-and-gist-wrapper-plan.md`
  summary: Story 20.7 landed with `followup_review_recommended: true`; the recommended independent follow-up review has not run and nothing else carries the recommendation.
  evidence: bmad-loop wave landing — the loop's own follow-up budget governed the recommendation.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-quartet-thin-out-and-gist-wrapper-plan.md
  origin: dispatch-followup-review
  severity: low
  promoted: 2026-10-03 — Story 66.2 backfill
  reason: bmad-loop wave landing — the loop's own follow-up budget governed the recommendation.
  status: closed

### DW-FRR-20-8: Follow-up review still recommended for story 20.8

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-end-to-end-verification-gate-plan.md`
  summary: Story 20.8 landed with `followup_review_recommended: true`; the recommended independent follow-up review has not run and nothing else carries the recommendation.
  evidence: bmad-loop wave landing — the loop's own follow-up budget governed the recommendation.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-end-to-end-verification-gate-plan.md
  origin: dispatch-followup-review
  severity: low
  promoted: 2026-10-03 — Story 66.2 backfill
  reason: bmad-loop wave landing — the loop's own follow-up budget governed the recommendation.
  status: closed

### DW-FRR-22-9: Follow-up review still recommended for story 22.9

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-complete-inventory-export-zero-deferred/tickets/story-quartet-workbook-retirement-plan.md`
  summary: Story 22.9 landed with `followup_review_recommended: true`; the recommended independent follow-up review has not run and nothing else carries the recommendation.
  evidence: bmad-loop wave landing — the loop's own follow-up budget governed the recommendation.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-complete-inventory-export-zero-deferred/tickets/story-quartet-workbook-retirement-plan.md
  origin: dispatch-followup-review
  severity: low
  promoted: 2026-10-03 — Story 66.2 backfill
  reason: bmad-loop wave landing — the loop's own follow-up budget governed the recommendation.
  status: closed

### DW-atlas-27-1: HollowVerificationSetError still aborts the full derived_artifacts Kedro run instead of skip-and-mark-stale on inventory outputs only (NFR-3).

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-phase-4-5-of-the-deferral-burn-down-atlas-s-open/tickets/story-the-inventory-exports-refuse-a-hollow-verificati-plan.md`
  summary: HollowVerificationSetError still aborts the full derived_artifacts Kedro run instead of skip-and-mark-stale on inventory outputs only (NFR-3).
  evidence: verification_sets raises inside inventory nodes; Kedro propagates and fails the SBOM path. Operator may prefer per-node stale markers without failing build_universe_sbom.
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/derived_artifacts/inventory_verification.py
  origin: spec-deferred 21585c8b7cfe — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-10-03 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open

### DW-FRR-27-1: Follow-up review still recommended for story 27.1

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-phase-4-5-of-the-deferral-burn-down-atlas-s-open/tickets/story-the-inventory-exports-refuse-a-hollow-verificati-plan.md`
  summary: Story 27.1 landed with `followup_review_recommended: true`; the recommended independent follow-up review has not run and nothing else carries the recommendation.
  evidence: Story 27.1 landed on origin/main with its tracked spec reading `status: done` and `followup_review_recommended: true`; dispatch-land finalize carried the recommendation.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-phase-4-5-of-the-deferral-burn-down-atlas-s-open/tickets/story-the-inventory-exports-refuse-a-hollow-verificati-plan.md
  origin: dispatch-followup-review
  severity: low
  promoted: 2026-10-04 — dispatch-land finalize
  resolved: 2026-10-08 (dispatch-land finalize: Merge pyforge-atlas/27-1 into main)
  status: closed

### DW-atlas-27-3-1: The distribution-breakdown facet filter's container intermittently renders empty, so its e2e test is quarantined.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-phase-4-5-of-the-deferral-burn-down-atlas-s-open/tickets/story-the-read-surfaces-render-what-design-md-specifie-plan.md`
  summary: Story 27.3's `test_declared_controls_render_against_real_rows` fails intermittently: `#distribution-breakdown--filter-facet` renders as an empty 0x0 `div` with no children (the filter control never builds), while `#distribution-breakdown--chart` renders at 1240x173. It failed in CI on #1836 (passed on rerun) and on #1838, and locally it failed every time after one early pass, both alone and in the full file. Neither a longer wait (networkidle plus 15 s) nor a `spawn` start method for the server fixed it, so the defect is in the filter build, not in the test. The test is quarantined with a non-strict xfail that names this row. Fix it in atlas Story 27.5 and remove the xfail there.
  evidence: 2026-10-04 local probes (DOM ids present; filter box 0x0, display block, visible, no children) and the CI logs of #1836 and #1838.
  location: src/shared/packages/pyforge-atlas/tests/integration/dashboard/test_dashboard_e2e.py:216
  origin: landing 2026-10-04 (operator session)
  severity: medium
  promoted: 2026-10-04 — quarantine hotfix
  resolution: Story 27.5 pins each filter-declaring page's data source to the build-time frame `_declared_filter_bundle` already read so Vizro does not mark the filter `_dynamic` and hide its selector until clientside reload.
  verified: src/shared/packages/pyforge-atlas/src/pyforge/atlas/dashboard/app.py:500 — `_data_page` registers `build_frame` in `data_manager` when `_declared_filter_bundle` succeeds.
  status: closed

### DW-atlas-25-1-1: Story 25.2's fleet sensor re-runs the 25.1 job over `params:dependency_history.repos` only, so the link to Warden's inventory (CAP-26) is nominal.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-atlas-keeps-each-scanned-repo-s-dependency-histo/tickets/story-a-per-repo-dependency-history-dataset-from-git-p-plan.md`
  summary: The `dependency_history_fleet_sensor` decides from Warden's fleet inventory which repos moved, but its `RunRequest` carries only tags (a run key and a moved-repo count), and the `build_repo_dependency_history` node it triggers scans the repos listed in `params:dependency_history.repos` (default `[]`). A repo Warden inventories but the params do not list is never scanned, and the moved-repo names never reach the job. Follow-up: carry the moved repos (with a clone source) from the inventory into the job -- run config or a catalog input that degrades to empty when the export is absent -- so the inventory, not the params list, is the scan set.
  evidence: 25.1 review iteration 2, `[low] [note]` (2026-10-10). The sensor's `RunRequest` passes no run config; the node's only input is `params:dependency_history.repos` (25.1 dropped the `warden_fleet_inventory` input because Kedro loaded the absent export before the flag could skip the node -- iteration-1 finding, high); the inventory rows hold `full_name` and `head_sha`, no clone URL.
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/orchestration/definitions.py (build_fleet_inventory_sensor, the RunRequest); src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/vcs_health/pipeline.py (build_repo_dependency_history inputs)
  origin: review finding, atlas Story 25.1 independent review iteration 2
  severity: low
  promoted: 2026-10-10 -- implementer response to 25.1 review iteration 2
  status: open

### DW-atlas-25-1-2: A timed-out `git pkgs` leaves `git-pkgs` running orphaned: the timeout kills only the top-level `git`.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-atlas-keeps-each-scanned-repo-s-dependency-histo/tickets/story-a-per-repo-dependency-history-dataset-from-git-p-plan.md`
  summary: `RepoDependencyHistoryDataset` runs git-pkgs as `git -C <clone> pkgs init|history` through `pyforge.core.process.PosixProcess.run` with a per-call timeout. On a timeout, `subprocess.run` kills only its direct child -- the `git` dispatcher -- so the `git-pkgs` it started survives as an orphan and keeps indexing (and holding its throwaway database directory) until it finishes on its own. The repo itself still reads `unresolved` and the run continues. Fix in pyforge-core, not in the station: have `PosixProcess.run` start the child in its own session or process group (`start_new_session=True`) and kill the whole group (`os.killpg`) on a timeout, so every caller's grandchildren die with the child.
  evidence: 25.1 independent review iteration 5, `[low] [defer]` (2026-10-10). Calling the `git-pkgs` binary directly instead of `git pkgs` was considered and not taken: the spec names `git pkgs init --no-hooks`, and a direct call removes only the `git` layer -- any process git-pkgs starts itself would still outlive a timeout -- so only a process-group kill closes it for every caller.
  location: src/shared/packages/pyforge-core/src/pyforge/core/process.py (PosixProcess.run, its timeout path); src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/dependency_history.py (`_git_pkgs_rows`, the `git pkgs` calls)
  origin: review finding, atlas Story 25.1 independent review iteration 5
  severity: low
  promoted: 2026-10-10 -- implementer response to 25.1 review iteration 5
  status: open

### DW-atlas-25-1-3: An emptied remote still wipes the history of a repo that was only ever built partially.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-atlas-keeps-each-scanned-repo-s-dependency-histo/tickets/story-a-per-repo-dependency-history-dataset-from-git-p-plan.md`
  summary: The empty-remote guard keys on the state head, which a partial build never advances; git-pkgs is absent on osx-arm64 and win-64, so there every build is partial. Verified: pixi rows go to 0, degradation "", reason "no commits yet". The Spec Change Log line "only a repo never built reads as an empty history" overstates the fix.
  evidence: 25.1 independent review iteration 6 (2026-10-10), recorded as a deferred low under the operator-capped review (only regressions and high/medium findings block landing).
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/dependency_history.py; src/shared/packages/pyforge-atlas/tests/unit/datasets/test_dependency_history.py
  fix: key the guard on an existing partition (`_partition_head(...) is not None`)
  origin: review finding, atlas Story 25.1 independent review iteration 6
  severity: low
  promoted: 2026-10-10 -- iteration-6 PASS triage
  status: resolved
  resolution: 2026-11-29 — fixed: an emptied remote keeps a partial partition that holds rows (`dependency_history.py:904-913`); `tests/unit/datasets/test_dependency_history.py::test_a_remote_emptied_after_a_partial_build_keeps_the_pixi_history`. (deferral burn-down, Story 56.2)

### DW-atlas-25-1-4: A `local_path` source follows whatever branch the operator has checked out.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-atlas-keeps-each-scanned-repo-s-dependency-histo/tickets/story-a-per-repo-dependency-history-dataset-from-git-p-plan.md`
  summary: Since iteration 5's `_follow_target`, a `local_path` clone resets to the source's current HEAD branch: a dependency added only on a feature branch appeared then vanished, and each branch switch re-walks the full history (before iteration 5 the clone stayed on its first upstream).
  evidence: 25.1 independent review iteration 6 (2026-10-10), recorded as a deferred low under the operator-capped review (only regressions and high/medium findings block landing).
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/dependency_history.py; src/shared/packages/pyforge-atlas/tests/unit/datasets/test_dependency_history.py
  fix: pin the walked ref for local paths, or name the walked ref in the spec
  origin: review finding, atlas Story 25.1 independent review iteration 6
  severity: low
  promoted: 2026-10-10 -- iteration-6 PASS triage
  status: open

### DW-atlas-25-1-5: A symlinked `.git/logs` (or `hooks`/`info`) planted in Atlas's own cache still passes `_clone_is_usable`.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-atlas-keeps-each-scanned-repo-s-dependency-histo/tickets/story-a-per-repo-dependency-history-dataset-from-git-p-plan.md`
  summary: Verified: reflog appends landed in the symlink's target repo. Requires a hand-placed symlink inside Atlas's cache; no code path creates one.
  evidence: 25.1 independent review iteration 6 (2026-10-10), recorded as a deferred low under the operator-capped review (only regressions and high/medium findings block landing).
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/dependency_history.py; src/shared/packages/pyforge-atlas/tests/unit/datasets/test_dependency_history.py
  fix: reject any symlink under the clone's `.git`
  origin: review finding, atlas Story 25.1 independent review iteration 6
  severity: low
  promoted: 2026-10-10 -- iteration-6 PASS triage
  status: resolved
  resolution: 2026-11-29 — fixed: a symlink anywhere under `.git` (`.git/logs` walked recursively) makes the clone unusable and it is cloned afresh (`dependency_history.py:735-760`); `tests/unit/datasets/test_dependency_history.py::test_a_clone_with_any_symlink_under_its_git_dir_is_cloned_afresh`. (deferral burn-down, Story 56.2)

### DW-atlas-25-1-6: Two story tests fail on hosts with `init.defaultBranch=main`, and the spec's Auto Run Result text is stale.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-atlas-keeps-each-scanned-repo-s-dependency-histo/tickets/story-a-per-repo-dependency-history-dataset-from-git-p-plan.md`
  summary: `test_a_default_branch_switch_is_followed` and `test_a_remote_head_naming_no_branch_keeps_the_last_good_history` fail where git's `init.defaultBranch` is `main` (verified); the spec's "Auto Run Result" still says "DuckDB sqlite scan", "fleet inventory + params" and "7 passed".
  evidence: 25.1 independent review iteration 6 (2026-10-10), recorded as a deferred low under the operator-capped review (only regressions and high/medium findings block landing).
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/dependency_history.py; src/shared/packages/pyforge-atlas/tests/unit/datasets/test_dependency_history.py
  fix: `git init -b master` in `_init_fixture_repo`; refresh or mark the Auto Run Result historical
  origin: review finding, atlas Story 25.1 independent review iteration 6
  severity: low
  promoted: 2026-10-10 -- iteration-6 PASS triage
  status: resolved
  resolution: 2026-11-29 — fixed: the fixture repo inits on master. (deferral burn-down, Story 56.2)

### DW-atlas-steward-100-7-1: Atlas fails mypy in `pyforge-foundry-full`, so `sbom-laptop-gate` is red on main

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-estate-s-library-and-bmad-pins-move-on-one-p/tickets/story-the-first-refresh-lands-through-the-path-plan.md`
  summary: `sbom-laptop-gate` runs `lint-types` inside `pyforge-foundry-full`, where Atlas's real runtime libraries (FastHTML, Dagster, Kedro, OpenLineage) are installed. `pyforge-guild` does not install them, so mypy reads them as `Any` there and the CI `lint-types` lane stays green. In `pyforge-foundry-full`, mypy checks Atlas against their real types and finds 72 errors in 8 files. Follow-up: type the call sites against the real library signatures (or add per-module, per-code overrides under the 2026-09-20 baseline rule), then make the foundry-full mypy leg part of a lane so it cannot drift again.
  evidence: 2026-10-14, `pixi run -e pyforge-foundry-full sbom-laptop-gate` on origin/main code (exit 1 at its `lint-types` dependency): `src/pyforge/atlas/dashboard/app.py` 61 errors (FastHTML `Nav` keyword spreads, missing `LandmarkDashboard` arguments), `datasets/upstream_discovery.py` 7, `views/widgets.py` 4, `orchestration/definitions.py` 2 (Dagster `GraphDefinition` dependencies, `UnresolvedAssetJobDefinition`), `query_plane_vectors.py` 2, `mcp/session.py` 1 (Kedro `AbstractSession`), `observability.py` 1 (OpenLineage facets), `rag/store.py` 1. The same run on branch `dispatch/pyforge-steward/100.7` gives the same 72, and so does main's own lock: the primary checkout's `pyforge-foundry-full` env (mypy 2.3.1, the same vizro 0.1.60, dagster 1.13.24, kedro 1.6.0, bokeh 3.10.0) reports `Found 72 errors in 8 files` for `mypy -p pyforge.atlas`. 54 of the 72 are `call-arg` on Vizro models (`Page`, `Card`, `AgGrid` fields with defaults read as required), so the pydantic mypy plugin may clear most of them. Doctor's one error in the same leg (`actuators/flag_kill_switch.py:46`) was fixed in Story 100.7.
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/ (the 8 files above); scripts/lint_types.py; scripts/sbom_laptop_gate.py
  origin: Story 100.7 `estate verify` (the register's import rows name `sbom-laptop-gate` as their test)
  owner: atlas
  severity: medium
  promoted: 2026-10-14 — recorded with the Story 100.7 landing
  note: 2026-10-14 re-measure at `846d8383f5` for Story 31.1 (fresh worktree, `pixi run --frozen -e pyforge-foundry-full lint-types`, exit 1; mypy 2.4.0, the lock's): still 72 errors in 8 files, but `dashboard/app.py` 59 (54 `call-arg`, 4 `arg-type`, 1 `operator`), `views/widgets.py` 4, `datasets/upstream_discovery.py` 2, `orchestration/definitions.py` 2, `query_plane_vectors.py` 2, and one each in `mcp/session.py`, `observability.py` and `rag/store.py`. The per-file counts above sum to 79, and the `Nav` is Dash's `html.Nav`, not FastHTML. The pydantic mypy plugin clears 10 of the 54 `call-arg`. The primary checkout's env is behind the lock on mypy alone (2.3.1) and reports the same 72.
  story: promoted to Story 31.1 (spec-pyforge-atlas CAP-20, Epic 31, minted 2026-10-14 on the operator's approval "chain the three DWs"); close when 31.1 lands, citing its merge.
  verified: 2026-10-14 dispatch/pyforge-atlas/31.1 — `pixi run --frozen -e pyforge-foundry-full mypy` exit 0; pyforge-atlas line ok after Success in 130 source files.
  status: closed

### DW-atlas-retro-2026-10-15-1: The dashboard e2e grid assertion uses Playwright's 5 s default where its neighbours allow 15 s, so it flakes under load.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/retros/retro-pyforge-atlas-2026-10-15.md`
  summary: `test_declared_controls_render_against_real_rows` waits 15 s for the facet filter, its dropdown and the chart, then asserts the grid's text with Playwright's 5 s default. Under host load the grid can take longer than that, and the test fails while the waits above it pass.
  evidence: `src/shared/packages/pyforge-atlas/tests/integration/dashboard/test_dashboard_e2e.py:238`-`:240` pass `timeout=15_000`; `:242` (`expect(grid).to_contain_text("linux-64")`) passes none. The comment at `:233`-`:235` records why the others were raised (a loaded CI runner took longer than 5 s twice on 2026-10-04, #1836 and #1838). This one failed under host load during atlas Story 31.1's local pr-preflight (2026-10-15).
  location: src/shared/packages/pyforge-atlas/tests/integration/dashboard/test_dashboard_e2e.py:242
  fix: pass `timeout=15_000` to the grid assertion, the budget its neighbours use. Test-only; no retry, skip or `xfail` (AD-11).
  origin: retrospective 2026-10-15 (Epics 25-31)
  severity: medium
  promoted: 2026-10-15 — atlas's 2026-10-15 retrospective
  resolution: Story 27.6 (atlas, Epic 27): right after `goto` the test waits up to 60 s for the AG Grid to mount inside `#distribution-breakdown--grid` (`.ag-root-wrapper` attached), the element the page draws last, then checks the filter, its dropdown, the chart and the `linux-64` row as before; the `networkidle` wait is gone. The proposed `timeout=15_000` on the row assertion was refined after measuring the cause: Vizro fills the grid from the page's `on_page_load` callback and the browser then loads dash-ag-grid's lazy grid chunk, and under load every step of the page waits on the same busy main thread (the grid mounted up to 22.3 s after `goto`, the dropdown up to 20.4 s), so 15 s steps still failed; putting the whole budget on the row instead would make a real missing row take 60 s to report. The row's evidence reads #1836 and #1838 as a loaded runner; those runs were Story 27.5's filter defect (`DW-atlas-27-3-1`), not load, and the test's comment no longer says otherwise.
  verified: 2026-10-24 atlas Story 27.6 (worktree `.claude/worktrees/exciting-faraday-1e4549`; landing PR to follow) -- `src/shared/packages/pyforge-atlas/tests/integration/dashboard/test_dashboard_e2e.py:255` waits on the mount (`expect_grid_mounted`, `:75`-`:77`, 60 s) and `:260` asserts the row; the file's other grid checks wait the same way (`:137`, `:155`, `:168`, `:182`, `:226`). Load harness (32 copies of the test, 16 xdist workers, busy loops): before the fix 4 of 24, 4 of 31 and 4 of 25 served copies failed; after it, no copy failed its assertions (setup errors, the fixture's server not binding within 60 s at that load, counted apart; per-batch counts in the story spec's Auto Run Result).
  status: closed

### DW-atlas-retro-2026-10-15-2: The two `mypy` lanes share each package's `.mypy_cache` when pr-preflight runs them at once.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/retros/retro-pyforge-atlas-2026-10-15.md`
  summary: Since atlas Story 31.1, `pr-preflight-lanes` runs `mypy` twice: in `pyforge-guild` (through `lint-types`) and in `pyforge-foundry-full`. Both run `mypy -p pyforge.<station>` from the package directory with no `--cache-dir`, so both write `<package>/.mypy_cache`. The two environments resolve third-party imports differently (Guild reads Vizro, Dagster, Kedro and OpenLineage as `Any`), so each lane can overwrite the other's cache entries mid-run. Not yet seen to change a verdict.
  evidence: `scripts/lint_types.py:181` (`_run(["mypy", "-p", ...], cwd=pkg)`); `pixi.toml:1639` (both lanes in `pr-preflight-lanes`); `src/shared/packages/pyforge-steward/src/pyforge/steward/preflight.py:843` (pool size = logical cores) and `:954` (`ThreadPoolExecutor`). Raised as nit 5 in steward Story 103.5's review ("not changed here; the orchestrating session tracks it separately"); no ledger row carried it before this one.
  location: scripts/lint_types.py; src/shared/packages/pyforge-steward/src/pyforge/steward/preflight.py
  fix: give each environment its own cache (for example `--cache-dir .mypy_cache/<environment>`), or serialize the two `mypy` lanes with a preflight mutex key.
  owner: steward (spec-pyforge-steward:CAP-153 owns `lint_types.py`; spec-pyforge-steward:CAP-159 owns the preflight)
  origin: retrospective 2026-10-15 (Epic 31; steward Story 103.5 review, nit 5)
  severity: low
  promoted: 2026-10-15 — atlas's 2026-10-15 retrospective
  story: promoted to steward Story 106.1 (a fix under spec-pyforge-steward:CAP-159, Epic 106, minted 2026-10-16; spec `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-two-mypy-lanes-keep-separate-caches/tickets/story-the-two-mypy-lanes-keep-separate-caches-plan.md`): one mypy cache per environment, `<package>/.mypy_cache/<environment>/`; close when 106.1 lands, citing its merge.
  verified: 2026-10-16 chain-preflight-mypy-cache-2026-10-16 (steward 106.1, `3df4461dbd` plus its review fixes; landing PR to follow) — `scripts/lint_types.py:219` passes `--cache-dir <package>/.mypy_cache/<environment>`; run at once, three times cold and three warm, `pixi run --frozen -e pyforge-guild mypy` exit 0 and `pixi run --frozen -e pyforge-foundry-full mypy` exit 0 every time, and all ten packages then held both `.mypy_cache/pyforge-guild/` and `.mypy_cache/pyforge-foundry-full/`.
  status: closed

### DW-atlas-retro-2026-10-15-3: A local pr-preflight on a loaded host fails lanes on timeouts, and its journal cannot tell that from a real red.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/retros/retro-pyforge-atlas-2026-10-15.md`
  summary: The preflight sizes its lane pool to the logical core count whatever else the host is running, and journals no load figure. Under heavy load, test-level timeouts red lanes the diff cannot reach, and the run record reads the same as a real failure.
  evidence: During atlas Story 31.1's landing (2026-10-15), a local `pr-preflight` on a heavily loaded host timed out in several lanes. `src/shared/packages/pyforge-steward/src/pyforge/steward/preflight.py:843` sets `worker_count` to the logical core count when `--jobs` is not given; `.steward/preflight-runs.jsonl` records `jobs` and `logical_cores` but no load. Example: on the steward-only 103.5 branch, run `0dfe01dc` (2026-10-15T00:42Z, 16 jobs on 16 cores) went red on `pyforge-atlas-test` after 380 s, a lane that diff cannot change; the journal does not say why.
  location: src/shared/packages/pyforge-steward/src/pyforge/steward/preflight.py
  fix: record the host load average with each run (and each red lane), and size `--jobs` from the cores not already busy, so a load timeout shows as one.
  owner: steward (spec-pyforge-steward:CAP-159)
  origin: retrospective 2026-10-15 (Epic 31's landing)
  severity: low
  promoted: 2026-10-15 — atlas's 2026-10-15 retrospective
  status: open

### DW-atlas-retro-2026-10-15-4: `pyforge-deps-test` runs for no atlas change, so an undeclared import reaches main.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/retros/retro-pyforge-atlas-2026-10-15.md`
  summary: `pyforge-deps-test` (`tests/packaging/test_dependency_completeness.py`, AUD-ATLAS-010: every hard import is a declared dependency) runs in no GitHub workflow, no pr-preflight lane and not in atlas's `verify_commands`. Twice on 2026-10-04 an atlas landing added an undeclared import, and main went red. The break showed up only when marshal's merge-tree preview refused another station's landing.
  evidence: Story 27.1's `numpy` import (fixed by #1809) and Story 27.3's module-level `from dash import html, no_update` (fixed by #1851; it refused every marshal landing at the merge-tree preview, MRS-DISP-044 on #1848). At `17ca13adaa`, no `.github/workflows/*.yml` step names `pyforge-deps-test` or `tests/packaging/test_dependency_completeness.py`; `pr-preflight-lanes` (`pixi.toml:1639`) does not list it; atlas's `verify_commands` (`_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/marshal-policy.toml:51`-`:54`) are `kedro-test` and `kedro-catalog-check`; marshal's policy is the one that runs it (`_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/marshal-policy.toml:96`). It passes on main today: `pixi run --frozen -e pyforge-ci pyforge-deps-test` exit 0 (130 passed, 3 skipped).
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/marshal-policy.toml (verify_commands); pixi.toml (pr-preflight-lanes)
  fix: add `pixi run --frozen -e pyforge-ci pyforge-deps-test` to atlas's `verify_commands` (atlas's call). A CI step or pr-preflight lane for every station is steward's (spec-pyforge-steward:CAP-159).
  owner: atlas (its verify_commands); steward for a fleet-wide lane
  origin: retrospective 2026-10-15 (Epic 27's 2026-10-04 hotfixes)
  severity: medium
  promoted: 2026-10-15 — atlas's 2026-10-15 retrospective
  status: resolved
  resolution: 2026-11-29 — already fixed: detectors.yml runs pyforge-deps-test. (deferral burn-down, Story 56.1)

### DW-atlas-retro-2026-10-15-5: `steward-test` still does not run when only a station's `src/` changes, though steward's guild-env test reads every station's `src/`.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/retros/retro-pyforge-atlas-2026-10-15.md`
  summary: `test_no_station_assumes_local_recipes.py` scans every `pyforge-*/src` tree, but the `steward` trigger in `pyforge-station-tests.yml` names no other station's `src/`. An atlas-only PR that shells out to `-e local-recipes` still runs no `steward-test` and reds main, as Story 27.3 did on 2026-10-04, after steward Story 98.1 derived the triggers from what each suite reads.
  evidence: Story 27.3's `dashboard/scan_submit.py` ran `env-inspect` through `-e local-recipes`; its PR (#1836) ran no `steward-test`, and main went red (hotfix #1840; spec-27-3 § Review Triage Log). At `17ca13adaa`, `steward_paths` (`.github/workflows/pyforge-station-tests.yml:367`-`:406`) lists steward's package, `src/shared/packages/pyforge-*/tests/*` and shared files, while the test reads `PACKAGES.glob("pyforge-*")` / `src` (`src/shared/packages/pyforge-steward/tests/meta/test_no_station_assumes_local_recipes.py:90`-`:91`). `git ls-files` over the steward pathspecs lists no file under `src/shared/packages/pyforge-atlas/src/`. Read and pathspec-matched, not run through the `changes` step.
  location: .github/workflows/pyforge-station-tests.yml (steward_paths); src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py (the derivation that missed the glob read)
  fix: add `src/shared/packages/pyforge-*/src` to `steward_paths`, and teach the trigger-map derivation the `PACKAGES.glob(...)` read so its meta-test reds this gap.
  owner: steward (spec-pyforge-steward:CAP-159, Story 98.1)
  origin: retrospective 2026-10-15 (Epic 27's 2026-10-04 hotfixes)
  severity: medium
  promoted: 2026-10-15 — atlas's 2026-10-15 retrospective
  status: resolved
  resolution: 2026-11-29 — fixed: the local-recipes env scan is a live-tree test. (deferral burn-down, Story 56.2)

### DW-atlas-retro-2026-10-15-6: Stories 25.2, 27.3, 29.1 and 31.1 landed with no independent review in their specs.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/retros/retro-pyforge-atlas-2026-10-15.md`
  summary: Four atlas stories landed between 2026-10-05 and 2026-10-15 with only a self-review, or none, in their specs. Implementation and review stay separate (AGENTS.md § Behavioural guidelines, item 8).
  evidence: spec-25-2 § Review Triage Log ("self-review against acceptance criteria … no subagent findings"); spec-27-3 ("No review has run yet"; the landing then needed hotfix #1840); spec-29-1 has no `## Review Triage Log`; spec-31-1 ("implementer verification"). Story 25.1 shows what this misses: its in-session review recorded one maybe-false finding, while a separate reviewer sent it back five times, with 2 high and 7 medium findings in iteration 1 alone (spec-25-1 § Review Triage Log).
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-atlas-keeps-each-scanned-repo-s-dependency-histo/tickets/story-a-poll-cursor-sensor-refreshes-the-history-over-plan.md; spec-27-3-the-read-surfaces-render-what-design-specifies-on-real-data.md; spec-29-1-the-range-test-server-records-each-response-before-the-client-can-read-it.md; spec-31-1-atlas-passes-mypy-in-pyforge-foundry-full-and-a-lane-keeps-it-so.md
  fix: run one independent review per story against its spec, in the per-station review batch the operator's 2026-10-03 ruling set up for Story 27.4's eight owed reviews, and record each verdict in the story spec.
  origin: retrospective 2026-10-15 (Epics 25, 27, 29, 31)
  severity: low
  promoted: 2026-10-15 — atlas's 2026-10-15 retrospective
  status: open

### DW-atlas-retro-2026-10-15-7: A single-story dispatch does not hold a story whose declared Deps are not `done`; Story 25.2 landed before 25.1.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/retros/retro-pyforge-atlas-2026-10-15.md`
  summary: Story 25.2 declares `**Deps:** S-25.1`. It landed on 2026-10-05 against a placeholder node while 25.1 was `blocked`. 25.1 landed on 2026-10-11 and changed the job 25.2 triggers, which left the sensor's link to Warden's inventory nominal (`DW-atlas-25-1-1`). A single-story dispatch checks Deps only against stories in flight; the not-`done` check is read only by the drain.
  evidence: `tickets.toml` Story 25.2 (`**Deps:** S-25.1`); spec-25-2 § Auto Run Result ("placeholder op"; "Residual risk: Story 25.1 still replaces the placeholder"); merges `3f2744da9e` (25.2) and `96dbe8a03a` (25.1). In `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py`, the dispatch preflight uses the Deps graph only at `:2374` (`story_transitively_depends_on(feed_story, in_flight, graph)`, for a LIVE story); `dispatch_prelaunch.unmet_deps` is read by the drain (`cli/drain_plan.py:657`) and its held rows (`cli/dispatch.py:5737`). How 25.2's launch was chosen is not recorded in its spec.
  location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py (the dispatch preflight)
  fix: decide between refusing a single-story dispatch whose declared Deps are not `done` and warning with an explicit override, then build that.
  owner: marshal
  origin: retrospective 2026-10-15 (Epic 25)
  severity: low
  promoted: 2026-10-15 — atlas's 2026-10-15 retrospective
  status: open

### DW-atlas-34-5-1: The nixpkgs Tier-3 store needs `brotli`, which pyforge-atlas does not declare.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-a-plain-run-fills-every-dataset-a-public-source/tickets/story-the-five-os-distro-indexes-refresh-themselves-plan.md`
  summary: The nixpkgs index is `packages.json.br`, served with `Content-Encoding: br`. The atlas env decodes it only because conda-forge's `urllib3` depends on `brotli-python`; PyPI's `urllib3` makes brotli an extra, so a pip install has none, and the store then marks stale ("the nixpkgs index arrived brotli-compressed and no brotli module is installed"). Declare `brotli>=1.2` in pyforge-atlas, following the `filelock` precedent. That edit moves `pyproject.toml`, which is atlas's chain-currency code stage, so make it alongside the next atlas retrospective.
  evidence: Story 34.5 review round 1, should-fix S4 (2026-10-18; brotli blocked, urllib3's decoders were gzip, x-gzip, deflate and zstd); round 2 nit 3.
  location: src/shared/packages/pyforge-atlas/pyproject.toml (dependencies); src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/tier3_sources.py (_brotli_decompress, NixpkgsPackagesDataset._frame)
  origin: review finding, atlas Story 34.5 independent review rounds 1-2
  severity: low
  promoted: 2026-10-18 -- implementer response to 34.5 review round 2
  resolved: 2026-10-25 (Story 34.13: pyproject.toml declares brotli>=1.2 (PyPI Brotli) and the package pixi.toml brotli-python = ">=1.2", the floor the env already resolves through conda-forge urllib3; pixi.lock records it for every pyforge-atlas source entry, and a fresh pixi install -e pyforge-atlas --locked in a clean clone reads the lock as current; the dependency-parity test maps brotli-python to brotli (CONDA_TO_PYPI); the guarded import in datasets/tier3_sources.py is unchanged)
  status: closed

### DW-atlas-34-6-1: The `pyforge-atlas-bootstrap` task description still names all three discovery stores as fetcher-less.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-a-plain-run-fills-every-dataset-a-public-source/tickets/story-the-public-discovery-stores-refresh-themselves-plan.md`
  summary: Since Story 34.6, `tools/bootstrap.py` lists the AOSS premium and Anaconda distribution stores as expected stale only while `pyforge.atlas.live_public_sources` is off; the Basilisk package listing is always listed. The `pyforge-atlas-bootstrap` task description in `pixi.toml` (mirrored in the generated `docs/how-to/pixi-tasks.md`) still says it lists all three. Fifteen Specs govern `pixi.toml`, so a description-only edit would move fifteen memlogs and their chain-currency gates; the edit belongs with the next `pixi.toml` change that touches those Specs anyway.
  evidence: Story 34.6 review round 1, should-fix 2 (2026-10-18); `scripts/.spec-surface-baseline.json` names `pixi.toml` under 15 Specs.
  location: pixi.toml (`[feature.pyforge-atlas.tasks.pyforge-atlas-bootstrap]` description); docs/how-to/pixi-tasks.md (regenerate with `pixi run -e pyforge-guild docs-pixi-tasks`)
  origin: review finding, atlas Story 34.6 independent review round 1
  severity: low
  promoted: 2026-10-18 -- implementer response to 34.6 review round 1
  status: resolved
  resolution: 2026-11-29 — fixed: the bootstrap task no longer names three fetcher-less stores (deferral burn-down, Story 56.2)

### DW-atlas-34-6-2: No story owns the Basilisk package listing, which answers unauthenticated.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-a-plain-run-fills-every-dataset-a-public-source/tickets/story-the-public-discovery-stores-refresh-themselves-plan.md`
  summary: `discovery_basilisk_packages_raw` (`BasiliskPackagesDataset`, `GET {BASILISK_BASE_URL}/v1/packages`) answered 200 with no credential on 2026-10-18, but stays fetcher-less. Whether Basilisk runs unattended is the Spec's open question on CAP-66, and Story 36.1 covers only the three `vulnerability_basilisk_*` datasets. The operator's ruling on that question decides whether 36.1 also wires this store or a new story does. Ruled 2026-10-18: the listing refreshes unattended and Story 36.1 wires it; the advisory endpoints now need a bearer token.
  evidence: Story 34.6 review round 1, should-fix 2 (a `limit=1` probe answered 200 unauthenticated); `spec-pyforge-atlas` Open Questions; `tickets.toml` Story 36.1's Surface line.
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/basilisk.py (BasiliskPackagesDataset); src/shared/packages/pyforge-atlas/tools/bootstrap.py (_NO_PUBLIC_REFRESHER)
  origin: review finding, atlas Story 34.6 independent review round 1
  severity: low
  promoted: 2026-10-18 -- implementer response to 34.6 review round 1; owned by Story 36.1 (operator ruling 2026-10-18)
  verified: 2026-10-18 atlas Story 36.1 (branch atlas-36-1-basilisk; landing PR to follow) -- `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/basilisk.py::BasiliskPackagesDataset._live_refresher` walks `/v1/packages` through `public_sources.fetch_text` with `pyforge.atlas.live_public_sources` on, and `tools/bootstrap.py` no longer lists the store as fetcher-less. Live on a 2026-10-18 root, `pyforge atlas run --pipelines upstream_discovery --nodes refresh_basilisk_packages` exit 0: 34,672 packages, no marker. Tests: `src/shared/packages/pyforge-atlas/tests/unit/datasets/test_basilisk_population.py`.
  status: closed

### DW-atlas-34-10-1: The Phase C mapping lacks legacy's name-coincidence and recipe-source-URL tiers, so Phase H covers about half of legacy's universe.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-a-plain-run-fills-every-dataset-a-public-source/tickets/story-phase-h-covers-every-mapped-pypi-project-gated-b-plan.md`
  summary: Atlas's Phase H fetches every candidate its mapping names (10,875 of 10,955, 2026-10-18), and those candidates are legacy's parselmouth-mapped names less one (`fairchem-core`). Legacy's Phase H universe is 20,938 distinct names (`v_actionable_packages`), because legacy fills two more tiers, each only where a conda package has no PyPI name yet. (1) Phase D's name coincidence (`_phase_d_update_working_set`, CFA:1835-1890): a PyPI project whose lower-cased name is the conda name. pandas, pillow, tensorflow and cryptography come from this tier, because the bot's mapping omits them; requests, scipy, django and flask, which it also omits, have PyPI sources, so either tier could have set them. (2) Phase C.5, folded into Phase E (CFA:2434-2446): every output of a feedstock whose recipe downloads from PyPI. Phase B resets `match_source` to 'none' on every run without clearing `pypi_name` (CFA:1482), so 10,846 legacy rows (10,019 PEP 503 names) read 'none'; 3,779 of those rows have a non-PyPI source registry and come from tier 1. Atlas's `match_source_urls` reads `pypi_json_raw`, the projects already fetched, so it cannot add either tier. Story 34.11 adds both to `map_pypi_conda`; measured on its branch, the mapping names 21,292 PyPI projects, 20,923 of legacy's 20,938.
  evidence: Story 34.10 live run and independent review round 1, 2026-10-18; Story 34.11 live run the same day.
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/pypi_intelligence/nodes.py (map_pypi_conda); src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/core_sources.py (node_attrs source URLs)
  origin: implementer finding, atlas Story 34.10 live parity; diagnosis corrected by its independent review round 1
  severity: high
  promoted: 2026-10-18 -- atlas Story 34.10 live parity against legacy Phase H; owned by Story 34.11
  verified: 2026-10-18 atlas Story 34.11 after its review rounds 1 and 2 (branch atlas-34-11-recipe-source-pypi; landing PR to follow) -- `src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/pypi_intelligence/nodes.py::map_pypi_conda` fills `name_coincidence` (legacy Phase D, PyPI side first) and `recipe_source_url` (Phase C.5 through Phase B.5's attribution). Live on a 2026-10-18 root: 22,328 rows naming 21,293 PyPI projects, 20,923 of legacy's 20,938 (99.93%); of 21,838 conda packages both map, 21,828 agree (99.95%). Tests: `src/shared/packages/pyforge-atlas/tests/unit/pipelines/pypi_intelligence/test_mapping_tiers.py`; `pixi run -e pyforge-atlas pyforge-atlas-test` exit 0.
  status: closed

### DW-atlas-35-1-1: The credentialed GitHub fill is unproven live, because the local github_token is the bootstrap placeholder.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-vcs-and-registry-fetches-cover-the-full-universe/tickets/story-one-opt-in-switch-and-github-authenticates-plan.md`
  summary: With `PYFORGE_ATLAS_CREDENTIALED=1`, Story 35.1's live run sent all 8 bearer POSTs (727 identity-scoped repos) to `api.github.com/graphql`, and GitHub answered 401 to each. The operator's `src/shared/packages/pyforge-atlas/conf/local/credentials.yml` is the bootstrap's placeholder file ("Local placeholder credentials for dryrun orchestration testing"), so no run can show rows landing from an accepted token. Only the operator can close this: put a real token in `github_token` (for example `token: ${oc.env:GITHUB_TOKEN}`), then re-run `pyforge atlas run --pipelines vcs_health --nodes refresh_vcs_github_store` with the switch. Epic 35's other live verifications (35.3, 35.4) and Story 36.2's need the same token.
  evidence: Story 35.1 live run, 2026-10-18 (marker "every GitHub batch failed (... 401 Client Error: Unauthorized ...) -- keeping last-good").
  location: src/shared/packages/pyforge-atlas/conf/local/credentials.yml (operator-owned, gitignored)
  origin: implementer finding, atlas Story 35.1 live verification
  severity: medium
  promoted: 2026-10-18 -- atlas Story 35.1; operator-owned (a credential)
  verified: 2026-10-18 by operator ruling, the verification run took the `gh` CLI's token through a gitignored `--env verify` (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/credentials.py::github_auth`); `pyforge atlas run --env verify --pipelines vcs_health --nodes refresh_vcs_github_store` with `PYFORGE_ATLAS_CREDENTIALED=1` exit 0, 727 repos: 723 health rows and 4 NOT_FOUND rows, no marker. The operator's own runs still need a real token in `conf/local/credentials.yml` (README, the `PYFORGE_ATLAS_CREDENTIALED` row).
  status: closed

### DW-atlas-35-1-2: The query-plane face-parity test can fail under xdist load on an ephemeral-port race.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-vcs-and-registry-fetches-cover-the-full-universe/tickets/story-one-opt-in-switch-and-github-authenticates-plan.md`
  summary: In one full `pyforge-atlas-test` run on 2026-10-18, `tests/unit/query_plane/test_face_parity.py::test_seeded_divergence_in_each_typed_column_fails_and_names_it[null]` failed with `pyarrow.lib.ArrowInvalid: Tried reading schema message, was null or length 0` (an empty HTTP body). The module then passed three times alone. `_ephemeral_port()` binds port 0, releases it, and the server binds it later; under xdist another worker can take the port in that gap, and `_wait_until_ready` accepts any server answering `SELECT 1`. Not caused by Story 35.1 (the test uses urllib, not requests).
  evidence: Story 35.1's full suite run, 2026-10-18 (1 failed, 2658 passed); three clean reruns of the module.
  location: src/shared/packages/pyforge-atlas/tests/unit/query_plane/test_face_parity.py (_ephemeral_port, _launcher_on_port, _wait_until_ready)
  fix: let the server bind port 0 itself and report the port it got (stdout or a port file), or hold the socket until the server takes it.
  origin: implementer finding, atlas Story 35.1 gate run
  severity: low
  promoted: 2026-10-18 -- atlas Story 35.1
  status: resolved
  resolution: 2026-11-29 — fixed: a dead query-plane port is retried on a fresh port (deferral burn-down, Story 56.2)

### DW-atlas-36-1-1: The Basilisk advisories stay empty until the operator supplies a Basilisk token.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-basilisk-the-ot-identity-sources-and-the/tickets/story-the-basilisk-population-runs-plan.md`
  summary: Basilisk's `/v1/querybatch` and `/v1/vulns` answer 401 with `www-authenticate: Bearer` (probed 2026-10-18). Story 36.1 wires both drivers to send a bearer token from `PYFORGE_ATLAS_BASILISK_TOKEN` only under `PYFORGE_ATLAS_CREDENTIALED=1`, so `vulnerability_basilisk_advisories`, `vulnerability_basilisk_details` and `vulnerability_basilisk_rollup` stay empty, with a marker naming the variable, until the operator sets one for an attended run. The querybatch's response shape is OSV's, assumed (no authorized call has been made); the first credentialed run confirms it or fails the batch and keeps last-good.
  evidence: the 2026-10-18 probe (querybatch 401, packages 200); Story 36.1's live run without a token.
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/basilisk.py (BasiliskBatchDataset.save, BasiliskDetailDataset.save); the operator's environment (PYFORGE_ATLAS_BASILISK_TOKEN)
  origin: operator ruling 2026-10-18 on CAP-66 ("Public listing now")
  severity: medium
  promoted: 2026-10-18 -- atlas Story 36.1; operator-owned (a credential)
  status: open

### DW-atlas-37-5-1: The cve-watcher has no vulnerability history to read.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md`
  summary: `VULN_HISTORY_PARQUET` (`primary/vuln_history/`) has no producer; `vulnerability_package_rollup` holds the current state only. Legacy keeps `vuln_history` and `cve_watcher.py` diffs two scans, so the board needs a snapshot-append node and at least two runs. The board stays honest-empty until the story lands (operator ruling 2026-10-19: "Data-first + 10 rewires", the six new-node boards to backlog).
  evidence: the 2026-10-19 board audit (page 9); `docs/dreams/pyforge-atlas.md` § Realization log, 2026-10-19.
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/dashboard/data.py (VULN_HISTORY_PARQUET); pipelines/vulnerability
  origin: operator ruling 2026-10-19 on CAP-69
  severity: low
  promoted: 2026-10-19 -- atlas Epic 37 chain; owned by Story 37.5
  resolved: 2026-10-23 (Story 37.5: snapshot_vulnerability_rollup appends each run's rollup to vulnerability_rollup_snapshots, and diff_vulnerability_snapshots writes derived_vuln_history, which the cve-watcher reads with pyforge.atlas.board_projections on)
  status: closed

### DW-atlas-37-6-1: The release-cadence has no per-version upload times.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md`
  summary: `RELEASE_CADENCE_PARQUET` has no producer: the board counts releases in 30, 90 and 365 days, and atlas reads only `current_repodata` (the latest version). Legacy reads `package_version_downloads.upload_unix`. The board stays honest-empty until the story lands (operator ruling 2026-10-19: "Data-first + 10 rewires", the six new-node boards to backlog).
  evidence: the 2026-10-19 board audit (page 11); `docs/dreams/pyforge-atlas.md` § Realization log, 2026-10-19.
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/dashboard/data.py (RELEASE_CADENCE_PARQUET); pipelines/core
  origin: operator ruling 2026-10-19 on CAP-69
  severity: low
  promoted: 2026-10-19 -- atlas Epic 37 chain; owned by Story 37.6
  resolved: 2026-10-23 (Story 37.6: core_repodata_uploads_raw streams every subdir's full repodata.json.zst into per-version earliest upload times, per the operator's ruling of that date; derived_artifacts' project_release_cadence writes legacy release-cadence's counts to derived_release_cadence, which the board reads with pyforge.atlas.board_projections on)
  status: closed

### DW-atlas-37-6-2: semantic_packages and the version-downloads board leave their upload times NULL.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-vizro-boards-read-what-the-pipelines-write-o/tickets/story-the-release-cadence-reads-per-version-upload-tim-plan.md`
  summary: `semantic_packages` declares `latest_conda_upload`, `latest_upload_age_days`, `releases_30d` and `total_versions` NULL (`metrics.METRIC_PROVENANCE`: "D2 wires the inputs"), so the adoption-stage board reads `unknown` for every package, and find-alternative's recency is 1.0 and its stage `unknown`. Story 37.6's `core_repodata_uploads_raw` now holds every version's earliest upload, which is what those columns derive from (legacy `adoption_stage.py`, `staleness_report.py`). The version-downloads board's `upload_date` (`core_version_download_history`, Story 37.3) is null for the same reason. Wiring them changes the adoption-stage, staleness, find-alternative and version-downloads boards' outputs, so it is its own story.
  evidence: Story 37.6 (2026-10-23, the spec's Residual risk); Story 37.7's Run results (adoption_stage all `unknown`).
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/semantic_packages/nodes.py (the deferred-input columns); pipelines/core (core_version_download_history.upload_date)
  origin: Story 37.6 (CAP-69)
  severity: low
  promoted: 2026-10-23 -- atlas Story 37.6; owned by Story 38.1 (2026-10-24)
  resolved: 2026-10-24 (Story 38.1, #2296: semantic_packages reads latest_conda_upload, latest_upload_age_days, releases_30d and total_versions from derived_release_cadence, over the upload store's newest build per version; the packages model classifies adoption stage and staleness on one clock; find-alternative's recency and stage read them; derived_version_downloads carries each version's UTC upload date, which the version-downloads board reads with pyforge.atlas.board_projections on)
  status: closed

### DW-atlas-37-7-1: The find-alternative has no candidate table.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md`
  summary: `ALTERNATIVE_CANDIDATES_PARQUET` has no producer; legacy `find_alternative.py` scores one archived package per query from summaries and keywords the store does not hold. The board stays honest-empty until the story lands (operator ruling 2026-10-19: "Data-first + 10 rewires", the six new-node boards to backlog).
  evidence: the 2026-10-19 board audit (page 12); `docs/dreams/pyforge-atlas.md` § Realization log, 2026-10-19.
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/dashboard/data.py (ALTERNATIVE_CANDIDATES_PARQUET)
  origin: operator ruling 2026-10-19 on CAP-69
  severity: low
  promoted: 2026-10-19 -- atlas Epic 37 chain; owned by Story 37.7
  resolved: 2026-10-23 (Story 37.7: derived_artifacts' score_alternative_candidates writes legacy find-alternative's top 10 candidates for every archived package on the channel to derived_alternative_candidates, from the summary and keywords the cf-graph anchor rows now carry; the board reads it with pyforge.atlas.board_projections on)
  status: closed

### DW-atlas-37-7-2: semantic_packages marks no feedstock archived on a public run.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-vizro-boards-read-what-the-pipelines-write-o/tickets/story-the-find-alternative-scores-candidates-for-archi-plan.md`
  summary: `semantic_packages.feedstock_archived` joins only `vcs_archived_feedstocks`, which legacy's Phase E.5 GitHub query fills and a public run leaves empty. So every package reads unarchived: 0 of 34,720 on Story 37.2's live root, where 828 packages on the channel are attributed to a feedstock the cf-graph flags archived. The actionable and adoption views count archived feedstocks as live. Story 37.7's scorer reads the cf-graph flag as well, and so does core's Phase J skip-set; the views that read `semantic_packages` do not.
  evidence: Story 37.7's real-data check (2026-10-23, the spec's Run results).
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/semantic_packages/nodes.py (feedstock_archived)
  origin: Story 37.7 (CAP-69)
  severity: low
  promoted: 2026-10-23 -- atlas Story 37.7; owned by Story 38.1 (2026-10-24)
  resolved: 2026-10-24 (Story 38.1, #2296: semantic_packages.feedstock_archived reads the cf-graph's own flag through derived_artifacts' derived_graph_archived_feedstocks, beside vcs_archived_feedstocks, through attribution; 828 packages archived on Story 37.2's live root, 99.99% agreement with legacy)
  status: closed

### DW-atlas-37-7-3: A package built by a live feedstock can be attributed to an archived one.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-vizro-boards-read-what-the-pipelines-write-o/tickets/story-the-find-alternative-scores-candidates-for-archi-plan.md`
  summary: Phase B.5 (core's `attribute_feedstocks` and `_pick_feedstock`, legacy CFA:1572) can attribute a package to an archived feedstock while a live feedstock now lists it as an output. Every view that reads the attribution then treats the package as archived. On Story 37.2's live root, 60 of the 828 packages attributed to an archived feedstock are also outputs of a live one, and find-alternative suggests replacements for them. Two paths lead there. In 44 cases the archived feedstock is the one named after the package (duckdb, grpcio, grpcio-tools, cryptography-vectors, email_validator), which `_pick_feedstock` prefers or the registry alone lists. In 16 cases the archived feedstock is not named after the package and comes through the first-entry fallback or a registry that never lists the live feedstock: libgcc and libstdcxx go to m2w64-gcc-libs, the apache-airflow-core family to apache-airflow-core-split, the mingw-w64-ucrt packages to m2w64-gcc, and spacy-model-en_core_web_* to spacy-model-en_core_web. Legacy attributes the same way, so the fix is a deliberate deviation in core's parity-gated attribution, not a scorer change.
  evidence: Story 37.7 reviews 1 (S2) and 2 (R2-S1), and its real-data check (2026-10-23, the spec's Run results).
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/core/nodes.py (_pick_feedstock, attribute_feedstocks)
  origin: Story 37.7 review 1
  severity: low
  promoted: 2026-10-23 -- atlas Story 37.7; no owning story yet
  status: open

### DW-atlas-37-8-1: The export-purls has no manifest of PURL artifacts.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md`
  summary: `PURL_EXPORT_MANIFEST_PARQUET` has no producer; `derived_purl_exports` writes only `artifactory_downloads.tsv`, and the six legacy `export_purls.py` artifacts are not ported. The board stays honest-empty until the story lands (operator ruling 2026-10-19: "Data-first + 10 rewires", the six new-node boards to backlog).
  evidence: the 2026-10-19 board audit (page 17); `docs/dreams/pyforge-atlas.md` § Realization log, 2026-10-19.
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/dashboard/data.py (PURL_EXPORT_MANIFEST_PARQUET); pipelines/derived_artifacts
  origin: operator ruling 2026-10-19 on CAP-69
  severity: low
  promoted: 2026-10-19 -- atlas Epic 37 chain; owned by Story 37.8
  resolved: 2026-10-23 (Story 37.8: derived_artifacts' export_purl_artifacts writes legacy export-purls' six artifacts to derived_purl_artifacts and their manifest to derived_purl_export_manifest; the board reads it with pyforge.atlas.board_projections on)
  status: closed

### DW-atlas-37-9-1: The mapping-gap has no classification.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md`
  summary: `MAPPING_GAP_PARQUET` has no producer; `pypi_conda_mapping` carries `pypi_name`, `conda_name` and `match_source`, and legacy `mapping_gap.py`'s classification is not ported. The board stays honest-empty until the story lands (operator ruling 2026-10-19: "Data-first + 10 rewires", the six new-node boards to backlog).
  evidence: the 2026-10-19 board audit (page 18); `docs/dreams/pyforge-atlas.md` § Realization log, 2026-10-19.
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/dashboard/data.py (MAPPING_GAP_PARQUET); pipelines/pypi_intelligence
  origin: operator ruling 2026-10-19 on CAP-69
  severity: low
  promoted: 2026-10-19 -- atlas Epic 37 chain; owned by Story 37.9
  resolved: 2026-10-23 (Story 37.9: pypi_intelligence's classify_mapping_gap writes derived_mapping_gap, legacy mapping_gap's classification and offline recovery, read-only; the board reads it with pyforge.atlas.board_projections on)
  status: closed

### DW-atlas-37-2-1: A plain `pyforge atlas run` fails on a fresh data root.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-vizro-boards-read-what-the-pipelines-write-o/tickets/story-the-pages-vizro-export-builds-the-public-atlas-d-plan.md`
  summary: With no `--pipelines`, `pyforge atlas run` runs `__default__`, the sum of every registered pipeline. It includes `query_plane_cache`, whose input `query_plane_estate_source` (`raw/query_plane_estate_source/`) has no producer until Story 36.3, so on a fresh data root the run stops with `DatasetError: query_plane_estate_source: Failed while loading data` after 12 of 86 nodes. CAP-64 promises that a plain run fills every public dataset; the Pages job names its pipelines instead.
  evidence: Story 37.2 live run, 2026-10-21, fresh scratch data root, no credentials: exit 1 at 5:25.
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipeline_registry.py (register_pipelines); conf/base/catalog.yml (query_plane_estate_source)
  origin: implementer finding, atlas Story 37.2 live verification
  severity: medium
  promoted: 2026-10-21 -- atlas Story 37.2; blocked on Story 36.3 (the estate source's producer)
  resolved: 2026-11-01 (Story 34.14: `pipeline_registry.NAMED_RUN_ONLY_PIPELINES` keeps `query_plane_cache` and `universal_sbom` out of `__default__`, the same two the `pyforge-atlas-bootstrap` task leaves out, so a plain `pyforge atlas run` on a fresh data root no longer reaches `query_plane_estate_source`; both stay reachable by name, and Story 36.3 takes `query_plane_cache` back when the estate source has a producer. `tests/integration/test_plain_run_fresh_root.py` runs `__default__` over an empty data root, the public fetches served from recorded responses, and it runs to the end; Story 34.15 keeps the same run green with every fetch refused)
  status: closed

### DW-atlas-37-4-1: `core_dependencies.depends_on` keeps unparsed requirement specs.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-vizro-boards-read-what-the-pipelines-write-o/tickets/story-behind-upstream-whodepends-live-catalog-coverage-plan.md`
  summary: `build_dependency_graph` copies the cf-graph's `depends_on` as it comes, and 76 of its distinct values are requirement specs, not package names (`boost>=1.67`, `moab[build="nompi_*"]`, `PyJWT[crypto]`). Since Story 37.4 the whodepends board shows them, and each splits its package's dependent count from the bare-name row. The node is parity-gated against legacy Phase J (AD-14), so normalizing the names needs its own legacy comparison, not a board story.
  evidence: Story 37.4 review round 2, 2026-10-22, over the public scratch root: 76 of 16,004 distinct `depends_on` values carry a version, build or extras spec.
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/core/nodes.py (build_dependency_graph)
  origin: reviewer finding, atlas Story 37.4 review round 2 (N3)
  severity: low
  promoted: 2026-10-22 -- atlas Story 37.4
  status: open

### DW-atlas-37-3-1: Two boards' static pages are too heavy to publish as they stand.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-vizro-boards-read-what-the-pipelines-write-o/tickets/story-the-seed-gap-version-download-and-distribution-b-plan.md`
  summary: Once Story 37.3 wires them, the static export writes every row: `version-downloads/index.html` is 37.2 MB (448,301 rows plus the chart) and `distribution-breakdown/index.html` is 23.1 MB (210,170 rows) over a full data root. The live AgGrid ships the same frames. Pages must not publish them uncapped.
  evidence: Story 37.3 review round 1 (2026-10-19), static export over the 2026-10-18 data root.
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/dashboard/static_export.py (_render_table, _render_chart)
  origin: Story 37.3 review round 1
  severity: medium
  promoted: 2026-10-21 -- atlas Story 37.3; owned by Story 37.2, which publishes the export
  verified: 2026-10-21 by atlas Story 37.2: a static page renders at most 5,000 rows of a frame, the largest by the page's chart measure (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/dashboard/static_export.py::_capped`, `STATIC_ROW_CAP`); the caption names both counts. The live dashboard is unchanged.
  status: closed

### DW-atlas-37-10-1: The bootstrap-index-health has no producer.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md`
  summary: `BOOTSTRAP_INDEX_HEALTH_PARQUET` has no producer; spec-20-9 left its path to be resolved at implementation. The board stays honest-empty until the story lands (operator ruling 2026-10-19: "Data-first + 10 rewires", the six new-node boards to backlog).
  evidence: the 2026-10-19 board audit (page 31); `docs/dreams/pyforge-atlas.md` § Realization log, 2026-10-19.
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/dashboard/data.py (BOOTSTRAP_INDEX_HEALTH_PARQUET)
  origin: operator ruling 2026-10-19 on CAP-69
  severity: low
  promoted: 2026-10-19 -- atlas Epic 37 chain; owned by Story 37.10
  resolved: 2026-10-23 (Story 37.10: the catalog_index pipeline's report_catalog_index_health writes catalog_index_health over CatalogIndexDataset after each build; the board reads it with pyforge.atlas.board_projections on)
  status: closed

### DW-atlas-38-1-1: One public vulnerability feed's outage fails the whole Pages data build.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-semantic-store-has-its-upload-times-and-arch/tickets/story-the-semantic-store-reads-its-upload-times-and-ar-plan.md`
  summary: `vulnerability_feeds.py`'s `CweCatalogDataset`, `EpssFeedDataset` and `CisaKevDataset` load through `APIDataset` with no fallback, so a connection failure raises `DatasetError` and stops the run. kedro-viz-publish's Vizro job builds the public data on every merge touching atlas, and five consecutive runs on main (2026-10-23, Stories 37.11 to 37.8) failed with `vulnerability_cwe_catalog_raw: Failed to connect to the remote server` (a cwe.mitre.org connect timeout). Pages kept its last export each time. CAP-64 promises a plain run fills every public dataset; AD-13 says a fetch failure keeps the last good copy under a staleness marker instead.
  evidence: Story 38.1 review 2's live check of kedro-viz-publish runs 39908595513, 39931632612, 39941141589, 40018149689, 40027620039 (2026-10-24).
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/vulnerability_feeds.py (CweCatalogDataset, EpssFeedDataset, CisaKevDataset); conf/base/catalog.yml (vulnerability_cwe_catalog_raw)
  origin: Story 38.1 review 2
  severity: medium
  promoted: 2026-10-24 -- atlas Story 38.1; owned by Story 34.12
  resolved: 2026-10-24 (Story 34.12: CisaKevDataset, EpssFeedDataset and CweCatalogDataset share VulnerabilityFeedDataset, which keeps the last frame that parsed to rows as raw/<entry>/last_good.parquet; a fetch failure, an HTTP error or a body that does not parse serves that copy, or on a fresh root the empty frame, under the AD-13 marker and never raises, so the run goes on)
  status: closed

### DW-atlas-37-12-1: The Pages last-good cache survives between runs only once the repository's Actions cache limit is raised.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-vizro-boards-read-what-the-pipelines-write-o/tickets/story-the-pages-data-build-keeps-its-last-good-copies-plan.md`
  summary: Story 37.12's `vizro` job saves the public stores' last-good copies with `actions/cache/save@v6` and restores the newest with `actions/cache/restore@v6`, so an outage on Pages serves the previous copy under its AD-13 marker. The repository's Actions cache is over its 10 GB limit (10,450,545,115 bytes in 29 entries on 2026-10-24, about 9.9 GB of them pixi environments), and GitHub evicts the least recently used entries, so how long an unread entry survives depends on how much the other workflows write: at 15:18Z the oldest entry had last been read at 11:42Z, and at 15:54Z it was still there (about 4 hours unread). Until the limit is raised, the copies survive only between runs a few hours apart, never to the weekly run; a miss is the fresh root of before. Operator ruling 2026-10-24 (option C, "Cache + raise limit"): keep actions/cache, and the operator raises the limit. Only the operator can close this: raise the repository's Actions cache size limit (repository Settings, Actions, cache storage), then confirm on a weekly `vizro` run that the restore step logs `Cache restored from key: pyforge-atlas-last-good-<run_id>-<run_attempt>`.
  evidence: Story 37.12 review 1, read-only `gh api repos/rxm7706/local-recipes/actions/caches?sort=last_accessed_at&direction=asc` and `gh api repos/rxm7706/local-recipes/actions/cache/usage`, 2026-10-24 15:13Z and 15:18Z.
  location: the GitHub repository setting for the Actions cache size limit (rxm7706/local-recipes; operator-owned, never changed from a session); `.github/workflows/kedro-viz-publish.yml` (the `vizro` job's restore and save steps)
  origin: Story 37.12 review 1 (blocker), operator ruling 2026-10-24
  severity: medium
  promoted: 2026-10-24 -- atlas Story 37.12; operator-owned (a repository setting)
  resolved: 2026-10-25 (the operator raised rxm7706/local-recipes' Actions cache limits: storage 40 GB and retention 45 days, read back with `gh api repos/rxm7706/local-recipes/actions/cache/storage-limit` and `.../retention-limit`, against 8.96 GB in use. kedro-viz-publish run 40178693436, a workflow_dispatch on main 028cbceaac, succeeded; its vizro job logged `Cache restored from key: pyforge-atlas-last-good-40126025801-1`, the entry run 40126025801 saved at 2026-10-24 21:15Z, and saved `pyforge-atlas-last-good-40178693436-1`. A full week between runs is not yet observed; the 45-day retention and the limit's headroom cover it.)
  status: closed

### DW-atlas-37-12-2: On Pages, the cve-watcher's snapshot history and the TTL row caches still start empty every run.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-vizro-boards-read-what-the-pipelines-write-o/tickets/story-the-pages-data-build-keeps-its-last-good-copies-plan.md`
  summary: Story 37.12 persists `data/raw` and `data/stores/*` (the last-good stores) between Pages runs and deliberately no output layer. Two kinds of output-layer dataset also read their own previous copy: `vulnerability_rollup_snapshots` (`primary/`, a `SnapshotHistoryDataset` each run appends to, which the cve-watcher diffs; Story 37.5's residual risk says the board stays empty on Pages "until a store persists across runs") and the `IncrementalParquetDataset` TTL row caches (`intermediate/`, `primary/`). On Pages they still start empty every run, so the cve-watcher board stays empty there. Persisting the snapshot store only helps once cached copies survive a week (two snapshots at least `params:cve_watcher.since_days`, 7, apart), so it waits on DW-atlas-37-12-1; then decide whether a history store joins the cache, and how a stale history is marked.
  evidence: Story 37.12 review 2 (2026-10-24); `conf/base/catalog.yml` (`vulnerability_rollup_snapshots`, the `# A3: IncrementalParquetDataset` entries); Story 37.5's spec, Residual risk.
  location: .github/workflows/kedro-viz-publish.yml (the vizro job's cache paths); src/shared/packages/pyforge-atlas/conf/base/catalog.yml (vulnerability_rollup_snapshots)
  origin: Story 37.12 review 2
  severity: low
  promoted: 2026-10-24 -- atlas Story 37.12 review 2
  resolved: 2026-10-24 (Story 37.12 review 3: the blocking reason was wrong -- `diff_vulnerability_snapshots` falls back to the second-latest snapshot when none is `since_days` old (`pipelines/vulnerability/nodes.py`, `older_ts = older[0] if older else int(stamps[1])`), so two cached snapshots hours apart already give the cve-watcher a pair to diff. The vizro job now caches `data/primary/vulnerability_rollup_snapshots` beside `raw/` and `stores/*` (operator ruling 2026-10-24: "Approve"), so on Pages the cve-watcher has a pair from the second run whose cache survives; a pair with no moved count still renders empty. The IncrementalParquetDataset TTL row caches stay uncached by design: an optimisation, each Pages build recomputes them as before)
  status: closed

### DW-atlas-37-12-3: On Pages, a run whose vulnerability database build fails republishes the previous cve-watcher diff as current.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-vizro-boards-read-what-the-pipelines-write-o/tickets/story-the-pages-data-build-keeps-its-last-good-copies-plan.md`
  summary: Story 37.12 caches the vulnerability snapshot history between Pages runs but never `stores/vdb`, which every run rebuilds. When that build fails, the store is absent, `vulnerability_package_rollup` is empty, and `SnapshotHistoryDataset.save` appends nothing for an empty frame, so `diff_vulnerability_snapshots` diffs the same two snapshots as the run before and writes the same `derived_vuln_history`. The cve-watcher board (`dashboard/data.py::load_cve_watcher`) shows no snapshot date, and its AD-17 stamp is the derived file's fresh mtime, so the old diff reads as current with no marker. On a workstation the vdb store keeps its last-good copy, so the rollup is not empty there. Fix in Story 37.5's nodes (out of Story 37.12's workflow-only boundary): mark the diff stale, or write it empty, when the latest snapshot is not this run's, or carry the latest snapshot's age to the board.
  evidence: Story 37.12 review 4 (2026-10-24), a probe over the real `SnapshotHistoryDataset` and `diff_vulnerability_snapshots`: with the third run's rollup empty, its diff equalled the second run's and the latest snapshot was 27 hours old.
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/vulnerability/nodes.py (snapshot_vulnerability_rollup, diff_vulnerability_snapshots); src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/snapshot_history.py (save skips an empty frame); src/shared/packages/pyforge-atlas/src/pyforge/atlas/dashboard/data.py (load_cve_watcher)
  origin: Story 37.12 review 4
  severity: low
  promoted: 2026-10-24 -- atlas Story 37.12; owner atlas (a fix to Story 37.5's nodes)
  resolved: 2026-10-24 (Story 37.13: SnapshotHistoryDataset leaves the AD-13 marker <store>.staleness.json on a save that appends no snapshot, an empty frame or a store it cannot read, and removes it after a save that writes rows; with pyforge.atlas.board_projections on, the cve-watcher's AD-17 stamp is the older of its latest snapshot's time and the diff file's mtime, and the stamp line says stale with the marker's reason, so an earlier run's diff is dated by its own snapshot and marked; with no snapshot store the board reads as a data gap)
  status: closed

### DW-atlas-39-1: Atlas PRD FR-15, FR-61 and FR-63 have no realizing capability: they keep the 2026-09-17 fold's counted arrows CAP-15, CAP-1 and CAP-3 until the operator picks their source.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-atlas-prd-s-fr-arrows-name-the-capabilities/tickets/story-every-atlas-prd-fr-arrow-names-the-spec-capabili-plan.md`
  summary: Atlas PRD FR-15, FR-61 and FR-63 have no realizing capability: they keep the 2026-09-17 fold's counted arrows CAP-15, CAP-1 and CAP-3 until the operator picks their source.
  evidence: Story 39.1 (2026-10-25) re-mapped the fold's counted FR arrows from evidence, and the operator ruled ("Approve as proposed") to leave these three unchanged pending a source-capability decision. FR-61 (kedro-skills audit-then-adopt) and FR-63 (a recorded verdict on vscode-kedro) come from spec-kedro-org-tooling-adoption, which numbered its capabilities as a plain list ("Capability 1..3"), not CAP-n. The fold (86d1cdf3ee) minted spec-pyforge-atlas CAPs only from CAP-n lines, so Capabilities 1 and 3 never became capabilities, while their stories (atlas 11.1, 11.3) stayed done; Capability 2's published DAG view is extended by CAP-41 and re-specified by CAP-62. FR-15 (Pixi-first, nebi-scaffolded, conda-forge-only) derives from the Spec's Constraints bullet "Conda-forge-only, pixi-managed, py3.14-floored provisioning", not from a CAP; its arrow names CAP-15, the derived layer. Options: restore kedro-org Capabilities 1 and 3 as spec-pyforge-atlas CAPs through the Spec skill of that release and point FR-61 and FR-63 at them, or retire those FRs; for FR-15, mint a toolchain CAP from the constraint, or let the FR cite the constraint instead of a CAP.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/prd-pyforge-atlas-2026-07-17/prd-pyforge-atlas-2026-07-17.md (FR-15, FR-61, FR-63)
  origin: spec-deferred 9588d5cf96f1 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-10-25 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  resolved: 2026-10-25 (Story 40.1, operator rulings "Restore 2 atlas CAPs (Recommended)" and "Cite the constraint (Recommended)": spec-pyforge-atlas CAP-70 and CAP-71 restore spec-kedro-org-tooling-adoption's Capabilities 1 and 3, shipped; FR-61 cites CAP-70 and FR-63 cites CAP-71; FR-15 cites the Spec constraint "Conda-forge-only, pixi-managed, py3.14-floored provisioning"; PRD § Currency reconciliation — 2026-10-25 (Story 40.1))
  status: closed

### DW-atlas-42-1-1: 48 capabilities of the atlas flag inventory stay `unresolved`: the join cannot reach their code, so the CAP-7 retrofit cannot judge whether they are reachable at runtime.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-every-pre-rule-atlas-runtime-capability-sits-beh/tickets/story-agents-trigger-and-read-the-pipeline-natively-si-plan.md`
  summary: 48 rows of `docs/governance/flag-inventory/pyforge-atlas.md` read `unresolved` after the join fix (doctor Story 51.1): 35 CAPs no story cites on a line naming the Spec, 12 cited only by stories not yet landed, 1 whose Surface path no longer exists. They are not the retrofit's debt (operator ruling R7 of 2026-10-26): a row the join cannot classify is a planning gap, not a capability known to be reachable.
  evidence: Regenerated 2026-10-26 on the fixed join (landed stories only, best class across citing stories). The residue is the inventory's blind spot by construction: a CAP joins only through a citing story's `Surface:` line in `tickets.toml` or a story spec's `Parent:` line. The follow-up shape is Doctor's: let the join also read each capability's own `verified:` sub-bullet citations (they name `file:line`), then re-measure; a station backfills `Surface:` lines only where a capability turns out runtime.
  location: docs/governance/flag-inventory/pyforge-atlas.md
  origin: spec-deferred — recorded by hand in the CAP-7 retrofit PR (operator ruling R7, 2026-10-26)
  severity: low
  promoted: 2026-10-26 — the retrofit chain commit
  status: open

### DW-atlas-egm-2026-11-1: A repodata subdir that answers with a JSON object holding no packages counts as a good fetch, so the other subdirs' rows can replace last-good.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-a-plain-run-fills-every-dataset-a-public-source/tickets/story-the-three-core-sources-keep-last-good-when-the-n-plan.md` (CAP-64); EGM fleet audit 2026-11-01 (marshal Story 113.7)
  summary: Story 34.15 gives `CondaRepodataDataset` an AD-13 last-good store, and its review follow-up makes a 200 answer with a non-JSON body a failed fetch for that subdir. A body that parses as JSON but carries no `packages` or `packages.conda` (for example `{}`) still adds no rows without counting as a failure, so a run where one subdir answers that way writes a smaller universe over `last_good.parquet`. Deciding whether an empty subdir is a failure needs a floor per subdir, which CAP-64's per-row floor (operator ruling 2026-11-01) can supply.
  evidence: Story 34.15 review follow-up, 2026-11-01 (noted in its spec's dev notes).
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/core_sources.py (`CondaRepodataDataset`)
  origin: atlas Story 34.15 review follow-up, 2026-11-01
  owner: atlas
  severity: low
  promoted: 2026-11-01 — EGM audit landing
  status: open
  note: 2026-11-30 — reopened by the audit of 2026-11-29: MAJOR finding 7 (`datasets/core_sources.py:758`) in the Tier-3 `AUDIT-FINDINGS.md` under pyforge-steward's `implementation-artifacts/deferral-triage-2026-11-29/`, provenance only; the row stays open until its fix lands with a test that failed first (scribe Story 42.2)

### DW-atlas-egm-2026-11-05-1: Nothing runs `skf-verify-provenance-completeness`, so a compiled skill's citations can go stale unseen (ATL-R-F3)

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md`; EGM audit 2026-11-05 (marshal Story 113.18)
  summary: Nothing runs `skf-verify-provenance-completeness`, so a compiled skill's citations can go stale unseen (ATL-R-F3)
  evidence: before steward Story 29.4 the four old provenance maps held 5/3/7/7 stale citations; nothing in pixi.toml, scripts, .github or a package test runs the verifier (second pass, 2026-11-05).
  location: .claude/skills/pyforge-atlas/
  origin: EGM audit 2026-11-05 (marshal Story 113.18)
  fix: wire the SKF provenance verifier into a repo check, or record that it stays attended.
  owner: steward
  severity: low
  promoted: 2026-11-05 — EGM audit landing (marshal Story 113.18)
  reason: deferred by triage: a fleet SKF property, not an atlas defect; it fits a recompile pass.
  status: open

### DW-atlas-46-1-1: Package comments still cite the pre-`tests/unit/` test layout and the archived intake spec's section numbers.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/research/cutover-readiness-audit-2026-11-10.md`
  summary: Docstrings and comments under src/shared/packages/pyforge-atlas/ name test paths that moved under tests/unit/ on 2026-09-07 and `spec § n` sections of docs/specs/cfe-atlas-datapipeline-kedro-migration.md, now under archive/. A reader following one lands nowhere. The audit counted 86 of 109 `tests/…` citations at the old layout and 123 `spec §` citations.
  evidence: `git grep -c "tests/catalog\|tests/parity\|spec §" -- src/shared/packages/pyforge-atlas`
  location: src/shared/packages/pyforge-atlas/src, conf and tools (comments and docstrings)
  origin: cutover readiness audit 2026-11-10 (atlas Story 46.1)
  fix: fix a module's citations when the module is next touched for another reason, so the touched-module coverage floor is paid once.
  owner: atlas
  severity: low
  promoted: 2026-11-10 — cutover readiness landing (atlas Story 46.1)
  reason: deferred by a named blocker: the touched-module coverage floor turns a comment sweep into a coverage effort on about 60 modules.
  resolution: 2026-11-25, atlas Story 53.3 (branch `named-blocker-rows-2026-11-25`; operator ruling 2026-11-25 "All 22 rows") - 135 citations in 71 files corrected, comments and docstrings alike: the coverage gate's fingerprint drops docstrings, so no module became touched and none was left. Every cited test path resolves. Three hits of the row's grep remain, each a string literal in code or a test, not a comment.
  status: resolved

### DW-atlas-46-1-2: Most open rows of this ledger carry no `severity:` and none was re-checked against the tree for the cutover.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/research/cutover-readiness-audit-2026-11-10.md`
  summary: The audit counted 137 open rows and 109 with no severity field, some with HIGH in their title; a plain count on 2026-11-10 gives 220 `### DW-` headings and 145 `status: open` lines. A sweep verifies each against the code, closes what is already resolved and gives the rest a severity.
  evidence: the audit's SHOULD RECHECK list (deferred work); `grep -c 'status: open'`
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/deferred-work-ledger.md
  origin: cutover readiness audit 2026-11-10 (atlas Story 46.1)
  fix: run bmad-loop-sweep over the open rows and record the partition.
  owner: atlas
  severity: low
  promoted: 2026-11-10 — cutover readiness landing (atlas Story 46.1)
  reason: deferred as a Dream-sized effort: a per-row check of about 145 rows against the tree.
  status: open

### DW-atlas-46-1-3: Atlas still reads A's conda-forge-expert tree and, in attended parity, the legacy conda_forge_atlas.db.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/research/cutover-readiness-audit-2026-11-10.md`
  summary: `paths.seed_root` defaults to .claude/skills/conda-forge-expert/data (three catalog seeds); `dashboard/scan_submit.py` and `datasets/refresh.py` shell to the vuln-db env and to .claude/scripts/conda-forge-expert/env_inspect.py; `parity/legacy_surface.py` reads the real legacy database. Stories 46.2 and 47.1 record each read in the Spec and in contract.md; Story 48.3 removes the views read.
  evidence: conf/base/globals.yml:165; dashboard/scan_submit.py:45-47; datasets/refresh.py; parity/legacy_surface.py
  location: src/shared/packages/pyforge-atlas/conf/base/globals.yml; src/shared/packages/pyforge-atlas/src/pyforge/atlas/dashboard/scan_submit.py; datasets/refresh.py; parity/
  origin: cutover readiness audit 2026-11-10 (atlas Story 46.1)
  fix: move the seeds into the package and give the scan pages a station-owned entry once conda-forge-expert has its own Spec.
  owner: atlas
  severity: medium
  promoted: 2026-11-10 — cutover readiness landing (atlas Story 46.1)
  reason: deferred by a named blocker: conda-forge-expert's Spec Story comes after the flip (operator ruling 3, 2026-11-10; mason Story 39.2).
  status: open

### DW-atlas-46-1-4: Seven atlas gate tasks run only in `-e local-recipes`.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/research/cutover-readiness-audit-2026-11-10.md`
  summary: `dashboard-dryrun`, `dashboard-serve`, `vizro-ai-dryrun`, `publish`, `publish-range`, `wasm-build` and `wasm-smoke` are in feature.local-recipes.tasks. CI already runs the wasm build and these suites in `-e pyforge-atlas`. gate-contract.md records the feature each task sits in. Steward declined the move in the 2026-11-10 change: it is an estate change (which environment solves the tasks' dependencies), not a truth fix, and steward Story 124.1 keeps the tasks in `-e local-recipes`. This is the row the plan's working id DW-atlas-cutover-2026-11-10-4 names, which steward Story 124.1's spec cites.
  evidence: pixi.toml feature.local-recipes.tasks; gate-contract.md; `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-shared-surfaces-carry-what-every-station-s-c/tickets/story-every-suite-that-marked-its-live-tree-readers-ha-plan.md` (Boundaries, Never)
  location: pixi.toml (steward's); _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/gate-contract.md
  origin: cutover readiness audit 2026-11-10 (atlas Story 46.1)
  fix: move the tasks to feature.pyforge-atlas, then update the gate-contract.md table (its meta-test names the rows).
  owner: steward
  severity: low
  promoted: 2026-11-10 — cutover readiness landing (atlas Story 46.1)
  reason: deferred by a named blocker: the file is steward's, and steward declined the move for the 2026-11-10 change (steward Story 124.1).
  resolution: 2026-11-25, steward Story 136.8 (branch `named-blocker-rows-2026-11-25`; operator ruling 2026-11-25 "All 22 rows") - all seven tasks resolve in -e pyforge-atlas and moved to feature.pyforge-atlas unchanged but for one description; gate-contract.md, its meta-test and the callers name the new environment. No dependency moved and pixi.lock is unchanged.
  status: resolved

### DW-atlas-46-1-5: The attended floors of CAP-64 and CAP-65 can only be measured where the legacy conda_forge_atlas.db exists.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/research/cutover-readiness-audit-2026-11-10.md`
  summary: Each live-sources.md row is held to the legacy figure of the same day (operator ruling 2026-11-01). A second root has no legacy database, so it cannot re-measure the attended floors of CAP-64 and CAP-65.
  evidence: live-sources.md header; the initiative ticket CAP-64 and CAP-65 success
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/live-sources.md
  origin: cutover readiness audit 2026-11-10 (atlas Story 46.1)
  fix: none to build. Ruling 4 of the 2026-11-10 second addendum (docs/dreams/pyforge-unifying-strategy.md § Realization log): CAP-64 and CAP-65 hold to the story-close figures live-sources.md records, so a root with no legacy database is held to the recorded figures and re-measures nothing; Story 46.2 writes that sentence into the companion's header and both capabilities.
  owner: atlas
  severity: low
  promoted: 2026-11-10 — cutover readiness landing (atlas Story 46.1)
  reason: recorded, not blocked: the operator ruled what the floors are held to; the row keeps visible that they cannot be re-measured off A.
  status: resolved
  resolution: 2026-11-29 — already fixed: live-sources.md holds the story-close figures and does not re-measure. (deferral burn-down, Story 56.1)

### DW-atlas-46-1-6: tier-taxonomy.md and complete-export-contract.md are live contracts that sit under archive/.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/research/cutover-readiness-audit-2026-11-10.md`
  summary: Story 45.1 archived the absorbed Spec folders with every companion. CAP-43 reads complete-export-contract.md and CAP-54 and CAP-55 read tier-taxonomy.md, so both are live; CHAIN-STANDARD § 11 item 2 says a live companion is carried into the station Spec folder. Story 46.2 cites all five companions by their archive path as the interim. org-audit-precedent.md, kedro-skills-audit-report.md and vscode-kedro-decision.md are records and may stay.
  evidence: `git ls-files | grep -E 'tier-taxonomy|complete-export-contract'` lists archive/ paths only; the initiative ticket CAP-43, CAP-54, CAP-55
  location: the archived folders of spec-atlas-kedro-catalog-expansion and spec-upstream-discovery
  origin: cutover readiness audit 2026-11-10 (atlas Story 46.1)
  fix: `git mv` the two files into specs/spec-pyforge-atlas/, add them to `companions:`, re-point the three cites through the memlog.
  owner: atlas
  severity: medium
  promoted: 2026-11-10 — cutover readiness landing (atlas Story 46.1)
  reason: deferred by a named blocker: the 2026-11-10 change does not edit archive/.
  resolution: 2026-11-25, atlas Story 53.1 (branch `named-blocker-rows-2026-11-25`; operator ruling 2026-11-25 "All 22 rows") - both files moved into specs/spec-pyforge-atlas/ by git mv, text unchanged; the initiative ticket lists them in companions: and CAP-43, CAP-54 and CAP-55 cite them by name (rendered from the memlog).
  status: resolved

### DW-atlas-46-1-7: The OpenLineage producer URI points at `…/tree/main/pyforge-atlas`, which does not exist.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/research/cutover-readiness-audit-2026-11-10.md`
  summary: `observability.PRODUCER` is stamped on every emitted event and facet. The path was never right after the package moved under src/shared/packages/. contract.md records the value as the code has it.
  evidence: src/shared/packages/pyforge-atlas/src/pyforge/atlas/observability.py:84
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/observability.py
  origin: cutover readiness audit 2026-11-10 (atlas Story 46.1)
  fix: rule what the producer names (a repository path, or a layout-free identifier), then change the constant and its test.
  owner: atlas
  severity: low
  promoted: 2026-11-10 — cutover readiness landing (atlas Story 46.1)
  reason: deferred by a named blocker: no ruling on what the producer URI names once two roots exist.
  resolution: 2026-11-25, atlas Story 53.2 (branch `named-blocker-rows-2026-11-25`; operator ruling 2026-11-25 "All 22 rows"; "Layout-free URN") - observability.PRODUCER is urn:local-recipes:pyforge-atlas; contract.md records it; a test builds and serializes an event with it.
  status: resolved

### DW-atlas-46-1-8: Story 24.2's attended, credentialed run has not happened, so CAP-43 stays ready and CAP-52's live-execution half stays open.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-turn-on-what-is-built-atlas-s-realization-gate-e/tickets/story-materialize-cap-8-s-canonical-parquets-one-recor-plan.md`
  summary: Story 24.2 is CAP-43's one recorded run (the absorbed `spec-atlas-kedro-catalog-expansion:CAP-8`): an attended operator runs the pipelines against live sources with the Artifactory credentials configured, and `identity_complete_export` and `enterprise_jfrog_consumption` both land with non-zero rows. Its ledger key is `blocked` on the credentialed Artifactory path. Until it runs, CAP-43 reads `(ready 2026-09-09; not met: …)`, and CAP-52's live-execution verification, the same attended run, stays open. No other open row names it: the story spec cites only DW-FU-23-5, closed 2026-10-03 by Story 27.1.
  evidence: the ledger key `24-2-materialize-cap-8-s-canonical-parquets-one-recorded-run` reads `blocked`; the initiative ticket CAP-43 and CAP-52 markers; DW-FU-23-5 (`closed: 2026-10-03`, `closed_by: Story 27.1`)
  location: src/shared/packages/pyforge-atlas/conf/base/catalog.yml (`identity_complete_export`, `enterprise_jfrog_consumption`); the operator's credentialed Artifactory path
  origin: the independent review of the cutover readiness mint, 2026-11-10 (atlas Story 46.1)
  fix: the operator runs Story 24.2's attended, credentialed run and records it; CAP-43 then reads shipped and CAP-52 drops its `not met` qualifier.
  owner: operator
  severity: medium
  promoted: 2026-11-10 — cutover readiness landing (atlas Story 46.1)
  reason: deferred by a named blocker: a credentialed, attended run is the operator's act (AD-11).
  status: open

### DW-atlas-46-1-9: The retired Unity satellite's 48 first-defined requirement ids stay arrowless and baselined in the FR baseline for good.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-every-atlas-requirement-derives-from-a-capabilit/tickets/story-every-atlas-nfr-names-the-capabilities-it-bounds-plan.md` (retired 2026-11-10)
  summary: The PRD's Unity satellite section first defines FR-23..FR-60 and NFR-1..NFR-10, 48 ids with no capability arrow, and `docs/governance/fr-baseline.json` `projects.pyforge-atlas` holds all 48. Story 41.3, which owned them, is retired with the satellite (the operator's "Retire both", 2026-11-10). Story 41.2's `Fold provenance` record section suppresses duplicates only: doctor's `sources/one_chain.py` `_fr_definitions` still returns a first definition there, so a `python scripts/fr_baseline.py --prune` (Story 41.2's, then doctor Story 58.4's final one) keeps them. They are retired satellite history held in the baseline, and no story gives them an arrow.
  evidence: `docs/governance/fr-baseline.json` (`projects.pyforge-atlas`: the 48 ids; `owners.pyforge-atlas`: two rows naming Stories 41.2 and 41.3 before Story 41.2 is built); src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/one_chain.py (`_fr_definitions`)
  location: docs/governance/fr-baseline.json; _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/prd-pyforge-atlas-2026-07-17/prd-pyforge-atlas-2026-07-17.md (the Unity satellite section)
  origin: the second review of the cutover readiness mint, 2026-11-10 (atlas Stories 41.2, 41.3 and 46.1)
  fix: none to build: the ids are retired history. Story 41.2 replaces the hand-maintained `owners.pyforge-atlas` rows, which name Stories 41.2 and 41.3, with one row naming this one, and doctor Story 58.4's final `--prune` keeps it (its AC12).
  owner: none (retired satellite history held in the baseline)
  severity: low
  promoted: 2026-11-10 — cutover readiness landing (atlas Story 46.1)
  reason: recorded, not blocked: the satellite is retired, never built (rule R4: each gap is a deferred-work row).
  status: open

### DW-atlas-review-2026-11-24-1: The SBOM intake drops dependencies and an empty intake passes the gate

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-the-documentation-says-what-the-tree-does/tickets/story-the-shelf-the-front-doors-and-the-dossier-say-wh-plan.md` (found by the review that story carries)
  summary: atlas defects from the review. (1) `parse_pyproject_toml` ends the dependency array at any line containing `]`, so the first dependency with extras stops the parse and later packages never reach the SBOM or the gate (lead confirmed the line). Reviewer-reported: (2) a zero-component match reads clean at the terminal gate, exit 0, so a truncated or unparsable intake passes; (3) `parse_environment_yml` reads `channel::name` as a package named for the channel and tags conda deps after the pip block as pypi; (4) the LuaRocks latest pick prefers `scm-1` over numeric versions; (5) `trending-candidates` exits 1 on a crash where the frozen domain says 2; (6) a Basilisk catalog walk can end complete while truncated.
  evidence: `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/sbom_intake.py:238`; `pipelines/universal_sbom/gate.py` (`assemble_and_gate`); `datasets/vcs_sources.py:73,345`; `trending_candidates/__main__.py`; `datasets/basilisk.py:686,876-881`.
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/sbom_intake.py:238
  origin: the repository review of 2026-11-24 at main `7da08791f3` (nine read-only reviewers; findings marked reviewer-reported were not re-traced by the session lead); written by doctor Story 61.1
  fix: parse with `tomllib`; make zero components indeterminate; strip a channel prefix and leave the pip block on dedent; return 2 on a crash.
  owner: atlas
  severity: medium
  promoted: 2026-11-24 — doctor Story 61.1 (the documentation review, branch `docs-verify-2026-11-24`)
  reason: a code, tooling or Spec change outside a documentation story's surface; each needs its own Story under the owning Spec (operator ruling 2026-09-29).
  resolved: 2026-11-25 (Story 52.1, branch `review-defects-2026-11-25`; each defect was first written as a test that failed on the tree as it was. (1) reproduced and fixed: `parse_pyproject_toml` parses `[project] dependencies` with `tomllib` after dropping a leading byte-order mark, so a dependency with extras no longer hides the ones after it. (2) reproduced and fixed: a match of zero components is an indeterminate rung, exit 1 through warden's verdict, and halts the run; a report with no `components` key stays not-applicable. (3) reproduced and fixed: `parse_environment_yml` strips a `channel::` prefix and leaves the pip block on dedent. (4) reproduced and fixed: the LuaRocks latest pick ranks a numeric version above `scm` and `dev`. (5) reproduced and fixed: `trending-candidates` validates its filters apart from the query (`query.validate_filters`), so only a bad filter value or a closed stdout pipe exits 1 and every other failure exits 2; its row of `contract.md` reads `0` `1` `2`. (6) reproduced and fixed: a Basilisk walk that ends with fewer items served than the reported total is partial and keeps the last-good store, judged on items served and never on rows kept, with each page counted before it is judged. None was closed as not a defect and none is left open.)
  status: closed

### DW-atlas-review-2026-11-24-2: The package `AGENTS.md` calls `pyforge-atlas-test` the whole suite

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-the-documentation-says-what-the-tree-does/tickets/story-the-shelf-the-front-doors-and-the-dossier-say-wh-plan.md` (found by the review that story carries)
  summary: the `bmad:context` block of `src/shared/packages/pyforge-atlas/AGENTS.md` says `pyforge-atlas-test` is the whole suite with `kedro-test` its alias; `pyforge-atlas-test` runs the package half only and `kedro-test` depends on both halves. The block is refreshed by `bmad-project-context`, never by hand, so the documentation story left it.
  evidence: `src/shared/packages/pyforge-atlas/AGENTS.md:71`; `pixi.toml` `[feature.pyforge-atlas.tasks.pyforge-atlas-test]` and `kedro-test`.
  location: src/shared/packages/pyforge-atlas/AGENTS.md:71
  origin: the repository review of 2026-11-24 at main `7da08791f3` (nine read-only reviewers; findings marked reviewer-reported were not re-traced by the session lead); written by doctor Story 61.1
  fix: refresh the block with `bmad-project-context` so it names `kedro-test` as the whole suite.
  owner: atlas
  severity: low
  promoted: 2026-11-24 — doctor Story 61.1 (the documentation review, branch `docs-verify-2026-11-24`)
  reason: named blocker: a `bmad:context` block is written only by its skill.
  resolved: 2026-11-25 (steward Story 134.4, branch `open-rows-and-onboarding-2026-11-25`: the bmad:context block of src/shared/packages/pyforge-atlas/AGENTS.md was refreshed by bmad-project-context and names kedro-test as the whole suite, pyforge-atlas-test the package half and pyforge-atlas-live-test the live-tree half)
  status: closed

### DW-atlas-audit-2026-11-29-1: string_column rejected a real string[pyarrow] column, accepted integers, and had no empty-frame test

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-rulings-and-the-lessons-reach-every-harness/tickets/story-the-audit-s-minors-and-reopened-rows-are-written-plan.md`
  summary: string_column() declares object, so it rejects a real string[pyarrow] column and accepts integers as 'strings'; nothing uses it and no test pins the empty-frame behavior the row asked for.
  evidence: At HEAD on 2026-11-30 (re-read by scribe Story 42.2): string_column() now declares no dtype and checks values with _holds_only_strings (empty, object, str and string[pyarrow] pass; an int column fails); test_validation_hook.py:348-370 pins the empty-frame and filled-frame behavior. The audit's evidence: script (pandas 3.0.6): schema with string_column(): string[pyarrow] column -> FAIL 'expected type object, got string'; object column of ints [1,2] -> OK.
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/validation.py
  origin: the PR #2460 audit of 2026-11-29, MINOR finding 2 of 74 (row DW-10-4-1, `src/shared/packages/pyforge-atlas/src/pyforge/atlas/validation.py:77`); the Tier-3 `AUDIT-FINDINGS.md` under pyforge-steward's `implementation-artifacts/deferral-triage-2026-11-29/`, provenance only; minted by scribe Story 42.2
  fix: Document or test the intended contract; prefer a check that accepts empty frames and string dtypes.
  severity: low
  status: resolved
  resolution: 2026-11-30 — already fixed: `src/shared/packages/pyforge-atlas/src/pyforge/atlas/validation.py:82` — string_column() now declares no dtype and checks values with _holds_only_strings (empty, object, str and string[pyarrow] pass; an int column fails); test_validation_hook.py:348-370 pins the empty-frame and filled-frame behavior.

### DW-atlas-audit-2026-11-29-2: Three review-budget follow-up rows were closed as obsolete without evidence the owed review ran

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-rulings-and-the-lessons-reach-every-harness/tickets/story-the-audit-s-minors-and-reopened-rows-are-written-plan.md`
  summary: These are origin: review-budget-followup rows (an owed independent follow-up review), the family that rulings.md routes to the operator ('waive with a reason, or run a review sweep'). They were closed as 'obsolete: review-budget nag' on the strength of later commits touching the same files; that is not evidence the owed review ran, so the closure is an agent-made waiver.
  evidence: At HEAD on 2026-11-30 (re-read by scribe Story 42.2): DW-10-5-9, DW-10-6-4 and DW-13-3-7 read 'status: open' again at HEAD (lines 2689, 2702, 2715), so the obsolete-review-budget closure was reverted. The audit's evidence: Each row: 'origin: review-budget-followup ... this entry preserves the lingering recommendation for a deliberate later review'; resolution cites only later commits/other DW rows.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/deferred-work-ledger.md
  origin: the PR #2460 audit of 2026-11-29, MINOR finding 3 of 74 (row DW-10-5-9 / DW-10-6-4 / DW-13-3-7, `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/deferred-work-ledger.md (rows DW-10-5-9, DW-10-6-4, DW-13-3-7)`); the Tier-3 `AUDIT-FINDINGS.md` under pyforge-steward's `implementation-artifacts/deferral-triage-2026-11-29/`, provenance only; minted by scribe Story 42.2
  fix: Reopen, or get the operator's waiver recorded in the resolution line.
  severity: low
  status: resolved
  resolution: 2026-11-30 — already fixed: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/deferred-work-ledger.md:2689` — DW-10-5-9, DW-10-6-4 and DW-13-3-7 read 'status: open' again at HEAD (lines 2689, 2702, 2715), so the obsolete-review-budget closure was reverted.

### DW-atlas-audit-2026-11-29-3: The pinned baseline in the viz export test was edited to include new workflow paths

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-rulings-and-the-lessons-reach-every-harness/tickets/story-the-audit-s-minors-and-reopened-rows-are-written-plan.md`
  summary: The workflow fix is right, but the test's BASELINE_ON_BLOCK, pinned to the shape at baseline_revision e134549afc, was edited to include the new paths so the test stays green; the baseline no longer is that revision's shape.
  evidence: At HEAD on 2026-11-30 (re-read by scribe Story 42.2): BASELINE_ON_BLOCK still lists pipeline_registry.py, settings.py and parameters.yml; a comment was added saying they joined the original set, but the pinned baseline is still the edited shape, not the old one plus an explicit superset. The audit's evidence: diff adds pipeline_registry.py, settings.py and parameters.yml entries to BASELINE_ON_BLOCK.
  location: src/shared/packages/pyforge-atlas/tests/unit/test_viz_export_artifact.py
  origin: the PR #2460 audit of 2026-11-29, MINOR finding 4 of 74 (row DW-12-2-1, `src/shared/packages/pyforge-atlas/tests/unit/test_viz_export_artifact.py:23`); the Tier-3 `AUDIT-FINDINGS.md` under pyforge-steward's `implementation-artifacts/deferral-triage-2026-11-29/`, provenance only; minted by scribe Story 42.2
  fix: Keep the old baseline and assert the new paths as an explicit superset.
  severity: low
  status: open

### DW-atlas-audit-2026-11-29-4: TrendingSnapshotDataset._write mutated the caller's frame and raised TypeError for a fractional count

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-rulings-and-the-lessons-reach-every-harness/tickets/story-the-audit-s-minors-and-reopened-rows-are-written-plan.md`
  summary: TrendingSnapshotDataset._write mutates the caller's frame (assigns Int64 columns in place) and a non-integer float count raises TypeError, not the ValueError the other checks raise. No test for the stable dtype.
  evidence: At HEAD on 2026-11-30 (re-read by scribe Story 42.2): _write now does frame = frame.copy() before the Int64 coercion and catches the TypeError into ValueError('... non-integer ...'); test_upstream_discovery.py:1266-1291 covers the stable dtype and the non-integer error. The audit's evidence: script: _write(frame with stars_total 1.5) -> TypeError 'cannot safely cast non-equivalent object to int64'; after _write(g) g['stars_total'].dtype went float64 -> Int64.
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/upstream_discovery.py
  origin: the PR #2460 audit of 2026-11-29, MINOR finding 5 of 74 (row DW-13-1-4, `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/upstream_discovery.py:381`); the Tier-3 `AUDIT-FINDINGS.md` under pyforge-steward's `implementation-artifacts/deferral-triage-2026-11-29/`, provenance only; minted by scribe Story 42.2
  fix: Copy the frame before coercing and catch the cast error into ValueError; add the mixed int/None dtype test.
  severity: low
  status: resolved
  resolution: 2026-11-30 — already fixed: `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/upstream_discovery.py:381` — _write now does frame = frame.copy() before the Int64 coercion and catches the TypeError into ValueError('... non-integer ...'); test_upstream_discovery.py:1266-1291 covers the stable dtype and the non-integer error.

### DW-atlas-audit-2026-11-29-5: Test names say exits_1 while asserting exit code 2

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-rulings-and-the-lessons-reach-every-harness/tickets/story-the-audit-s-minors-and-reopened-rows-are-written-plan.md`
  summary: Test names still say 'exits_1' after asserting 2.
  evidence: At HEAD on 2026-11-30 (re-read by scribe Story 42.2): The test named ..._exits_1_... now asserts main(['--json']) == 1 (lines 293 and 267), so name and assertion agree; the exit-2 change was reverted. The audit's evidence: test_a_buffered_broken_pipe_exits_1_and_spares_the_hosts_own_stdout_fd asserts main([...]) == 2.
  location: src/shared/packages/pyforge-atlas/tests/unit/trending_candidates/test_main.py
  origin: the PR #2460 audit of 2026-11-29, MINOR finding 6 of 74 (row DW-13-5-1, `src/shared/packages/pyforge-atlas/tests/unit/trending_candidates/test_main.py:273`); the Tier-3 `AUDIT-FINDINGS.md` under pyforge-steward's `implementation-artifacts/deferral-triage-2026-11-29/`, provenance only; minted by scribe Story 42.2
  fix: Rename with the contract resolution.
  severity: low
  status: resolved
  resolution: 2026-11-30 — already fixed: `src/shared/packages/pyforge-atlas/tests/unit/trending_candidates/test_main.py:273` — The test named ..._exits_1_... now asserts main(['--json']) == 1 (lines 293 and 267), so name and assertion agree; the exit-2 change was reverted.

### DW-atlas-audit-2026-11-29-6: DW-13-5-2 was closed as fixed but the stamp still hashes working-tree bytes, and the resolution omits it

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-rulings-and-the-lessons-reach-every-harness/tickets/story-the-audit-s-minors-and-reopened-rows-are-written-plan.md`
  summary: Closed as already fixed on the strength of the flock and the memlog cross-check, but the row's first complaint (a stamp hashes working-tree bytes, not the committed blob) is still true (AGENTS.md Known pitfalls says so). The resolution line omits the residual.
  evidence: At HEAD on 2026-11-30 (re-read by scribe Story 42.2): DW-13-5-2 still resolves 'already fixed: the spec-surface stamp is flocked and names every drifted path' with no word on the working-tree-bytes residual; AGENTS.md Known pitfalls still states that --write-baseline reads the working tree. The audit's evidence: AGENTS.md: '--write-baseline reads the working tree; a dirty checkout bakes uncommitted content into the baseline.'
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/deferred-work-ledger.md
  origin: the PR #2460 audit of 2026-11-29, MINOR finding 7 of 74 (row DW-13-5-2, `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/deferred-work-ledger.md (DW-13-5-2)`); the Tier-3 `AUDIT-FINDINGS.md` under pyforge-steward's `implementation-artifacts/deferral-triage-2026-11-29/`, provenance only; minted by scribe Story 42.2
  fix: State the residual in the resolution line or split it into its own row.
  severity: low
  status: open

### DW-atlas-audit-2026-11-29-7: Two face-parity tests still race on an ephemeral port with no retry

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-rulings-and-the-lessons-reach-every-harness/tickets/story-the-audit-s-minors-and-reopened-rows-are-written-plan.md`
  summary: Only _run_face_parity retries on a fresh port; the two other users of _ephemeral_port (lines 370-377 and 433-437) keep the race, and _wait_until_ready now raises _PortNotReady (a RuntimeError) there instead of failing the test cleanly.
  evidence: At HEAD on 2026-11-30 (re-read by scribe Story 42.2): _wait_until_ready is still called bare at lines 377 and 437; only _run_face_parity (line 321) has the retry on a fresh port, and _PortNotReady is still a RuntimeError. The audit's evidence: grep: _wait_until_ready called at 321, 377, 437; retry loop only around 321.
  location: src/shared/packages/pyforge-atlas/tests/unit/query_plane/test_face_parity.py
  origin: the PR #2460 audit of 2026-11-29, MINOR finding 8 of 74 (row DW-atlas-35-1-2, `src/shared/packages/pyforge-atlas/tests/unit/query_plane/test_face_parity.py:377`); the Tier-3 `AUDIT-FINDINGS.md` under pyforge-steward's `implementation-artifacts/deferral-triage-2026-11-29/`, provenance only; minted by scribe Story 42.2
  fix: Route the other two launches through the same retry helper.
  severity: low
  status: open

### DW-atlas-hunk-survival-2026-11-30-1: Fifteen resolved atlas rows rest on batch hunks the audit's commit reverted

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-rulings-and-the-lessons-reach-every-harness/tickets/story-the-audit-s-minors-and-reopened-rows-are-written-plan.md`
  summary: doctor's `hunk-survival` replay of PR #2460 (`--base 29ed526669 --head 3bc0160e1d`) finds two atlas batch commits whose hunks `6ede74dcbb` ("atlas fixes completed or reverted") reverted while the rows they closed stay resolved as fixed: `b7a9d747ab` (`tests/integration/publish/test_emit_range.py`, `tools/normalize_viz_build.py`: the `COALESCE` projection and the anchor argument), owned by the station rule by DW-10-4-1, DW-10-4-3, DW-10-5-3, DW-10-5-6, DW-13-1-3, DW-13-1-4, DW-13-1-7 and DW-13-1-9; and `fcfff17244` (`trending_candidates/__main__.py` and its test: the closed-pipe exit), owned by DW-10-5-4, DW-10-5-8, DW-10-6-3, DW-12-2-1, DW-13-1-6, DW-13-1-8 and DW-atlas-retro-2026-10-15-5.
  evidence: doctor Story 77.2's AC3 replay (`python -m pyforge.doctor.sources hunk-survival --base 29ed526669 --head 3bc0160e1d`, exit 2) reports both groups; its Spec Change Log lists the rows. None of the fifteen names a file of its batch, so the replay cannot tell which row a hunk served; each row's own resolution line names no commit that fixes it now.
  location: src/shared/packages/pyforge-atlas/tools/normalize_viz_build.py
  origin: doctor Story 77.2's hunk-survival replay of PR #2460 (2026-11-30); carried by scribe Story 42.2
  fix: for each of the fifteen rows, re-cite the commit and path:line that fixes it at HEAD, or reopen it; then `pixi run -e pyforge-guild hunk-survival-check` holds the range.
  severity: medium
  status: open

### DW-atlas-47-1-1: The public-contract meta-test does not derive environment reads through an `env` mapping or outside `src/` and `tools/`

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-atlas-public-contract-is-written-and-held-to/tickets/story-atlas-s-public-contract-is-written-beside-the-sp-plan.md`
  summary: The meta-test derives environment reads exactly as Story 47.1's Approach names them (`os.environ.get`, `os.environ[...]`, `os.getenv`, the five reads through a variable, and `${env_or:…}` in `conf/base/*.yml`), in `src/` and `tools/`. Two reads stay outside that derivation, and `contract.md` lists both as prose the test does not judge: (1) four modules read through an `env` mapping that defaults to `os.environ` (`factory/lasuite.py`, `nl/backend.py`, `orchestration/definitions.py`, `pipelines/universal_sbom/gate.py`; 13 names, among them the five `PYFORGE_ATLAS_<KEY>` profile overrides built from `PROFILES` in a loop); (2) `wasm/build.py`, outside `src/` and `tools/`, whose `sys.exit("<message>")` exits `1`.
  evidence: At HEAD `a8f545a672` (2026-12-03): `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/contract.md:351-352` and `:399-401` still name the two reads as underived (DW-atlas-47-1-1); spec-47-1 § Planned deferral (lines 139-149) handed the row to "the atlas station closer", and spec-48-4 lines 192-200 to the change's ledger close, which never wrote it.
  location: src/shared/packages/pyforge-atlas/tests/meta/test_public_contract.py
  fix: Extend the derivation to a mapping parameter whose default is `os.environ` (the profile loop needs its table resolved from `PROFILES`'s keys) and to the member's other script roots, then move those rows into the judged tables (spec-pyforge-atlas:CAP-73).
  owner: atlas (spec-pyforge-atlas:CAP-73)
  origin: Story 47.1's planned deferral (written at build, 2026-11-10); retro 2026-11-12 action 1; retro 2026-12-03 finding 6
  severity: low
  promoted: 2026-12-03 — atlas's 2026-12-03 retrospective, action 2 (`_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/retros/retro-pyforge-atlas-2026-12-03.md`, finding 6)
  status: open

### DW-atlas-41-2-1: Doctor's live test still asserted atlas's `fr-duplicate-id` after the satellite sections became record sections

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-every-atlas-requirement-derives-from-a-capabilit/tickets/story-the-satellite-prds-fr-ids-leave-the-kernel-s-id-plan.md`
  summary: Story 41.2 retitled the two satellite PRD sections to `Fold provenance` record sections, which ends atlas's `fr-duplicate-id` findings by design (`sources/one_chain.py` `_fr_definitions` suppresses second definitions in a record section). Doctor's live test `test_live_tree_reference_headings_never_duplicate_and_satellites_do` still asserted `"fr-duplicate-id:FR-1" in dups["pyforge-atlas"]`, so it failed (reproduced 2026-11-11). The fix is a one-line flip to `dups["pyforge-atlas"] == []`, in a file outside 41.2's `files_owned`; owner doctor:S-56.4 (wave BUILD-4).
  evidence: At HEAD `a8f545a672` (2026-12-03): `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_one_chain_fr_arrows.py:179` reads `assert dups["pyforge-atlas"] == []  # atlas 41.2: the Unity / Wasm satellites are Fold provenance record sections`.
  location: src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_one_chain_fr_arrows.py
  fix: Flip the assertion to `dups["pyforge-atlas"] == []` and drop the satellite comment.
  owner: doctor (doctor:S-56.4)
  origin: Story 41.2's planned deferral (written at build, 2026-11-11); retro 2026-11-12 action 1; retro 2026-12-03 finding 6
  severity: medium
  promoted: 2026-12-03 — atlas's 2026-12-03 retrospective, action 2 (`_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/retros/retro-pyforge-atlas-2026-12-03.md`, finding 6)
  status: resolved
  resolution: 2026-12-03 — already fixed: `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_one_chain_fr_arrows.py:179` — the assertion reads `dups["pyforge-atlas"] == []`; filed resolved so the row the specs cite exists (spec-48-4 lines 197-200)

### DW-atlas-48-4-1: The gate contract accepts a table row whose task runs no pytest over the package

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-atlas-package-and-its-suite-stand-apart-from/tickets/story-one-memlog-event-reconciles-every-atlas-path-thi-plan.md`
  summary: `_gate_problems` (lines 268-273) checks a `gate-contract.md` table row only for its task existing in the feature it names, so a row for a task that runs no pytest over the package passes (the `kedro-test` alias row today; a `viz` row passes too, reproduced 2026-11-12 with the module's helpers).
  evidence: At HEAD `a8f545a672` (2026-12-03): `src/shared/packages/pyforge-atlas/tests/meta/test_catalog_contract.py:268-273` still only reports a row whose named feature holds no such task, and `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/gate-contract.md:41` keeps the `kedro-test` alias row ("none of its own").
  location: src/shared/packages/pyforge-atlas/tests/meta/test_catalog_contract.py
  fix: Refuse a table row whose task is not a derived gate, or move the alias row out of the table (spec-pyforge-atlas:CAP-73, the other direction of its success).
  owner: atlas (spec-pyforge-atlas:CAP-73)
  origin: retro 2026-11-12 finding 7, minted as a planned row by spec-48-4 (lines 201-206); retro 2026-12-03 finding 6
  severity: low
  promoted: 2026-12-03 — atlas's 2026-12-03 retrospective, action 2 (`_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/retros/retro-pyforge-atlas-2026-12-03.md`, finding 6)
  status: open

### DW-atlas-48-4-2: The one member-root rule has four resolvers

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-atlas-package-and-its-suite-stand-apart-from/tickets/story-one-memlog-event-reconciles-every-atlas-path-thi-plan.md`
  summary: The one member-root rule has four resolvers: `query_plane_boot._member_root` (line 81) and `dashboard/identity_gist._member_root` (line 204, the same body, Story 48.2), `dashboard/data.default_data_root` (line 127) and `admission._resolve_base` (line 328).
  evidence: At HEAD `a8f545a672` (2026-12-03): the four definitions still sit at `src/shared/packages/pyforge-atlas/src/pyforge/atlas/query_plane_boot.py:81`, `dashboard/identity_gist.py:204`, `dashboard/data.py:127` and `admission.py:328`; Stories 53.3 and 54.1 edited `admission.py` (`7a323dc44a`, `deb12951c7`) but not `_resolve_base`.
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/
  fix: Fold them into one helper in the next story that touches one (spec-pyforge-atlas:CAP-69).
  owner: atlas (spec-pyforge-atlas:CAP-69)
  origin: retro 2026-11-12 finding 9, minted as a planned row by spec-48-4 (lines 207-211); retro 2026-12-03 finding 6
  severity: low
  promoted: 2026-12-03 — atlas's 2026-12-03 retrospective, action 2 (`_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/retros/retro-pyforge-atlas-2026-12-03.md`, finding 6)
  status: open

### DW-atlas-54-2: `tests/durations/pyforge-atlas-live.json` keeps about twenty ids of the tests this Story removed or renamed and lacks the new ones; the durations check still passes, so the file only waits on steward's next duration refresh.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-atlas-s-exit-codes-are-held-to-their-declared-do/tickets/story-atlas-s-factory-status-page-reads-the-ticket-tre-plan.md`
  summary: `tests/durations/pyforge-atlas-live.json` keeps about twenty ids of the tests this Story removed or renamed and lacks the new ones; the durations check still passes, so the file only waits on steward's next duration refresh.
  evidence: 2026-12-17, the separate review of Story 54.2 (its third deferral); the owner is steward's duration refresh. `tests/durations/pyforge-atlas-live.json` lines 563 to 578 name `test_default_paths_shape`, `test_read_epics_status_*` and `test_read_sprint_status_*`, which the Story removed, and lines 81 to 87 the dryrun ids it renamed; `tests/scripts/test_durations_files.py` passed (5) on the lane.
  location: tests/durations/pyforge-atlas-live.json:564
  origin: spec-deferred 9b5e504c810e — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open

### DW-atlas-54-2-2: An initiative ticket whose `status` is a YAML list renders the factory-status row text `['a', 'b']`, because the row casts the status with `str()`, a cast carried over from the retired epics reader.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-atlas-s-exit-codes-are-held-to-their-declared-do/tickets/story-atlas-s-factory-status-page-reads-the-ticket-tre-plan.md`
  summary: An initiative ticket whose `status` is a YAML list renders the factory-status row text `['a', 'b']`, because the row casts the status with `str()`, a cast carried over from the retired epics reader.
  evidence: 2026-12-17, the separate review of Story 54.2 (its fourth deferral, older than the Story); the owner is atlas. `factory_status.py` returns `str(status)` for the initiative row; the row is never `None`, so nothing is needed unless the page should refuse a status that is not a scalar.
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/dashboard/factory_status.py:106
  origin: spec-deferred 58d88fed65db — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open

### DW-atlas-20-7: Verification_Timestamp_UTC diverges between the persisted xlsx tab/CSV and the published gist on every non-`--skip-gist` run.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-quartet-thin-out-and-gist-wrapper-plan.md`
  summary: Verification_Timestamp_UTC diverges between the persisted xlsx tab/CSV and the published gist on every non-`--skip-gist` run.
  evidence: write_gist_markdown has always unconditionally re-stamped Verification_Timestamp_UTC to a fresh datetime.now(...) for the gist -- confirmed unchanged at baseline commit 07da273ba7, so this pre-dates Story 21.7 and is not caused by it. main()/write_xlsx_tab/write_csv persist whatever the Parquet (or, before this story, the single per-run construction-time timestamp) carried instead.
  location: scripts/conda-forge-packaging-inventory-operations_ot_identity.py:672-674
  origin: spec-deferred f4754e3304f6 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-12-20 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open

### DW-atlas-20-7-2: read_identity_export_records() has no try/except around pd.read_parquet, so a corrupt or unreadable Parquet crashes uncaught instead of producing a hard, named error.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-quartet-thin-out-and-gist-wrapper-plan.md`
  summary: read_identity_export_records() has no try/except around pd.read_parquet, so a corrupt or unreadable Parquet crashes uncaught instead of producing a hard, named error.
  evidence: The I/O & Edge-Case Matrix only enumerates "Parquet present" and "Parquet missing"; a present-but-corrupt Parquet is an unstated edge case. The missing-file path already returns a clean, named stderr error + None -- a malformed-but-present file should plausibly follow the same pattern, but that's an inference, not something the matrix states.
  location: scripts/conda-forge-packaging-inventory-operations_ot_identity.py:read_identity_export_records
  origin: spec-deferred fa8bdb04bb38 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-12-20 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open

### DW-atlas-20-7-3: RANKING_MERGE_COLUMNS (this script) and the Atlas-side gist-export column list are two independently hand-maintained copies of the same GIST_SCHEMA contract, with no test enforcing they stay aligned.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-quartet-thin-out-and-gist-wrapper-plan.md`
  summary: RANKING_MERGE_COLUMNS (this script) and the Atlas-side gist-export column list are two independently hand-maintained copies of the same GIST_SCHEMA contract, with no test enforcing they stay aligned.
  evidence: RANKING_MERGE_COLUMNS is derived from GIST_COLUMNS, so it self-updates on this side when GIST_SCHEMA changes -- but the pyforge-atlas upstream_discovery pipeline that produces identity_export_parquet lists its own export columns separately. Touching that file is out of this story's scope (Never: "Implement identity_export_parquet or the Atlas Phase D node").
  location: scripts/conda-forge-packaging-inventory-operations_ot_identity.py:132 vs. src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/upstream_discovery/nodes.py
  origin: spec-deferred f92afd5e3e46 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-12-20 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open

### DW-atlas-20-7-4: No test exercises the real, Atlas-pipeline-produced identity_export_parquet -- every test builds its own hand-authored, already-conforming fixture.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-quartet-thin-out-and-gist-wrapper-plan.md`
  summary: No test exercises the real, Atlas-pipeline-produced identity_export_parquet -- every test builds its own hand-authored, already-conforming fixture.
  evidence: A genuine schema-parity check between this script's COLUMNS/GIST_SCHEMA expectations and what the real Story 21.6 Phase D join actually emits doesn't exist on either side of the contract. This is a cross-cutting testing-strategy gap, not something one story should absorb -- a fixture captured from a real pipeline run (matching pyforge-atlas's own Wave B parity-diff pattern) would be the natural shape for it.
  location: tests/packaging/test_ot_handoffs.py
  origin: spec-deferred 5b99152de8df — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-12-20 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open

### DW-atlas-20-7-5: merge_ranking_columns merges ~12 secondary ranking/JFROG columns with a bare membership check and no warning if one is absent from the ranked tab.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-quartet-thin-out-and-gist-wrapper-plan.md`
  summary: merge_ranking_columns merges ~12 secondary ranking/JFROG columns with a bare membership check and no warning if one is absent from the ranked tab.
  evidence: Only the primary P/Rank/Score/Work columns get an explicit missing-columns error in publish_gist_from_tab; the remaining RANKING_MERGE_COLUMNS entries (Platforms, Downloads, JFROG fields, etc.) are copied with `if col in ranking_row`, so an older or hand-edited ranked tab missing one silently produces a blank cell with no observability.
  location: scripts/conda-forge-packaging-inventory-operations_ot_identity.py:merge_ranking_columns
  origin: spec-deferred 3b3553623f84 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-20 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open

### DW-atlas-20-7-6: A Parquet column holding a list/array value crashes pd.isna() in read_identity_export_records with an ambiguous-truth-value ValueError.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-quartet-thin-out-and-gist-wrapper-plan.md`
  summary: A Parquet column holding a list/array value crashes pd.isna() in read_identity_export_records with an ambiguous-truth-value ValueError.
  evidence: read_identity_export_records's per-cell stringify does `"" if pd.isna(v) else str(v).strip()` without first checking for a non-scalar value; pandas raises ValueError on pd.isna() for an array/list input rather than returning a scalar boolean.
  location: scripts/conda-forge-packaging-inventory-operations_ot_identity.py:read_identity_export_records
  origin: spec-deferred 7b55fcdfdc80 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-20 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open

### DW-atlas-20-7-7: Two ranked-tab rows normalizing to the same pep503 name silently discard the earlier row in merge_ranking_columns, with no warning (unlike the miss case).

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-quartet-thin-out-and-gist-wrapper-plan.md`
  summary: Two ranked-tab rows normalizing to the same pep503 name silently discard the earlier row in merge_ranking_columns, with no warning (unlike the miss case).
  evidence: ranking_by_name is built as a dict keyed by pep503_name(Core_Python_Package_Name); a later duplicate overwrites an earlier one with no diagnostic, asymmetric with the explicit stderr warning merge_ranking_columns emits on a no-match miss.
  location: scripts/conda-forge-packaging-inventory-operations_ot_identity.py:merge_ranking_columns
  origin: spec-deferred 455bfc2f8e97 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-20 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open

### DW-atlas-20-7-8: PYFORGE_ATLAS_DATA_ROOT="" (empty string) is falsy and silently resolves to the default path instead of being treated as an explicit-but-invalid override.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-kedro-catalog-expansion-self-contained-inventory/tickets/story-quartet-thin-out-and-gist-wrapper-plan.md`
  summary: PYFORGE_ATLAS_DATA_ROOT="" (empty string) is falsy and silently resolves to the default path instead of being treated as an explicit-but-invalid override.
  evidence: identity_export_parquet_path() does `os.environ.get(PYFORGE_ATLAS_DATA_ROOT_ENV, "data")`, so an explicitly-set-but-empty env var (as opposed to unset) is indistinguishable from the unset default -- a narrow operator-error edge case, not currently triggered by any documented invocation.
  location: scripts/conda-forge-packaging-inventory-operations_ot_identity.py:identity_export_parquet_path
  origin: spec-deferred 357967cd59c8 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-20 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open

### DW-atlas-16-2: No rate-limiting/backoff for bulk gh issue create / gh project item-add calls when --create-issues runs live against many missing names.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-packaging-inventory-intake-engine-governed/tickets/story-handoffs-are-execution-ready-plan.md`
  summary: No rate-limiting/backoff for bulk gh issue create / gh project item-add calls when --create-issues runs live against many missing names.
  evidence: This repo has already hit GitHub secondary rate limits under lighter concurrent load (Phase K, 8 workers -> 15% 403s). create_missing_issues fires one issue-create + one project item-add per missing name in a tight loop with no backoff. Gated behind an opt-in flag that requires deliberate attended execution with real credentials -- defer to the first real attended --create-issues run.
  location: scripts/conda-forge-packaging-inventory-operations_ot_identity.py:create_missing_issues
  origin: spec-deferred b3138001da0c — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-12-20 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open

### DW-atlas-16-2-2: CANVAS_DIR is a hardcoded absolute path under the operator's home directory, so the canvas writers only work on this machine/account.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-packaging-inventory-intake-engine-governed/tickets/story-handoffs-are-execution-ready-plan.md`
  summary: CANVAS_DIR is a hardcoded absolute path under the operator's home directory, so the canvas writers only work on this machine/account.
  evidence: Pre-existing convention, not introduced by this story: priority.py's own --canvas argparse default already hardcodes the identical "/home/rxm7706/.cursor/projects/.../canvases" path for the Catalog canvas. This story's two new canvas writers follow that same established (if machine-specific) pattern rather than inventing a new one.
  location: scripts/ot_identity_dashboards.py:CANVAS_DIR
  origin: spec-deferred 7e4275d49560 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-20 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open

### DW-atlas-16-2-3: write_ops_canvas: records whose P/Work falls back to the "?" sentinel are counted in the total but invisible in every per-bucket breakdown table; build_by_type silently drops recipe types outside the fixed RECIPE_TYPE_ORDER list.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-packaging-inventory-intake-engine-governed/tickets/story-handoffs-are-execution-ready-plan.md`
  summary: write_ops_canvas: records whose P/Work falls back to the "?" sentinel are counted in the total but invisible in every per-bucket breakdown table; build_by_type silently drops recipe types outside the fixed RECIPE_TYPE_ORDER list.
  evidence: Mirrors a pre-existing pattern already present in this same file's render() function (verified against the live file, not just the diff). Cosmetic, dashboard-only impact; neither this canvas nor its sibling has any live-rendering verification yet in this environment.
  location: scripts/ot_identity_dashboards.py:write_ops_canvas
  origin: spec-deferred c16f45319f0d — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-20 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open

### DW-atlas-16-2-4: write_workbook_canvas: a pep503-name dict collision keeps only the last matching record, and jfrog_by.setdefault drops duplicate JFrog rows without counting them toward the skip total.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-packaging-inventory-intake-engine-governed/tickets/story-handoffs-are-execution-ready-plan.md`
  summary: write_workbook_canvas: a pep503-name dict collision keeps only the last matching record, and jfrog_by.setdefault drops duplicate JFrog rows without counting them toward the skip total.
  evidence: Same pre-existing-pattern, cosmetic-dashboard rationale as the write_ops_canvas sentinel/order-filtering item above.
  location: scripts/ot_identity_dashboards.py:write_workbook_canvas
  origin: spec-deferred dd31a9730da4 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-20 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open

### DW-atlas-16-2-5: write_workbook_canvas's "Needs a staged-recipes PR" bucket excludes JFrog names with no identity match at all, inconsistent with the neither_rows bucket in the same function which does include them.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-packaging-inventory-intake-engine-governed/tickets/story-handoffs-are-execution-ready-plan.md`
  summary: write_workbook_canvas's "Needs a staged-recipes PR" bucket excludes JFrog names with no identity match at all, inconsistent with the neither_rows bucket in the same function which does include them.
  evidence: `if ident_row and not on_cf and not has_pr` requires a truthy ident_row, so a JFrog name with zero identity-tab match -- arguably the strongest "needs packaging" signal -- never appears in need_pr, while neither_rows counts exactly that case.
  location: scripts/ot_identity_dashboards.py:write_workbook_canvas
  origin: spec-deferred a3cf2966f7e0 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-20 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open

### DW-atlas-16-2-6: No try/finally around the second load_workbook() call in write_workbook_canvas -- a mid-loop exception skips wb.close() and leaks the file handle.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-packaging-inventory-intake-engine-governed/tickets/story-handoffs-are-execution-ready-plan.md`
  summary: No try/finally around the second load_workbook() call in write_workbook_canvas -- a mid-loop exception skips wb.close() and leaks the file handle.
  evidence: Minor resource leak in a short-lived CLI process; real but low real-world impact.
  location: scripts/ot_identity_dashboards.py:write_workbook_canvas
  origin: spec-deferred a2f22cdb51f9 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-20 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open

### DW-atlas-16-2-7: _CANVAS_PREFIX is duplicated as a separate string literal in ot_identity_dashboards.py instead of being imported from priority.py, where the original copy lives.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-the-packaging-inventory-intake-engine-governed/tickets/story-handoffs-are-execution-ready-plan.md`
  summary: _CANVAS_PREFIX is duplicated as a separate string literal in ot_identity_dashboards.py instead of being imported from priority.py, where the original copy lives.
  evidence: Drift risk between the two copies; mitigated but not eliminated by a new test (test_write_ops_canvas_empty_records_is_valid_and_schema_shaped) that asserts the two are byte-identical.
  location: scripts/ot_identity_dashboards.py:_CANVAS_PREFIX
  origin: spec-deferred 44b3bfd83ae4 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-20 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open

### DW-atlas-6-3: No job atlas defines holds `kedro-dagster`'s two pipeline hook ops, so on a Dagster run of an atlas job run admission takes no lock and no pipeline span opens; adding the ops needs a decision on what admission locks for a job that runs part of the pipeline.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-wave-e-a2a-integration-lineage-observability/tickets/story-the-observability-hook-takes-the-call-kedro-dagster-s-after-result.md`
  summary: No job atlas defines holds `kedro-dagster`'s two pipeline hook ops, so on a Dagster run of an atlas job run admission takes no lock and no pipeline span opens; adding the ops needs a decision on what admission locks for a job that runs part of the pipeline.
  evidence: 2026-12-24. Measured while building atlas Story 6.3, by listing the nodes of each job. The job `kedro-dagster` 0.8.1 translates from atlas's project, `local____default__`, holds `before_pipeline_run_hook___default__` and `after_pipeline_run_hook___default__`. None of the fifteen jobs of `pyforge.atlas.orchestration.definitions.defs` holds either, and the translated job is not among them: `build_definitions` makes each Kedro job a selection of `node_ops`, which leaves the hook ops out (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/orchestration/definitions.py:815`). `test_no_job_atlas_defines_holds_a_pipeline_hook_op` holds it (`src/shared/packages/pyforge-atlas/tests/unit/orchestration/test_pipeline_hook_ops.py`). By a reading of `kedro_dagster/nodes.py`, the node hooks fire inside each node's op. Not fixed in the Story: `kedro-dagster` builds one pair of hook ops for each `jobs:` entry of `conf/base/dagster.yml`, over that entry's pipeline. Atlas declares one entry, `__default__`, and `RunAdmissionHooks.before_pipeline_run` locks `pipeline.all_outputs()` (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/admission.py:827`), so a job that selected that pair and ran three nodes would lock every output of the DAG, and two cadence jobs could not overlap; the pair also names every such run `__default__`. `kedro-dagster`'s sensor for `on_pipeline_error` is not among atlas's four sensors either. Severity medium: the single-writer rule of AD-23 and the pipeline span of ATLAS-REQ-12 are absent on the Dagster plane, whose live schedules are not brought up yet (`DW-C1-1`). Two records say otherwise and are not changed here: the initiative ticket's constraint "One execution plane" (`_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md:190`) and the spine's rule (`_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/architecture-pyforge-atlas-2026-07-17/architecture-pyforge-atlas-2026-07-17.md:228`) say that every entry point, a scheduled job and a sensor included, runs identical machinery and that run admission is implemented. Two routes, neither tried: an entry of `conf/base/dagster.yml` for each cadence job, each over its own filtered pipeline, so that each job gets its own pair of hook ops and locks its own outputs (found by the Story's review, which built one such entry on a copy; not tried against the glue's budgets, op selections and schedules); or the remedy `DW-AD23-2` gives for its residuals 2 and 4, a run-scoped Dagster resource. The operator rules on it.
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/orchestration/definitions.py:815
  origin: spec-deferred fbaed43c9399 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-12-24 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open

### DW-atlas-6-3-2: `ProjectHooks.after_catalog_created` gives `conf_catalog` and `parameters` default values, and pluggy never passes an argument that has a default, so no TTL from `params:ttls` reaches an `IncrementalParquetDataset` on any plane and the hook's guard for a missing TTL never runs.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-wave-e-a2a-integration-lineage-observability/tickets/story-the-observability-hook-takes-the-call-kedro-dagster-s-after-result.md`
  summary: `ProjectHooks.after_catalog_created` gives `conf_catalog` and `parameters` default values, and pluggy never passes an argument that has a default, so no TTL from `params:ttls` reaches an `IncrementalParquetDataset` on any plane and the hook's guard for a missing TTL never runs.
  evidence: 2026-12-24. Found by the independent review of atlas Story 6.3, which asked which other hook of `settings.HOOKS` misses arguments. `pluggy._hooks.varnames` on the method gives `('catalog',)` as the arguments pluggy passes, and `conf_catalog`, `conf_creds`, `parameters`, `save_version` and `load_versions` as never passed (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/hooks.py:49`). The body then reads `(parameters or {}).get("ttls")` and finds nothing, and its guard reads `conf_catalog or {}` and finds no flipped entry. The reviewer's probe of a real `KedroSession` found 16 incremental entries and none with a TTL. `src/shared/packages/pyforge-atlas/tests/unit/test_hooks.py` calls the method directly with its arguments, so it passes. Not fixed in Story 6.3: it is another hook and another requirement (FR-3, AD-5), and no code under `src/` calls the dataset's `stale_mask`, `fresh_mask` or `is_stale` (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/incremental_parquet.py:313`), so what the missing TTL changes at run time is not measured. Dropping the defaults makes pluggy pass the arguments and turns the guard on for every plane, which needs its own Story and a run of each plane. Severity medium until that is measured.
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/hooks.py:49
  origin: spec-deferred d9493efdeeab — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-12-24 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-24 — fixed: atlas Story 2.4. `ProjectHooks.after_catalog_created` declares `catalog`, `conf_catalog` and `parameters` with no default, so pluggy passes them (src/shared/packages/pyforge-atlas/src/pyforge/atlas/hooks.py:79), and it reads the TTLs from `params:ttls`, the key Kedro passes them under (src/shared/packages/pyforge-atlas/src/pyforge/atlas/hooks.py:92). This row named the defaults only; the key was found when the fix was measured on a real session, where dropping the defaults alone made the guard raise for all 16 incremental entries. After the Story's independent review the hook also builds the incremental entries and no other, and lets a build error of one through (src/shared/packages/pyforge-atlas/src/pyforge/atlas/hooks.py:120): it had built every entry `params:ttls` names, 36 of them, and swallowed a build error, which left the catalog without the entry. With all three, each of the 16 holds its TTL in a session's catalog, in the catalog a session run hands its runner, in the MCP face's catalog and in the Dagster IO managers, and the guard for an entry with no TTL runs. Test nodes `tests/unit/test_hooks.py::test_kedro_s_own_call_gives_each_incremental_dataset_its_ttl`, `tests/unit/test_hooks.py::test_only_incremental_entries_are_built`, `tests/unit/test_hooks.py::test_an_incremental_entry_that_cannot_be_built_fails_the_build_with_its_own_error` and `tests/unit/orchestration/test_ttl_reaches_each_plane.py::test_a_session_s_catalog_holds_the_ttl_of_every_incremental_entry`, each red on the code as it stood. What the TTL changes at run time is the row `DW-atlas-2-4`, and the environment file that replaces the `ttls` block is the row `DW-atlas-2-4-2`.

### DW-atlas-2-4: No node asks an `IncrementalParquetDataset` whether its rows are stale, so the TTL each incremental dataset holds changes no fetch.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-wave-a-nebi-scaffold-catalog/tickets/story-the-ttl-hook-takes-the-call-kedro-makes-and-each-incremental-result.md`
  summary: No node asks an `IncrementalParquetDataset` whether its rows are stale, so the TTL each incremental dataset holds changes no fetch.
  evidence: 2026-12-24. Measured while building atlas Story 2.4, which made the TTL reach each of the 16 incremental entries on every plane. `git grep -n -w -I "stale_mask\|fresh_mask" -- src/shared/packages/pyforge-atlas/src` finds the two names in `datasets/incremental_parquet.py` and in no other file, and the two calls of `is_stale(` under `src/` are on another class and pass no frame (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/vcs_sources.py:810`, `:928`). So outside the class itself nothing reads the verdict the TTL feeds (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/incremental_parquet.py:313`). ATLAS-REQ-3 says the class shall preserve TTL gating, and ATLAS-CAP-3 that freshness, resumption and re-fetch decisions are made in the dataset class and never in a node: the class can give the verdict and no fetch asks for it. The catalog contract states the same intent, and its lines are not changed here: "Row re-fetches; fresh rows skip" (`_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/catalog-contract.md:257`), "Nodes never read TTLs" (`:265`), while nodes of three pipelines bind `params:ttls` as cadences, and "A node calls the mask" (`:319`). Not measured: what each pipeline that writes one of the 16 entries fetches on a second run, every row again or a part by some other gate. Fetches are gated by other routes, none of them this verdict. A source dataset skips a refresh that is not yet due by a cadence a node reads from `params:ttls` (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/vcs_sources.py:810`, `:928`; `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:1119`, `:1578`). For three incremental entries, `vcs_upstream_versions`, `vcs_registry_versions` and `pypi_current_versions`, that cadence is the entry's own value in `params:ttls` (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/vcs_health/nodes.py:114`, `:154`; `src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/pypi_intelligence/nodes.py:951`): the value gates a whole refresh there, while the TTL the dataset holds gates nothing. One source dataset also picks rows by rules of its own: `PyPIJsonFanOutDataset._eligible` takes a name never fetched, one whose serial moved, or one fetched more than 30 days ago (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:1339`). Not fixed in the Story: which fetch gates on the dataset's verdict is a decision for each pipeline's port, and the fetches sit in source datasets, so it is more than a call added to a node. Severity medium: a requirement and a capability rest on a verdict nothing reads. The Dagster schedules are not brought up yet (`DW-C1-1`); a weekly workflow does run the pipelines, on a fresh runner (`.github/workflows/kedro-viz-publish.yml:37`, `:252`). Corrected after the Story's independent review: an earlier wording of this line named a recheck in a node, which is not on the run path, said no schedule fetches on a cadence, and named one gate where there are several.
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/incremental_parquet.py:313
  origin: spec-deferred c2c11c356527 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-12-24 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  verified: 2026-12-24 — still open, and now measured (atlas Story 2.5): what the TTL of an incremental dataset is for is the operator's to rule on. That TTL cannot gate a fetch as the pipelines are built. The dataset is written after the fetch; Kedro refuses a node that reads its own output; each save overwrites the file and stamps every row with the time of the save (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/incremental_parquet.py:249`, `:271`), so rows read fresh after any run, whatever their source fetched; and the weekly workflow keeps none of the sixteen files between runs (`.github/workflows/kedro-viz-publish.yml:226`). The gates that exist stand in the source datasets: a cadence for 26 entries, an ETag for 3, a rule for each project in one, and none between runs for 22. Sixteen of the 36 TTL values are read, as the cadence of a source store, three of them an incremental entry's. And a gate on the incremental datasets would save nothing that was measured: in three real runs the entries that fetch took 98 percent of a build of 82 to 93 minutes, each run started from nothing, and what a run spends is spent where a gate already stands or where a copy is not kept. What stands in the way is at `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-wave-a-nebi-scaffold-catalog/tickets/spike-what-each-run-fetches-again-and-where-a-ttl-gate-can-stand-result.md:231`, six places a gate can stand at `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-wave-a-nebi-scaffold-catalog/tickets/spike-what-each-run-fetches-again-and-where-a-ttl-gate-can-stand-result.md:241`, and five rulings at `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-wave-a-nebi-scaffold-catalog/tickets/spike-what-each-run-fetches-again-and-where-a-ttl-gate-can-stand-result.md:257`, four in the order of the seconds each would change and last the question this row asks: the cache (`DW-atlas-2-5`), the vulnerability store (`DW-atlas-2-5-3`), a cadence equal to the weekly schedule, the small ones, and what this TTL is for.
  status: resolved
  resolution: 2026-12-25 — obsolete: the row held the code to a contract that the measure of atlas Story 2.5 showed to be wrong, and the operator chose to reword the contract (atlas Story 2.6). ATLAS-CAP-3 names the dataset classes (_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md:114), and the contract says that the source store is the gate (_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/catalog-contract.md:257, _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/catalog-contract.md:264) and that no node calls the mask (_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/catalog-contract.md:327). What is left, a stamp that is not a fetch time and thirteen TTL values that only the hook reads, is the row `DW-atlas-2-6`.

### DW-atlas-2-4-2: An environment file that sets any key of `ttls` replaces the whole block, because Kedro merges an environment's parameters one top-level key at a time: a file that leaves an incremental entry without a TTL makes the TTL hook's guard fail every catalog build, and a file that names all sixteen builds and drops every other cadence without a word.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-wave-a-nebi-scaffold-catalog/tickets/story-the-ttl-hook-takes-the-call-kedro-makes-and-each-incremental-result.md`
  summary: An environment file that sets any key of `ttls` replaces the whole block, because Kedro merges an environment's parameters one top-level key at a time: a file that leaves an incremental entry without a TTL makes the TTL hook's guard fail every catalog build, and a file that names all sixteen builds and drops every other cadence without a word.
  evidence: 2026-12-24. Found by the independent review of atlas Story 2.4, on copies of the project with a `conf/local/parameters.yml` of three kinds (the review's logs, kept outside the repository; read by the Story's author, not run again). A file that sets one incremental entry's key: the catalog build fails with the guard's `ValueError`, which names the other fifteen. A file that sets one key of another class: it fails and names all sixteen. A file that sets all sixteen incremental keys: the build passes, and `trending_candidates` is gone from `ttls`. With the hook as it stood before the Story every such build passed and every TTL was `None`. Kedro's config loader merges destructively unless told otherwise (`kedro/config/omegaconf_config.py:626`, `:801`), and atlas's `CONFIG_LOADER_ARGS` name no `merge_strategy` (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/settings.py:109`). A node that reads a cadence gets a default for a key that is missing: `_coerce_cadence` and `clamp_ttl_cadence` (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/upstream_discovery/nodes.py:37`, `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/refresh.py:825`). So the silent loss of cadences predates the Story, and since the Story the guard stops the build in the first two cases before any node runs. A run-time override of one TTL merges deep and works. Not fixed in the Story: a `merge_strategy` of `soft` for parameters would merge every parameter block deep, which changes what every environment file means; the operator rules on it. Severity low: the likely mistake, a file that sets one key, is loud and names the entries; the silent case needs a file that names all sixteen incremental entries; `conf/base/parameters.yml` is the only parameters file git tracks, and `conf/local/` is ignored.
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/settings.py:109
  origin: spec-deferred b2cce34abecf — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-24 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open

### DW-atlas-2-5: No last-good copy survives between runs of the weekly workflow: the Actions cache refuses every save under a spending budget and keeps an entry seven days, so each run starts from nothing and fetches everything again.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-wave-a-nebi-scaffold-catalog/tickets/spike-what-each-run-fetches-again-and-where-a-ttl-gate-can-stand-result.md`
  summary: No last-good copy survives between runs of the weekly workflow: the Actions cache refuses every save under a spending budget and keeps an entry seven days, so each run starts from nothing and fetches everything again.
  evidence: 2026-12-24. Measured while building atlas Story 2.5, from the logs of the `vizro` job in the three runs of `kedro-viz-publish.yml` that built the data since 2026-12-20: runs 50657246643 (2026-12-20), 50734980329 (2026-12-21) and 51653339221 (2026-12-24). In each, the restore step logged `Cache not found for input keys: pyforge-atlas-last-good-<run>-1, pyforge-atlas-last-good-`, and the save step logged `Cache reservation failed: You have reached your configured budget, your cache is now read only to prevent additional charges` and `Failed to save: Unable to reserve cache`. Each run then built from nothing: its log says `vdb is -1 s old (cadence 604800 s): rebuilding it` and `pypi_json_raw: 21829 of 21829 candidates eligible this run` (21815 and 21816 in the two earlier runs). The build took 86.1, 81.5 and 92.8 minutes by Kedro's own clock, in jobs of 88.7, 83.7 and 95.7 minutes. Read on 2026-12-24 with `gh api repos/rxm7706/local-recipes/actions/cache/usage` (exit 0): 11,015,059,481 bytes in 19 entries; `.../actions/cache/storage-limit` (exit 0): 70 GB; `.../actions/cache/retention-limit` (exit 0): 7 days. The closed row `DW-atlas-37-12-1` recorded 40 GB and 45 days on 2026-10-25, and a restore that worked. Seven days is the gap between two weekly runs, so an entry saved by one would be at its limit when the next reads it. The steps are `.github/workflows/kedro-viz-publish.yml:236` and `:259`; the key is one for each run attempt (`:245`), so each run that saves adds an entry, whose size is not measured. Not fixed in the Story: the budget and the retention are settings of the repository and its account, the operator's, never changed from a session, and raising a budget costs money. Until they change, no fetch gate has a store to read on the weekly run, whatever is wired. Severity medium: a source that cannot be reached on a run serves an empty table there instead of its last copy, which is what Story 37.12 was built to prevent, and each run repeats source steps of 80 to 91 minutes, the vulnerability scan among them.
  location: .github/workflows/kedro-viz-publish.yml:236
  origin: spec-deferred 1af99228ced5 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-12-24 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open

### DW-atlas-2-5-2: `GitHubRequestDataset.save` deletes the store's stale marker when a refresh is not yet due, so the rows a partly failed refresh could not read lose their marker, and are not asked again until the cadence passes.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-wave-a-nebi-scaffold-catalog/tickets/spike-what-each-run-fetches-again-and-where-a-ttl-gate-can-stand-result.md`
  summary: `GitHubRequestDataset.save` deletes the store's stale marker when a refresh is not yet due, so the rows a partly failed refresh could not read lose their marker, and are not asked again until the cadence passes.
  evidence: 2026-12-24. Found while building atlas Story 2.5. The gate reads `if not data.force and not self._refresh_due(data.cadence_seconds): self._clear_stale(); return` (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:1119`), and a partly failed refresh writes the store, which makes it young, and marks it stale (the same file, `:1041` to `:1052`). The stores of the hosts and of the registries also ask `not self.is_stale()` before they skip (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/vcs_sources.py:810`, `:928`), so they ask again after a failed run; this one does not. Run on the class with a scratch store and no network (`unshare -rn`, a script kept outside the repository, run by the author and again by the Story's review): after a store and a marker are written, `is_stale()` is `True`; after one `save` of a request whose cadence is 604800, `is_stale()` is `False` and the marker file is gone, and nothing was fetched. No test asks for this behaviour, and one holds the other for the hosts and the registries (`src/shared/packages/pyforge-atlas/tests/unit/datasets/test_failure_budget.py`, `test_the_run_after_a_stopped_run_asks_again_whatever_the_stores_age`). Not fixed in the Story: the operator said no wiring yet, and the fix changes what a run fetches. Severity low: the fetch needs a credential, and in the three real runs of the weekly workflow this store sent nothing (0 seconds each).
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:1119
  origin: spec-deferred 9f474ea1988c — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-24 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-24 — fixed: atlas Story 35.6. A run that is not due returns without clearing the marker (src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:1120), so the rows a partly failed refresh could not read stay marked until a refresh reads everything. Test node `tests/unit/datasets/test_github_versions_health.py::test_a_run_inside_the_cadence_keeps_the_marker_of_a_partly_failed_refresh`, red on the code as it stood. The other half of this row, that those rows are not asked again until the cadence passes, is left on purpose: the operator asked for the marker and no other gate. It is the row `DW-atlas-35-6`.
  verified: 2026-12-24 — fixed, with one clause of the line above corrected after the Story's review: the marker goes at the next refresh that writes the store (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/refresh.py:987`), which need not have read everything; a flag-off refresh that partly fails clears it too (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:736`).

### DW-atlas-2-5-3: The weekly workflow leaves the whole of `stores/vdb` out of its cache, though the store's gate reads only the parsed file there: with that file kept, a run inside the cadence would skip the rebuild and the scan, 26 to 38 minutes of each run.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-wave-a-nebi-scaffold-catalog/tickets/spike-what-each-run-fetches-again-and-where-a-ttl-gate-can-stand-result.md`
  summary: The weekly workflow leaves the whole of `stores/vdb` out of its cache, though the store's gate reads only the parsed file there: with that file kept, a run inside the cadence would skip the rebuild and the scan, 26 to 38 minutes of each run.
  evidence: 2026-12-24. Found by the independent review of atlas Story 2.5 and run again by the author. The store's gate judges the age of `vdb_parsed.parquet` (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/refresh.py:347`, `:459`); the database under `home`, about 10 GB, is opened only once that file is due (`:553`), and a read needs the parsed file alone (`:591`). A probe on the real class with a scratch store, a stand-in for the subprocess and no network (`unshare -rn`, kept outside the repository): with a parsed file one day old and no `home`, a `save` runs no subprocess; with the file eight days old it runs the age check, the build and the extract. The workflow's cache paths exclude all of `stores/vdb` (`.github/workflows/kedro-viz-publish.yml:244`, `:267`), and its comment says the 9.6 GB are rebuilt every run (`:221`). The step took 1893, 1591 and 2250 seconds in the three real runs, and wrote 427,712, 427,719 and 451,133 rows; the size of the parsed file is not measured. Two things stand before the gain. The cache must keep a copy at all (`DW-atlas-2-5`). And the cadence, 604800 seconds, equals the weekly schedule: the run of 2026-12-24 judged the store at 20:18 and wrote the file after 20:55, so a run one week later, judging at the same minute, would find it about 37 minutes short of due and skip, and the run after would rebuild (`:320` to `:328`; reasoned from the log, not run, and whether a restored file keeps its time is not checked). A kept file has a cost of its own: the scan is of the versions the packages had when it ran, so on a run that skips, a package that has released since reads as not affected in its current version and a new package has no row. A probe on the node `summarize_vdb_vulns` with made-up frames, written by the review and run again by the author, shows both: with the scan's version current the count of known exploited flaws is 1, with a newer version current it is 0. Today every run scans, so this would be new on the published pages. A third choice is to keep the database and scan on every run; the store's own note times a build at 16 minutes and a scan at 5 minutes 28 seconds (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/refresh.py:465`), and it needs code. Not fixed in the Story: it is a change of the workflow's two cache path lists, a scope the operator approved on 2026-10-24 (`DW-atlas-37-12-2`), and whether the cache takes back one file under a folder its list excludes is not checked. Severity medium: it is the second largest step of a run.
  location: .github/workflows/kedro-viz-publish.yml:244
  origin: spec-deferred 1f1abb547061 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-12-24 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open

### DW-atlas-2-5-4: Twenty-two source entries have no gate between runs, so each run asks for them again, and seven raw sources and stores have a TTL declared in `params:ttls` that no code reads.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-wave-a-nebi-scaffold-catalog/tickets/spike-what-each-run-fetches-again-and-where-a-ttl-gate-can-stand-result.md`
  summary: Twenty-two source entries have no gate between runs, so each run asks for them again, and seven raw sources and stores have a TTL declared in `params:ttls` that no code reads.
  evidence: 2026-12-24. Measured while building atlas Story 2.5, after its independent review found the first count short. Of the 69 catalog entries a real run loads or saves that are not plain files, 22 go to the network with nothing that remembers the run before: `core_cf_graph_raw`, which holds a copy in memory for an hour and loads 11 times in a run (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/core_sources.py:937`), `core_repodata_raw`, loaded three times (`:755`), the two channeldata entries (`:803`), `core_feedstock_outputs_raw` (`:711`), `pypi_simple_index_raw`, loaded twice (`:1035`), `pypi_cross_channel_repodata_raw` (`:1179`), `pypi_clickhouse_downloads_raw` (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/clickhouse_downloads.py:275`), the three vulnerability feeds (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/vulnerability_feeds.py:342`), `pypi_parselmouth_mapping_raw`, `pypi_endoflife_raw` and `seed_spdx_upstream_list_raw` (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/json_sources.py:158`), the six migration entries (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/migration_status.py:194`, `:328`), and the two Basilisk advisory entries, whose requests are always forced (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/vulnerability/nodes.py:667`, `:676`) and which sent nothing in the three real runs for want of a credential. Together the 22 took 120, 128 and 123 seconds in those runs. Seven keys of `params:ttls` name a raw source or a store and are read by no code: `core_cf_graph_raw` (`src/shared/packages/pyforge-atlas/conf/base/parameters.yml:28`), `pypi_conda_map_store` (`:36`), `pypi_endoflife_raw` (`:37`), the three feeds (`:50`, `:53`, `:54`) and `vulnerability_osv_offline_store` (`:55`). Each carries a `future_consumer` note that names the Story which was to gate the fetch; the hook hands a TTL to incremental datasets alone (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/hooks.py:124`). One of the 22 must stay as it is: the serials of the simple index decide which PyPI projects are asked again (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:1576`). Not fixed in the Story: which source gets a gate, and of what kind, is a design the operator rules on. Severity low: about two minutes of a run of 82 to 93, and a source fetched on every run is as fresh as it can be.
  location: src/shared/packages/pyforge-atlas/conf/base/parameters.yml:28
  origin: spec-deferred d265fadb020c — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-24 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open

### DW-atlas-2-5-5: Each run of the weekly workflow spends its whole failure budget on GitLab: the host answers 429 to requests that carry no credential, 45 to 63 of 412 identifiers finish, and the run waits six to seven minutes.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-wave-a-nebi-scaffold-catalog/tickets/spike-what-each-run-fetches-again-and-where-a-ttl-gate-can-stand-result.md`
  summary: Each run of the weekly workflow spends its whole failure budget on GitLab: the host answers 429 to requests that carry no credential, 45 to 63 of 412 identifiers finish, and the run waits six to seven minutes.
  evidence: 2026-12-24. Measured while building atlas Story 2.5, from the logs of the three real runs. Each says `gitlab: asking for 412 identifier(s)` and then `gitlab unavailable this run: HTTP 429; 361 s spent on failed requests (budget 300 s); finished 63 of 412; the host said RateLimit-Name=unauthenticated_traffic_per_ip ... Retry-After=3600` (45 of 412 in the first run). The store's save took 380, 412 and 388 seconds. The budget is 300 seconds of failures for a host in a run (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/rate_limit.py:211`). A stopped store is marked stale and is asked again on the next run whatever its age (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/vcs_sources.py:810`), the longest unasked identifiers first (`:549`), so with a store kept between runs each run would move on by some fifty identifiers; with none kept, each asks the same ones. No TTL gate changes this. Not fixed in the Story: a credential for the host is the operator's, and stopping at the first 429 whose `Retry-After` is longer than the budget is a change of the refresh. Severity low: six to seven minutes of a run, and the rows not reached keep their last-good values only where a store is kept.
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/vcs_sources.py:810
  origin: spec-deferred 474aa25bfe49 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-24 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open

### DW-atlas-35-6: The GitHub store is not asked again after a partly failed refresh until its cadence passes, while the stores of the hosts and of the registries are asked on the next run.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-vcs-and-registry-fetches-cover-the-full-universe/tickets/story-the-github-store-keeps-its-stale-marker-on-a-run-that-is-not-result.md`
  summary: The GitHub store is not asked again after a partly failed refresh until its cadence passes, while the stores of the hosts and of the registries are asked on the next run.
  evidence: 2026-12-24. The half of `DW-atlas-2-5-2` that atlas Story 35.6 left on purpose. The Story keeps the store's stale marker on a run that is not due (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:1120`); the run still fetches nothing, so the rows a refresh could not read wait up to 604800 seconds, now marked. Story 50.1 made a stale store due whatever its age for the hosts and the registries (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/vcs_sources.py:810`, `:928`). The same condition here would send every request of the universe again, on the operator's token, after any partly failed run, since a refresh asks for all its repositories and not only for the failed ones. Asking only the rows that were not read would need the store to say which they are, and it does not: a repository a stop left unsent is skipped and keeps its old row with no error (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:919`, `:959`), so a rule on `last_error` would miss all of them. Not done in the Story: the operator asked for the marker and no other gate. Severity low: the fetch runs only with the credentialed switch set, and the store now says that some rows were not read.
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:1120
  origin: spec-deferred 980c02e5273a — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-24 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open

### DW-atlas-35-6-2: The Basilisk package store loses its stale marker on a run that is not due, so a partial catalog written when no last-good copy existed reads as complete from the next run on.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-vcs-and-registry-fetches-cover-the-full-universe/tickets/story-the-github-store-keeps-its-stale-marker-on-a-run-that-is-not-result.md`
  summary: The Basilisk package store loses its stale marker on a run that is not due, so a partial catalog written when no last-good copy existed reads as complete from the next run on.
  evidence: 2026-12-24. Found while building atlas Story 35.6, by the same probe, with no network. A walk that stops part way with no last-good store on disk writes the partial catalog and marks it stale (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/basilisk.py:933`). The next run inside the cadence clears the marker in the inherited save (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/refresh.py:347`, `:349`) and fetches nothing: after the partial write `is_stale()` is `True`, after one more `save` it is `False`. That line serves every `ExternalRefreshDataset`; for a store whose failed refresh writes nothing it does no harm, since such a store stays due. Not fixed in the Story: the operator said no other gate. Severity low: it needs a walk cut short on a run with no last-good copy, which is every run of the weekly workflow today (`DW-atlas-2-5`), but there no later run sees that store.
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/refresh.py:349
  origin: spec-deferred 56c20e84a18c — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-24 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-25 — fixed: atlas Story 36.4. While the store holds a partial catalog, `BasiliskPackagesDataset.save` keeps that reason first in the marker (src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/basilisk.py:944): a run that is not due leaves it in place, and a run that wrote nothing is named after it (:954), so only a refresh that writes the store removes it. A walk that stops short over a whole catalog says `last-good kept` (:760), and its marker is cleared as before. Test nodes `tests/unit/datasets/test_basilisk.py::test_a_run_inside_the_cadence_keeps_the_marker_of_a_partial_walk`, `tests/unit/datasets/test_basilisk.py::test_a_run_that_writes_nothing_keeps_the_partial_reason_first`, `tests/unit/datasets/test_basilisk.py::test_a_whole_store_is_not_held_partial_by_a_walk_it_outlived` and `tests/unit/datasets/test_basilisk.py::test_a_partial_store_is_walked_again_when_the_requests_cadence_has_passed`.
  verified: 2026-12-25 — fixed, and read again after atlas Story 10.9 moved the file: the three lines above are now src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/basilisk.py:941, :951 and :757. That Story changed the Basilisk advisory and detail stores, not this one.

### DW-atlas-35-6-3: A single failed read of a GitHub, host or registry store marks it "store unreadable", a later good read does not clear that, and since atlas Story 35.6 the GitHub store keeps the marker until its next refresh.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-vcs-and-registry-fetches-cover-the-full-universe/tickets/story-the-github-store-keeps-its-stale-marker-on-a-run-that-is-not-result.md`
  summary: A single failed read of a GitHub, host or registry store marks it "store unreadable", a later good read does not clear that, and since atlas Story 35.6 the GitHub store keeps the marker until its next refresh.
  evidence: 2026-12-24. Found by the independent review of atlas Story 35.6 and run again by the author, with no network: a clean store, one failed read (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/refresh.py:950`), then good reads. The marker stays. Before the Story the next run that was not due cleared it; now it stays until a refresh writes the store (`:987`), up to 604800 seconds. The hosts' and the registries' stores are asked again on the next run, so theirs goes with that. Not fixed in the Story: the operator asked for the marker to be kept and for no other gate. Clearing a "store unreadable" marker on a good read would settle it. Severity low: it needs a read that fails once, and it errs towards calling good data stale.
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/refresh.py:950
  origin: spec-deferred f8a6a6508f0c — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-24 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-25 — fixed: atlas Story 10.8, since the read tools show these markers now. A marker a degraded read wrote says so (src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/refresh.py:214), and a good read removes it (:217, :304, :970), in every store of the two refresh families and not only the GitHub, host and registry stores. What a refresh said stays until a refresh answers it. Test node `tests/unit/orchestration/test_no_stale_marker_is_hidden.py::test_a_good_read_of_a_refresh_store_removes_what_a_degraded_read_said_and_nothing_else`, which walks atlas's own catalog; on the code as it stood 28 stores failed it.
  verified: 2026-12-25 — fixed; the lines moved by six with the credential rule of the same Story: src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/refresh.py:220, :223, :310 and :976.

### DW-atlas-35-6-4: Two kinds of partly failed GitHub refresh leave no stale marker, so there is none to keep: an error GitHub gives one upstream repository, and a flag-off refresh in which only some repositories fail.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-vcs-and-registry-fetches-cover-the-full-universe/tickets/story-the-github-store-keeps-its-stale-marker-on-a-run-that-is-not-result.md`
  summary: Two kinds of partly failed GitHub refresh leave no stale marker, so there is none to keep: an error GitHub gives one upstream repository, and a flag-off refresh in which only some repositories fail.
  evidence: 2026-12-24. Found by the independent review of atlas Story 35.6 and run again by the author, with no network. One: a `FORBIDDEN` for one repository in a batch that was answered writes that row with no version and leaves no marker. Only a whole failed batch counts as failed for the upstream versions (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:938`), so the last-good version is not carried over either, though the method's docstring says it is; the feedstock rows do count such an error (`:991`). Two: with the flag off a partly failed refresh is marked only when it was stopped (`:736`, `:737`), and its write clears a marker an earlier refresh left. Older than the Story. Severity low: the fetch needs a credential, and a lost version comes back with the next good refresh.
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:938
  origin: spec-deferred 3b669aef9758 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-24 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-25 — fixed: atlas Story 10.9. An upstream repository GitHub refuses inside a batch it answered, or whose releases it refuses, keeps its last-good version and marks the store (src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:1065, :983). One rule serves the upstream versions, the feedstocks and the fetch with the flag off: a row whose error says the run could not read it (:118) takes its last-good values wherever GitHub gave nothing (:1110), so a refused field keeps its old value beside the new ones (:1031, :753). With the flag off, the store is marked with how many repositories failed and the first cause, never an exception's text (:776), and of two repositories with one name the one that was read is kept (:780). An error that names no repository counts where the answer left a null, at any depth (:194), a store written before the kinds carries its values too (:1099), a write that failed stays named (:793), and the marker counts repositories, not packages (:1083). A repository that is gone, or that has no tags, is no failure, as before. Test nodes `tests/unit/datasets/test_github_versions_health.py::test_an_upstream_repository_github_refuses_keeps_its_version_and_marks_the_store`, `tests/unit/datasets/test_github_versions_health.py::test_a_refused_repository_is_counted_once_however_many_packages_name_it`, `tests/unit/datasets/test_github_versions_health.py::test_when_every_repository_is_refused_the_store_is_kept_and_no_batch_is_blamed`, `tests/unit/datasets/test_github_versions_health.py::test_a_feedstocks_refused_field_keeps_its_last_good_value_beside_the_new_ones`, `tests/unit/datasets/test_github_versions_health.py::test_an_error_that_names_none_counts_for_a_null_deep_in_the_answer`, `tests/unit/datasets/test_github_versions_health.py::test_with_the_flag_off_a_refused_repository_keeps_its_values_and_marks_the_store`, `tests/unit/datasets/test_github_versions_health.py::test_with_the_flag_off_a_batch_that_failed_marks_the_store_without_the_errors_text`, `tests/unit/datasets/test_github_versions_health.py::test_with_the_flag_off_a_refused_repository_leaves_its_namesakes_values_alone`, `tests/unit/datasets/test_github_versions_health.py::test_with_the_flag_off_a_store_from_before_the_kinds_keeps_a_refused_repositorys_values`, `tests/unit/datasets/test_github_versions_health.py::test_with_the_flag_off_a_field_refused_everywhere_holds_back_no_other_value`, `tests/unit/datasets/test_github_versions_health.py::test_with_the_flag_off_a_batch_answered_without_data_keeps_its_values`; on the code as it stood each is red in at least one case.

### DW-atlas-35-6-5: The MCP read face reports the GitHub store as a live fetch of this moment and never shows its stale marker.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-vcs-and-registry-fetches-cover-the-full-universe/tickets/story-the-github-store-keeps-its-stale-marker-on-a-run-that-is-not-result.md`
  summary: The MCP read face reports the GitHub store as a live fetch of this moment and never shows its stale marker.
  evidence: 2026-12-24. Found by the independent review of atlas Story 35.6 and run again by the author, with no network: on a store marked stale `resolve_for_catalog_dataset` returns `live-fetch` and no reason. The store is not among the classes whose marker is read (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/provenance.py:272`), and it holds an inner API dataset, so it falls to the branch that stamps a live fetch (`:310`, `:315`), though its `load()` only reads the file. The catalog index does show the marker. Older than the Story. The host and registry stores were not tried. Severity medium: a reader of the MCP face is told week-old or partly read rows are current.
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/provenance.py:310
  origin: spec-deferred 4a49b8b74089 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-12-24 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-24 — fixed: atlas Story 10.7. The store says that a read of it is no fetch and where its file is (src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/refresh.py:991), and the read face takes it among the stores it dates by their copy (src/shared/packages/pyforge-atlas/src/pyforge/atlas/provenance.py:284): `read_dataset` gives the file's own time and `stale: <the marker's reason>`. The PyPI JSON store, which made the same false claim, is corrected with it. Test nodes `tests/unit/mcp/test_read_surface.py::test_read_dataset_gives_a_refresh_stores_own_age_and_its_stale_marker` and `tests/unit/mcp/test_read_surface.py::test_read_dataset_of_a_clean_refresh_store_is_dated_by_its_file`, red on the code as it stood. After the Story's review the ten host and registry entries are left out, as they were: their file's time can be newer than every row (`DW-atlas-10-7`).

### DW-atlas-10-7: The MCP read tools still give no age and no stale marker for 42 catalog entries that keep one, the GitLab, Codeberg and registry stores among them, and still call the read of an Anaconda downloads entry that fetches nothing a live fetch.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-post-audit-remediation-round-3-findings/tickets/story-the-read-tools-date-a-refresh-store-by-its-file-and-show-its-result.md`
  summary: The MCP read tools still give no age and no stale marker for 42 catalog entries that keep one, the GitLab, Codeberg and registry stores among them, and still call the read of an Anaconda downloads entry that fetches nothing a live fetch.
  evidence: 2026-12-24. Measured while building atlas Story 10.7 and by its independent review, by reading each entry through the read face with no network. All 42 answer `unavailable`, "no provenance available for dataset type ..." (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/provenance.py:329`), which is an honest gap and not a false claim. Ten are the GitLab, Codeberg and registry stores. Their file's time cannot be given as it stands: a run its failure budget stopped rewrites the file with last-good rows, only to record what it asked (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/vcs_sources.py:583`), so after an outage the file is dated today though no row is. The review showed it with a fetcher that always fails. Keeping the file's time on such a run, or giving the marker with no time, would settle it. Sixteen are the stores whose class derives from `ExternalRefreshDataset`: the vulnerability and OSV stores, the five OS indexes, the Basilisk package list, trending, `pypi_conda_map_store` and six discovery and identity stores. Sixteen more keep a marker of their own: the two Basilisk advisory entries, `vulnerability_rollup_snapshots`, the six migration entries, three tables that degrade to empty (`core_feedstock_attribution`, `identity_packages_primary`, `vcs_migration_categories`), three tracked seeds (`discovery_curated_groups_seed`, `seed_cwe_categories`, `seed_spdx_schema`) and `repo_dependency_history`. The count is of the classes of atlas's own catalog that can write a marker. And `core_anaconda_downloads_raw`, whose `load()` returns an empty frame and opens no connection (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:398`), answers `live-fetch` with zero rows, since it holds an HTTP dataset inside (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/provenance.py:318`). Not fixed in the Story: the operator asked for the GitHub store. Severity low: the gap says it is one, and the empty entry holds no row to misread.
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/provenance.py:329
  origin: spec-deferred 61d88c82cddb — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-24 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-25 — fixed: atlas Story 10.8. The read tools add `stale: <reason>` for every entry that keeps a marker, with no time (src/shared/packages/pyforge-atlas/src/pyforge/atlas/provenance.py:333), and an entry whose read fetches nothing is no `live-fetch` (src/shared/packages/pyforge-atlas/src/pyforge/atlas/provenance.py:321). No marker is written or read with the user and password of a URL it quotes (src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/refresh.py:208). The table, seed and history classes give their marker (src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/degraded_json.py:46, src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/degrading_parquet.py:62, src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/dependency_history.py:692), and a good read of a table or a seed removes it (degraded_json.py:53, degrading_parquet.py:69). Test nodes `tests/unit/orchestration/test_no_stale_marker_is_hidden.py::test_no_entry_of_the_catalog_hides_the_marker_it_keeps`, `tests/unit/mcp/test_read_surface.py::test_read_dataset_of_an_entry_that_fetches_nothing_is_no_live_fetch`, `tests/unit/mcp/test_read_surface.py::test_read_dataset_never_dates_a_host_or_registry_store_by_its_file`, `tests/unit/datasets/test_story_27_2_degraded_datasets.py::test_a_degraded_read_leaves_a_marker_and_the_next_good_read_removes_it`, `tests/unit/datasets/test_refresh_assets.py::test_a_marker_never_holds_the_user_and_password_of_a_url` and `tests/unit/datasets/test_dependency_history.py::test_the_marker_a_degraded_repository_leaves_is_readable`, each red on the code as it stood; and `tests/unit/datasets/test_story_27_2_degraded_datasets.py::test_a_good_read_with_no_marker_deletes_nothing`, red on this Story's first fix.

### DW-atlas-2-6: An incremental dataset stamps each row with the time it was saved and not the time its source was fetched, so its staleness verdict tells a reader nothing about the age of the data, and thirteen TTL values in `params:ttls` inform nobody.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-wave-a-nebi-scaffold-catalog/tickets/story-the-ttl-contract-says-where-the-gate-before-a-fetch-stands-result.md`
  summary: An incremental dataset stamps each row with the time it was saved and not the time its source was fetched, so its staleness verdict tells a reader nothing about the age of the data, and thirteen TTL values in `params:ttls` inform nobody.
  evidence: 2026-12-25. What is left of `DW-atlas-2-4` after the contract was reworded (atlas Story 2.6). `IncrementalParquetDataset.save` stamps every row that comes with no fetch time (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/incremental_parquet.py:249`, `:250`), and none of the thirteen nodes that write one hands it a time (measured by Story 2.5), so rows read fresh after any run, whatever their source fetched. The contract now says so (`_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/catalog-contract.md:327`). Sixteen of the 36 TTL values are read as the cadence of a source store; seven more name sources and stores whose value no code reads (`DW-atlas-2-5-4`), and thirteen name incremental datasets and are read by the hook alone. Two ways to make them mean something, neither chosen: pass each source's fetch time through, so that the verdict is a reader's measure of age; or hand the thirteen values to the source stores as cadences. Not done in the Story: the operator chose the wording and no code. Severity low: nothing reads the verdict, and the contract no longer says that something does.
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/incremental_parquet.py:250
  origin: spec-deferred 7c30f7a1751d — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-25 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open

### DW-atlas-10-8: A stale marker that cannot be parsed reads as no marker in the refresh, Basilisk and migration stores, so the read tools do not show it, while a snapshot, table or seed store calls such a marker stale.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-post-audit-remediation-round-3-findings/tickets/story-the-read-tools-give-the-reason-of-every-stale-marker-result.md`
  summary: A stale marker that cannot be parsed reads as no marker in the refresh, Basilisk and migration stores, so the read tools do not show it, while a snapshot, table or seed store calls such a marker stale.
  evidence: 2026-12-25. Found by the independent review of atlas Story 10.8, which put a garbled marker beside the vulnerability and Basilisk package stores and read no `stale:`. Their `staleness()` answers `None` for one (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/refresh.py:315` and the readers like it), and two tests hold that on purpose: `tests/unit/datasets/test_refresh_assets.py::test_staleness_robust_to_malformed_marker` and `tests/unit/datasets/test_vulnerability_feeds.py::test_a_garbled_marker_reads_as_none`. `read_staleness` (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/snapshot_history.py`) says `staleness marker unreadable` instead. The fix is to choose one rule for both and change the other's tests. Not done in the Story: it reverses a rule those tests state. Severity low: the markers are written whole or not at all, so one is garbled only by hand or by a failing disk.
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/refresh.py:315
  origin: spec-deferred e53f5da1bcc5 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-25 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open

### DW-atlas-10-8-2: The Basilisk advisory and migration detail stores keep the marker of a read that found nothing after a later read finds rows, so the read tools show it beside them.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-post-audit-remediation-round-3-findings/tickets/story-the-read-tools-give-the-reason-of-every-stale-marker-result.md`
  summary: The Basilisk advisory and migration detail stores keep the marker of a read that found nothing after a later read finds rows, so the read tools show it beside them.
  evidence: 2026-12-25. Found by the second independent review of atlas Story 10.8 and run by the reviewer, with no network: a store read empty (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/basilisk.py:457` and `:620`, `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/migration_status.py:500`), then filled by hand, then read again gives its row and the marker `not yet populated` or `no detail partitions yet`. The next refresh that writes the store clears it. Story 10.8 has a good read clear such a marker in the two refresh families, the tables and the seeds; these two classes write theirs in their own way and were left. The fix is the same: say in the marker that a read wrote it, and clear it on a read that finds rows. Severity low: it needs a store filled by hand, and it errs towards calling good data stale.
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/basilisk.py:457
  origin: spec-deferred 0be80777309a — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-25 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-25 — fixed: atlas Story 10.9. In the Basilisk advisory and detail stores and in both migration stores, a marker a read wrote says so, and a read that finds the data removes it (src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/basilisk.py:342, src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/migration_status.py:342 and :518). A read replaces what an earlier read said and never what a refresh said (src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/basilisk.py:259, src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/migration_status.py:215), so a good read cannot take a failure away; an offline refresh asked nothing, so its words count as a read's, also in a marker written before the key (src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/refresh.py:228). Rows, a list or a partition that cannot be read are said (src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/basilisk.py:344, src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/migration_status.py:344 and :513). Test nodes `tests/unit/datasets/test_basilisk_population.py::test_a_read_that_finds_the_rows_removes_what_an_earlier_read_said`, `tests/unit/datasets/test_basilisk_population.py::test_a_wired_store_read_with_its_rows_drops_the_pending_marker`, `tests/unit/datasets/test_basilisk_population.py::test_no_read_writes_over_or_removes_what_a_refresh_said`, `tests/unit/datasets/test_basilisk_population.py::test_rows_that_cannot_be_read_are_said_and_not_called_a_refresh_that_never_ran`, `tests/unit/datasets/test_basilisk_population.py::test_a_refresh_with_no_fetcher_does_not_write_over_what_a_refresh_said`, `tests/unit/datasets/test_migration_status.py::test_a_read_that_finds_the_partitions_removes_what_an_earlier_read_said`, `tests/unit/datasets/test_migration_status.py::test_a_wired_category_read_with_its_list_drops_the_pending_marker`, `tests/unit/datasets/test_migration_status.py::test_no_read_of_the_details_writes_over_or_removes_what_a_sweep_said`, `tests/unit/datasets/test_migration_status.py::test_no_read_of_a_category_writes_over_or_removes_what_a_refresh_said`, `tests/unit/datasets/test_migration_status.py::test_a_partition_that_cannot_be_read_is_said_until_it_can`, `tests/unit/datasets/test_migration_status.py::test_an_offline_marker_goes_at_the_next_read_with_the_flag_on`, `tests/unit/datasets/test_migration_status.py::test_an_offline_marker_from_before_the_key_goes_when_the_partitions_are_read`, `tests/unit/datasets/test_migration_status.py::test_an_offline_sweep_does_not_write_over_what_a_sweep_said`, `tests/unit/datasets/test_migration_status.py::test_a_category_read_replaces_what_an_earlier_read_said`, each red on the code as it stood.

### DW-atlas-10-8-3: A good read that clears a marker can delete one a refresh wrote between its look and its delete.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-post-audit-remediation-round-3-findings/tickets/story-the-read-tools-give-the-reason-of-every-stale-marker-result.md`
  summary: A good read that clears a marker can delete one a refresh wrote between its look and its delete.
  evidence: 2026-12-25. Found by the second independent review of atlas Story 10.8, which forced the order of the two steps: `_clear_read_marker` (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/refresh.py:223`) reads the marker, a refresh in another process writes its own, and the delete removes that one. The time between the two steps is very short, and only a marker a read had written opens it. A lock, or a rename before the look, would close it. Severity low: the next refresh that fails marks the store again.
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/refresh.py:223
  origin: spec-deferred 651597c8f9e9 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-25 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open

### DW-atlas-10-9: The GitLab, Codeberg, registry and PyPI JSON stores leave no stale marker when only some of their requests fail, and a host or registry store writes an empty version over the last-good one.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-post-audit-remediation-round-3-findings/tickets/story-three-stores-say-when-they-are-stale-and-only-then-result.md`
  summary: The GitLab, Codeberg, registry and PyPI JSON stores leave no stale marker when only some of their requests fail, and a host or registry store writes an empty version over the last-good one.
  evidence: 2026-12-25. Found while atlas Story 10.9 fixed the same fault in the GitHub store, and run with no network: two packages were fetched well, then fetched again with one failing. The host store (`codeberg`) and the registry store (`npm`) then held no version for that package, its `last_error`, and no marker. Their run marks itself only when the host stopped it (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/vcs_sources.py:588`), and only then is a failed row kept from the store (`:572`). The PyPI JSON store kept the old row and said nothing: it marks only a batch in which every request failed (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:1510`, `:1596`). The fix the GitHub store has would do: carry the last-good values over and name how many failed. Severity low: the failed rows of a host or registry store carry their error, and each store asks again at a later refresh.
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/vcs_sources.py:588
  origin: spec-deferred 0d0c89953990 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-25 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-25 — fixed: atlas Story 10.10. In the GitLab, Codeberg and registry stores, a row the run could not read keeps its last-good version beside its error (src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/vcs_sources.py:625), and a run that finished marks the store with how many repositories or packages failed and the first cause, never an exception's text (:643). Not read means refused, failed, a body that is no JSON or an error object although it came with status 200, or one the store cannot read (:245, :233, :274); one that answers 404 or 410, or that has no version, was read and is no failure. A tag does not stand in for releases the host failed to give (:831). Such a marker does not make the store due before its cadence, and a run that is not due leaves it; a run the host stopped, or a file that cannot be read, is still due at once (:543). The PyPI JSON store marks the projects that failed and are not gone, with the flag on and off (src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:1536, :1532, :1625), counts an answer that is no project as failed (:1274), names a chunk that could not be written (:1622), and with the flag off keeps its marker on a run that is not due (:1647). Test nodes `tests/unit/datasets/test_partly_failed_refreshes.py::test_a_row_that_failed_keeps_its_last_good_version_and_marks_the_store`, `tests/unit/datasets/test_partly_failed_refreshes.py::test_a_row_that_was_read_and_holds_no_version_is_no_failure`, `tests/unit/datasets/test_partly_failed_refreshes.py::test_the_marker_counts_what_was_asked_and_names_the_first_cause`, `tests/unit/datasets/test_partly_failed_refreshes.py::test_a_run_the_host_stopped_keeps_a_refused_rows_version_and_its_own_reason`, `tests/unit/datasets/test_partly_failed_refreshes.py::test_a_tag_does_not_stand_in_for_releases_the_host_failed_to_give`, `tests/unit/datasets/test_partly_failed_refreshes.py::test_a_store_some_requests_failed_for_waits_for_its_cadence_and_keeps_its_marker`, `tests/unit/datasets/test_partly_failed_refreshes.py::test_a_store_a_stopped_or_empty_run_marked_is_still_due_at_once`, `tests/unit/datasets/test_partly_failed_refreshes.py::test_a_project_that_failed_keeps_its_row_and_marks_the_store`, `tests/unit/datasets/test_partly_failed_refreshes.py::test_a_project_pypi_does_not_serve_is_no_failure`, `tests/unit/datasets/test_partly_failed_refreshes.py::test_a_chunk_that_could_not_be_written_stays_named`, `tests/unit/datasets/test_partly_failed_refreshes.py::test_with_the_flag_off_a_run_that_is_not_due_asks_nothing_and_keeps_the_marker`; all but the second, seventh and ninth are red on the code as it stood, and those three hold what must not change.

### DW-atlas-10-10: With the flag off, or under a cap, the PyPI JSON store's stale marker speaks only for the part of the list asked last, so a project that failed is no longer named once the next part answers.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-post-audit-remediation-round-3-findings/tickets/story-the-host-registry-and-pypi-json-stores-keep-what-a-failed-request-did-not-give-result.md`
  summary: With the flag off, or under a cap, the PyPI JSON store's stale marker speaks only for the part of the list asked last, so a project that failed is no longer named once the next part answers.
  evidence: 2026-12-25. Found by the independent review of atlas Story 10.10, and run with no network: with the flag off, a limit of 2 and four projects, the first run fails `a` and marks the store; the second asks `c` and `d`, both answer, and the marker is gone, although `a` was never read. The marker is written from the failures of one run (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:1536`) and each good write clears the one before it. The default limit is 200 projects a run with the flag off, so any longer list shows this. Before Story 10.10 the store said nothing at all in this case. Keeping the failed names beside the store, as `misses.json` keeps the projects PyPI does not serve, would do. Severity low: the project keeps its last-good row and is asked again when its turn comes.
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:1536
  origin: spec-deferred 041d5b5a8ba4 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-25 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-25 — fixed: atlas Story 10.11. The PyPI JSON store keeps, in `failed.json` beside its rows, each project whose last request failed or whose answer could not be written, with its cause (a status, a type or fixed words, never an exception's text), until the store holds an answer for it or PyPI says it does not serve it (src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:301, :308). The names are kept after the batch with the flag off (:1567), in an outage too (:1553), and after each chunk with the flag on (:1648), where the marker is written with them (:1650). The marker counts the named projects that are still candidates, whichever run they failed in (:1572, :1575), unless nothing answered, a write failed or the limit is 0, which it says instead; a run with nothing to ask writes or removes it by the same names (:1613). What is asked, and when, does not change. Test nodes `tests/unit/datasets/test_partly_failed_refreshes.py::test_a_failed_project_stays_named_while_the_rotation_asks_the_others`, `tests/unit/datasets/test_partly_failed_refreshes.py::test_a_failed_project_a_limit_leaves_out_stays_named`, `tests/unit/datasets/test_partly_failed_refreshes.py::test_the_marker_counts_the_failures_of_every_run`, `tests/unit/datasets/test_partly_failed_refreshes.py::test_a_failed_project_is_named_only_while_the_mapping_names_it`, `tests/unit/datasets/test_partly_failed_refreshes.py::test_a_run_with_nothing_to_ask_keeps_the_name_the_serials_leave_out`, `tests/unit/datasets/test_partly_failed_refreshes.py::test_a_run_with_nothing_to_ask_ends_a_marker_no_project_stands_behind`, `tests/unit/datasets/test_partly_failed_refreshes.py::test_a_project_whose_answer_was_not_written_is_named_after_the_next_good_write`, `tests/unit/datasets/test_partly_failed_refreshes.py::test_an_outage_leaves_its_projects_named_until_each_is_read`, `tests/unit/datasets/test_partly_failed_refreshes.py::test_a_run_that_broke_off_leaves_what_had_failed_named`, `tests/unit/datasets/test_partly_failed_refreshes.py::test_a_failed_project_pypi_no_longer_serves_is_named_no_more`; all but the last are red on the code as it stood, and the last holds what must not change.
