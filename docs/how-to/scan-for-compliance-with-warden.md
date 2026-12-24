---
sources:
  - src/shared/packages/pyforge-warden/src/pyforge/warden/cli.py
  - src/shared/packages/pyforge-warden/src/pyforge/warden/verdict.py
  - src/shared/packages/pyforge-warden/src/pyforge/warden/tea_advisory.py
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/contract.md
verified: 2026-12-24
---

# How to scan for compliance with warden

Use the `warden scan` CLI to check a project's Python, conda and pixi manifests for dependency-hygiene and vulnerability problems, and to read the single status and exit code it reports.

## When to use this

- You want a compliance verdict on a project directory before a change lands.
- You are adopting the gate on a project that already has findings.
- You need the report as JSON, or a CycloneDX SBOM beside it.
- You want TEA's review of the changed tests in the same report.
- A scan gave a result you do not trust and you want to check the scanner's own environment.

## When to skip this

- You want to know whether engines and feeds are present across a checkout, with other pre-flight checks. `pyforge doctor check` wraps warden's self-check; see [How to diagnose with doctor](diagnose-with-doctor.md).

:::note
**Prerequisites.** Run from the repository root, in warden's own environment, `-e pyforge-warden`; the session default `pyforge-guild` does not carry it. `warden scan …` and `pyforge warden scan …` are the same command. Warden scans offline: the OSV database and the KEV, EPSS and end-of-life feeds must already be on disk for their axes to be assessed.
:::

:::caution[Important]
The CLI is the only publisher of the verdict. Relay its status and exit code as printed; do not import `pyforge.warden` or recompute a status yourself.
:::

## Steps

### 1. Check the scanner's environment first

```bash
pixi run -e pyforge-warden pyforge warden scan --self-check
```

`--self-check` is a flag on `scan`, not a separate command. It checks the engines, the offline OSV database and the feed caches, scans no project and uses no network:

```text
warden: self-check status=problem checks=7
  [self-check] deptry ok -- within tested range <0.26,>=0.25.1
  [self-check] osv-scanner ok -- within tested range <2.5,>=2.4.0
  [self-check] osv-db problem -- OSV_SCANNER_LOCAL_DB_CACHE_DIRECTORY is unset or empty -- no offline OSV database configured
  [self-check] kev-feed ok -- operating air-gapped: kev feed not present -- ...
```

It exits `0` when every check is healthy and `2` otherwise. It never exits `1`, because it reports on the environment, not on a project.

Run it before any scan. A scan can only assess what the environment can assess: with no OSV database the vulnerability axis is not assessed at all.

### 2. Provision what `--self-check` says is missing

| Missing | How it is provided |
| --- | --- |
| The offline OSV database | Set `OSV_SCANNER_LOCAL_DB_CACHE_DIRECTORY` to its root. `scripts/platform-provision-osv-offline-db.sh` provisions one. |
| The KEV, EPSS or end-of-life feed | Set `PYFORGE_WARDEN_FEED_CACHE_DIR` to the cache root. The refresh scripts under `src/shared/packages/pyforge-warden/scripts/` (`refresh_kev_feed.py`, `refresh_epss_feed.py`, `refresh_endoflife_feed.py`) fill it. |

An absent feed is reported as "operating air-gapped" and does not fail `--self-check`. An absent KEV feed still matters: the `fail-on-kev` gate is on by default, so a default scan composes `indeterminate` on the vulnerability axis until the feed is there.

The provisioning scripts fetch from the network and write caches. They are not run by a scan and were not run for this page.

### 3. Scan a project

```bash
pixi run -e pyforge-warden pyforge warden scan <path>
```

`path` defaults to the current directory. The default output is one summary line; diagnostics go to stderr.

A scan reads `pyproject.toml`, `pixi.toml`, `environment.yml` and `environment.yaml`, `meta.yaml`, `recipe.yaml`, `pixi.lock` and `conda-lock.yml`. With flag `pyforge.warden.pypi_manifests`, on in every environment, it also reads `requirements.txt` and the PyPI lockfiles (`poetry.lock`, `pdm.lock`, `uv.lock`, `Pipfile.lock`, `pylock.toml`), each through osv-scanner's own parser. A `requirements.txt` version counts only where a line pins it exactly; every other package is listed with its version withheld, never guessed. A `-r` or `-c` include that resolves outside the scanned tree refuses the whole file and the scan exits `2`.

