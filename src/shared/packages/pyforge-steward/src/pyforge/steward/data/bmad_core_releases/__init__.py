# ARCHIVED by steward Story 165.1. The per-version 6.x release catalogs (X.Y.Z.yaml) the upgrade duty's 6.x
# pre-flight read. Since the duty moved to v7 no steward code reads them: a v7 target is read from its own records
# (retired.toml, customize.toml, bmod.toml, migration-*.toml) and no catalog is written for it. One test of the
# recipe skill still reads them: .agents/skills/conda-forge-expert/tests/meta/test_no_retired_bmad_skill_ids.py globs
# this folder and checks each catalog's skill_renames. They stay, as tracked files, while that test, the how-to, the
# Spec's pages and steward's citation test cite them; nothing new is added here.
