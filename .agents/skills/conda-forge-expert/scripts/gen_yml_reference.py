#!/usr/bin/env python3
"""gen_yml_reference.py — auto-generate exhaustive Markdown references for
conda-forge.yml and recipe.yaml from their upstream JSON Schemas.

Outputs to:
  .agents/skills/conda-forge-expert/reference/conda-forge-yml-reference-full.md
  .agents/skills/conda-forge-expert/reference/recipe-yaml-reference-full.md

The curated *-reference.md files (hand-written, opinionated subset with
"when to use" rationale + canonical shapes) remain authoritative for
judgment calls. These *-reference-full.md files mirror every schema key
for completeness — link to them from the curated docs.

Usage:
    python gen_yml_reference.py                         # fetch live, write both
    python gen_yml_reference.py --target conda-forge    # one target only
    python gen_yml_reference.py --target recipe         # one target only
    python gen_yml_reference.py --schema-file recipe=path.json   # air-gapped
    python gen_yml_reference.py --target conda-forge \
        --schema-file conda-forge=a.json --schema-file bot=b.json \
        --schema-file linter-messages=c.json                     # air-gapped
    python gen_yml_reference.py --dry-run               # stdout, no write
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.request
from pathlib import Path
from typing import Any

_SCRIPTS_DIR = str(Path(__file__).resolve().parent)
if _SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, _SCRIPTS_DIR)
from _paths import get_skill_root  # noqa: E402

# Marker walk via _paths, never a hand-rolled parents[N]: this script is copied
# into the compiled cfe-recipe-lifecycle slice two directories deeper, where
# parents[4] resolved one level short and the embedded default below diverged
# (the slice-2 equivalence harness's "known path-depth bug", fixed v8.85.2).
# The skill's own folder, the real one under .agents/skills/ (steward Story 164.12).
REFERENCE_DIR = get_skill_root() / "reference"

SCHEMAS = {
    "conda-forge": {
        "url": "https://raw.githubusercontent.com/conda-forge/conda-smithy/main/conda_smithy/data/conda-forge.json",
        "out_name": "conda-forge-yml-reference-full.md",
        "title": "conda-forge.yml — Full Schema Reference",
        "curated": "conda-forge-yml-reference.md",
        "intent": "Per-feedstock + per-recipe smithy config. Consumed by `conda smithy rerender` and `conda-smithy lint`.",
        "messages_url": "https://raw.githubusercontent.com/conda-forge/conda-smithy/main/conda_smithy/data/linter-messages.json",
    },
    "recipe": {
        "url": "https://raw.githubusercontent.com/prefix-dev/recipe-format/main/schema.json",
        "out_name": "recipe-yaml-reference-full.md",
        "title": "recipe.yaml — Full Schema Reference (rattler-build / recipe-v1)",
        "curated": "recipe-yaml-reference.md",
        "intent": (
            "Recipe v1 spec. Consumed by `rattler-build` and the conda-forge v1 recipe pipeline.\n\n"
            "Two defaults in the schema are wrong: it gives `error` for `overlinking_behavior` and "
            "`overdepending_behavior`; rattler-build's own default for both is `ignore`."
        ),
    },
}

# The sources the conda-forge.yml page reads beside its schema: the schema its `bot` key points at, and
# conda-smithy's lint messages. Each takes a local file through `--schema-file`, as a target does.
LINT_MESSAGES = "linter-messages"
COMPANIONS = ("bot", LINT_MESSAGES)


def fetch_schema(url: str, *, timeout: int = 30) -> dict:
    req = urllib.request.Request(url, headers={"User-Agent": "cfe-gen-yml-reference/1.0"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.load(resp)


def load_source(name: str, url: str, files: dict[str, Path]) -> dict:
    """The JSON of one source: the local file given for ``name``, else ``url``. A failure names the source."""
    path = files.get(name)
    print(f"[{name}] loading ({'file: ' + str(path) if path else 'live fetch'})...", file=sys.stderr)
    try:
        return json.loads(path.read_text()) if path else fetch_schema(url)
    except Exception as e:
        print(f"[{name}] failed to load {path or url}: {e}", file=sys.stderr)
        sys.exit(2)


def external_refs(schema: dict) -> dict[str, str]:
    """The top-level keys whose whole body is a ``$ref`` to another file, with its address."""
    refs = {name: body.get("$ref", "") for name, body in schema.get("properties", {}).items()}
    return {name: ref for name, ref in refs.items() if ref.startswith(("http://", "https://"))}


def inline_external_refs(schema: dict, loaded: dict[str, dict]) -> dict:
    """``schema`` with each key of ``loaded`` replaced by the schema its ``$ref`` points at.

    The definitions of the loaded schema join the root's, because its own ``#/$defs/`` references then
    resolve there. Two definitions of one name cannot both be kept, so that is refused.
    """
    out = {**schema, "properties": dict(schema["properties"]), "$defs": dict(collect_defs(schema))}
    for name, external in loaded.items():
        defs = collect_defs(external)
        clash = sorted(set(defs) & set(out["$defs"]))
        if clash:
            raise ValueError(f"the schema of `{name}` defines {', '.join(clash)}, which the page already has")
        out["$defs"].update(defs)
        body = {k: v for k, v in external.items() if k not in ("$defs", "definitions", "$schema", "title")}
        kept = {k: v for k, v in schema["properties"][name].items() if k != "$ref"}
        out["properties"][name] = {**body, **kept}
    return out


def resolve_ref(ref: str, root: dict) -> dict:
    if not ref.startswith("#/"):
        return {}
    node: Any = root
    for part in ref[2:].split("/"):
        part = part.replace("~1", "/").replace("~0", "~")
        if part not in node:
            return {}
        node = node[part]
    return node


def resolve_chain(body: dict, root: dict, *, depth: int = 0) -> dict:
    if depth > 6 or not isinstance(body, dict):
        return body if isinstance(body, dict) else {}
    if "$ref" in body:
        return resolve_chain(resolve_ref(body["$ref"], root), root, depth=depth + 1)
    return body


def repr_default(v: Any) -> str:
    try:
        return json.dumps(v)
    except (TypeError, ValueError):
        return str(v)


def slugify(name: str) -> str:
    """The anchor GitHub gives a heading: it keeps the underscore and drops ``$`` and ``.``."""
    return re.sub(r"[^\w\- ]", "", name.lower()).replace(" ", "-")


def describe_type(schema: dict, root: dict, *, depth: int = 0) -> str:
    """One-line type description with $ref resolution and combinator support."""
    if depth > 5 or not isinstance(schema, dict):
        return "_(deep)_"
    if "$ref" in schema:
        name = schema["$ref"].split("/")[-1]
        return f"`{name}`"
    if "enum" in schema:
        vals = schema["enum"]
        if len(vals) > 6:
            return "enum: " + ", ".join(f"`{repr_default(v)}`" for v in vals[:6]) + ", …"
        return "enum: " + ", ".join(f"`{repr_default(v)}`" for v in vals)
    if "const" in schema:
        return f"const `{repr_default(schema['const'])}`"
    if "anyOf" in schema:
        parts = [describe_type(v, root, depth=depth + 1) for v in schema["anyOf"]]
        return " \\| ".join(dict.fromkeys(parts))  # dedup, preserve order
    if "oneOf" in schema:
        parts = [describe_type(v, root, depth=depth + 1) for v in schema["oneOf"]]
        return " *or* ".join(dict.fromkeys(parts))
    if "allOf" in schema:
        parts = [describe_type(v, root, depth=depth + 1) for v in schema["allOf"]]
        return " & ".join(dict.fromkeys(parts))
    t = schema.get("type")
    if t == "array":
        return f"array of {describe_type(schema.get('items', {}), root, depth=depth + 1)}"
    if t == "object":
        if "properties" in schema:
            return "object (see nested keys)"
        ap = schema.get("additionalProperties")
        if isinstance(ap, dict):
            return f"mapping str → {describe_type(ap, root, depth=depth + 1)}"
        return "object"
    if isinstance(t, list):
        return " \\| ".join(f"`{x}`" for x in t)
    if t is None:
        if "properties" in schema:
            return "object (see nested keys)"
        return "_(unspecified)_"
    return f"`{t}`"


def collect_top_level_keys(schema: dict) -> list[tuple[str, dict]]:
    """The schema's own ``properties`` and those of each top-level ``oneOf`` branch.

    The recipe schema has no ``properties`` of its own: it is a single-output or a
    multi-output recipe, each a ``$ref``.
    """
    keys = dict(schema.get("properties", {}))
    for branch in schema.get("oneOf", []):
        for name, body in resolve_chain(branch, schema).get("properties", {}).items():
            keys.setdefault(name, body)
    return sorted(keys.items())


def collect_defs(schema: dict) -> dict[str, dict]:
    return schema.get("$defs", schema.get("definitions", {}))


def collect_nested_properties(body: dict, root: dict, *, depth: int = 0) -> dict[str, dict]:
    if depth > 4 or not isinstance(body, dict):
        return {}
    if "$ref" in body:
        return collect_nested_properties(resolve_ref(body["$ref"], root), root, depth=depth + 1)
    if "properties" in body:
        return body["properties"]
    if "anyOf" in body:
        for variant in body["anyOf"]:
            nested = collect_nested_properties(variant, root, depth=depth + 1)
            if nested:
                return nested
    return {}


def clean_desc(text: str | None) -> str:
    if not text:
        return ""
    # Upstream writes its descriptions for its own site.
    text = text.replace("](/docs/", "](https://conda-forge.org/docs/")
    # The schema's own text links an anchor the page renamed (read 2026-12-23).
    text = text.replace(
        "infrastructure#output-validation)", "infrastructure#output-validation-and-feedstock-tokens)"
    )
    return " ".join(text.split()).replace("|", "\\|")


def format_nested_row(name: str, body: dict, root: dict) -> str:
    resolved = resolve_chain(body, root)
    type_str = describe_type(body, root)
    default = "—"
    if "default" in resolved:
        default = f"`{repr_default(resolved['default'])}`"
    desc = clean_desc(resolved.get("description") or body.get("description"))
    if not desc:
        desc = "—"
    if len(desc) > 220:
        desc = desc[:217] + "..."
    deprecated = "⚠️ " if resolved.get("deprecated") or body.get("deprecated") else ""
    return f"| `{name}` | {type_str} | {default} | {deprecated}{desc} |"


def render_key_section(name: str, body: dict, root: dict) -> list[str]:
    resolved = resolve_chain(body, root)
    lines: list[str] = []
    lines.append(f"### `{name}`")
    lines.append("")
    if resolved.get("deprecated") or body.get("deprecated"):
        lines.append("> **⚠️ Deprecated.**")
        lines.append("")
    type_str = describe_type(body, root)
    lines.append(f"- **Type**: {type_str}")
    if "default" in resolved:
        lines.append(f"- **Default**: `{repr_default(resolved['default'])}`")
    desc = clean_desc(resolved.get("description") or body.get("description"))
    if desc:
        lines.append(f"- **Description**: {desc}")
    nested = collect_nested_properties(body, root)
    if nested:
        lines.append("")
        lines.append("**Nested keys:**")
        lines.append("")
        lines.append("| Key | Type | Default | Description |")
        lines.append("|---|---|---|---|")
        for sub_name, sub_body in sorted(nested.items()):
            lines.append(format_nested_row(sub_name, sub_body, root))
    lines.append("")
    return lines


def describe_lint(message: dict) -> str:
    """The first paragraph of a lint message's documentation, or its text where that is only a link."""
    text = (message.get("documentation") or "").strip().split("\n\n")[0]
    if re.sub(r"<?https?://\S+|\bSee\b|[\s.]", "", text) == "":
        text = (message.get("message") or "").replace("${dollar}", "$")
    text = clean_desc(re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text))
    return text if len(text) <= 220 else text[:217] + "..."


