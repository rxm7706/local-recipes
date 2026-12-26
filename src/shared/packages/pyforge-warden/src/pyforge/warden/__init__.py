"""pyforge.warden — unified dependency-hygiene + vulnerability scanner.

Orchestrates ``deptry`` (unused / missing / transitive deps) and Google's
``osv-scanner`` (known CVEs) over Python / Conda / Pixi manifests, emitting a
single schema-validated ``ComplianceReport`` and a strict CI/CD exit-code gate.

The contract is the station's initiative ticket in
``_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/``; every surface a
caller reaches is listed in ``contract.md`` beside it.
"""

__version__ = "0.1.0"
