---
name: "pixi-env-repair-needs-env-dir-delete"
description: "Repair a corrupted pixi env by deleting its whole env directory; pixi install --frozen over it repairs nothing"
metadata:
  type: feedback
---

When files are missing from an environment's `site-packages` while its `conda-meta/*.json` records still claim them, `pixi install -e <env> --frozen` reports success and repairs nothing. Deleting the broken packages' records only drops those packages from the env, because pixi reconciles against its own ledger, `.pixi/envs/<env>/conda-meta/pixi`; deleting that file as well is still not enough.

**Why:** on 2026-09-02 the `platform-ci-test` environment had 5,832 files missing across 45 packages (pytest, celery, django-allauth, mypy, sphinx). Two `pixi install` runs left it broken; deleting the environment directory fixed it in one run.

**How to apply:** do not trust a green `pixi install` on an environment that just failed to import a package it declares; verify with a real import. If the prefix is inconsistent, delete `.pixi/envs/<env>` by its literal path from the repo root, then `pixi install -e <env> --frozen`. The env is derived from the lock, so this is reversible and fast with a warm package cache; if the rattler package cache was pruned too, the reinstall needs network. To detect the state, walk every `conda-meta/*.json` and check that each declared `files:` entry exists in the prefix.
