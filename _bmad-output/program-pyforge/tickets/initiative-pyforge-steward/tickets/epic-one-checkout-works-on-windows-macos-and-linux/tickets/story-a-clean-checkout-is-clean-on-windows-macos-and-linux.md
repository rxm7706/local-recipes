---
id: 1
type: story
title: "a clean checkout is clean on Windows, macOS and Linux"
parent: epic-one-checkout-works-on-windows-macos-and-linux
covers: [STEWRD-CAP-217, STEWRD-REQ-90, STEWRD-REQ-93]
after: []
refined: false
hitl: false
risk: medium
flag-exempt: no-new-user-surface   # files, attributes and one workflow
surface: ["docs/how-to/set-up-macos-windows-or-linux.md", ".gitattributes", "src/platform/.gitattributes", ".gitignore", "recipes/Pillow/**", "recipes/Pydantic-SQLAlchemy/**", "src/shared/packages/pyforge-warden/tests/**", "src/shared/packages/pyforge-steward/tests/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/marshal-policy.toml", ".github/workflows/checkout-portability.yml", "docs/governance/ci-surfaces.yaml", "docs/reference/github-workflows.md", "scripts/pixi_version_registry.py", "_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/oracle-map.md"]
---

# a clean checkout is clean on Windows, macOS and Linux

## Description

Three pairs of folders differ only in the case of their names, and most text files have no line-ending rule. On macOS and Windows a fresh checkout then shows changes that nobody made. This Story removes the pairs, gives every text file one rule, and proves it on GitHub's free runners.

## Requirements

- **STEWRD-REQ-90 — one folder:** The tree shall hold only the lowercase folder of each pair: `recipes/pillow`, `recipes/pydantic-sqlalchemy`, and the same Pydantic folder in warden's test corpus.
- **STEWRD-REQ-90 — line endings:** `.gitattributes` shall give LF to every text file, CRLF to `*.bat` and `*.cmd`, and no conversion to `*.patch`, `*.diff` and `*.age`.
- **STEWRD-REQ-90 — one rule file:** `src/platform/.gitattributes` shall go, because its one line overrides the root rules for that folder.
- **STEWRD-REQ-90 — no stored change:** WHEN the line-ending rule changes, `git add --renormalize .` shall change no stored file.
- **STEWRD-REQ-90 — litter:** `.gitignore` shall ignore `desktop.ini` and `._*`.
- **STEWRD-REQ-90 — private copies:** `.gitignore` shall ignore each copy of a private file: `.env.*`, `.env-*`, `.env~`, `.secrets*`, `settings.local.json*`, `*.local.env*` and `machine_setup-*`.
- **STEWRD-REQ-93 — clean checkout:** WHEN a pull request changes a file the workflow watches, `checkout-portability` shall check the repository out on `ubuntu-latest`, `macos-latest` and `windows-latest`.
- **STEWRD-REQ-93 — dirty:** IF `git status --porcelain` prints a line after the checkout, THEN the workflow shall fail and print it.
- **STEWRD-REQ-93 — links:** IF a tracked link is not a link on that system, or does not resolve, THEN the workflow shall fail and name it.
- **STEWRD-REQ-93 — cost:** The workflow shall use only GitHub's free standard runners.

## Invariants & Boundaries

- Must not change: the text of any stored file, except the removed ones.
- The Windows job sets git's `core.longpaths` before its checkout, as `test-windows.yml` does: 13 paths pass 259 characters under the runner's folder, and the checkout itself would fail.
- Shown red first: the workflow lands on the branch before the folders go. Only the Pillow pair holds files of the same name, so only that pair shows red here; Story 211.2 shows all three.
- Marshal's policy test refuses a line that matches no file, so three lines leave `marshal-policy.toml` in the same commit: the two removed folders and `src/platform/.gitattributes`.
- `recipes/pillow` stays incomplete until Story 211.3; both land in one pull request.
- Warden's corpus is warden's surface: its memlog gets a `Surface reconcile` line and a scoped stamp.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| red first | the workflow on the branch before the removals | macOS and Windows jobs fail and name the Pillow files | the run, linked in the result file |
| clean checkout | the workflow after the removals | three green jobs | the run |
| no stored change | `git add --renormalize .` on a temporary index | only the files this Story edits differ | the Story's proof |
| private copies | `git check-ignore` on a dated copy of each private file | each is ignored | a meta-test, red first |
| corpus | warden's corpus regression | passes; the unparseable rate moves only by the removed duplicate | `src/shared/packages/pyforge-warden/tests` |

Verify: `checkout-portability` is red on macOS and Windows before the removals and green on all three systems after them

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-one-checkout-works-on-windows-macos-and-linux/epic-one-checkout-works-on-windows-macos-and-linux.md
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md, STEWRD-CAP-217
- dream — docs/dreams/pyforge-steward.md, 2026-12-26
