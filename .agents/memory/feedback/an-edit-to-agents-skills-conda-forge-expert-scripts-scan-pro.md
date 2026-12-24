---
name: "an-edit-to-agents-skills-conda-forge-expert-scripts-scan-pro"
description: "Editing scan_project.py or github_version_checker.py moves a line doctor's hygiene test pins; move the pin too"
metadata:
  type: feedback
---

An edit to `.agents/skills/conda-forge-expert/scripts/scan_project.py` or `github_version_checker.py` that adds or removes lines above a known finding turns doctor's live lane red, and the skill's own suite stays green. Doctor's `src/shared/packages/pyforge-doctor/tests/unit/test_live_checks_env_hygiene.py` pins two known credential findings in those scripts by file, line and variable (`_KNOWN_PRE_EXISTING`), so that a third finding still fails. On 2026-12-23 the upstream-audit fixes moved the `OCI_REGISTRY_TOKEN` line of `scan_project.py` from 1899 to 1912; the offline skill suite passed and the full preflight failed in `pyforge-doctor-live-test`. After such an edit, run that test in the `pyforge-doctor` environment and move the pinned line in the same change. The finding itself (a token sent to the registry the image reference names, with no host check) is still open.

Enforcement: detector — src/shared/packages/pyforge-doctor/tests/unit/test_live_checks_env_hygiene.py
