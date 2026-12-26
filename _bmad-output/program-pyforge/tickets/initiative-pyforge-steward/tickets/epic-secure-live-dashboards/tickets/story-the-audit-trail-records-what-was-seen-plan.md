---
title: 'The audit trail records what was seen (Epic 9 Story 9.3, pyforge-steward)'
type: feature
ticket: 3
created: '2026-08-12'
status: done
baseline_revision: '1fe009f09986195db1b1c9692d14735217f67933'
final_revision: '9e8564fbf9fc685dee41412dc2b29b835352470c'
review_loop_iteration: 0
followup_review_recommended: true
context:
  - '{project-root}/_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/architecture-pyforge-steward-2026-07-25/architecture-pyforge-steward-2026-07-25.md'
warnings: ['oversized']
---

<intent-contract>

## Intent

**Problem:** STEWRD-CAP-112 requires every data load, filter, navigation, and export to write a durable, role-isolated audit record naming who saw how many rows of what; today `pyforge.steward.dashboard` has no store for it at all, and two Story 9.1 deferrals (verbatim, un-normalized identity/role values; an sld:AD-13 scaffold shipped early with no real model to prove it) explicitly name this story as their first consumer.

**Approach:** Add `AuditEntry` — this package's first Django model with migrations — plus a small `audit.py` write/read/retention API: `record_audit_entry` (the STEWRD-CAP-112 primitive), `query_audit_entries` (which itself audits its own read, per AD-7), and `purge_expired_entries`, which takes a required `AuditRetention` declaration (new in `declarations.py`, mirroring `AccessDeclaration`'s style) with no default — AD-7's "refused rather than run unbounded," enforced by signature the same way AD-6 enforces filter-then-search.

## Boundaries & Constraints

**Always:**
- `record_audit_entry` requires a non-blank `actor`; blank/`None` raises `ValueError` — STEWRD-CAP-112's "who saw" must never be unanswerable by construction. `role` may legitimately be `None` (Story 9.1's "no role established" scope state) and is stored as `NULL`, never coerced to `""`. `target` (the "of what") is optional — a caller with nothing more specific than the action itself may omit it — and defaults to `""`, never `None`.
- `actor`/`role`/`target` are stored **verbatim** — no trim, case-fold, or Unicode normalization. The trail's job is recording what was actually presented; normalizing would substitute this pattern's own reinterpretation for what was seen. This is the identity-model decision Story 9.1's review pass 3 deferred here.
- Each of `actor`/`role`/`target` is length-capped and validated **in Python before any DB write**, not left to the column type: SQLite (dev) does not enforce `VARCHAR(n)`, PostgreSQL (deployment) does — relying on the backend would make the boundary hold in production and silently not in development, the inverse of sld:AD-14's intent.
- `purge_expired_entries(retention: AuditRetention, ...)` has no default for `retention` and no module-level fallback constant — there is no call path that expires entries without one.
- `query_audit_entries` calls `record_audit_entry(..., action=AuditAction.AUDIT_READ)` for its own invocation — reading the trail is itself a recorded act (AD-7).
- `models.py`, `migrations/*`, and `audit.py` require Django, same tier as `apps.py`/`cache.py`. The new `AuditRetention` in `declarations.py` stays import-free of `django`/`channels`, consistent with its two existing dataclasses.

**Block If:**
- If `django.setup()` + `call_command("migrate")` against an in-memory SQLite `DATABASES` cannot produce a working `AuditEntry` table inside a plain pytest process (no `pytest-django` installed) — HALT and report.

**Never:**
- Wire `record_audit_entry` into `navigation.py`, `filtering.py`, `views.py`, or an export endpoint — none of those files exist in this worktree (Stories 9.2/9.4 are in-flight in sibling worktrees of this same bmad-loop run). This story ships only the primitive their call sites will use once merged.
- Ship a Channels consumer or any per-message/WebSocket handling — sld:AD-11/sld:AD-12's per-message re-resolution and closing-on-unresolvable-identity belong to whichever story ships the first persistent-connection consumer, matching this epic's established pattern of deferring consumer-side concerns to their first real caller.
- Prove sld:AD-14's PostgreSQL contention claim — no PostgreSQL CI service exists in this repo's pixi environments yet. Tests validate against SQLite only; the contention proof is a new deferred-work entry, not attempted here.
- Wire retention verification into `steward deploy` — that surface is Story 9.5's, per the identical precedent DW-FU-9-4-5 already set for export-gating verification.
- Reconcile DW-FU-9-2-3 (the whitespace-role inconsistency between `filter_by_role` and `build_navigation`) — both live in files absent from this worktree.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| Normal write | `actor="alice"`, `role="east"`, `action=LOAD`, `row_count=42` | one `AuditEntry` row with those fields + `occurred_at` | No error expected |
| Write with no role | `actor="alice"`, `role=None`, `action=NAVIGATE`, `row_count=0` | row created with `role` NULL | No error expected |
| Blank actor | `actor=""` | — | `ValueError` naming `actor` as blank |
| Actor exceeding the length cap | `actor="x" * 300` | — | `ValueError` naming the field and the cap; no row written |
| Negative row count | `row_count=-1` | — | `ValueError` (not left to the DB) |
| Read the trail | 3 prior entries; `query_audit_entries(reader_actor="bob", reader_role="auditor")` | returns the 3 rows **and** writes a 4th entry, `action=AUDIT_READ` | No error expected |
| Purge with a declared retention | entries older/newer than the cutoff; `AuditRetention(days=30)` | only entries older than the cutoff are deleted; return value equals the deleted count | No error expected |
| Purge called with no retention | caller omits the argument | — | `TypeError` from Python itself — proves the refusal is a signature property, not a skippable runtime check |
| Retention declared non-positive | `AuditRetention(days=0)` or `days=-5` | — | `ValueError` naming the invalid value |