When a `pixi.lock` holds more than one environment, warden extracts the union of top-level packages and says so. Scope the scan with `--pixi-environment NAME` and `--pixi-platform PLATFORM`.

### 4. Adopt the gate without blocking

```bash
pixi run -e pyforge-warden pyforge warden scan <path> --warn-only
```

`--warn-only` downgrades every still-blocking status (`policy-violation`, `indeterminate`) to `warn` before the verdict is composed, so findings are reported and the run exits `0`.

:::caution
A green `--warn-only` run is not a clean vulnerability verdict. With no OSV database, the vulnerability axis composes `indeterminate` findings, and `--warn-only` downgrades those like any other, leaving the axis silently unassessed. That is why step 1 comes first. An operational error still exits `2` under `--warn-only`: a manifest that cannot be parsed, or a missing engine, is never downgraded.
:::

### 5. Get the report as JSON, or an SBOM

```bash
pixi run -e pyforge-warden pyforge warden scan <path> --format json
pixi run -e pyforge-warden pyforge warden scan <path> --sbom-output <file>
```

`--format json` puts exactly one schema-valid `ComplianceReport` on stdout. `--sbom-output` also writes a CycloneDX 1.6 SBOM; a failure to write it is a stderr diagnostic and never changes the exit code.

### 6. Tighten the policy

These flags decide which findings compose which status. Each also has a key in a `[tool.pyforge-warden]` table in the scanned project's `pyproject.toml` or `pixi.toml`; a CLI flag wins over both files.

| Flag | Effect |
| --- | --- |
| `--fail-on {critical,high,medium,low,none}` | The severity at or above which a vulnerability is a `policy-violation` (default `critical`). |
| `--fail-under-coverage N` | An axis that assessed less than N percent of dependencies is `indeterminate`. |
| `--allow-licenses`, `--deny-licenses` | Turn on the license axis with an SPDX allow-list or deny-list. |
| `--max-lag N`, `--require-lts`, `--fail-on-eol` | Turn on the currency axis. |
| `--min-epss N` | A vulnerability with an EPSS score at or above N is a `policy-violation`. |
| `--warn-as-error` | A composed `warn` exits `1`; the text report prints a `[warn-as-error]` line naming why. |

`--baseline PATH` suppresses the findings a committed `.warden-baseline.yaml` lists, and `--baseline-emit` prints a stanza for such a file without suppressing anything. `--bypass --reason TEXT` marks every remaining finding `bypassed` and prints a waiver stanza for a human to commit; it never writes into the scanned tree.

### 7. Add TEA's review of the changed tests

The optional scanner `tea-test-review` adds a review of the test files changed since `refs/remotes/origin/main` to the report, as an advisory: warden starts the review after it has composed the verdict, so neither a poor score nor what the review writes to the project changes that scan's status or exit code. That was tested on projects that do not hold warden itself; a scan of a project that holds warden's own installed files was not. The next scan reads the project as the review left it. The scanner is off by default, and so is the flag in front of it, `pyforge.warden.tea_test_review`.

The review is the skill `bmad-tea-test-review`, and running a skill means starting a coding agent session. Warden does not start one by itself. It runs a command that you name, the runner. It ships no runner and does not look for one.

A scan starts the runner when three conditions hold: the flag is on, the scanner is enabled, and a runner is named. The flag is off in each environment of `src/platform/config/flag-overlays.json`, so in that tree turning it on is your act. By turning it on you take on what the caution says: from then on two environment variables are enough for a scan to start an agent session that the scanned project steers and warden does not confine.

