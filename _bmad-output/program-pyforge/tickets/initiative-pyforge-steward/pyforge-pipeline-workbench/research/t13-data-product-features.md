# T13 exports, self-documentation, lineage and meaning — digest

Extends T7 section B3 without repeating it.

## Q1 Data product specifications

Table read 2026-12-23.

| Specification (steward) | Version, date | Required | Also declares | Readers, writers | Source [confidence] |
|---|---|---|---|---|---|
| Open Data Product Specification, "ODPS" (Linux Foundation) | 4.2, 2026-10-26 | `schema`, `version`, `product`; per-language `details`: `name`, `productID`, `visibility`, `status`, `type` | contract, SLA, data quality, access ports, pricing, license, data holder | OpenMetadata converter (targets 4.1); `open-data-products` SDK 0.9.0 | https://opendataproducts.org/v4.2/ https://opendataproducts.org/ https://github.com/open-metadata/OpenMetadata/blob/main/openmetadata-service/src/main/java/org/openmetadata/service/util/ODPSConverter.java [high; date medium] |
| Open Data Product Standard, also "ODPS" (Bitol) | 1.1.0, 2026-09-08 | `apiVersion`, `kind`, `id` | input, output, management ports, team, support, AI `context`; schema and quality sit in linked contracts | `dataproduct-cli` 0.3.2, Entropy Data, Databricks Ontos | https://github.com/bitol-io/open-data-product-standard [high] |
| Open Data Contract Standard, ODCS (Bitol) | 3.2.0, 2026-09-08 | `version`, `apiVersion`, `kind`, `id` | schema, quality, SLA, servers, team, roles, price, `context` | `datacontract-cli` 1.3.1; DataHub (reads 3.0–3.2); OpenMetadata (3.1 import, export) | https://github.com/bitol-io/open-data-contract-standard https://github.com/datacontract/datacontract-cli https://github.com/datahub-project/datahub/tree/master/metadata-ingestion/docs/sources/odcs [high; OpenMetadata medium] |
| Data Product Descriptor Specification, DPDS (Open Data Mesh) | 1.1.0, 2026-12-11 | spec version; `info` (`name`, `version`, `domain`, `owner.id`); versioned output ports | promises, expectations, obligations; internal components; team | Open Data Mesh tooling (memory) | https://github.com/opendatamesh-initiative/odm-specification-dpdescriptor/blob/main/versions/1.1.0.md [high; readers low] |
| DCAT 3 (W3C) | Recommendation 2024-08-22 | no cardinality constraints unless stated | datasets, distributions, services, series, versions, license, rights, publisher, `conformsTo` | `ckanext-dcat` 2.4.6; OpenMetadata RDF | https://www.w3.org/TR/vocab-dcat-3/ https://github.com/ckan/ckanext-dcat/releases [high; OpenMetadata medium] |
| Croissant (MLCommons) | 1.1, 2026-01-29 | `@context`, `@type`, `conformsTo`, `name`, `description`, `license`, `url`, `creator`, `datePublished`, `distribution` | `version` (recommended only), record sets, PROV-O provenance, ODRL or DUO usage policy | Hugging Face, Kaggle, OpenML embed; Dataverse, CKAN, TensorFlow, PyTorch load; `mlcroissant` 1.1.1 | https://docs.mlcommons.org/croissant/docs/croissant-spec-1.1.html https://mlcommons.org/2026/02/croissant-1-1-standard/ [high] |

- Bitol's `context` block holds instructions, constraints and verified questions for AI agents. — https://github.com/bitol-io/open-data-product-standard/blob/main/docs/context.md, accessed 2026-12-23 [confidence: high]
- `datacontract-cli` imports from SQL, Excel, dbt, Unity Catalog, Iceberg, Parquet, Postgres and others, and exports ODCS, HTML, RDF, Great Expectations and Excel among others. — https://github.com/datacontract/datacontract-cli/tree/main/datacontract, accessed 2026-12-23 [confidence: high]

## Q2 Metadata catalogs

Table read 2026-12-23.

