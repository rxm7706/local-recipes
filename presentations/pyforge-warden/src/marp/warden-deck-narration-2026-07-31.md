# Narration script — Warden Deck

> Extracted from `project/Warden Deck.dc.html` speaker notes (regenerable — do not hand-edit; edit the prototype's `data-speaker-notes` and re-extract). 28 scenes.

## Scene 01 — Cover

Warden. The thesis in three words: never false-green. A green check must mean something — that the dependencies were actually assessed and found safe. Warden is a CI gate for BOTH Python ecosystems: pip/PyPI apps and the conda/conda-forge scientific and ML/AI world.

## Scene 02 — Act I

Act I frames the problem. A CI gate's whole job is to answer one question honestly: is this safe to merge? The danger isn't a red X — it's a green check that never actually looked.

## Scene 03 — Exit 0 ≠ safe

Every CI gate reduces to an exit code. 0 merges, non-zero blocks. But exit 0 conflates two very different states: 'I checked and it's clean' and 'I didn't really check.' A scanner that finds nothing returns 0 whether it looked hard or not at all.

## Scene 04 — False-green: empty DB

First false-green mode: the empty or corrupt vulnerability database. If the OSV database failed to download, is empty, or is stale, a naive scanner queries it, gets zero hits, and reports clean. You get a green check that means the opposite of safe.

## Scene 05 — False-green: unassessable

Second false-green mode: the unassessable dependency. deptry and osv-scanner don't parse conda meta.yaml, recipe.yaml, environment.yml, or pixi.toml. A naive pipeline silently skips what it can't read — so a conda-heavy ML repo scans 'clean' while most of its dependencies were never seen.

## Scene 06 — Two ecosystems

The blind spot has structure. Python is really two ecosystems: PyPI — open upload, any license, the world of applications and libraries — and conda-forge — curated, FOSS-only feedstocks, the world of scientific, analytics and ML/AI stacks. The engines read the PyPI half natively; nothing reads the conda half. Warden reads both: deptry reads a project's pyproject.toml natively and Warden extracts its dependencies for osv-scanner, and Warden bridges the conda and pixi manifests itself. Behind the flag pyforge.warden.pypi_manifests, on in every environment, Warden also discovers requirements.txt and the PyPI lockfiles — poetry.lock, pdm.lock, uv.lock, Pipfile.lock and pylock.toml — and hands each to osv-scanner's own parser; a requirements.txt version counts only where a line pins it exactly.

## Scene 07 — Act II

Act II: the contract. Warden's answer to false-green is a single, frozen, machine-readable contract — one report schema, one verdict lattice, one exit enum. Nothing downstream has to guess.

## Scene 08 — One report

Everything flows into one artifact: the ComplianceReport, validated against a committed JSON Schema. Both engines, all axes, coverage, and provenance merge here. It's producer-agnostic and the single source of truth — the human summary is just a rendering of it.

## Scene 09 — Verdict lattice

The verdict lattice — seven rungs, highest wins. error and policy-violation and indeterminate all block; warn, bypassed, clean, not-applicable all pass. The key design move: indeterminate sits ABOVE the pass line. An unproven result blocks, it never slides to clean.

## Scene 10 — Exit enum

The exit enum is frozen: 0 for clean, warn, bypassed and not-applicable; 1 for policy-violation or indeterminate, and for a warn under --warn-as-error; 2 for an operational error; 130 for an interrupt. Four values, no drift; adding one is a major change. And every operational failure is one of nine typed errors with a named owner — unparsable-manifest goes to the developer, engine-unavailable to the platform, the rest to the tool's maintainers — so a failure routes to whoever can fix it.

## Scene 11 — Act III

Act III: the engines and how they run. Warden orchestrates deptry and osv-scanner behind one report, reads the manifests it discovers natively, isolates each engine behind a hardened subprocess seam, and scans at three concentric rings of the supply chain.

## Scene 12 — deptry — hygiene

Axis 1, hygiene, runs deptry and gates by default. It does AST import analysis and cross-checks against declared dependencies, emitting DEP001 through DEP005: missing, unused, transitive, misplaced-dev, and a standard-library module declared as a dependency. It honors existing tool.deptry ignore config so teams keep their tuning. deptry emits no severity, so the hygiene-to-status table is Warden's own: DEP001 blocks on a confident conda-to-PyPI mapping; the rest warn.

## Scene 13 — osv-scanner — security

Axis 2, security, runs osv-scanner against the offline OSV database and gates by default. The database is provisioned ahead of the scan and found only through one environment variable — never fetched mid-scan — and Warden pre-flights its content and its age before trusting a result. That's the fix for false-green number one.

## Scene 14 — Subprocess seam

The engines are external binaries, so Warden isolates each behind a hardened subprocess seam: no shell, explicit argv, timeouts and resource caps, captured stdout/stderr, and a distinction between an engine that's unavailable versus one that crashed. A misbehaving engine becomes a typed error and exit 2 — never a silent pass.

## Scene 15 — The manifests

The manifest engine is the wedge: neither stock engine parses conda or pixi. Warden discovers and reads pyproject.toml and pixi.toml via tomllib, environment.yml and environment.yaml, meta.yaml v0 with jinja and selector neutralization, and recipe.yaml v1 via yaml.safe_load — plus pixi.lock and conda-lock.yml, the locked closure. Behind the flag pyforge.warden.pypi_manifests, requirements.txt and the PyPI lockfiles — poetry.lock, pdm.lock, uv.lock, Pipfile.lock and pylock.toml — go to osv-scanner's own parsers. No untrusted input is ever executed.

## Scene 16 — Three rings

Warden runs at three depths, and the further out it scans, the more it prevents rather than reports. Consumption edge — repos, desktops, CI — is today. Registry perimeter — block/allow lists on Artifactory/JFrog — is first in the v1.x order: a census of everything that enters. Public upstream — scanning PyPI and conda-forge for malicious and typosquat packages — is the vision.

## Scene 17 — Act IV

Act IV: offline and air-gap trust. Enterprise Python often runs where the internet doesn't reach. Warden is built for that: no socket in the scan's own process, a report that reproduces byte for byte, and a database it verifies before it trusts.

## Scene 18 — Deny-by-default egress

The scan's own process opens no socket, and a test asserts it. The database and feeds are provisioned ahead of time, engines are declared dependencies, and the feed refresh scripts never run inside a scan. Opening fix pull requests is opt-in and explicit. That's what makes runs safe in regulated and air-gapped environments.

## Scene 19 — Deterministic runs

Two properties make Warden auditable. Determinism: identical inputs and an identical database snapshot give a byte-identical report, by default; the --deterministic flag is accepted and reserved. And the pre-flight: Warden verifies the database's content, provenance and age before trusting it, and records the source and snapshot of every verdict. Together these turn a scan into evidence you can defend in an audit.

## Scene 20 — First contact

Adoption starts at a terminal, not a pipeline. warden scan --self-check first: it names what the host is missing — here, no offline database — and exits 2, never 1. Then warden scan . --warn-only shows the real findings and exits 0 with the status warn, never clean, so nobody is blocked on day one. This is the on-ramp.

## Scene 21 — Act V

Act V: from a gate to governance. Warden is six-axis by identity and four-axis in what runs today: hygiene, security, license and currency are live; provenance and maintenance are named and unbuilt. The engines are pluggable, so a new axis registers behind the same report and the same lattice.

## Scene 22 — Six axes

Six axes, each a different question. Hygiene and security gate by default; license and currency are flag-activated and, unconfigured, feed a visible warn. Those four are live. Provenance and maintenance are named and unbuilt.

## Scene 23 — KEV / EPSS

The security axis prioritizes by real-world exploitability. Not every CVE matters equally. CISA KEV tells you it's being exploited in the wild right now. FIRST EPSS gives a probability it will be. KEV gating is on by default through the fail-on-kev key; --min-epss adds a threshold. Together they let the gate block on what's actually dangerous — critical, KEV-listed, or high-EPSS — instead of drowning teams in theoretical findings.

## Scene 24 — License & currency

Two axes are flag-activated. License: read SPDX expressions from declared metadata — the conda recipe's about-license or the installed distribution's metadata — via license-expression, and gate on allow and deny lists; once gated, an unreadable license is indeterminate, not clean. Currency: a bundled LTS registry, endoflife.date and N / N-1 flag EOL and lagging dependencies, and the Python runtime itself. Unconfigured, both feed a visible warn, never a silent clean.

## Scene 25 — Act VI

Act VI: the payoff. Everything reduces to one command with one trustworthy exit code. Wire it into CI and the same honest verdict runs fleet-wide.

## Scene 26 — Gate in CI

Here's the same command as a CI check. It blocks the merge with exit 1 on a KEV-listed advisory, and the check surfaces the driver — the axis and the finding id — with the report beside it. Green is earned — by locking, waiving with an expiring reason, or fixing — never faked.

## Scene 27 — Never false-green

The close. A bare recipe.yaml scan exits non-zero by design until you lock, waive, or run warn-only. That's the lock-nudge working, not a bug. Warden's promise is simple: a green check means it was actually checked.

## Scene 28 — Appendix · Personas

Appendix: who Warden serves at the executive level. The CISO gets exploitability-prioritized risk and audit evidence. The Chief Developer Experience Officer gets a gate that runs locally first and doesn't cry wolf. The CIO gets one gate across the fleet, one verdict per repo, and offline compliance. The Chief Data & Analytics Officer gets coverage of the conda/ML footprint that stock tools miss.
