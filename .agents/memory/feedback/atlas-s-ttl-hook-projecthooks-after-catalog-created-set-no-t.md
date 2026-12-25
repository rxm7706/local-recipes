---
name: "atlas-s-ttl-hook-projecthooks-after-catalog-created-set-no-t"
description: "Test a hook through the framework's own hook manager and on a real session, never only by a direct call"
metadata:
  type: feedback
---

On a real session, atlas's TTL hook, ProjectHooks.after_catalog_created, set no TTL on any dataset, as measured on 2026-12-24, while its eight unit tests passed. They called the method directly with parameters={'ttls': ...}. Two facts about the real call made that worthless. pluggy passes a hook implementation only the arguments it declares without a default value, and the hook gave five of its six arguments a default, so Kedro's call handed it the catalog alone. Kedro passes the parameters argument keyed parameters, params:<name> and params:<name>.<field>, so there is no bare ttls key in it. No test found either fault. The review of atlas Story 6.3 found the first by asking pluggy which arguments it passes (pluggy._hooks.varnames), and a script on a real session found the second while Story 2.4's fix was being measured. The tests Story 2.4 added would have found both: they make the call through Kedro's own hook manager (kedro.framework.hooks.manager._create_hook_manager and _register_hooks) with every argument of the hookspec, and read the result from a real KedroSession of the project on each plane: the session's catalog, the catalog a session run hands its runner, the MCP face's catalog and the Dagster IO managers. So: for a hook, write one test that goes through the framework's dispatcher and one that builds the real thing.

Enforcement: prose — this record