| Catalog | Licence; version | Push interfaces | Glossary, classification | MCP | Source [confidence] |
|---|---|---|---|---|---|
| OpenMetadata | Apache-2.0, but `ingestion/` is under the Collate Community License (bars competing hosted services); 2.1.2, 2026-12-16 | REST, Python SDK, OpenLineage HTTP, contract and product import | glossary terms (synonyms, typed relations, IRI, concept mappings, reviewers); classifications, tags | built in, read and write | https://github.com/open-metadata/OpenMetadata/blob/main/ingestion/LICENSE [high] |
| DataHub | Apache-2.0; 1.10.0, 2026-12-11 | REST, GraphQL, Python SDK, OpenLineage HTTP, ODCS and RDF sources | term groups, terms (inherits, contains), tags, domains | yes; Core writes from 1.10.0 | https://github.com/datahub-project/datahub/releases [high] |
| Apache Atlas | Apache-2.0; 2.5.0, 2026-04-30 | REST, Kafka-fed hooks | glossary, classifications | none found | https://release-catalog.apache.org/atlas/2.5.0/index.html [medium] |
| Amundsen | archived September 2026 | — | — | — | https://github.com/amundsen-io/amundsen [high] |
| Marquez | Apache-2.0; 0.50.0, 2024-10-24; last main commit 2026-04-12 | OpenLineage `POST /api/v1/lineage` | tags only | none found | https://github.com/MarquezProject/marquez [high] |
| Unity Catalog OSS | Apache-2.0; 0.8.0, 2026-12-10 | REST; no lineage ingestion yet | tags and OpenLineage planned 0.9; ontology after 1.0 | planned after 1.0 | https://github.com/unitycatalog/unitycatalog/blob/main/roadmap.md [high] |
| Apache Gravitino (newer) | Apache-2.0; 2.0.0, 2026-12-07 | REST; OpenLineage HTTP `/api/lineage`, forwarded to sinks | business glossary, tags, semantic models, ontologies | read and write, audit logging | https://gravitino.apache.org/blog/gravitino-2-0-0-release-notes [high] |

- No Kedro connector was found: OpenMetadata's pipeline connectors include Airflow, Dagster, Prefect and OpenLineage but not Kedro, and DataHub's repository shows no Kedro source. — https://github.com/open-metadata/OpenMetadata/tree/main/ingestion/src/metadata/ingestion/source/pipeline, accessed 2026-12-23 [confidence: high; DataHub medium]
- OpenMetadata's OpenLineage path is `/api/v1/openlineage/lineage`, not the client default; it needs a JWT and, by default, processes only `COMPLETE` events. — https://docs.open-metadata.org/v2.1.x/api-reference/lineage/openlineage.md, accessed 2026-12-23 [confidence: high]
- It never creates pipelines, creates missing tables only for mapped namespaces, and reports unresolved datasets (for example a name without schema and table, or a storage path with no matching container). — same URL, accessed 2026-12-24 [confidence: high]
- Its batch endpoint requires an object with an `events` array; the OpenLineage API specification and DataHub take a bare array. — same URL and https://github.com/OpenLineage/OpenLineage/blob/main/spec/OpenLineage.yml, accessed 2026-12-24 [confidence: high]
- DataHub serves `/openapi/openlineage/api/v1/lineage` and `/lineage/batch` and stores 26 of 38 standard facets; `sourceCode`, `executionParameters`, `environmentVariables`, `dataQualityAssertions`, `inputStatistics` and run tags are dropped. — https://docs.datahub.com/docs/lineage/openlineage, accessed 2026-12-23 [confidence: high]
- DataHub's RDF source turns SKOS concepts (in some dialects, OWL classes) into glossary terms. — https://github.com/datahub-project/datahub/tree/master/metadata-ingestion/docs/sources/rdf, accessed 2026-12-24 [confidence: high]
- DataHub's MCP server reads search results, entities and table or column lineage, and writes tags, terms, owners, descriptions and data products; approval tools are Cloud only. — https://docs.datahub.com/docs/features/feature-guides/mcp, accessed 2026-12-23 [confidence: high]
- OpenMetadata's MCP writes include `create_entity`, `patch_entity` and `create_lineage`, with a read-only mode and optional `pendingApproval`; SPARQL and SHACL tools appear when RDF is on, and graph results ignore asset and domain policies. — https://docs.open-metadata.org/v2.1.x/how-to-guides/mcp/reference.md, accessed 2026-12-23 [confidence: high]

## Q3 Lineage in depth

