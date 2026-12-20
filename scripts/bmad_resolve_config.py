#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# ///
"""Resolve BMad's central TOML layers to JSON, with the local-recipes per-project overlay.

The estate's own copy (steward Story 164.2, STEWRD-CAP-192) of the multi-project logic the 6.x
``_bmad/scripts/resolve_config.py`` carried. v7 setup writes its own ``resolve_config.py`` and ``config_utils.py``
into ``_bmad/scripts/``, so this copy is self-contained: the strict TOML loading and the structural merge it took
from the 6.x ``config_utils.py`` are copied in below. It is kept until marshal's Story 139.1 gives project
addressing its v7 home.

    python scripts/bmad_resolve_config.py --project-root . [--key core.output_folder] [--project <slug>]

Layers, highest priority last:

  1. {project-root}/_bmad/config.toml                                   (team; required)
  2. {project-root}/_bmad/config.user.toml                              (user)
  3. {project-root}/_bmad/custom/config.toml                            (custom team, global)
  4. {project-root}/_bmad/custom/config.user.toml                       (custom user, global)
  5. {project-root}/_bmad-output/projects/<slug>/.bmad-config.toml      (project team)  [if a project resolves]
  6. {project-root}/_bmad-output/projects/<slug>/.bmad-config.user.toml (project user)  [if a project resolves]

Active project (only layers 5 and 6 read it):
  a. --project <slug>                              (per call; highest priority)
  b. BMAD_ACTIVE_PROJECT environment variable
  c. {project-root}/_bmad/custom/.active-project   (one-line slug marker, gitignored)
  d. none: layers 5 and 6 are skipped.

EXIT  0 resolved · 1 a layer cannot be used · 2 an invalid project slug
"""

import argparse
import json
import os
import re
import sys
import tomllib
from collections.abc import Iterable
from pathlib import Path
from typing import Any

# ---- copied from the 6.x _bmad/scripts/config_utils.py (strict TOML layers, structural merge) ----


class ConfigError(ValueError):
    """Raised when a present configuration layer cannot be used safely."""


_KEYED_MERGE_FIELDS = ("code", "id")


def load_toml(path: Path, *, required: bool = False) -> dict[str, Any]:
    """Load a TOML table, allowing absence only for optional layers."""
    if not path.exists():
        if required:
            raise ConfigError(f"required TOML file not found: {path}")
        return {}
    if not path.is_file():
        raise ConfigError(f"TOML layer is not a file: {path}")
    try:
        with path.open("rb") as stream:
            parsed = tomllib.load(stream)
    except tomllib.TOMLDecodeError as error:
        raise ConfigError(f"failed to parse {path}: {error}") from error
    except OSError as error:
        raise ConfigError(f"failed to read {path}: {error}") from error
    if not isinstance(parsed, dict):
        raise ConfigError(f"TOML layer did not parse to a table: {path}")
    return parsed


def _detect_keyed_merge_field(items: list[Any]) -> str | None:
    if not items or not all(isinstance(item, dict) for item in items):
        return None
    for candidate in _KEYED_MERGE_FIELDS:
        if all(candidate in item for item in items):
            for item in items:
                value = item[candidate]
                if not isinstance(value, str):
                    raise ConfigError(
                        f"keyed array identifier `{candidate}` must be a string, "
                        f"got {type(value).__name__}"
                    )
                if not value:
                    raise ConfigError(
                        f"keyed array identifier `{candidate}` must not be empty"
                    )
            return candidate
    return None


def _merge_arrays(base: list[Any], override: list[Any]) -> list[Any]:
    keyed_field = _detect_keyed_merge_field(base + override)
    if keyed_field is None:
        return list(base) + list(override)

    result: list[Any] = []
    index_by_key: dict[str, int] = {}
    for item in base:
        copied = dict(item)
        index_by_key[copied[keyed_field]] = len(result)
        result.append(copied)
    for item in override:
        copied = dict(item)
        key = copied[keyed_field]
        if key in index_by_key:
            result[index_by_key[key]] = copied
        else:
            index_by_key[key] = len(result)
            result.append(copied)
    return result


def structural_merge(base: Any, override: Any) -> Any:
    """Merge tables recursively, keyed table arrays by identity, and append other arrays."""
    if isinstance(base, dict) and isinstance(override, dict):
        result = dict(base)
        for key, value in override.items():
            result[key] = structural_merge(result[key], value) if key in result else value
        return result
    if isinstance(base, list) and isinstance(override, list):
        return _merge_arrays(base, override)
    return override


