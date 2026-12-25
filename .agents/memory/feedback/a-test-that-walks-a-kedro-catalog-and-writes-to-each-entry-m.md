---
name: "a-test-that-walks-a-kedro-catalog-and-writes-to-each-entry-m"
description: "A test that writes into every catalog store must refuse a path outside its own temporary folder"
metadata:
  type: feedback
---

A test that walks a Kedro catalog and writes to each entry must assert, before the first load or save, that the entry's path lies under its own temporary folder. A data-root variable is not enough: conf/local/catalog.yml can name a store by an absolute path, and the test then writes over the operator's data and passes. The review of atlas Story 10.8 showed it on a copy: a 27 byte file became parquet. A load writes too, when it leaves a marker beside a missing file, so the assertion comes before it.

Enforcement: prose — the reviewer of the change