What can be expressed:
- The OpenLineage column facet (1-2-0) maps output columns to input columns with `DIRECT` or `INDIRECT` type, subtype, description and masking flag, plus dataset-wide inputs such as filters. — https://github.com/OpenLineage/OpenLineage/blob/main/spec/facets/ColumnLineageDatasetFacet.json, accessed 2026-12-23 [confidence: high]
- OpenLineage 2-0-2 has run, job and dataset events, so design-time lineage needs no run; `runId` must be a UUID. — https://openlineage.io/spec/2-0-2/OpenLineage.json, accessed 2026-12-24 [confidence: high]
- Naming is prescribed: Postgres `postgres://{host}:{port}` with `{database}.{schema}.{table}`, local files `file` with a path, S3 `s3://{bucket}` with a key; no DuckDB form is listed. — https://openlineage.io/docs/spec/naming, accessed 2026-12-24 [confidence: high]
- OpenMetadata edges carry `columnsLineage`, `sqlQuery` and a source type including `OpenLineage`. — https://github.com/open-metadata/OpenMetadata/blob/main/openmetadata-spec/src/main/resources/json/schema/type/entityLineage.json, accessed 2026-12-24 [confidence: high]
- DataHub stores column lineage on the job; Marquez has a `/column-lineage` API; Atlas models it for Hive. — https://docs.datahub.com/docs/lineage/openlineage https://github.com/MarquezProject/marquez/blob/main/spec/openapi.yml https://github.com/apache/atlas/blob/master/addons/models/1000-Hadoop/1030-hive_model.json, accessed 2026-12-24 [confidence: high; Atlas medium]

SQL against DataFrame code:
- `sqlglot` 30.41.0 `lineage()` traces output columns of SELECT queries; an undefined source ends in a placeholder leaf. — https://sqlglot.com/sqlglot/lineage.html, accessed 2026-12-23 [confidence: high]
- DataHub parses SQL with a `sqlglot`-based module; OpenMetadata uses `collate-sqllineage`. — https://github.com/datahub-project/datahub/tree/master/metadata-ingestion/src/datahub/sql_parsing https://github.com/open-metadata/OpenMetadata/blob/main/ingestion/pyproject.toml, accessed 2026-12-24 [confidence: high]
- OpenLineage's Spark integration derives column lineage from the logical plan, for listed relation types; the page does not discuss UDFs. — https://openlineage.io/docs/integrations/spark/spark_column_lineage, accessed 2026-12-24 [confidence: high]
- `polars-lineage` 2.0.0, a young third-party package, says it reads Polars `LazyFrame` plans without running them and emits OpenLineage column facets. — https://pypi.org/project/polars-lineage/, accessed 2026-12-24 [confidence: medium]
- For pandas no standard mechanism was found, only self-described packages such as `lineagelite`. — https://pypi.org/project/lineagelite/, accessed 2026-12-24 [confidence: low]
- dbt states that column lineage cannot be parsed through Python models. — https://docs.getdbt.com/docs/explore/column-level-lineage, accessed 2026-12-24 [confidence: high]
- Dagster lets an asset declare column dependencies by hand. — https://docs.dagster.io/guides/build/assets/metadata-and-tags/column-level-lineage, accessed 2026-12-24 [confidence: medium]

What Kedro knows:
- Kedro 1.9.0's inspection snapshot holds pipelines, nodes (name, function, namespace, tags, inputs, outputs, source lines), datasets (name, type, filepath) and parameter names, but no columns. — https://github.com/kedro-org/kedro/blob/1.9.0/kedro/inspection/models.py, accessed 2026-12-24 [confidence: high]
- A Kedro design document proposes an official OpenLineage plugin, a `metadata.kedro` catalog namespace and later column lineage by runtime discovery. Only its vision session is written, and it sits on branch `chore/spike_lineage`, not `main`. — https://github.com/kedro-org/kedro/pull/5727, accessed 2026-12-24 [confidence: high]
- It notes that Kedro's `run_id` is not a UUID and that dataset naming (memory, factory, versioned) is undecided. — same URL, accessed 2026-12-24 [confidence: high]
- The community `kedro-openlineage` proof of concept is archived and not on PyPI. — https://github.com/astrojuanlu/kedro-openlineage, accessed 2026-12-24 [confidence: high]

