---
marp: true
paginate: true
size: 16:9
title: Warden — never false-green
style: |
  section { background:#f3f2f2; color:#201e1d; font-family:'Archivo',Arial,Helvetica,sans-serif; font-size:26px; }
  h1 { letter-spacing:-0.03em; color:#201e1d; }
  h2,h3 { letter-spacing:-0.02em; color:#201e1d; }
  strong { color:#c22a10; }
  a { color:#c22a10; }
  code { background:#eae9e9; color:#c22a10; padding:0 .3em; }
  section.lead { background:#ec3013; color:#f3f2f2; }
  section.lead h1, section.lead h2, section.lead h3, section.lead strong, section.lead code { color:#f3f2f2; }
  section.lead code { background:rgba(255,255,255,.15); }
  section.dark { background:#201e1d; color:#f3f2f2; }
  section.dark h1, section.dark h2, section.dark h3, section.dark code { color:#f3f2f2; }
  section.dark strong { color:#ec3013; }
  hr { border:none; border-top:3px solid #201e1d; margin:.35em 0; }
  table { font-size:.72em; border-collapse:collapse; }
  th { background:#201e1d; color:#f3f2f2; text-align:left; }
  th,td { border:1px solid #d3d0cf; padding:6px 10px; }
  pre { background:#1a1918; color:#e8e6e4; font-size:.62em; }
---

<!-- _class: lead -->

WARDEN · Dependency-trust gate · `spec-pyforge-warden`

# never false-green

A CI dependency-trust gate for **both Python ecosystems** — PyPI applications and the conda / conda-forge world of scientific, analytics & ML/AI computing. As of <span data-fact="tree_commit_date">2026-11-29</span>.

Brand **Warden** · dist `pyforge-warden` · import `pyforge.warden` · CLI `warden`

<!-- The thesis in three words: never false-green. A green check must mean the dependencies were actually assessed and found safe. -->

---

<!-- _class: dark -->

## ACT I

# The green check that lies

An exit-code gate can pass while your dependencies are unassessed, unparsed, or unsafe. That's the failure Warden exists to end.

---

## 01 · Exit 0 is not a promise

A gate reduces to one number. **0 merges, non-zero blocks.** But exit 0 quietly conflates two very different states:

- **exit 0 — assessed & clean** — the tool looked hard and found nothing.
- **exit 0 — never looked** — the tool found nothing because it couldn't check.

Warden refuses to collapse them — an unproven result is **never** reported as clean.

---

## 02 · False-green #1 — the empty database

A vulnerability scanner is only as honest as its database. Missing, empty, corrupt or stale — a naïve scanner gets zero hits and reports clean.

| Input | Naïve scanner | Warden |
| --- | --- | --- |
| an empty or absent database | `clean` | `indeterminate` |

Warden content-pre-flights the database — advisory shape, a non-zero PyPI advisory count, provenance and age — before it trusts a single result.

---

## 03 · False-green #2 — the unassessable dependency

The stock engines don't parse conda & pixi manifests. A naïve pipeline silently skips what it can't read — and silence scores as clean.

| Manifest | Naïve pipeline |
| --- | --- |
| `pyproject.toml` · `requirements.txt` | seen |
| `environment.yml` · `meta.yaml` · `pixi.toml` | **skipped** |

Warden's manifest engine reads the conda and pixi manifests too — and marks anything it genuinely can't resolve `indeterminate`, not clean.

---

## 04 · Two ecosystems, one blind spot

**Ecosystem 1 · PyPI — Application Python.** Open upload, any license. deptry reads `pyproject.toml` **natively**; Warden extracts its `[project]` dependencies for osv-scanner. `requirements.txt` and the PyPI lockfiles go to osv-scanner's own parsers (flag `pyforge.warden.pypi_manifests`, on in every environment).

**Ecosystem 2 · conda-forge — Scientific & Data Python.** Curated, FOSS-only feedstocks. `environment.yml`, `meta.yaml`, `recipe.yaml`, `pixi.toml`, `pixi.lock`, `conda-lock.yml` — no engine parses them; Warden **bridges** them.

---

<!-- _class: dark -->

## ACT II

# The frozen contract

One report schema. One verdict lattice. One exit enum. Honesty encoded as a data structure.

---

## 05 · One report, one schema

Every engine and axis merges into one **ComplianceReport**, schema-validated against a committed contract — one document on stdout, or empty.

```json
{
  "tool": { "name": "warden", … },
  "status": { "value": "indeterminate",
              "driver": { "axis": "vulnerability",
                          "finding_id": "indeterminate:offline-db-unavailable:requests@…" } },
  "exit_code": 1,
  "coverage": [ { "axis": "hygiene", "resolution_depth": "direct-only", … }, … ],
  "findings": [ … ], "suppressions": [ … ], …
}
```

---

## 06 · The verdict lattice — highest wins

| Rung | Exit |
| --- | --- |
| `error` | 2 · operational |
| `policy-violation` | 1 · blocks |
| `indeterminate` | 1 · unproven |
| `warn` | 0 (1 under `--warn-as-error`) |
| `bypassed` | 0 · waiver, audited |
| `clean` | 0 |
| `not-applicable` | 0 |

`indeterminate` sits **above** the pass line: an unproven axis fails the gate — it never slides down to clean.

---

## 07 · A frozen exit enum & typed errors

| Exit | Means |
| --- | --- |
| `0` | `clean` · `warn` · `bypassed` · `not-applicable` |
| `1` | `policy-violation` · `indeterminate` · a `warn` under `--warn-as-error` |
| `2` | operational error · an unhealthy self-check |
| `130` | interrupted (SIGINT) |

Every operational failure is one of nine **typed errors with a named owner** — `unparsable-manifest` to the developer, `engine-unavailable` to the platform, the rest to the tool's maintainers.

---

<!-- _class: dark -->

## ACT III

# The engines, orchestrated

Pluggable engines behind one report — the manifests read natively, each engine isolated behind a hardened seam, across three supply-chain rings.

---

## 08 · deptry — the hygiene axis (live)

AST import analysis over the source tree, cross-checked against declared dependencies. Honors your existing `[tool.deptry]` config.

- **DEP001** missing — imported, not declared
- **DEP002** unused — declared, not imported
- **DEP003** transitive — used, not declared
- **DEP004** misplaced dev dependency
- **DEP005** stdlib — a standard-library module declared as a dependency

---

## 09 · osv-scanner — the security axis (live)

The OSV database checked against the resolved dependency set, offline. It is provisioned **ahead of the scan** and found only through `OSV_SCANNER_LOCAL_DB_CACHE_DIRECTORY`.

- **Provisioned** — osv-scanner's own offline download, held in a CI cache keyed by its snapshot date.
- **Pre-flighted** — advisory shape validated and a non-zero PyPI advisory count required before any clean is trusted.
- **Fails honest** — absent, empty, older than seven days or without provenance → `indeterminate`.

---

## 10 · The hardened subprocess seam

Engines are external binaries. Warden runs each behind a strict seam so a misbehaving engine can't corrupt a verdict.

- no shell — explicit **argv**
- timeouts + resource caps
- captured stdout / stderr
- **unavailable ≠ crash ≠ clean** — each a distinct typed error and exit 2, never a silent pass

---

## 11 · The manifests Warden discovers — read natively

| Manifest | Read with |
| --- | --- |
| `pyproject.toml` — `[project]` dependencies | `tomllib` |
| `pixi.toml` — deps · pypi-deps · features | `tomllib` |
| `environment.yml` · `environment.yaml` — deps + nested `pip:` | `safe_load` |
| `meta.yaml` (v0) — jinja + `# [selector]` | neutralize → `safe_load` |
| `recipe.yaml` (v1) | `safe_load` |

`pixi.lock` and `conda-lock.yml` carry the locked closure. `requirements.txt` and the PyPI lockfiles (`poetry.lock` · `pdm.lock` · `uv.lock` · `Pipfile.lock` · `pylock.toml`) go to osv-scanner's own parsers, behind the flag `pyforge.warden.pypi_manifests`. No untrusted input is ever executed.

---

## 12 · Three rings — scan the whole supply chain

| Ring | Where | State |
| --- | --- | --- |
| Consumption edge | repos, desktops & CI — the axes on what apps actually pull | **today** |
| Registry perimeter | block / allow lists on Artifactory / JFrog — a census of everything that enters | first in the v1.x order |
| Public upstream | PyPI & conda-forge — malicious, typosquat & stale | vision |

---

<!-- _class: dark -->

## ACT IV

# Offline by default

No socket in the scan, byte-identical reports, a pre-flighted database. Trust that survives the air gap.

---

## 13 · Deny-by-default egress

The scan's own process **opens no socket** — a socket-guard test asserts it. Network is confined to named engine subprocesses run with offline flags.

| Surface | Posture |
| --- | --- |
| network egress from the scan | **deny** |
| OSV database · KEV, EPSS, end-of-life feeds | local caches |
| engines | declared dependencies |
| feed refresh · fix pull requests | opt-in |

---

## 14 · Deterministic & pre-flighted

**Same inputs, same report.** Identical inputs and an identical database snapshot give a byte-identical report, by default — sorted keys, no wall-clock field. `--deterministic` is accepted and reserved.

**Verify before you trust.** Advisory content, provenance and age are checked first; every verdict records its data source and snapshot — a scan becomes evidence you can defend in an audit.

---

## 15 · First contact — at your terminal

```text
$ warden scan --self-check
warden: self-check status=problem
  deptry ok · osv-scanner ok · osv-db problem — OSV_SCANNER_LOCAL_DB_CACHE_DIRECTORY is unset
$ warden scan . --warn-only
warden: status=warn exit_code=0
  [vulnerability] indeterminate:offline-db-unavailable:requests
  [vulnerability] indeterminate:range-only:requests
  [currency] currency:unknown:requests
  [warn-only] findings not enforced while --warn-only is set
```

The self-check exits 2 and names what is missing; `--warn-only` exits 0 with the status `warn`, never `clean`. (Output abbreviated.)

---

<!-- _class: dark -->

## ACT V

# From a gate to governance

Six axes of dependency trust by identity, four live behind one report — hygiene, security, license & currency; provenance & maintenance named and unbuilt.

---

## 16 · Six axes of dependency trust

| Axis | Question | Engine / signal | State |
| --- | --- | --- | --- |
| 1 · Hygiene | Is it used? | deptry | **live** · gates |
| 2 · Security | Is it vulnerable? | osv-scanner + KEV/EPSS | **live** · gates |
| 3 · License | Is it allowed? | license-expression | **live** · flag-activated |
| 4 · Currency | Is it patchable? | LTS registry → endoflife.date → N/N-1 | **live** · flag-activated |
| 5 · Provenance | Is it authentic? | Sigstore / SLSA | vision |
| 6 · Maintenance | Is it maintained? | OpenSSF Scorecard | vision |

---

## 17 · KEV + EPSS — prioritize by exploitability

Not every CVE matters equally. Warden enriches each finding so the gate blocks on **what's actually dangerous** — not theoretical noise.

- **CISA KEV — exploited in the wild.** A known-exploited advisory on a pinned version blocks regardless of CVSS: `fail-on-kev = true` is the default.
- **FIRST EPSS — probability it will be.** A 0–1 exploit-prediction score; `--min-epss` sets a threshold.

---

## 18 · License & currency, flag-activated

**Axis 3 · License — is it allowed?** SPDX from declared metadata — the conda recipe's `about: license` or installed-distribution metadata — normalized via license-expression; gate with `--allow-licenses` / `--deny-licenses`. No source scanning.

**Axis 4 · Currency — is it patchable?** A bundled LTS registry, then endoflife.date, then N / N-1 from channel data — the Python runtime included; gate with `--max-lag` · `--require-lts` · `--fail-on-eol`. A stale registry is never consulted.

Unconfigured, both feed a visible `warn` — never a silent clean.

---

<!-- _class: dark -->

## ACT VI

# One command, one honest gate

The same command you ran locally becomes the merge gate — fleet-wide, and it never lies.

---

## 19 · The gate, in CI

| `warden / dependency-gate` | ✗ failing |
| --- | --- |
| hygiene | ✓ clean |
| vulnerability | ✗ **KEV-listed** on a pinned version — driver `vuln:<advisory-id>:<pkg>@<ver>` |
| license | ✓ clean |
| verdict | `policy-violation` · exit 1 |

Exit 1 **blocks the merge** — and the check shows exactly why. Green is **earned**: lock the environment, file an expiring waiver with a reason, or fix the finding.

---

<!-- _class: lead -->

## The honest-adoption posture

# A green check should mean it was actually checked.

No empty database, no skipped manifest, no false green. A bare `recipe.yaml` scan exits non-zero by design — until you lock, waive, or run `--warn-only`. That's the lock-nudge working, not a bug.

Warden · `spec-pyforge-warden` · `docs/dreams/pyforge-warden.md`

---

## Appendix · Who Warden serves

| Leader | Gets |
| --- | --- |
| **CISO** — provable risk posture | exploitability-prioritized findings (KEV/EPSS) and audit-grade, reproducible evidence — every accepted risk on a clock |
| **Chief Dev Experience** — a gate devs trust | runs locally first, one command, no false alarms |
| **CIO** — standardized & offline | one gate fleet-wide, one verdict per repo, air-gap-ready |
| **Chief Data & Analytics** — the ML footprint, covered | conda / conda-forge coverage — the stack stock tools never see |

---

## Ledger

<span data-fact="tree_commit_date">2026-11-29</span> · <span data-fact="cfe_skill_version">8.106.6</span> · <span data-fact="bmad_core_version">6.12.2</span> · <span data-fact="fleet_epics_done_total">586/604</span> · <span data-fact="fleet_stories_done_total">2022/2052</span>
