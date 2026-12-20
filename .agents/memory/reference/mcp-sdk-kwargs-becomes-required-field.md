---
name: "mcp-sdk-kwargs-becomes-required-field"
description: "The mcp SDK's @server.tool() turns **kwargs into one required field of that name; declare an explicit payload dict"
metadata:
  type: reference
---

The mcp Python SDK builds a tool's call schema from the function signature, and it does not read a var-keyword parameter as "any extra keys allowed". A `**payload: Any` parameter becomes one required field literally named `payload`, so a client that sends the fields flat fails validation with `Field required ... payload`. Re-checked 2026-12-02 against mcp 2.3.0, whose `func_metadata` turns every parameter into a named field and rejects a parameter name that starts with an underscore.

**Why:** found 2026-09-12 (spec-mcp-host-real-station-tools) the first time marshal's portal tools `publish_loop_run` and `heartbeat_loop_run` became reachable. They took `**payload: Any`, and their only client, `HostPublisher` in `src/shared/packages/pyforge-marshal/src/pyforge/marshal/adapters/publisher_host.py`, sent flat fields, so every publish failed. Both tools now declare `payload: dict[str, Any] | None = None`, and the client nests its fields under `payload`.

**How to apply:** on an `@server.tool()` function that accepts an open bag of fields, declare an explicit `payload: dict[str, Any] | None = None`, never `**kwargs`. Before calling an MCP tool, read its `tools/list` schema, or its source, for a literal field name and nest under it. The pattern lives in `src/shared/packages/django-marshal/src/django_marshal_portal/mcp_asgi.py`.
