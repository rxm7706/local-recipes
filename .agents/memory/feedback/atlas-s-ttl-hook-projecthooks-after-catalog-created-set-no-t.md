---
name: "atlas-s-ttl-hook-projecthooks-after-catalog-created-set-no-t"
description: "Test a hook through the framework's own hook manager and on a real session, never only by a direct call"
metadata:
  type: feedback
---

Atlas's TTL hook, ProjectHooks.after_catalog_created, set no TTL on any dataset from the day it was written until atlas Story 2.4 (2026-12-24), and its eight unit tests passed the whole time. They called the method directly with parameters={'ttls': ...}. Two facts about the real call made that worthless. pluggy passes a hook implementation only the arguments it declares without a default value, and the hook gave five of its six arguments a default, so Kedro's call handed it the catalog alone. Kedro passes the parameters argument keyed parameters, params:<name> and params:<name>.<field>, so there is no bare ttls key in it. The tests that found it make the call through Kedro's own hook manager (kedro.framework.hooks.manager._create_hook_manager and _register_hooks) with every argument of the hookspec, and read the result from a real KedroSession of the project on each plane: the session's catalog, the catalog a session run hands its runner, the MCP face's catalog and the Dagster IO managers. The same review found a test of an except branch that never reached the branch: removing the try left every test green. So: for a hook, write one test that goes through the framework's dispatcher and one that builds the real thing; and for a branch a test claims to hold, remove the branch on a copy and see the test fail.

Enforcement: prose — this record