:::caution
The scanned project steers the agent session. The skill takes scripts, activation steps, rules, settings and facts from files of the project, and it reads the project's changed test files and other files, which an agent can take as instructions. Among them are scripts under the project's `_bmad/scripts/`; `activation_steps_prepend`, `activation_steps_append`, `on_complete` and `persistent_facts` from `_bmad/custom/bmad-tea-test-review.toml`, `_bmad/custom/bmad-tea-test-review.user.toml`, `_bmad/custom/rules.toml` and `_bmad/custom/rules.user.toml`; and settings from `_bmad/config.toml`, `_bmad/custom/config.toml`, `_bmad/custom/config.user.toml` and the `bmod.toml` of a skill folder in the project. This list is not complete: treat every file of the project as able to steer the session. Your runner's agent tool may also load instruction files, settings, hooks and skills of the project by itself, the skill `bmad-tea-test-review` among them. So enabling this scanner on a project means that project's code runs in the agent session, with whatever that session can reach. Enable it only for a project and a branch whose authors you trust, never for a pull request from outside.

Warden does not confine the session, and gives it the environment of the scan, credentials included. The session can write to your terminal and into warden's own output. With this advisory on, the scan's verdict is its exit code; do not trust its printed report on its own. A session can also change the exit code: stand-in runners that signalled warden gave 130, 137 and 143. None gave 0, and nothing proves a session cannot, so a scan with this advisory on is no stronger than your trust in the project. Set the three variables for the one command, as below, not in your shell profile or a tracked file: while they are set, a scan of any project that holds the `[modules.tea]` table below starts the runner.

The flag is a guard for you, not against the project. Without `PYFORGE_FLAGS_PATH`, or when it names no file, warden reads the flag tree it finds from the folder you start it in, upwards, so a scan started inside a project that holds its own `src/platform/config/flags.json` reads that one.
:::

Turn the flag on first, in a copy of the flag tree, so that no tracked file changes. From the root of the repository:

```bash
FLAGS_COPY=$(mktemp -d)
cp src/platform/config/flags.json src/platform/config/flag-overlays.json "$FLAGS_COPY"
sed -i '/"dev": {/,/}/s/"pyforge.warden.tea_test_review": "off"/"pyforge.warden.tea_test_review": "on"/' "$FLAGS_COPY/flag-overlays.json"
```

The last command turns the flag on under `dev`, the environment warden reads when `PYFORGE_ENVIRONMENT` is not set. If you set that variable, name its environment instead. Turn the flag on in one environment, not in all three: warden refuses a flag tree that has a flag on in each of them and no date for it, and the scan exits `2`.

Copy both files. The other flags then read as they do from the repository's own tree; a copy of `flags.json` alone reads `pyforge.warden.non_python_ecosystems` off, and the scan leaves out the npm, Go and Cargo lockfiles. Delete the folder when you are done.

Then, in the same shell, name the copy, the scanner and your runner for the one scan:

```bash
PYFORGE_FLAGS_PATH="$FLAGS_COPY/flags.json" \
WARDEN_OPTIONAL_SCANNERS=tea-test-review \
WARDEN_TEA_REVIEW_RUNNER="/absolute/path/to/your-runner" \
pixi run -e pyforge-warden pyforge warden scan <path> --format json
```

`WARDEN_TEA_REVIEW_RUNNER` holds a command line. Quote a word that contains a space, as in a shell; no shell runs it, so variables and pipes in it do nothing. The first word must be an absolute path. A script you name after it needs one too, because the runner does not start in the project. Warden does not read a runner from a configuration key or a file.

The scanned project must also hold a `[modules.tea]` table in `_bmad/custom/config.toml`. Without it, and with the flag on, the scan refuses the scanner with a `config-validation` error and exits `2`.

What your runner has to do:

