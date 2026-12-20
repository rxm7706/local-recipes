---
title: "153.3: The platform's JWKS loader reads a file URL's decoded path"
type: bugfix
ticket: 3
created: '2026-11-29'
status: done
difficulty: 'easy'
story: 153-3-the-platform-s-jwks-loader-reads-a-file-url-s-decoded-path
spec: spec-pyforge-unifying-strategy
surface:
  - src/shared/packages/django-pyforge/src/django_pyforge/assertion/jwks.py
  - src/platform/tests/test_django_pyforge_assertion.py
  - _bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-153-3-the-platform-s-jwks-loader-reads-a-file-url-s-decoded-path.md
review_loop_iteration: 0
followup_review_recommended: false
context:
  - docs/dreams/pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
warnings: []
deferred: []
declared_low_risk: true
---

<intent-contract>

## Intent

**Problem:** running Platform CI's local twin inside `pr-preflight` (Story 153.2) failed eight platform tests that pass when the twin runs alone. Each preflight lane's temp dir holds an `@`; the tests write a JWKS file there and pass `Path.as_uri()`, which writes `@` as `%40`; `JWKSKeySet._fetch_document` reads `Path(urlparse(url).path)` without decoding it, finds no file and refuses every bearer ("JWKS fetch failed"). An operator whose key file sits under a path with `@` or a space meets the same refusal.

**Approach:** read `Path(url2pathname(parsed.path))`, which decodes the escapes (`urllib.request.url2pathname`, the inverse of `Path.as_uri()`); a platform test writes the JWKS file in a directory named with `@` and a space and resolves a bearer signed with its key. The scheme rules (`https`, `file`, in-cluster `http`) do not move.

Ledger key: `153-3-the-platform-s-jwks-loader-reads-a-file-url-s-decoded-path`. Type / Effort / Deps: fix / S / none.

### Living CAP citations

- `spec-pyforge-unifying-strategy` UNIFY-CAP-6 (one client, carrying identity): realized with no text change; a service can still verify which user a call was made for, now whatever the key file's path.
- No flag: under `spec-feature-flag-governance` Q1 a `fix` needs none.

## Boundaries & Constraints

**Always:** decode the file URL's path exactly once; keep the refusal message for a file that is truly missing.

**Never:** widen the allowed schemes; read a URL that is not `file://` as a path; import `pyforge.*` into `src/platform/`.

</intent-contract>

## Acceptance Criteria

- **AC1 — the escaped path loads.** `test_a_file_jwks_url_with_escaped_characters_loads` fails before the change ("JWKS fetch failed") and passes after it.
- **AC2 — the suite passes in a lane.** Platform CI's local twin passes inside a full `pr-preflight`, whose lane temp dirs hold an `@`.

## Verification

**Commands:**
- `pixi run -e platform-ci-test bash -c "cd src/platform && python -m pytest tests/test_django_pyforge_assertion.py -q"` -- expected: exit 0.
- `PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight -- --keep-going` -- expected: exit 0, the `platform-ci-local-test` lane green.

## Spec Change Log

- 2026-11-29: minted from the steward Dream's entry "a push that touches the platform runs Platform CI's checks first" (its Found sentence) when Story 153.2's twin lane failed eight platform tests inside the preflight. The test failed first ("JWKS fetch failed"); with the decoded path the module's 50 tests pass.
- 2026-11-29: done. An independent adversarial review read the branch's diff against the Spec (one blocker, four majors, four minors); the fixes landed, a verify pass by the same reviewer confirmed each, and the minors not fixed here are DW-steward-153-2-1 to -3. The full `pr-preflight` runs before the push.

## Criteria from v6 epics.md (Story 153.3)

As an operator whose IdP keys sit in a JWKS file,
I want the verifier to find that file wherever it lives,
So that a key file under a path with `@` or a space does not refuse every bearer.

**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-unifying-strategy UNIFY-CAP-6 (realized, no text change); no AD moves
**Flag:** none (`type: fix`, `spec-feature-flag-governance` Q1)
**Surface:** `src/shared/packages/django-pyforge/src/django_pyforge/assertion/jwks.py`, `src/platform/tests/test_django_pyforge_assertion.py`
**Spec:** `planning-artifacts/specs/spec-153-3-the-platform-s-jwks-loader-reads-a-file-url-s-decoded-path.md`
**Given** `JWKSKeySet._fetch_document` reads `Path(urlparse(url).path)` for a `file://` JWKS URL, and `Path.as_uri()` percent-encodes `@` as `%40` and a space as `%20`
**When** it reads `Path(url2pathname(parsed.path))` instead
**Then** a JWKS file in a directory named with `@` and a space loads, and a bearer signed with its key resolves
**And** the platform suite passes inside a `pr-preflight` lane, whose temp dir holds an `@`
**Status:** done