Readability at scale:
- Kedro-Viz warns when nodes plus 1.5 times edges exceeds 1,000, and lays out in a web worker. — https://github.com/kedro-org/kedro-viz/blob/main/src/selectors/layout.js, accessed 2026-12-24 [confidence: high]
- DataHub expands hop by hop and can focus on one column. — https://docs.datahub.com/docs/features/feature-guides/lineage, accessed 2026-12-24 [confidence: high]
- OpenMetadata limits upstream depth, downstream depth and nodes per layer. — https://docs.open-metadata.org/v2.1.x/how-to-guides/admin-guide/preferences/lineage, accessed 2026-12-24 [confidence: medium]
- Marquez limits by depth (default 20); Dagster nests asset groups as boxes. — https://github.com/MarquezProject/marquez/blob/main/spec/openapi.yml https://docs.dagster.io/guides/build/assets/metadata-and-tags, accessed 2026-12-24 [confidence: high]
- Sigma.js 4.1.4 targets thousands of nodes with WebGL; `elkjs` 0.12.2 (EPL-2.0 or GPL-3.0) does layout. — https://github.com/jacomyal/sigma.js https://registry.npmjs.org/elkjs, accessed 2026-12-24 [confidence: high]

## Q4 Meaning: glossaries, ontologies, semantic layers

Table read 2026-12-23 and 24.

| Standard or tool | Models | File form | Read by | Weight | Source [confidence] |
|---|---|---|---|---|---|
| SKOS (W3C, 2009) | concepts, labels, broader, narrower, related | RDF | DataHub; OpenMetadata mappings mirror its match types | vocabulary only | https://www.w3.org/TR/skos-reference/ [high] |
| OWL 2 (2012) on RDF (1.2 is a candidate draft) | classes, properties, axioms | RDF | catalog importers, triple stores | reasoner for inference (memory) | https://www.w3.org/TR/owl2-overview/ https://www.w3.org/TR/rdf12-concepts/ [high] |
| SHACL (2017; 1.2 draft) | graph constraints | RDF | OpenMetadata | validator | https://www.w3.org/TR/shacl/ [high] |
| LinkML 1.12.2 | classes, slots, enums | YAML | generates JSON Schema, Pydantic, SHACL, OWL, SQL, Ossie, docs | library | https://github.com/linkml/linkml [high] |
| schema.org `Dataset` | a dataset's description | JSON-LD | Google Dataset Search (`name`, `description` required) | static markup | https://developers.google.com/search/docs/appearance/structured-data/dataset [high] |
| Apache Ossie (incubating), was Open Semantic Interchange | datasets, joins, fields, metrics, AI context; ontology layer | YAML, JSON; spec 0.3.0.dev0, release 0.1.1 | converters (dbt, Snowflake, Databricks, Cube, OWL); Gravitino | files, Python SDK | https://github.com/apache/ossie https://github.com/apache/ossie-converters [high] |
| dbt semantic layer, MetricFlow 0.214.0 (Apache-2.0) | semantic models, entities, dimensions, metrics | YAML in dbt project | local CLI; downstream querying needs a paid plan | library; paid service | https://docs.getdbt.com/docs/build/metricflow-commands [high] |
| Cube Core 1.8.47 (Apache-2.0, MIT client) | cubes, views, measures, dimensions, joins, access policy, `ai_context` | YAML, JavaScript | SQL, REST, GraphQL | server | https://github.com/cube-js/cube [high] |
| Malloy 0.0.443 (MIT) | sources, joins, measures, queries | `.malloy` | Malloy tools; Publisher (REST, MCP) | library, optional server | https://github.com/malloydata/malloy [high] |
| `boring-semantic-layer` 0.3.19 (MIT), on Ibis | dimensions, measures, joins | Python, YAML | Python, MCP | library | https://github.com/boringdata/boring-semantic-layer [high] |

## Q5 AI assistance for metadata

