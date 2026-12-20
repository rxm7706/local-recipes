---
name: "du-counts-each-inode-once-per-invocation-and-pixi-hardlinks"
description: "Measure one pixi env's size with du -sm on that env alone; one du over several envs counts shared hardlinks once"
metadata:
  type: feedback
---

`du` counts each inode once per invocation, and pixi hardlinks package files from its cache into every environment. `du -sm .pixi/envs/*` therefore credits shared files to whichever env it reads first: the Guild read 2,031 MiB that way and 2,749 MiB measured alone, which is how `estate verify` measures STEWRD-CAP-5's bound.

**Why:** 2026-12-04: a 'main measured about 1,799 MB before the refresh' figure in a hand-off did not hold; the Guild alone measured 2,412 MiB on `origin/main` before the refresh.

**How to apply:** for a bound or a before/after, run `du -sm .pixi/envs/<env>` by itself, on both sides. For per-package attribution, sum the file blocks listed in each `conda-meta/*.json`, counting each inode once.