def merge_layers(layers: Iterable[dict[str, Any]]) -> dict[str, Any]:
    merged: dict[str, Any] = {}
    for layer in layers:
        merged = structural_merge(merged, layer)
    return merged


def load_central_config(project_root: Path) -> dict[str, Any]:
    bmad_dir = project_root / "_bmad"
    return merge_layers(
        (
            load_toml(bmad_dir / "config.toml", required=True),
            load_toml(bmad_dir / "config.user.toml"),
            load_toml(bmad_dir / "custom" / "config.toml"),
            load_toml(bmad_dir / "custom" / "config.user.toml"),
        )
    )


# ---- the multi-project resolver ----


_MISSING = object()

_SLUG_PATTERN = re.compile(r"^[a-z0-9][a-z0-9_-]*$")


def write_json_stdout(output) -> None:
    """Pin stdout to UTF-8 — a Windows cp1252 default cannot encode emoji icons."""
    reconfigure = getattr(sys.stdout, "reconfigure", None)
    if reconfigure is not None:
        reconfigure(encoding="utf-8")
    sys.stdout.write(json.dumps(output, indent=2, ensure_ascii=False) + "\n")


def extract_key(data, dotted_key: str):
    current = data
    for part in dotted_key.split("."):
        if isinstance(current, dict) and part in current:
            current = current[part]
        else:
            return _MISSING
    return current


def resolve_active_project(project_root: Path, cli_project: str | None) -> str | None:
    """
    Resolve the active project slug using the documented precedence:
      1. --project flag (cli_project)
      2. BMAD_ACTIVE_PROJECT env var
      3. _bmad/custom/.active-project marker file
      4. None
    Validates slug format (lowercase alphanumeric + hyphens/underscores).
    Returns the slug, or None if no active project is set.
    """
    candidates = [
        ("--project flag", cli_project),
        ("BMAD_ACTIVE_PROJECT env", os.environ.get("BMAD_ACTIVE_PROJECT")),
    ]
    marker_path = project_root / "_bmad" / "custom" / ".active-project"
    if marker_path.exists():
        try:
            marker_value = marker_path.read_text(encoding="utf-8").strip()
            candidates.append((f"{marker_path}", marker_value or None))
        except OSError as error:
            sys.stderr.write(f"warning: failed to read {marker_path}: {error}\n")

    for source, value in candidates:
        if not value:
            continue
        if not _SLUG_PATTERN.match(value):
            sys.stderr.write(
                f"error: invalid project slug from {source}: {value!r} "
                f"(expected lowercase alphanumeric + hyphens/underscores)\n"
            )
            sys.exit(2)
        return value
    return None


def main() -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Resolve BMad central config using up-to-six-layer TOML merge "
            "with optional per-project overlay."
        )
    )
    parser.add_argument(
        "--project-root",
        "-p",
        required=True,
        help="Absolute project root containing _bmad/",
    )
    parser.add_argument(
        "--key",
        "-k",
        action="append",
        default=[],
        help="Dotted field path to resolve (repeatable). Omit for full dump.",
    )
    parser.add_argument(
        "--project",
        help=(
            "Active project slug — overrides BMAD_ACTIVE_PROJECT env and the "
            ".active-project marker for this call."
        ),
    )
    parser.add_argument(
        "--show-active-project",
        action="store_true",
        help="Print the resolved active project slug to stderr (debug).",
    )
    args = parser.parse_args()

    project_root = Path(args.project_root).resolve()

    try:
        merged = load_central_config(project_root)

        active_project = resolve_active_project(project_root, args.project)
        if args.show_active_project:
            sys.stderr.write(f"active_project: {active_project or '(none)'}\n")

        if active_project:
            project_dir = project_root / "_bmad-output" / "projects" / active_project
            merged = structural_merge(
                merged, load_toml(project_dir / ".bmad-config.toml")
            )
            merged = structural_merge(
                merged, load_toml(project_dir / ".bmad-config.user.toml")
            )
            # Surface the active project for downstream consumers.
            if isinstance(merged, dict):
                merged.setdefault("active_project", active_project)
    except ConfigError as error:
        sys.stderr.write(f"error: {error}\n")
        return 1

    output = merged
    if args.key:
        output = {}
        for key in args.key:
            value = extract_key(merged, key)
            if value is not _MISSING:
                output[key] = value
    write_json_stdout(output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