</intent-contract>

## Code Map

- `src/shared/packages/pyforge-steward/src/pyforge/steward/dashboard/declarations.py` -- MODIFY: add `AuditRetention` frozen dataclass (`days: int`, construction-validated positive), mirroring `AccessDeclaration`'s validation style -- AD-7's declaration half
- `src/shared/packages/pyforge-steward/src/pyforge/steward/dashboard/models.py` -- NEW: `AuditAction(models.TextChoices)` (`load`/`filter`/`navigate`/`export`/`audit_read`) + `AuditEntry` model (`actor`, `role` nullable, `action`, `target`, `row_count`, `occurred_at`) -- STEWRD-CAP-112's durable store
- `src/shared/packages/pyforge-steward/src/pyforge/steward/dashboard/migrations/__init__.py` -- NEW: package marker
- `src/shared/packages/pyforge-steward/src/pyforge/steward/dashboard/migrations/0001_initial.py` -- NEW: initial migration for `AuditEntry`
- `src/shared/packages/pyforge-steward/src/pyforge/steward/dashboard/audit.py` -- NEW: `record_audit_entry`, `query_audit_entries`, `purge_expired_entries` -- STEWRD-CAP-112's write/read/retention API
- `src/shared/packages/pyforge-steward/tests/unit/test_dashboard_declarations.py` -- MODIFY: add `AuditRetention` construction-validation cases
- `src/shared/packages/pyforge-steward/tests/unit/test_dashboard_audit.py` -- NEW: real `django.setup()` + migrate against in-memory SQLite; exercises every I/O-matrix row and proves app-registry + migration loadability (closes the proof-strength gap named in the deferred-work ledger against `test_dashboard_appconfig_is_ad13_compliant`)

## Tasks & Acceptance

**Execution:**
- [x] `dashboard/declarations.py` -- add `AuditRetention` -- AD-7's no-default retention declaration
- [x] `dashboard/models.py` -- add `AuditAction` + `AuditEntry` -- STEWRD-CAP-112's store
- [x] `dashboard/migrations/0001_initial.py` -- generate/hand-write the initial migration
- [x] `dashboard/audit.py` -- implement `record_audit_entry`, `query_audit_entries`, `purge_expired_entries`
- [x] `tests/unit/test_dashboard_declarations.py` -- cover `AuditRetention`'s valid/invalid construction cases
- [x] `tests/unit/test_dashboard_audit.py` -- cover every I/O-matrix row against a real migrated SQLite DB

**Acceptance Criteria:**
- Given this story's migration, when the full test suite runs, then `pyforge.steward.dashboard` registers in Django's app registry and the migration applies with no error against SQLite.
- Given `pyforge-steward` installed without the `[dashboard]` extra, when the base package runs, then `models.py`/`migrations/`/`audit.py` are never imported and `steward --version` still succeeds unchanged.
- Given any call to `record_audit_entry`, when it returns without raising, then exactly one durable `AuditEntry` row exists carrying the actor, role, action, and row count passed in — never fewer, never a merged/deduplicated write.
- Given `purge_expired_entries` is inspected, when its signature is read, then no default value or module constant supplies a retention policy — AD-7's refusal is a property of the API, not a documented convention.

## Spec Change Log

## Review Triage Log