| Part | Contract |
| --- | --- |
| Arguments | Your own words come first. Warden then adds `--skill bmad-tea-test-review --project-root <dir> --base refs/remotes/origin/main --json <file>`. `<dir>` is the absolute path of the scanned project's root. |
| Work | Run that skill in that project, without prompting, on the test files changed in `<base>...HEAD`, then turn its Markdown report into the JSON below. The skill's `customize.toml` describes the settings for an unattended run: `headless`, `review_files` (the files to review) and `output_file_override` (where the report goes). |
| Working folder | An empty folder that warden makes for the run and deletes after it, not the project: a command that looks a file up in its working folder does not find the project's. Your runner enters the project itself; leave it as you found it. |
| Environment | The environment of the scan, credentials included, plus `NO_COLOR=1` and without `WARDEN_OPTIONAL_SCANNERS` and `WARDEN_TEA_REVIEW_RUNNER`, so that a scan started inside the session does not start the runner again. Standard input is empty. Standard output and standard error are discarded. |
| Output, after a review | One JSON object in `<file>`, UTF-8, at most 1,048,576 bytes: `qualityScore` (a number from 0 to 100), `recommendation` (a string) and `violations` (an object that counts the findings by severity). At least one of the first two must be there. |
| Output, with nothing to review | `{"skipped": true, "reason": "<why>"}` in `<file>`. |
| Exit code | `0` or `1` when the review was made; `1` says it judged the tests poor. Another code says there is no review, whatever the file holds. |
| Time | 1800 seconds. Warden then kills the process it started, but not a session that process started, so give the session a shorter limit of its own. |

For example, a review that found two high and one medium violation:

```json
{"qualityScore": 40, "recommendation": "Request Changes", "violations": {"critical": 0, "high": 2, "medium": 1, "low": 0}}
```

It appears in the report's `advisory` list, with the score, the recommendation and the findings counted by severity:

```json
{"tool": "tea-test-review", "score": 40, "recommendation": "Request Changes", "summary": "tea-test-review: recommendation=Request Changes score=40 violations(critical=0, high=2, low=0, medium=1)"}
```

When there is no review, the list holds a record with `"skipped": true` and the `reason`, and the scan goes on. This is the reason while the flag is off, whether or not a runner is named:

```text
the flag pyforge.warden.tea_test_review is off: to turn it on for one run, copy flags.json and flag-overlays.json from src/platform/config/ into one folder, set it to on under your environment (dev by default) in the copied overlays, and name the copied flags.json in PYFORGE_FLAGS_PATH
```

This is the reason when the flag is on and no runner is named:

```text
no runner is named: set WARDEN_TEA_REVIEW_RUNNER to a command that runs the skill bmad-tea-test-review
```

A runner that does not exist, exits with another code, runs out of time or writes something else is reported the same way. Warden takes escape sequences and control characters out of the text the runner returns, cuts a string after 300 characters, and shows a count that is not a whole number from 0 to 1,000,000 as `unknown`. `--self-check` says whether the `[modules.tea]` table and a runner are there and, when `WARDEN_OPTIONAL_SCANNERS` enables the scanner, says so when the flag is off. It does not start the runner.

## How to tell it worked

Warden composes one status from seven, strongest first. The strongest status any finding reaches is the report's status, and the exit code follows from it.

| Status | Exit | Meaning |
| --- | --- | --- |
| `error` | `2` | The scan could not finish: an unparsable manifest, a missing or failed engine, a bad configuration. |
| `policy-violation` | `1` | A finding breaks the policy. |
| `indeterminate` | `1` | An axis could not be assessed, so no trusted verdict exists. |
| `warn` | `0` | Findings below the blocking threshold, or downgraded by `--warn-only`. |
| `bypassed` | `0` | Findings waived. |
| `clean` | `0` | Assessed, nothing found. |
| `not-applicable` | `0` | Nothing to assess. |

| Exit | Meaning |
| --- | --- |
| `0` | `clean`, `warn`, `bypassed` or `not-applicable`; a healthy `--self-check`. |
| `1` | `policy-violation` or `indeterminate`; a `warn` under `--warn-as-error`. |
| `2` | `error`, a usage error, or an unhealthy `--self-check`. |
| `130` | Interrupted. |

Read the exit code directly (`echo $?`), never through a pipe. `indeterminate` exits `1` on purpose: "could not check" is never reported as a pass.

## Tips

- `--allow-empty` exits `0` when manifests parse but yield nothing to assess. The status stays `indeterminate`.
- `--open-fix-prs` opens remediation pull requests through the forge API. That is outward work: an agent uses `--fix-prs-dry-run`, which plans the same proposals and opens no connection.
- The station's MCP face runs one command, `warden scan <target> --format json`. See [Reach a station's MCP endpoint](reach-a-station-mcp-endpoint.md).
- Every flag, configuration key, status, error kind and exit code is a row of the station contract, `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/contract.md`.
