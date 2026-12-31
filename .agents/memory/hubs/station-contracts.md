# Station contracts and their meta-tests

Read when: adding or renaming a station's CLI command, exit code, feature flag or output stream.

## Entries

- [a-new-feature-flag-in-src-platform-config-flags-json-must-jo](../feedback/a-new-feature-flag-in-src-platform-config-flags-json-must-jo.md) — Add a new flags.json key to core test_flags.py and platform _SHIPPED_BOOLEANS; only Platform CI checks the second
- [bind-station-exit-constants-with-a-meta-test](../feedback/bind-station-exit-constants-with-a-meta-test.md) — Keep station exit constants as integer literals and bind them to pyforge.core with a meta-test
- [renaming-a-station-command-sweeps-readiness-and-docs](../feedback/renaming-a-station-command-sweeps-readiness-and-docs.md) — Renaming a station command updates machine-readiness.yaml's argv and the docs, skills, Frames and transcripts naming it
- [guard-a-missing-stderr-in-cli-output](../feedback/guard-a-missing-stderr-in-cli-output.md) — Guard sys.stderr is None and swallow OSError/ValueError; print(file=sys.stderr) lands on stdout when fd 2 is closed
- [exit-zero-is-not-a-verdict](../feedback/exit-zero-is-not-a-verdict.md) — Read the verb's own verdict field, not its exit code; some CLIs exit 0 on failure and some exit 2 on ERROR
- [mcp-sdk-kwargs-becomes-required-field](../reference/mcp-sdk-kwargs-becomes-required-field.md) — The mcp SDK's @server.tool() turns **kwargs into one required field of that name; declare an explicit payload dict
- [retiring-a-doctor-source-removes-it-from-every-place-that-na](../feedback/retiring-a-doctor-source-removes-it-from-every-place-that-na.md) — Retire a Doctor source everywhere at once: Source and schema value, registry, dispatch, detectors, task, contract, decks
- [a-station-s-refusal-or-finding-text-is-quoted-outside-its-pa](../feedback/a-station-s-refusal-or-finding-text-is-quoted-outside-its-pa.md) — Before rewording a refusal text, grep every surface that quotes it and hold the quote against the constant
- [a-new-or-renamed-station-command-must-follow-the-one-grammar](../feedback/a-new-or-renamed-station-command-must-follow-the-one-grammar.md) — A new station command follows the grammar and takes --format/--json, or is exempt with a reason; never a known-gaps row
- [doctor-ticket-tree-shapes-must-register-story-slug-result-md](../feedback/doctor-ticket-tree-shapes-must-register-story-slug-result-md.md) — Ticket-tree story result classify before story leaf
- [story-96-3-removed-shipped-clocks-and-shipped-booleans-the-f](../feedback/story-96-3-removed-shipped-clocks-and-shipped-booleans-the-f.md) — Keep shipped flag keys as text in core and platform flag tests for flag-gate
- [story-241-2-steward-reads-the-prove-rows-gate-switch-from-or](../feedback/story-241-2-steward-reads-the-prove-rows-gate-switch-from-or.md) — Steward reads pyforge.steward.gate.prove_rows from origin/main in prove_rows_gate.py and does not import pyforge.doctor
- [when-a-story-sets-detector-none-and-drops-a-detector-from-de](../feedback/when-a-story-sets-detector-none-and-drops-a-detector-from-de.md) — A retired detector drops its LIVE_TASKS row; a gate flag's residual CLI must honor ON skip and OFF fallback
- [doctor-sources-must-not-hold-a-judged-station-package-string](../feedback/doctor-sources-must-not-hold-a-judged-station-package-string.md) — Keep a judged station flag key out of doctor sources; read it from a doctor module outside sources/
- [story-241-3-steward-reads-the-detectors-sweep-gate-switch-fr](../feedback/story-241-3-steward-reads-the-detectors-sweep-gate-switch-fr.md) — Steward reads pyforge.steward.gate.detectors_sweep from origin/main in detectors_sweep_gate.py
- [scripts-detectors-py-lists-a-detector-as-skipped-from-the-ga](../feedback/scripts-detectors-py-lists-a-detector-as-skipped-from-the-ga.md) — Detector skip listing reads origin/main, not the branch flags.json
- [derived-oracle-rows-reads-stewrd-cap-ids-from-a-steward-test](../feedback/derived-oracle-rows-reads-stewrd-cap-ids-from-a-steward-test.md) — A new steward test that cites a STEWRD-CAP id must join that capability oracle row
