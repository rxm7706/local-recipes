#!/usr/bin/env python3
"""
Programmatic Recipe Editor for conda-forge recipes.

This script uses ruamel.yaml to safely modify recipe files while preserving
comments and formatting. It supports actions like updating values, adding to
lists, and automatically calculating source hashes.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path
from typing import Dict, Any, List

# Sibling helper — path confinement shared with submit_pr.py and the MCP server.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _path_guard import validate_recipe_file_path  # noqa: E402

try:
    from ruamel.yaml import YAML
    RUAMEL_AVAILABLE = True
except ImportError:
    RUAMEL_AVAILABLE = False

try:
    import requests
    REQUESTS_AVAILABLE = True
except ImportError:
    REQUESTS_AVAILABLE = False

try:
    import jinja2
    from jinja2.sandbox import ImmutableSandboxedEnvironment
    JINJA2_AVAILABLE = True
except ImportError:
    JINJA2_AVAILABLE = False


def render_source_url(url: str, context: Any) -> str:
    """Render a source URL's ``${{ ... }}`` expressions from ``context``, as rattler-build does.

    Whatever cannot be rendered stays in the result as written, so a caller tests
    for a leftover ``${{``. A context value may name another. Recipe text comes
    from feedstocks, so it renders in a sandbox (mason Story 25.21).
    """
    if not hasattr(context, "items"):
        return url
    values = {str(key): str(value) for key, value in context.items()}
    if not JINJA2_AVAILABLE:
        for key, value in values.items():
            url = url.replace(f"${{{{ {key} }}}}", value)
        return url
    env = ImmutableSandboxedEnvironment(
        variable_start_string="${{", variable_end_string="}}", undefined=jinja2.StrictUndefined,
    )
    # The filters rattler-build adds to Jinja's own.
    env.filters["split"] = lambda value, sep=None: str(value).split(sep)
    env.filters["version_to_buildstring"] = lambda value: "".join(str(value).split()[0].split(".")[:2])

    def render(text: str) -> str:
        try:
            return env.from_string(text).render(values)
        except Exception:  # an expression can raise anything; what fails stays unrendered
            return text

    for _ in range(3):  # a context value may name another
        values = {key: render(value) for key, value in values.items()}
    return render(url)

def get_nested_item(data: Dict, path: str):
    """Access a nested dictionary item using a dot-separated path."""
    keys = path.split('.')
    for key in keys:
        if isinstance(data, dict):
            data = data.get(key)
        elif isinstance(data, list):
            try:
                data = data[int(key)]
            except (ValueError, IndexError):
                return None
        else:
            return None
    return data

def set_nested_item(data: Dict, path: str, value: Any):
    """Set a nested dictionary item using a dot-separated path."""
    keys = path.split('.')
    d = data
    for key in keys[:-1]:
        if key.isdigit() and isinstance(d, list):
            d = d[int(key)]
        else:
            d = d.setdefault(key, {})
    d[keys[-1]] = value

def calculate_sha256_from_url(url: str) -> str:
    """Download a file and calculate its SHA256 hash."""
    if not REQUESTS_AVAILABLE:
        raise ImportError("The 'requests' library is required for hash calculation.")
    
    print(f"  Downloading {url} to calculate SHA256...")
    try:
        response = requests.get(url, stream=True, timeout=300)
        response.raise_for_status()
        
        hasher = hashlib.sha256()
        for chunk in response.iter_content(chunk_size=8192):
            hasher.update(chunk)
            
        sha256 = hasher.hexdigest()
        print(f"  Calculated SHA256: {sha256}")
        return sha256
    except requests.RequestException as e:
        raise RuntimeError(f"Failed to download source for hash calculation: {e}") from e

def execute_actions(recipe_path: Path, actions: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Execute a list of modification actions on a recipe file."""
    if not RUAMEL_AVAILABLE:
        return {"success": False, "error": "ruamel.yaml is not installed."}

    # AUD-CFE-002: a suffix check alone let this rewrite ANY .yaml/.yml in the
    # repo (pixi.toml's siblings, .github/workflows/*.yml, conda-forge.yml at the
    # root). Confine writes to the recipes/ subtree.
    try:
        recipe_path = validate_recipe_file_path(recipe_path)
    except ValueError as e:
        return {"success": False, "error": str(e)}

    yaml = YAML()
    yaml.preserve_quotes = True
    yaml.indent(mapping=2, sequence=4, offset=2)
    # ruamel.yaml's default width=80 folds long strings into multi-line YAML
    # (continuation indented one level deeper). The fold is semantically a
    # no-op but cosmetically reviewers ask "why is this wrapped?". Bump to
    # a value larger than any plausible command line so single-line items
    # stay single-line through the load-modify-dump cycle.
    yaml.width = 4096

    try:
        with open(recipe_path) as f:
            data = yaml.load(f)
    except Exception as e:
        return {"success": False, "error": f"Failed to read or parse recipe: {e}"}

    for i, action in enumerate(actions):
        action_type = action.get("action")
        path = action.get("path")
        
        try:
            if action_type == "update":
                set_nested_item(data, path, action["value"])
            
            elif action_type == "add_to_list":
                item = get_nested_item(data, path)
                if isinstance(item, list):
                    item.append(action["value"])
                else:
                    raise TypeError(f"Target for 'add_to_list' is not a list at path: {path}")

            elif action_type == "remove_from_list":
                item = get_nested_item(data, path)
                if isinstance(item, list):
                    item.remove(action["value"])
                else:
                    raise TypeError(f"Target for 'remove_from_list' is not a list at path: {path}")

            elif action_type == "calculate_hash":
                source_block = get_nested_item(data, path)
                if not isinstance(source_block, dict) or "url" not in source_block:
                    raise ValueError(f"Invalid source block at path: {path}")

                # A list holds mirrors of one file: the first stands for all.
                first = source_block["url"]
                if isinstance(first, list):
                    first = first[0] if first else ""
                # Resolve rattler-build context expressions before downloading
                url = render_source_url(str(first), data.get("context", {}))
                if "${{" in url:
                    raise ValueError(f"source url does not render from context: {url}")

                sha256 = calculate_sha256_from_url(url)
                source_block["sha256"] = sha256
            
            else:
                raise ValueError(f"Unknown action type: {action_type}")

        except (KeyError, ValueError, TypeError, RuntimeError) as e:
            return {"success": False, "error": f"Action {i} failed: {e}"}

    try:
        with open(recipe_path, "w") as f:
            yaml.dump(data, f)
    except Exception as e:
        return {"success": False, "error": f"Failed to write updated recipe: {e}"}
        
    return {"success": True, "message": f"Successfully applied {len(actions)} actions to {recipe_path.name}."}

def main():
    parser = argparse.ArgumentParser(description="Programmatically edit conda recipes.")
    parser.add_argument("recipe_path", type=Path, help="Path to the recipe file.")
    parser.add_argument(
        "actions_json",
        type=str,
        help="A JSON string representing a list of actions to perform."
    )
    
    args = parser.parse_args()

    try:
        actions = json.loads(args.actions_json)
        if not isinstance(actions, list):
            raise ValueError("Actions JSON must be a list of objects.")
    except (json.JSONDecodeError, ValueError) as e:
        print(json.dumps({"success": False, "error": f"Invalid actions JSON: {e}"}))
        sys.exit(1)

    result = execute_actions(args.recipe_path, actions)
    print(json.dumps(result, indent=2))
    
    sys.exit(0 if result["success"] else 1)

if __name__ == "__main__":
    main()
