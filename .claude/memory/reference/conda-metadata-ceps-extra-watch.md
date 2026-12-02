---
name: "conda-metadata-ceps-extra-watch"
description: "Put conda package metadata in its CEP home, not recipe extra:; on CEP 63 ratification move factory purls to about.purls"
metadata:
  type: reference
---

Recipe `extra:` is the wrong home for nearly all package metadata; each class has, or expects, a CEP-defined home. Map from two research runs on 2026-06-19:

- CEP 34: the package's `info/` (about.json, index.json, paths.json, run_exports.json, recipe/).
- CEP 36 and 38: channel-served repodata.json and channeldata.json.
- CEP 12: run_exports served as run_exports.json; build infrastructure reads it from the channel.
- CEP 27: publish attestation in an external Sigstore bundle beside the `.conda` (rattler-build `--generate-attestation`); for a sole-maintained feedstock the lever is attestation in feedstock CI.
- CEP 31: build provenance, filled in by the build tool under info/about.json's own `extra`, never hand-authored. Recipe-authoring provenance has no CEP, so the factory's own `cfe-*` fields do not collide with it.

conda-forge-expert already records the SBOM half (its home is `conda-meta/` per the unratified CEP #127) and the attestation half.

**Why:** a field in recipe `extra:` reaches no consuming tool for these classes, and mirroring some of them there (run_exports, an SBOM) is wrong, not merely inert.

**How to apply:** before adding a metadata field to recipes, find its home above. Watch CEP 63 (PURLs; an open draft as of 2026-06-05), whose target is recipe `about.purls`, then PackageRecord, then repodata. On ratification: (1) move the purls from the factory's local-only, stripped-before-push `extra.cfe-purls` to `about.purls`; (2) re-check the `pkg:conda` form. The draft used a channel namespace with build and platform qualifiers, upstream purl-spec uses `pkg:conda/<name>@<ver>?channel=&subdir=`, and the factory writes `?channel=conda-forge` only (conda-forge-expert G98).
