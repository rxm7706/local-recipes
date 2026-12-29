# Round 1, push 2: Consistency Check

Target: the BRD (verbatim copy), the operator brief of 2026-12-28 and the research report. Form: pairs of claims that conflict.

| Claim A | Claim B | Keep | Why |
|---|---|---|---|
| BRD: `apache-airflow-providers-cncf-kubernetes >=10.17.0` (CVE-2026-49298) | Research Q2: CVE-2026-120353 affects 10.5.0 to <11.0.0 | ≥ 11.0.0 (conda-forge has 12.1.0) | The later advisory supersedes the BRD's floor |
| BRD: zot 2.1.2 | Research Q6: zot v2.1.24 is latest; 2.1.x enters maintenance | Pin 2.1.24, hold below the next major | Storage migration in the next release is one-way |
| BRD: `S3DagBundle` | Research Q4: no versioning; slow per-task staging | `S3ArchiveDagBundle` default, `S3DagBundle` allowed | Same ADR-05 intent; better behaviour under KubernetesExecutor |
| BRD OQ list: OQ-01..OQ-07 | Operator brief: OQ-01..OQ-09 | Brief's numbering for the locked defaults; BRD ids kept for its open questions | Both sources stay traceable (PRD, OQ map) |
| BRD: Marquez in Wave 2 | Operator brief: drop Marquez from Wave 2 | Brief | Operator ruling; research Q5 supports it |
| Brief: version `2026.12.28.0` | Repo rule: unpadded `YYYY.M.D` | Record both; tag `pyforge-governed-analytics-2026.12.28` | Operator call named in the PR |
| BRD: `django-waffle 6.0.0` staged | conda-forge: 4.1.0 | BRD (staged recipe in the companion recipes PR) | Feedstock lags; bump is an operator call |

## Findings

1. Raise the cncf-kubernetes floor to ≥ 11.0.0 and add `providers-standard ≥ 1.22.0`, `common-sql ≥ 3.0.0`.
2. Pin zot 2.1.24.
3. Name `S3ArchiveDagBundle` as the default bundle.