### 2026-08-12 — Review pass
- intent_gap: 0
- bad_spec: 0
- patch: 10 (high 0, medium 6, low 4)
- defer: 2 (high 0, medium 0, low 2)
- reject: 1 (high 0, medium 0, low 1)
- addressed_findings:
  - `medium` `patch` `record_audit_entry`'s `action` parameter had zero validation despite `AuditEntry.action` being modeled as a closed `AuditAction` enum — Django's `choices=` is enforced only by `full_clean()`, which `.objects.create()` never calls, so an arbitrary string would have been written straight into a column every future reader assumes is a closed vocabulary. Fixed by rejecting any `action not in AuditAction.values`.
  - `medium` `patch` `query_audit_entries` returned rows in unspecified DB order (no `Meta.ordering`, no `.order_by()`) — SQLite's incidental rowid order made the tests look deterministic, but PostgreSQL (the declared production engine, sld:AD-14) gives no such guarantee. Fixed by adding `AuditEntry.Meta.ordering = ["-occurred_at"]`, which Django applies to any queryset (including this one) that doesn't specify its own order; the migration was regenerated to match (still `0001_initial.py`, nothing had shipped).
  - `medium` `patch` `AuditRetention.days` had no upper bound, so a value past `datetime.timedelta`'s own ceiling constructed cleanly and only failed later, inside `purge_expired_entries`, with a bare unhandled `OverflowError`. Fixed by rejecting `days > timedelta.max.days` at construction time with this module's own named error.
  - `medium` `patch` `record_audit_entry`'s `occurred_at` and `purge_expired_entries`'s `now` accepted naive datetimes with no validation; under this suite's `USE_TZ=True` that degrades to a Django `RuntimeWarning` and a silently UTC-offset-shifted timestamp rather than a rejection. Fixed by rejecting a naive/aware mismatch against `timezone.now()`'s own awareness in both functions.
  - `medium` `patch` `record_audit_entry`'s `row_count` accepted `bool` (a `True < 0`/`False < 0` check both pass, since `bool` is an `int` subclass) — the exact coercion class this same diff already guards against for `AuditRetention.days`. Fixed by rejecting `isinstance(row_count, bool)` explicitly, mirroring the existing `AuditRetention`/`cache.py` precedent.
  - `medium` `patch` `record_audit_entry`'s `row_count` had no upper bound, so a value past `PositiveIntegerField`'s PostgreSQL ceiling (2,147,483,647) would succeed on SQLite and fail on PostgreSQL — the same dev/prod asymmetry this module's own docstring already calls out for the string fields. Fixed by rejecting values above that ceiling.
  - `low` `patch` `test_dashboard_audit.py`'s comment claimed its Django-settings configuration was "a strict SUPERSET that satisfies both files regardless of which one wins the race" against `test_dashboard_cache.py`, but `test_dashboard_cache.py`'s own `settings.configure()` only ever set `CACHES`, never `INSTALLED_APPS`/`DATABASES` — so the claim was false in the untested direction (today harmless only because alphabetical collection order always lets `audit` win first). First fix attempt (extending `test_dashboard_cache.py`'s `settings.configure()` to a matching superset) was verified insufficient by execution: it left `django.setup()`/`migrate` gated behind the same `if not settings.configured` guard, so when `test_dashboard_cache.py` wins the race those calls are skipped entirely and every `AuditEntry` query in `test_dashboard_audit.py` fails (`AppRegistryNotReady`/`no such table`) — reproduced directly by importing the two test modules in reverse order and confirming the crash, then confirming the real fix closes it. Final fix: `test_dashboard_cache.py`'s settings now match `test_dashboard_audit.py`'s superset, AND `django.setup()`/`migrate` in `test_dashboard_audit.py` run unconditionally (both are idempotent) rather than only inside the `settings.configure()` guard. Verified in both directions by execution, including an explicit reverse-order import test and a real `record_audit_entry` ORM write succeeding after `test_dashboard_cache` loads first.
  - `low` `patch` `record_audit_entry`'s `actor`/`role` blank checks conflated "wrong type" and "blank" into one `ValueError`, unlike the adjacent, structurally identical `target` check which correctly raises `TypeError` for a non-string. Split into `TypeError` for wrong type, `ValueError` for blank, for both parameters.
  - `low` `patch` No test pinned the deliberate `occurred_at__lt=cutoff` (strict less-than) boundary behavior — a row exactly at the retention cutoff surviving one more cycle was implicit in the code but unasserted. Added a test.
  - `low` `patch` `AuditEntry.actor` had no DB index despite `query_audit_entries` being exercised filtering by it against a trail expected to accumulate unboundedly between purges (only `occurred_at` was indexed). Added `db_index=True` to `actor`; migration regenerated to match.
  - `defer` sld:AD-14's PostgreSQL contention proof is not delivered for the new audit store — logged as `DW-FU-9-3` (no PostgreSQL CI service exists in this repo yet; the spec's own Boundaries already scoped this out and named the plan to log it here).
  - `defer` `query_audit_entries` does not filter its results by the reader's role, so AD-7's "the trail is itself role-isolated data" is only half-implemented (the "reading is a recorded act" half, not the row-isolation half) — logged as `DW-FU-9-3-2` (depends on Story 9.2's `filtering.py`, absent from this worktree, and no current Epic 9 story obviously owns retrofitting it).
  - `reject` `query_audit_entries`'s open `**filters` surface (no field allowlist) — intended flexibility per this story's own design, not a defect; no spec requirement was violated.

### 2026-08-12 — Review pass (follow-up)
- intent_gap: 0
- bad_spec: 0
- patch: 13 (high 0, medium 4, low 9)
- defer: 4 (high 0, medium 1, low 3)
- reject: 2 (high 0, medium 1, low 1)
- addressed_findings:
  - `medium` `patch` `AuditRetention`'s upper bound — added in pass 1 specifically to replace a bare `OverflowError` with a named error — was set at the wrong ceiling and did not do that. It capped `days` at `timedelta.max.days` (999,999,999), but the operation that overflows is `now - timedelta(days=...)`, bounded by the **datetime** range, not the timedelta range. Reproduced by execution: `purge_expired_entries(AuditRetention(days=timedelta.max.days))` raised verbatim the `OverflowError: date value out of range` the guard's own comment claimed was "caught here instead." Fixed with a two-part bound: `declarations.py` now rejects anything above `(datetime.max - datetime.min).days` (3,652,058 — time-independent, the widest gap any two representable datetimes can have, so it can never itself be wrong), and `purge_expired_entries` catches the residual band that only a *specific* `now` cannot span, raising this module's own named error at the point of computation. A construction-time check alone cannot close this: it has no `now` to measure against.
  - `medium` `patch` `AuditEntry.Meta.ordering = ["-occurred_at"]` — added in pass 1 to make read order deterministic — had no tiebreaker, so it wasn't. Reproduced on SQLite, no PostgreSQL required: six rows sharing one `occurred_at` came back in insertion order from `.filter(actor=…)` (which can use the `actor` index) and reverse insertion order from `.all()` (which cannot), so `query_audit_entries()` and `query_audit_entries(actor=…)` returned the same rows in opposite orders. Ties are not exotic here — `record_audit_entry` accepts an explicit `occurred_at`, so any caller stamping a batch creates them. Fixed with `["-occurred_at", "-id"]`; migration regenerated to match (still `0001_initial.py`, nothing has shipped).
  - `medium` `patch` `query_audit_entries` executed its `SELECT` **before** validating the reader, so a read that could not be recorded still happened: with a blank `reader_actor`, the trail was fully read and `record_audit_entry` then raised, leaving zero `audit_read` rows behind — an unrecorded read available on demand, which is precisely what AD-7 forbids. Reproduced by execution. Fixed by extracting the actor/role rules into a shared `_check_actor_and_role` and applying them to the reader before any query runs, with the read and its `audit_read` write wrapped in one `transaction.atomic()`. The regression test counts queries via `CaptureQueriesContext` rather than asserting "no `audit_read` row was written" — that assertion passed against the broken version too, which simply crashed after reading.
  - `medium` `patch` `purge_expired_entries`' `now` parameter — a test affordance — accepted a future value, which widens the purge past the declared retention and, far enough ahead, deletes the entire trail regardless of `retention`. Reproduced: `now=+100,000 days` deleted every row. That makes AD-7's required-declaration a formality on the one code path that destroys evidence. Fixed by refusing a future `now`. Deliberately **not** applied to `record_audit_entry`'s `occurred_at`, which is on the request path where NTP skew would turn the same guard into failed audit writes — that asymmetry and its reasoning are recorded as `DW-FU-9-3-6`.
  - `low` `patch` `occurred_at`/`now` had no type check, so a `str`, a `date`, or an epoch `int` reached `timezone.is_aware(value)` and died with a bare `AttributeError: 'str' object has no attribute 'utcoffset'` — leaking Django's internals and naming neither the parameter nor the expectation, uniquely among this module's parameters. Fixed with a named `TypeError` (checking `datetime` before `date`, since `datetime` is a `date` subclass).
  - `low` `patch` An embedded NUL byte passed every check: SQLite stores `\x00` inside a TEXT value, PostgreSQL refuses the write outright. That is the same dev/prod asymmetry the module docstring says the Python-side checks exist to close, on the primitive every load/filter/navigate/export calls — a call green in every dev test would raise in production. Fixed by refusing NUL in all three string fields.
  - `low` `patch` `_MAX_FIELD_LENGTH = 255` was hand-copied from `AuditEntry`'s column, so the two agreed only by comment — narrow the column and the Python guard keeps admitting the old width, exactly the asymmetry it exists to close. Fixed by reading the cap off `AuditEntry._meta.get_field(name).max_length`. The test narrows the model field at runtime and asserts the refusal follows it; asserting against the current 255 would have passed with the copied constant in place and proved nothing.
  - `low` `patch` `query_audit_entries`' docstring quoted AD-7's "the trail is itself role-isolated data" as the justification for what it does, while implementing only the recorded-act half — `reader_role` is written to the log and never applied, so the parameter reads as an authorization input it is not. Fixed by stating plainly in both the function and module docstrings that row isolation is not implemented here (the substantive gap remains `DW-FU-9-3-2`).
  - `low` `patch` `test_dashboard_audit.py`'s "wrong settings" guards ran **after** `django.setup()` + `migrate`, making them useless for the case that matters: had another module configured a file-backed sqlite `NAME`, tables were already created in that real database — and the autouse fixture would then `DELETE FROM …auditentry` against it twice per test — before any assert could complain. Fixed by moving both asserts above `django.setup()` and adding a `NAME == ":memory:"` assert; engine equality says nothing about *which* database is about to be migrated and truncated.
  - `low` `patch` The same file's `assert list(settings.INSTALLED_APPS) == [...]` hard-coupled it to `test_dashboard_cache.py`'s duplicate `settings.configure()` block: editing the list in one file only made the run pass or die with a module-scope `AssertionError` during collection, depending on which module won the one-shot race — a nondeterministic failure whose cause lives in another file. Relaxed to a containment check, which is also the more accurate statement of what this file actually needs; both files' comments updated to match.
  - `low` `patch` The pass-1 boundary test for the retention ceiling asserted only that `AuditRetention(days=timedelta.max.days)` *constructed* — which is exactly why the wrong bound survived that pass, with the `OverflowError` waiting one call downstream. Rewritten: the accepted boundary is now handed to `purge_expired_entries` (in `test_dashboard_audit.py`, where the settings and database that call needs exist) and asserted to produce a named refusal; `test_dashboard_declarations.py` stays django-free so it keeps importing without the `[dashboard]` extra.
  - `low` `patch` Three structurally identical guards were untested — `role`'s length cap, `target`'s non-string `TypeError`, and any non-datetime `occurred_at`/`now` — so a future edit could drop one with a green suite. Added; the length-cap test is now parametrized across all three fields, replacing the two single-field copies.
  - `low` `patch` Nothing detected model↔migration drift. A *new* field fails loudly (`no such column`), but a changed `max_length`, a dropped `db_index`, or a changed `Meta.ordering` produces no failure at all, because SQLite enforces none of the three — the shipped migration could silently diverge and only adopters on PostgreSQL would find out. Added a `makemigrations --check --dry-run` test; verified non-vacuous (it fails against the pre-patch tree, which had the model and migration out of step).
  - `defer` `purge_expired_entries` destroys audit rows without recording who destroyed them, while reads are recorded — logged as `DW-FU-9-3-3` (needs a sixth action value, a migration change, and an actor parameter; the spec closes the vocabulary at five and gives purge no actor).
  - `defer` `query_audit_entries` materializes the whole result set with no limit on an explicitly-unbounded table, and each read appends a row the next read returns — logged as `DW-FU-9-3-4` (adding a limit changes the published API rather than correcting it).
  - `defer` A zero-width-character-only `actor` passes the non-blank check, since `str.strip()` removes only whitespace — logged as `DW-FU-9-3-5` (the right rule is a boundary-normalization policy, the question this story deliberately answered with "store verbatim").
  - `defer` A future-dated `occurred_at` is never older than any cutoff, so such rows outlive every retention policy — logged as `DW-FU-9-3-6`, with the reasoning for why the identical guard *was* applied to `purge_expired_entries`' `now` and not here.
  - `reject` `query_audit_entries` returning rows regardless of `reader_role` — real, but already recorded as `DW-FU-9-3-2` in pass 1; re-filing it would duplicate an open entry. Only the docstring's overclaim was new, and that is patched above.
  - `reject` A proposal to raise when `reader_role is None` — that would break Story 9.1's documented "no role established" state, which this spec's Boundaries explicitly preserve.

### 2026-08-12 — Review pass (follow-up 2)
- intent_gap: 0
- bad_spec: 0
- patch: 14 (high 0, medium 4, low 10)
- defer: 2 (high 0, medium 2, low 0)
- reject: 4 (high 0, medium 0, low 4)
- addressed_findings:
  - `medium` `patch` `query_audit_entries`' `transaction.atomic()` and its queries bound to two different databases. `transaction.atomic()` with no `using=` always opens on `"default"`, while the ORM routes `AuditEntry` through `DATABASE_ROUTERS` — so an adopter routing the trail to a dedicated audit database (an ordinary shape for an audit trail) got a pointless transaction on an unrelated database while the `SELECT` and the `AUDIT_READ` `INSERT` both ran unprotected on the routed one. Reproduced with a two-alias router: inside the block `connections["default"].in_atomic_block` was `True` and `connections["audit"].in_atomic_block` was `False`, with both statements executing on `"audit"`. Fixed by resolving `router.db_for_write(AuditEntry)` and binding both the atomic block and the read to it, so the pair genuinely shares one transaction as the docstring promises. Verified by execution in both directions (the probe asserts false against the pre-patch code).
  - `medium` `patch` `purge_expired_entries`' future-`now` refusal — added in pass 2 to stop a far-future reference time deleting the whole trail — was applied with zero tolerance, so it also refused ordinary inter-host clock skew: a purge cron on a host one millisecond ahead of the app host raised instead of purging, and a job that never purges is precisely the unbounded trail AD-7's declaration exists to prevent — the guard starving the trail it protects. Only `now=+100,000 days` was pinned by a test, so nothing noticed. Fixed with a named 60-second tolerance: far below any retention this API can express (`AuditRetention` is denominated in whole days, so it cannot meaningfully widen a purge) and far above NTP-managed skew — the same skew argument pass 2 used to leave `record_audit_entry`'s `occurred_at` unguarded. The new test pins both halves: skew is tolerated, and a materially future `now` is still refused.
  - `medium` `patch` `**filters` accepted a naive datetime under `USE_TZ=True` that the write path hard-rejects, so a read window silently shifted by the local UTC offset — and the `AUDIT_READ` row this call writes recorded a `row_count` describing that misinterpreted window. Django only emits a `RuntimeWarning` here. Reproduced by execution. Fixed by applying `_check_reference_datetime` to every `datetime` among the filters (including inside a list/tuple, for `__in`/`__range`) before the query runs, so the read path and the write path refuse the identical value.
  - `medium` `patch` `query_audit_entries`' docstring claimed its `transaction.atomic()` block closed AD-7's unrecorded-read hole. It does not: Django's `atomic()` nested inside a caller's open transaction is a savepoint, so under `ATOMIC_REQUESTS=True` or any outer `@transaction.atomic` a rollback discards the `AUDIT_READ` row while the caller already holds the rows it read. Reproduced by both reviewers independently. The docstring now states the guarantee accurately — scope, not durability — and names the caller's responsibility; the substantive fix changes what deployments may call the function and is logged as `DW-FU-9-3-7`. Same shape as pass 2's handling of the role-isolation overclaim.
  - `low` `patch` `purge_expired_entries`' `isinstance(retention, AuditRetention)` check carried a docstring claiming it "keeps AD-7's refusal from being bypassed by a look-alike object", but `isinstance` admits subclasses and a subclass overriding `__post_init__` without calling `super()` skips every construction-time check. Reproduced: such a subclass with `days=0` passed the check, produced `cutoff = now`, and deleted the entire trail. Fixed by re-checking `retention.days` at the point of use, so the refusal no longer rests on a check inheritance defeats.
  - `low` `patch` `_MAX_ROW_COUNT = 2_147_483_647` was hand-copied from the column — the identical defect pass 2 removed for the string caps, left standing fifteen lines above the fix. Reproduced by swapping `row_count` to a `PositiveSmallIntegerField` (PostgreSQL ceiling 32,767) and recording `row_count=40_000` cleanly. Fixed by deriving the ceiling from the field's own `get_internal_type()` against `BaseDatabaseOperations.integer_field_ranges` — read off the BASE class deliberately, since SQLite's subclass reports "no range at all", which is the dev-side blindness this module exists to close. The new test swaps the field type and asserts the guard follows.
  - `low` `patch` The derived string cap crashed on an uncapped column: `max_length is None` (what a `TextField` reports) made `len(value) > None` raise a bare `TypeError: '>' not supported between instances of 'int' and 'NoneType'` on every audit write, on the request path — the same unnamed-internals failure class pass 2 removed for `occurred_at`, reintroduced by the fix for the copied constant. Deriving the cap is precisely what makes such a column change possible, so the branch has to exist. Fixed and pinned by a test that also asserts the field's other guards still apply.
  - `low` `patch` Pass 2's extraction of `_check_actor_and_role` left every message hard-coded to `record_audit_entry`'s parameter names, so `query_audit_entries(reader_actor="")` raised *"record_audit_entry requires a non-blank actor"* — sending a caller to a function they did not call and a parameter their call does not have, the same defect pass 2 fixed for `occurred_at`. Fixed by parameterizing the helper (and `_check_string_field`) with the caller and parameter labels; the test pins all four reader messages.
  - `low` `patch` A lone surrogate (`json.loads('"\ud800alice"')` produces one, so any identity from a JSON field or JWT claim can carry it) passed the blank, length and NUL checks and then died inside `objects.create()` with a bare `UnicodeEncodeError`, naming neither the field nor the caller, on the request path. Refused by name in `_check_string_field`, by the same rule and for the same reason as the NUL guard directly above it.
  - `low` `patch` `AuditEntry.action` is the one `CharField` never checked against its own column — vocabulary-checked only. Unreachable today (longest declared value 10 chars against a 16-char cap), but a future sixth `AuditAction` longer than 16 would leave the whole suite green on SQLite while PostgreSQL adopters failed at runtime on the primitive every load/filter/navigate/export calls. Closed with a test asserting every declared value fits the column rather than a runtime guard that can never fire — this belongs in CI, not in production.
  - `low` `patch` `dashboard/__init__.py`'s statement that "of its submodules only `apps.py` and `cache.py` import `django` at all" was made false by this story's three new django-importing modules, and that docstring is the package's load-bearing statement of which modules an adopter without the `[dashboard]` extra may touch. `tests/meta/test_invariants.py` guards only the django-free side, so nothing detected the drift. Restated to name both halves of the split.
  - Reproduced by execution. Fixed with `interactive=False`, under which Django answers "no", emits a drop+add, and still exits non-zero — so drift is still detected and now says so.
  - `low` `patch` `test_dashboard_audit.py`'s settings guards subscripted `settings.DATABASES["default"]`, so a module configuring settings without `DATABASES` at all — verbatim the scenario the guards' own comment describes, and what `test_dashboard_cache.py` itself used to do — raised a bare `KeyError: 'default'` before either diagnostic message could be built. The guards added to name that misconfiguration did not name it. Fixed with `.get()`.
  - `low` `patch` The accepted-boundary tests re-copied the very constants the module's derived-cap principle forbids copying (`"x" * 255`, `2_147_483_647`), while their rejection counterparts correctly derive from the model. Narrowing a column would have turned one into a confusing guard-regression failure and left the other silently endorsing the drift. Both now derive.
  - `defer` `query_audit_entries`' `transaction.atomic()` is a savepoint under a caller's transaction, so an outer rollback discards the `AUDIT_READ` row while the caller keeps the rows — logged as `DW-FU-9-3-7` (both available fixes, `durable=True` or an independent connection, change what deployments may call it; the choice belongs with the first real request-path caller).
  - `defer` Nothing makes the trail append-only — one `.update()` rewrote an export row with no record of the rewrite — logged as `DW-FU-9-3-8` (distinct from `DW-FU-9-3-3`, which covers the sanctioned purge; the real mechanisms are an INSERT-only grant or a hash chain, i.e. deployment/schema decisions this spec does not scope).
  - `reject` A backdated `occurred_at` being purged early — real, but already recorded inside `DW-FU-9-3-6`, whose evidence names this direction explicitly ("a row stamped far in the past is conversely expired on the next cycle"). Re-filing it would duplicate an open entry.
  - `reject` A future-dated `occurred_at` outliving every retention policy — already `DW-FU-9-3-6`.
  - `reject` `purge_expired_entries` recording no actor for the rows it destroys — already `DW-FU-9-3-3`.
  - `reject` `query_audit_entries` materializing an unbounded result set — already `DW-FU-9-3-4`.

### 2026-08-12 — Review pass (follow-up 3)
- intent_gap: 0
- bad_spec: 0
- patch: 8 (high 0, medium 1, low 7)
- defer: 2 (high 0, medium 2, low 0)
- reject: 4 (high 0, medium 0, low 4)
- addressed_findings:
  - `medium` `patch` The `**filters` datetime guard added in pass 3 dispatched on the **value's Python type** (`isinstance(element, datetime)`), so it closed only the spellings it recognized. Reproduced by execution under `TIME_ZONE="America/New_York"` with one row at `2026-01-01 03:00Z`: `occurred_at__gte="2026-01-01"` (an ISO string — the archetypal shape of a dashboard query-string parameter) and `occurred_at__gte=date(2026,1,1)` were both accepted, read as local midnight (`05:00Z`), returned 0 rows instead of 1 with only a Django `RuntimeWarning`, and wrote an `AUDIT_READ` row recording that misinterpreted window as `row_count=0` — while `record_audit_entry` refuses both by name. So the trail recorded something untrue about a read, which is the one thing this module exists to prevent. Fixed by rewriting the check to dispatch on the **target column** (`_check_filters`): anything compared against `occurred_at` must satisfy the identical rule `occurred_at` itself does, however it is spelled. Date-part lookups are exempt by name (`_DATE_PART_LOOKUPS`), since `occurred_at__date=<date>` and `occurred_at__year=2026` are correct as written and a blanket "reject a `date`" rule would have broken them — pinned by its own test.
  - `low` `patch` The same guard unwrapped only `list`/`tuple`, so the byte-identical naive datetime passed inside a `set`, a `frozenset` or a generator — all legal `__in` values Django accepts. Reproduced for all three. Fixed in the same rewrite; a generator is additionally **materialized and written back**, because iterating one to validate it consumes it and would otherwise hand Django an exhausted iterator that silently matches nothing — a worse failure than the one being fixed, so it has its own test. The refusal test is parametrized across `set`/`frozenset`/generator/`list`/`tuple`.
  - `low` `patch` Filter strings were never held to the storability rules the write path enforces: `query_audit_entries(..., actor="alice\ud800")` died with a bare `UnicodeEncodeError: 'utf-8' codec can't encode character '\ud800'` raised from inside the ORM, naming neither the parameter nor the caller — verbatim the failure the module docstring says the surrogate check exists to eliminate, closed on the write path and left open on the read path — and a NUL in a filter matched nothing on SQLite while PostgreSQL refuses the statement outright. Fixed by extracting `_check_storable_string` (NUL + surrogate) out of `_check_string_field` and applying it to string filters. The **length cap deliberately does not** apply to filters: an over-long filter value matches nothing, which is a legitimate query, not an error — asserted by its own test so a later pass does not "tighten" it into an invented refusal.
  - `low` `patch` `_max_row_count()` subscripted `BaseDatabaseOperations.integer_field_ranges[internal_type]` unguarded, so a `row_count` column changed to a type absent from that table (which covers Django's nine integer types only) turned **every** audit write on the request path into a bare `KeyError: 'DecimalField'`, naming neither the field nor the caller. Reproduced. That is the identical unnamed-internals failure class the `max_length is None` branch fifteen lines below was added to prevent — the derivation was hardened in one direction and not the other, in the same pass. Fixed by returning `None` for an unranged column and skipping the ceiling check, mirroring the string-cap branch exactly.
  - `low` `patch` `action` was the one parameter still conflating wrong **type** with wrong **value**: `action=None`, `5` and `["load"]` all raised `ValueError` while every other parameter raises `TypeError` for a bad type — the same conflation pass 1 split apart for `actor`/`role`, never applied to the last parameter that had it. Fixed with a named `TypeError`, parametrized test.
  - `low` `patch` `test_dashboard_audit.py`'s settings-race guards named the app registry and the database and stopped there, omitting `USE_TZ` — the one setting this module's entire datetime contract turns on. Simulated another module winning the one-shot `settings.configure()` race with everything asserted and only `USE_TZ=False`: the module imports and migrates fine, then all three naive/aware refusal tests fail with a bare `DID NOT RAISE ValueError` — verbatim the "nondeterministic failure whose cause lives in another file" the `INSTALLED_APPS` guard was added to prevent, left standing for the setting that matters most here. Fixed with a fourth assert.
  - `low` `patch` Pass 3 fixed `dashboard/__init__.py`'s drifted module-split docstring with more prose and no mechanism, so the identical drift recurs on the next dashboard module — mutation-proved: dropping in a `views.py` containing `from django.db import models` left all 513 tests green with the package's load-bearing statement of which modules an adopter without the `[dashboard]` extra may touch silently false (`tests/meta/test_invariants.py` pins only the django-**free** half). Fixed with an AST-derived pin that fails when the django-importing set changes AND asserts the docstring names each member, so the two cannot agree in the test while disagreeing in the file. Verified non-vacuous by the same mutation.
  - `low` `patch` AC-3's actual claim — "exactly one durable row … never fewer, never a merged/deduplicated write" — had no direct evidence: every write test either makes one call or varies a field between calls, so two calls with byte-identical arguments were never asserted to produce two rows. Added.
  - `defer` The identity perimeter admits an actor longer than `AuditEntry.actor`'s cap that `record_audit_entry` then refuses, so such a user could neither use the dashboard nor have the attempt recorded once 9.2/9.4's call sites land — logged as `DW-FU-9-3-9` (the cap and reject-not-truncate are explicit spec decisions, and the spec's Boundaries forbid wiring any call site here; closing it is a cross-story identity-model choice, same family as `DW-FU-9-3-5`).
  - `defer` Every `AUDIT_READ` row records the constant `target="audit_trail"` and persists nothing about the filters that scoped the read, so STEWRD-CAP-112's read-side "of what" is unrecoverable — logged as `DW-FU-9-3-10` (every fix changes the shipped schema or narrows the deliberately-open `**filters` surface; belongs with `DW-FU-9-3-2`).
  - `reject` `_check_reference_datetime`'s `USE_TZ=False` branch is structurally uncoverable by this suite (Django settings are one-shot per process and this module pins `USE_TZ=True`) — a coverage gap over three lines of message formatting, verified correct out-of-band, not a defect.
  - `reject` `declarations.py`'s "plain `dataclasses`" docstring being stale now that it imports `datetime` — the sentence's operative claim ("import-free of `django`/`channels`, so this module works with or without the `[dashboard]` extra") remains exactly true, and stdlib `datetime` does not violate the dependency tier it names.
  - `reject` `purge_expired_entries` recording nothing about the rows it destroys — already `DW-FU-9-3-3`.
  - `reject` `query_audit_entries` materializing an unbounded result set (measured at 148 MB peak over 200,000 rows) — already `DW-FU-9-3-4`.

## Design Notes

**Verbatim storage over normalization.** Story 9.1's review pass 3 explicitly named this story as the place to decide identity/role trimming, case/Unicode normalization, and a length cap. This spec resolves it: store verbatim (STEWRD-CAP-112's contract is "records what was actually seen," and normalizing at write time would silently substitute a reinterpretation), cap length only as a robustness bound, and reject rather than truncate an overlong value so evidence is never silently corrupted.

**Length caps enforced in Python, not the column type.** SQLite performs no `VARCHAR(n)` enforcement at all; PostgreSQL does. A cap expressed only as `models.CharField(max_length=255)` would therefore hold in production and silently not in development — backwards from sld:AD-14's "proven, not inferred" intent, and the same class of dev/prod asymmetry sld:AD-14 already warns against for a different mechanism (contention). Explicit `len()` checks in `audit.py` close this regardless of backend.

**`purge_expired_entries` takes no default retention, ever.** This mirrors AD-6's already-established pattern in this epic ("enforced by signature, not by discipline") applied to AD-7: a Python function with a required positional parameter and no module-level fallback cannot be called into silently expiring nothing (or everything) the way a defaulted parameter or an implicit setting could.

**Why no Channels consumer here.** sld:AD-11/sld:AD-12 describe per-message re-resolution and audit on persistent connections, but no consumer exists anywhere in this codebase yet to call into. Every prior story in this epic (9.1's async cache variant, 9.4's async webhook call) deferred its own async-context concern to "whichever story first puts this on an async hot path" rather than inventing a caller; this story follows the same precedent for the write API's first per-message caller.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-steward pyforge-steward-test` — expected: pass (station policy verify command; reconciled 2026-08-30 after policy drifted from this spec's original declaration).

## Auto Run Result

Status: `done` (review pass 4 — a follow-up review of an already-`done` spec, per the workflow's `done` → fresh-review route).

**Change under review.** Story 9.3 ships STEWRD-CAP-112's durable audit store: `AuditEntry` (this package's first Django model, with its initial migration), the `AuditRetention` declaration, and the `record_audit_entry` / `query_audit_entries` / `purge_expired_entries` API. This pass reviewed the whole story diff since `1fe009f099` again and patched what three prior passes left.

**Files changed in this pass:**
- `src/.../dashboard/audit.py` — filter validation rewritten to dispatch on the target column (`_check_filters`, `_DATE_PART_LOOKUPS`); NUL/surrogate refusal extracted as `_check_storable_string` and applied to string filters; `_max_row_count()` returns `None` for an unranged column instead of raising `KeyError`; `action` gains a named `TypeError`.
- `src/.../tests/unit/test_dashboard_audit.py` — `USE_TZ` added to the settings-race guards; 9 new tests covering every patch above plus AC-3's two-identical-calls claim and the "an over-long filter value is still a legitimate query" boundary.
- `src/.../tests/meta/test_invariants.py` — new AST-derived pin on the dashboard django-importing module set, replacing the prose-only claim in `dashboard/__init__.py`.

**Findings breakdown.** intent_gap 0 · bad_spec 0 · patch 8 (1 medium, 7 low, all applied) · defer 2 (`DW-FU-9-3-9`, `DW-FU-9-3-10`) · reject 4 (2 duplicates of open ledger entries, 2 non-defects). Detail in the pass-4 triage-log entry above.

**Verification.**
- `pixi run -e pyforge-steward pyforge-steward-test` — **533 passed** (513 before this pass).
- `pixi run -e pyforge-steward steward --version` — `steward 0.1.0`, unchanged.
- Every patched defect was reproduced by execution against a real migrated SQLite database before the fix and re-run after: the ISO-string / bare-`date` / `set` / generator / surrogate / NUL filters all now raise a named error instead of silently querying, and the `DecimalField` `row_count` probe no longer raises `KeyError`.
- The new module-split pin was mutation-proved non-vacuous (a planted `dashboard/views.py` importing `django` fails it; the file was removed afterwards).

**Residual risks.**
- Ten open follow-ups on the ledger (`DW-FU-9-3` … `-10`). The load-bearing ones for any adopter: the trail is not role-isolated (`-2`), not append-only (`-8`), records neither its purges (`-3`) nor what a read was scoped to (`-10`), and `query_audit_entries`' atomic block is a savepoint under a caller's transaction (`-7`).
- sld:AD-14's PostgreSQL contention claim is still unproven (`DW-FU-9-3`); all tests run against SQLite only, so every dev/prod-asymmetry guard in `audit.py` is reasoned from Django's own field metadata rather than measured against the deployment engine.

## Criteria (Story 9.3)

**Type:** feature • **Effort:** M • **Deps:** S-9.1 • **FR/AD:** spec-pyforge-steward STEWRD-CAP-112; AD-7, sld:AD-11, sld:AD-12
**Surface:** audit-trail store, retention config
**Given** any data load, filter, navigation or export **Then** a durable role-isolated trail
entry records what was actually seen, not merely that an event fired; **retention is declared
with no default and deployment is refused without it** (AD-7); per-message isolation holds
(sld:AD-11/12).
