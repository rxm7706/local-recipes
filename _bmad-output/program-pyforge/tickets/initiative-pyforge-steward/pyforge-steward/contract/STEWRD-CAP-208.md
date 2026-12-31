# Contract — STEWRD-CAP-208

| `0` | `preflight.EXIT_OK` | `python -m pyforge.steward.preflight` | Every selected lane passed; with `--fix`, nothing the branch changes needed a fix. | STEWRD-CAP-159, STEWRD-CAP-208 |
| `1` | `preflight.EXIT_LANE_RED` | `python -m pyforge.steward.preflight` | A lane failed; with `--fix`, the commit hook's fixes (`scripts/precommit_ruff_fix.py`, which stages nothing) changed a file of the branch, each named, or left lint ruff cannot fix, each named at its line (Story 169.1). | STEWRD-CAP-159, STEWRD-CAP-208 |
| `2` | `preflight.EXIT_CONFIG` | `python -m pyforge.steward.preflight` | The lane graph or the scope could not be read, or a lane's CI job runs a lane before it that `pr-preflight-lanes` does not declare (`CI_LANE_SETUP`); with `--fix`, the fixes could not run (no ruff, no base ref). | STEWRD-CAP-159, STEWRD-CAP-208 |
