---
name: "steward-s-test-station-tests-trigger-map-py-statically-reads"
description: "In a package half, compare against the tests' own folder; passing parents[N] (repo root) to a call fails the trigger map"
metadata:
  type: feedback
---

Steward's test_station_tests_trigger_map.py statically reads every test file: a value derived as the repo root (Path(__file__).resolve().parents[N], or a parents loop looking for pixi.toml) that is passed to a call, list or dict counts as handing the repo root to the code under test, and the package half must read nothing outside its package unless ROOT_HANDOFF_INPUTS declares it. It ran only in the full preflight's pyforge-steward-live-test lane, after herald Story 73.1's conftest passed parents[5] to a path comparison (2026-12-05). When a check needs only a directory inside the checkout, use the tests' own directory (Path(__file__).resolve().parent): it shares a directory below / with another path exactly when the checkout does.
