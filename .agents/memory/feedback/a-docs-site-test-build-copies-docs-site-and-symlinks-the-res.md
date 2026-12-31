---
name: "a-docs-site-test-build-copies-docs-site-and-symlinks-the-res"
description: "Run deck_facts station --help from the script checkout when a build tree links .pixi"
metadata:
  type: feedback
---

A docs-site test build copies docs-site and symlinks the rest of the tree, including .pixi. deck_facts station --help must run pixi from the script checkout when .pixi is a symlink, or pixi refuses a moved environment and the derived ledger drops verb rows.

Enforcement: prose — herald Story 77.2