def render_lint_messages(catalog: dict) -> list[str]:
    messages = sorted(catalog["messages"], key=lambda m: m["identifier"])
    lines = [
        "## Lint messages",
        "",
        f"The {len(messages)} messages `conda-smithy lint` can report. `linter.skip` takes the name, never the code,",
        "and only where the fourth column says yes.",
        "",
        "| Name | Code | Kind | `linter.skip` | What it says |",
        "|---|---|---|---|---|",
    ]
    for m in messages:
        retired = f" (retired in {m['deprecated_in']})" if m.get("deprecated_in") else ""
        skip = "yes" if m["skippable"] else "no"
        lines.append(f"| `{m['name']}` | {m['identifier']} | {m['kind']}{retired} | {skip} | {describe_lint(m)} |")
    return [*lines, "", "---", ""]


def render_doc(
    target: str, schema: dict, *, messages: dict | None = None, sources: dict[str, str] | None = None
) -> str:
    """The page of ``target``; ``sources`` names each file read beside the schema, with its address."""
    meta = SCHEMAS[target]
    lines: list[str] = []
    lines.append(f"# {meta['title']}")
    lines.append("")
    lines.append("> **Auto-generated** by `.agents/skills/conda-forge-expert/scripts/gen_yml_reference.py`")
    lines.append("> from the upstream JSON Schema. Do not edit by hand — re-run")
    lines.append("> `pixi run -e cfe gen-yml-reference` after the upstream schema changes.")
    lines.append(">")
    lines.append(f"> **Schema source**: <{meta['url']}>")
    for name, url in (sources or {}).items():
        lines.append(f"> and, for `{name}`, <{url}>")
    lines.append(">")
    lines.append(f"> **Curated companion** (opinionated subset + rationale + canonical shapes):")
    lines.append(f"> [`{meta['curated']}`]({meta['curated']})")
    lines.append("")
    lines.append("## Intent")
    lines.append("")
    lines.append(meta["intent"])
    lines.append("")

    top = collect_top_level_keys(schema)
    lines.append(f"## Top-level keys ({len(top)})")
    lines.append("")
    if top:
        lines.append("| Key | Type | Default |")
        lines.append("|---|---|---|")
        for name, body in top:
            resolved = resolve_chain(body, schema)
            type_str = describe_type(body, schema)
            default = "—"
            if "default" in resolved:
                default = f"`{repr_default(resolved['default'])}`"
            lines.append(f"| [`{name}`](#{slugify(name)}) | {type_str} | {default} |")
        lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Detail per top-level key")
    lines.append("")
    for name, body in top:
        lines.extend(render_key_section(name, body, schema))
        if name == "linter" and messages:
            lines.append("The names `skip` takes, and what each one means: [Lint messages](#lint-messages).")
            lines.append("")
        lines.append("---")
        lines.append("")

    if messages:
        lines.extend(render_lint_messages(messages))

    defs = collect_defs(schema)
    if defs:
        lines.append(f"## Schema definitions / `$defs` ({len(defs)})")
        lines.append("")
        lines.append("Named definitions referenced by `$ref` from keys above.")
        lines.append("")
        for def_name, def_body in sorted(defs.items()):
            lines.append(f"### `{def_name}`")
            lines.append("")
            type_str = describe_type(def_body, schema)
            lines.append(f"- **Type**: {type_str}")
            desc = clean_desc(def_body.get("description"))
            if desc:
                lines.append(f"- **Description**: {desc}")
            if "enum" in def_body:
                vals = def_body["enum"]
                lines.append("- **Allowed values**: " + ", ".join(f"`{repr_default(v)}`" for v in vals))
            nested = collect_nested_properties(def_body, schema)
            if nested:
                lines.append("")
                lines.append("**Nested keys:**")
                lines.append("")
                lines.append("| Key | Type | Default | Description |")
                lines.append("|---|---|---|---|")
                for sub_name, sub_body in sorted(nested.items()):
                    lines.append(format_nested_row(sub_name, sub_body, schema))
            lines.append("")
    return "\n".join(lines) + "\n"


