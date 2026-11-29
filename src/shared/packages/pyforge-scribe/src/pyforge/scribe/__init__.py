"""pyforge.scribe — direct-capture CLI for checked-in team memory.

`scribe capture` writes decisions, ADRs, and project state straight into
`.claude/memory/` (append-only, no clobber). `scribe graph compile` rebuilds
the compiled graph from the named surfaces, and `scribe recall` answers from
that graph alone, with a citation or not at all.

The public contract is the `scribe` CLI itself (AD-7). ``GraphSchemaMissing``
is re-exported so a caller can catch a durable store that Liquibase has not
provisioned yet; everything else stays behind the CLI.
"""

__version__ = "0.1.0"

__all__ = ["GraphSchemaMissing", "__version__"]


def __getattr__(name: str):
    if name == "GraphSchemaMissing":
        from pyforge.scribe.graph_store_pg import GraphSchemaMissing

        return GraphSchemaMissing
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