- DataHub's AI documentation is generally available from Cloud 0.3.17; it uses names, types, sample values and lineage, marks unreviewed text with a sparkle icon, and warns of hallucinations. — https://docs.datahub.com/docs/automations/ai-docs, accessed 2026-12-24 [confidence: high; Cloud-only medium]
- OpenMetadata auto-classification matches column names and scans sample values with NLP (default confidence 80); the page describes no review step. — https://docs.open-metadata.org/v2.1.x/how-to-guides/data-governance/classification/auto-classification, accessed 2026-12-23 [confidence: high]
- Its tag label records `labelType` (including `Automated`, `Generated`), `state` (`Suggested`, `Confirmed`), `reason`, `appliedBy`, `appliedAt`. — https://github.com/open-metadata/OpenMetadata/blob/main/openmetadata-spec/src/main/resources/json/schema/type/tagLabel.json, accessed 2026-12-23 [confidence: high]
- DataHub attaches time, actor, source and source detail to term associations. — https://github.com/datahub-project/datahub/blob/master/metadata-models/src/main/pegasus/com/linkedin/common/MetadataAttribution.pdl, accessed 2026-12-23 [confidence: high]
- Databricks comments are saved only on accept or edit; the page says to review them and not to rely on the model to detect personal data. It names no stored AI marker. — https://docs.databricks.com/aws/en/comments/ai-comments, accessed 2026-12-24 [confidence: high]
- Snowflake descriptions use schema and optional sample data and are saved only by the user; no AI marker is named. — https://docs.snowflake.com/en/user-guide/ui-snowsight-cortex-descriptions, accessed 2026-12-24 [confidence: high]
- Open-source catalogs serve natural-language questions through MCP search; Ask DataHub and AskCollate chat assistants are commercial. — https://datahub.com/products/ai-data-management/ https://docs.open-metadata.org/v2.1.x/how-to-guides/mcp/reference.md, accessed 2026-12-24 [confidence: medium]

Accuracy reports:
- On BIRD-Bench, GPT-4o rewrites raised columns rated "perfect" from 40.24% to 70.80%, while "can't tell" rose from 0.81% to 7.27%. — https://arxiv.org/html/2408.04691v2, accessed 2026-12-24 [confidence: high]
- On personal data in tables, a 2025 study reports average macro F1 of 0.608 for Presidio and 0.865 for a GPT-4o method; Presidio scored 0.293 on the Kaggle set. — https://arxiv.org/html/2506.22305v1, accessed 2026-12-24 [confidence: high]
- A 2026 enterprise preprint reports sensitivity-tagging F2 of 0.890 (0.050 for regex alone) and no accuracy figure for its descriptions. — https://arxiv.org/html/2609.10430v1, accessed 2026-12-24 [confidence: high]

Open-source detection:
- Presidio (MIT, 2.2.366) moved from Microsoft to the community `data-privacy-stack`; `presidio-structured` covers tables; maintainers guarantee no complete detection. — https://github.com/data-privacy-stack/presidio, accessed 2026-12-24 [confidence: high]
- `DataProfiler` (Apache-2.0, 0.14.0) ships a pretrained column labeler for personal data; `piicatcher` is archived. — https://github.com/capitalone/DataProfiler https://github.com/tokern/piicatcher, accessed 2026-12-24 [confidence: high]

## Q6 Documentation that writes itself

Table read 2026-12-24.

| Tool | Reads | Writes, refresh | Human text lives | Source [confidence] |
|---|---|---|---|---|
| dbt docs | code, YAML, warehouse catalog, artifacts | static site on `dbt docs generate`; v2 queries Parquet with DuckDB-WASM from a CDN, with column lineage | YAML `description`, Markdown docs blocks | https://docs.getdbt.com/docs/build/view-documentation [high] |
| Dagster | asset definitions, runs | live UI; catalog page is Dagster+ only; no static export found | `description`, else docstring | https://dagster.io/docs/guides/build/assets/asset-catalog https://github.com/dagster-io/dagster/blob/master/python_modules/dagster/dagster/_core/definitions/decorators/op_decorator.py [high] |
| Kedro-Viz | code, catalog, run events | `kedro viz build` static folder; `--save-file`; `deploy` | code, `catalog.yml` | https://github.com/kedro-org/kedro-viz/blob/main/docs/share_kedro_viz.md [high] |
| Great Expectations Data Docs | expectations, validation results | static HTML; checkpoint action rebuilds | not documented | https://docs.greatexpectations.io/docs/core/configure_project_settings/configure_data_docs/ [medium] |
| Datasette 0.65.7 | SQLite and a metadata file | live web app | JSON or YAML descriptions, column notes, source, license | https://docs.datasette.io/en/stable/metadata.html [high] |
| Quarto 1.11.10 | documents with code | sites, documents; `freeze` reuses results, data changes need a full re-render | the source document | https://github.com/quarto-dev/quarto-web/blob/main/docs/projects/code-execution.qmd [high] |

