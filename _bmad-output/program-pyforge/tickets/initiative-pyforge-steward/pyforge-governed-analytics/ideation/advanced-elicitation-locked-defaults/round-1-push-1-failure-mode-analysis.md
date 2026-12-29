# Round 1, push 1: Failure Mode Analysis

Reader: the lead, inline (no fresh session; the brief forbids subagents). Target: the operator's locked defaults OQ-01..OQ-09
(Dream, § Operator rulings). Form: one line per component.

| Component | Failure | Effect | Detection | Prevention |
|---|---|---|---|---|
| Corporate OIDC (OQ-01) | IdP outage | No new logins; running servers continue | Synthetic login probe | Fail-closed error page; session lifetime ≥ one working day |
| Device flow (OQ-02) | IdP lacks RFC 8628 | CLI tools cannot sign in | Discovery doc lacks `device_authorization_endpoint` | Fallback: API token minted in the portal after web login |
| Flat `groups` (OQ-02) | Claim is nested or named otherwise | Everyone is denied, or worse, allowed | Contract test on a sample token | `OIDC_GROUPS_CLAIM` in the overlay; deny on missing claim |
| Zero-Helm (OQ-03) | Kustomize drift between overlays | Estate deploys a different topology than tested | `oc kustomize` render diff in CI | Overlays compose components; no copy-paste bases |
| Two namespaces (OQ-04) | Client refuses two | Product cannot start | Pre-flight `oc auth can-i` | Single-namespace overlay with the same NetworkPolicies |
| AutoSys → Airflow (OQ-05) | Token expiry mid-run | AutoSys job fails though the DAG runs | AutoSys `success_criteria_json` mismatch | Trigger returns run id; a second AutoSys job polls state |
| GHE git (OQ-06) | Outputs committed | Data leak to GHE | Pre-commit `nbstripout --verify` | nbstripout installed and configured in every image |
| S3 lineage (OQ-07) | S3 append silently overwrites | Lineage loss | Count events vs task instances | `append: false`, one object per event (research Q5) |
| skillsctl (OQ-08) | Skill catalogue unreachable | Agents run without skills | Health check | Catalogue baked into image at build |
| Superset hybrid (OQ-09) | PyPI wheel pulls an unpinned compiled dep | Build differs from lock | `pixi.lock` diff | Compiled deps from conda-forge first; PyPI only for `apache-superset` |

## Findings

1. OQ-07 as written ("JSONL sink") fails silently on S3 append. Change: state one object per event.
2. OQ-05 has no stated return path for the run's end state. Change: add a poll endpoint or a second AutoSys job.
3. OQ-02 needs a stated fallback when the IdP lacks the device grant.
