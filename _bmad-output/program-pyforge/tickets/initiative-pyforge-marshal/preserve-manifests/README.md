# Preserve manifests (marshal)

Operator-facing JSON records of the refs that preserved work sits under. CI does not produce them.

- **`legacy-preserve-promote-2026-10-22.json`** lists the older preservation refs, the archive tag each one has or
  needs, and whether the operator has reviewed the row.
- **`scripts/orphan_tip_archive.py`** writes its own dated manifest here, for branch tips that nothing else reaches. It
  is a dry run unless `--execute` is given, which writes local archive tags only. Run it on the primary checkout.
- Pushing a tag is a separate act: `marshal preserve push` passes it through the content gate, on the operator's
  confirmation.