- `cog` regenerates only marked regions and can checksum them, stopping rather than overwriting a hand edit. — https://github.com/nedbat/cog, accessed 2026-12-24 [confidence: high]
- DataHub keeps UI edits in a separate record so pipeline ingestion does not overwrite them. — https://github.com/datahub-project/datahub/blob/master/metadata-models/src/main/pegasus/com/linkedin/dataset/EditableDatasetProperties.pdl, accessed 2026-12-24 [confidence: high]
- `dbt-osmosis` 1.6.0 writes schema YAML and inherits column descriptions down lineage; it is audited only for dbt Core 1.x. — https://github.com/z3z1ma/dbt-osmosis, accessed 2026-12-24 [confidence: high]
- MkDocs' last release is 1.6.1 (2024-08-30); Material for MkDocs gets fixes only until 2027-05-05, with successor Zensical at 0.1.7. — https://github.com/squidfunk/mkdocs-material/issues/8523, accessed 2026-12-24 [confidence: high]
- Prefect announced on 2026-07-13 that it would acquire Dagster Labs, with both products continuing. — https://dagster.io/blog/prefect-is-acquiring-dagster, accessed 2026-12-24 [confidence: medium]

## Q7 Export to office formats

Versions from PyPI and npm, read 2026-12-23 and 24.

| Library (licence) | Version, date | State | What matters for a report | Source [confidence] |
|---|---|---|---|---|
| XlsxWriter (BSD-2) | 3.3.7, 2026-12-19 | active | write-only; native charts, tables, formats; custom properties; image alt text; very hidden sheets; `constant_memory`; sheet limit 1,048,576 by 16,384 | https://github.com/jmcnamara/XlsxWriter/tree/main/dev/docs/source [high] |
| openpyxl (MIT) | 3.1.5, 2024-06-28 | last commit seen 2025-10-01 | read and write; charts; custom properties; re-saving a file loses shapes | https://openpyxl.readthedocs.io/en/stable/tutorial.html [high] |
| python-calamine (MIT), fastexcel (MIT) | 0.11.0, 2026-12-17; 0.22.0, 2026-12-03 | active | readers only | https://pypi.org/project/python-calamine/ https://pypi.org/project/fastexcel/ [high] |
| pandas writers | 3.1.2, 2026-11-30 | active | XlsxWriter if present, else openpyxl | https://github.com/pandas-dev/pandas/blob/main/doc/source/user_guide/io.rst [high] |
| Polars `write_excel` | 2.2.0, 2026-11-24 | active | on XlsxWriter: table styles, column and conditional formats, sparklines, autofit | https://docs.pola.rs/api/python/stable/reference/api/polars.DataFrame.write_excel.html [high] |
| python-pptx (MIT) | 1.0.2, 2024-08-07 | no commits since | templates and masters; native charts, tables, notes; core properties; no public alt-text property | https://github.com/scanny/python-pptx [high] |
| PptxGenJS (MIT) | 4.0.1, 2025-06-26 | last push 2025-11-28 | native charts, tables, masters, notes; alt text on images and charts only; title, subject, author, company | https://github.com/gitbrent/PptxGenJS [high] |
| marp-cli (MIT) | 4.5.1, 2026-09-06 | active | HTML, PDF, PPTX, PNG, JPEG, notes text | https://github.com/marp-team/marp-cli [high] |

- Marp is Markdown with `---` slide breaks, directives, and HTML comments as presenter notes. — https://github.com/marp-team/marpit/blob/main/docs/usage.md, accessed 2026-12-24 [confidence: high]
- Marp PDF, PPTX and image export need Chrome, Edge or Firefox. Default PPTX holds pre-rendered slide pictures; `--pptx-editable` is experimental, needs LibreOffice and drops notes. — https://github.com/marp-team/marp-cli#readme, accessed 2026-12-24 [confidence: high]
- Marp sets title, description and author on HTML, PDF and PPTX, keywords on HTML and PDF only. — same URL, accessed 2026-12-24 [confidence: high]
- PowerPoint screen readers follow insertion order; Microsoft also asks for unique slide titles and alt text on visuals and tables. — https://support.microsoft.com/en-us/office/make-your-powerpoint-presentations-accessible-to-people-with-disabilities-6f7772b2-2f33-4bd2-8ca7-dae3b2b3ef25, accessed 2026-12-24 [confidence: medium]
- Plotly static export uses Kaleido (1.5.2), which since 1.0 needs an installed Chrome or Chromium. — https://plotly.com/python/static-image-export/, accessed 2026-12-24 [confidence: high]
- Vizro 1.0.1 `export_data` writes CSV or XLSX data, not chart pictures. — https://github.com/mckinsey/vizro/blob/main/vizro-core/src/vizro/actions/_export_data.py, accessed 2026-12-24 [confidence: high]
- Kedro-Viz exports PNG or SVG from the browser page; no command-line image export was found. — https://github.com/kedro-org/kedro-viz/blob/main/src/components/export-modal/export-graph.js, accessed 2026-12-24 [confidence: high; absence medium]
- `vl-convert-python` renders Vega-Lite (not Plotly) to SVG or PNG without a browser. — https://pypi.org/project/vl-convert-python/, accessed 2026-12-24 [confidence: high]

