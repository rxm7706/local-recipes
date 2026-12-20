# v1 feedstock trackers

Operator checklists for the conda-forge `meta.yaml` to `recipe.yaml` conversion. Each feedstock has a compare link, the version and build number to put on the pull request, and eight checkboxes a later run can mark from the `feedstock:` and `step:` comments.

These files stay here, next to each other, and are edited in place. They are not Diátaxis pages. The docs site publishes only `docs/tutorials/`, `docs/how-to/`, `docs/reference/`, and `docs/explanation/`, so this directory is not on the site.

| File | Who |
|---|---|
| `sole-maintainer-v1-tracker.md` | Feedstocks whose CODEOWNERS line is only `@rxm7706` |
| `co-maintainer-v1-tracker.md` | Feedstocks `@rxm7706` maintains with someone else |

The OT FT distribution (`ot-ai/ot-conda-dists` `distributions/ft.toml`) is split into two lists that together cover every identity in that file.

| File | Who |
|---|---|
| `ot-conda-lob.md` | Identities that carry a line of business |
| `ot-conda-nonapp.md` | Identities with no line of business. Not written yet. |
