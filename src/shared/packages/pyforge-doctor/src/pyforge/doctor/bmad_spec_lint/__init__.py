"""BMAD-METHOD's specification linter, carried in Doctor's package (doctor Story 87.1, DOCTOR-CAP-114).

``spec_lint.py`` and the ``frontmatter.py`` it imports are BMAD-METHOD v7.2.1's
``skills/method/bmod-method/scripts/`` files, byte for byte (commit 5b9138e610fb5f9d16e302b4be3f5f031f440864), under
the MIT licence in ``LICENSE`` beside them. v7.2.1 is the last release that ships the linter: v7.3.0 ships none and
its install deletes the copy under ``_bmad/method/scripts/``, which is where the ``spec-lint`` source read it before.

The two files are run as a script (``sources/spec_lint.py`` runs ``spec_lint.py`` by its path), never imported, and
no formatter or linter of this repository reads them: a change to either is a change to the gate's rules, which is a
Story of its own. ``tests/unit/test_sources_store.py`` holds each to its digest.
"""