## Q8 Provenance inside an exported file

- XlsxWriter and openpyxl write custom document properties; python-pptx documents core properties only. — https://github.com/jmcnamara/XlsxWriter/blob/main/dev/docs/source/workbook.rst https://foss.heptapod.net/openpyxl/openpyxl/-/blob/branch/3.1/doc/workbook_custom_doc_props.rst https://github.com/scanny/python-pptx/blob/master/docs/index.rst, accessed 2026-12-24 [confidence: high; absence medium]
- Office's Document Inspector can remove custom properties, custom XML, hidden worksheets, hidden rows and columns, and speaker notes. — https://support.microsoft.com/en-us/office/collab-files/remove-hidden-data-and-personal-information-by-inspecting-documents-presentations-or-workbooks, accessed 2026-12-24 [confidence: high]
- C2PA 2.5 (October 2026) defines embedding in PDF and in ZIP formats including Office Open XML (`META-INF/content_credential.c2pa`), hashing every other entry; native OOXML signing must come first. Manifests may also live outside the file. — https://spec.c2pa.org/specifications/specifications/2.5/specs/C2PA_Specification.html, accessed 2026-12-24 [confidence: high]
- By that hash binding, a file edited and re-saved no longer matches its manifest. — same URL, accessed 2026-12-24 [confidence: medium, inference]
- `c2pa-rs` 0.92.10 registers `docx`, `xlsx` and `pptx` in its ZIP handler and has a feature-gated PDF handler; the Python binding is 0.39.2. — https://github.com/contentauth/c2pa-rs/blob/main/sdk/src/asset_handlers/zip_io.rs, accessed 2026-12-24 [confidence: high; Python Office support low]
- Trusted status depends on the signer chaining to the C2PA Trust List; the interim list froze on 2026-01-01. — https://opensource.contentauthenticity.org/docs/conformance/trust-lists, accessed 2026-12-24 [confidence: high]
- Other routes are PDF XMP metadata (`pikepdf`), PAdES signatures (`pyHanko`, B-B to B-LTA) and detached Sigstore signatures. — https://github.com/pikepdf/pikepdf https://github.com/MatthiasValvekens/pyHanko https://github.com/sigstore/sigstore-python, accessed 2026-12-24 [confidence: high]

## Contradictions between sources

- OpenMetadata's batch body differs from the OpenLineage API specification.
- The `c2pa-rs` supported-formats table lists no Office formats; its source registers them.
- The ODPS home page calls 4.2 current, its footer lists 4.1; in 4.2, `productVersion` appears in the mandatory example but the optional table.
- Two different standards both use the name "ODPS".
- DataHub's AI documentation page says generally available; another docs version, seen only in a search summary, says closed beta.
- Material for MkDocs' end date of 2026-11-05 was extended to 2027-05-05.

## Open questions

- Does OpenMetadata keep the column facet received over HTTP? Its API page reports only dataset-level edge counts.
- Which AI description features does open-source OpenMetadata 2.x have without Collate?
- Do Google Sheets and Slides, LibreOffice or web Office keep custom properties, custom XML, hidden sheets or a C2PA manifest? No primary source found.
- Does any office application display C2PA credentials?
- How should DuckDB tables and Parquet file sets be named so that catalogs resolve them?
- Does Marp output keep image alt text for assistive tools? Not tested.

## Could not verify

- From memory: Open Data Mesh tooling reads DPDS; OWL inference needs a reasoner.
- Not checked: whether PptxGenJS can open existing files (its documentation shows creation only); PowerPoint and PDF size or speed limits; Marp PDF accessibility tagging.
- Resting on search summaries: OpenMetadata ODCS version, Dagster column lineage and acquisition, PowerPoint accessibility, Atlas release date.
- No benchmark was found of hallucination rates in generated catalog metadata.
