# CI shards and durations files

Read when: sharding a suite in CI or writing a tests/durations/*.json file.

## Entries

- [write-durations-files-from-runner-times](../feedback/write-durations-files-from-runner-times.md) — Write tests/durations/*.json from the CI runner's times; a laptop's times do not balance the runner's shards
- [simulate-a-split-offline-before-pushing-durations](../feedback/simulate-a-split-offline-before-pushing-durations.md) — Score a durations file offline with pytest-split's duration_based_chunks per && segment before pushing it
- [write-durations-path-with-an-equals-sign](../feedback/write-durations-path-with-an-equals-sign.md) — Write --durations-path=<path> with '='; a bare path value can move pytest's rootdir
- [pass-pytest-split-options-only-with-more-than-one-shard](../feedback/pass-pytest-split-options-only-with-more-than-one-shard.md) — Pass pytest-split options only when a job has more than one shard, and check no shard of any segment is empty
- [read-shard-times-over-several-runs](../feedback/read-shard-times-over-several-runs.md) — Read shard times over at least two runs before calling a shard or a change slow; runner noise is large
- [a-durations-only-pr-runs-none-of-its-jobs](../feedback/a-durations-only-pr-runs-none-of-its-jobs.md) — Read a durations-file change on the next PR that touches the station; a durations-only PR runs none of those jobs
- [add-pytest-split-to-a-newly-sharded-feature](../feedback/add-pytest-split-to-a-newly-sharded-feature.md) — Add pytest-split to a newly sharded station's pixi feature; only CI runs sharded and sees it missing
- [move-a-renamed-tests-durations-key](../feedback/move-a-renamed-tests-durations-key.md) — Renaming a test moves its durations key: store its module into an empty path and move only those keys
- [name-shard-artifacts-per-group](../feedback/name-shard-artifacts-per-group.md) — Upload one coverage artifact per shard named <half>-<group> and check the gate's glob reads them all