def parse_schema_file_args(raw: list[str]) -> dict[str, Path]:
    out = {}
    for item in raw:
        if "=" not in item:
            raise SystemExit(f"--schema-file expects target=path, got: {item}")
        target, path = item.split("=", 1)
        valid = [*sorted(SCHEMAS), *COMPANIONS]
        if target not in valid:
            raise SystemExit(f"unknown target {target!r}; valid: {valid}")
        out[target] = Path(path)
    return out


def main():
    p = argparse.ArgumentParser(description=(__doc__ or "").strip().split("\n")[0])
    p.add_argument("--target", choices=sorted(SCHEMAS) + ["all"], default="all",
                   help="Which schema to generate (default: all)")
    p.add_argument("--schema-file", action="append", default=[], metavar="TARGET=PATH",
                   help="Use a local file instead of fetching (air-gapped). TARGET is a target, or "
                        f"{' or '.join(COMPANIONS)} for what the conda-forge page reads beside its schema. Repeatable.")
    p.add_argument("--out-dir", type=Path, default=REFERENCE_DIR,
                   help=f"Output dir (default: {REFERENCE_DIR})")
    p.add_argument("--dry-run", action="store_true",
                   help="Print to stdout instead of writing files")
    args = p.parse_args()

    schema_files = parse_schema_file_args(args.schema_file)
    targets = sorted(SCHEMAS) if args.target == "all" else [args.target]

    for target in targets:
        schema = load_source(target, SCHEMAS[target]["url"], schema_files)
        sources = external_refs(schema)
        if sources:
            schema = inline_external_refs(
                schema, {name: load_source(name, url, schema_files) for name, url in sources.items()}
            )
        messages = None
        if messages_url := SCHEMAS[target].get("messages_url"):
            messages = load_source(LINT_MESSAGES, messages_url, schema_files)
            sources = {**sources, LINT_MESSAGES: messages_url}
        print(f"[{target}] rendering...", file=sys.stderr)
        doc = render_doc(target, schema, messages=messages, sources=sources)
        if args.dry_run:
            print(doc)
            continue
        out_path = args.out_dir / SCHEMAS[target]["out_name"]
        out_path.write_text(doc)
        print(f"[{target}] wrote {out_path} ({len(doc.splitlines())} lines)", file=sys.stderr)


if __name__ == "__main__":
    main()
