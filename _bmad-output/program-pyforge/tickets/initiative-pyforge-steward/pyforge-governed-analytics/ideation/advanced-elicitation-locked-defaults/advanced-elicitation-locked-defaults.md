---
title: "Advanced elicitation: the locked defaults of governed-analytics"
skill: bmad-advanced-elicitation
mode: full-review
created: 2026-12-28
status: complete
---

# Advanced elicitation: the locked defaults

Produced by `bmad-advanced-elicitation` (Full review, `references/review.md`), headless, on behalf of `bmad-agent-analyst`. Target: the
operator's locked defaults OQ-01..OQ-09 as the Dream states them. Three challenges from different directions: Failure Mode Analysis
(weakest assumption), Consistency Check (BRD vs brief vs research), and an open challenge from the second estate's side.

**Isolation.** Independent fresh readers were not available (the brief forbids subagents); the lead ran each method inline. Disclosed.

## Headlines

1. **Failure Mode Analysis:** the defaults hold, but OQ-07 fails silently on S3 append and OQ-05 lacks a return path.
2. **Consistency Check:** the BRD's Airflow provider floor and zot version are stale; the BRD's `S3DagBundle` should be the archive
   bundle.
3. **Open (second estate):** each ADR needs a `core` or `overlay-default` tag, and the overlay needs a machine-checked schema.

## Revision (accepted into the plan)

Settled decisions are unchanged; these refine how the locked defaults are expressed.

1. ADR-07: "S3 JSONL sink" → "OpenLineage file transport to `s3://`, `append: false`, one object per event". (push 1, push 2)
2. ADR-05: add "the trigger returns the run id; a status endpoint returns its end state for an AutoSys poll job". (push 1)
3. ADR-05: default bundle `S3ArchiveDagBundle`; credentials only through Connections. (push 2)
4. ADR-02: fallback when the IdP lacks the device grant — a portal-minted API token. (push 1)
5. Stack: `cncf-kubernetes ≥ 11.0.0`, `providers-standard ≥ 1.22.0`, `common-sql ≥ 3.0.0`, zot 2.1.24. (push 2)
6. Architecture: tag each ADR `core` or `overlay-default`; add an overlay schema and pre-apply check. (push 3)

## Set aside

- "Replace the corporate IdP with JupyterHub 6.3's OIDC provider": set aside — conflicts with OQ-01 (operator ruling).

## Push files

- `round-1-push-1-failure-mode-analysis.md`
- `round-1-push-2-consistency-check.md`
- `round-1-push-3-open.md`
