# T7 agents and governance — digest

## A1 Model Context Protocol
- The current specification revision is 2026-07-28. — https://modelcontextprotocol.io/specification, accessed 2026-12-23 [confidence: high]
- It removed the initialize handshake and sessions; each request carries version and capabilities, and servers must implement `server/discover`. — https://modelcontextprotocol.io/specification/2026-07-28/changelog, accessed 2026-12-23 [confidence: high]
- Server-initiated requests were replaced: the server returns `input_required` and the client retries with responses. — same URL, accessed 2026-12-23 [confidence: high]
- Stream resumability was removed; a broken response stream loses the request, which the client must re-issue. — same URL, accessed 2026-12-23 [confidence: high]
- A new `subscriptions/listen` stream carries change notifications; Roots, Sampling and Logging are deprecated with a minimum twelve-month window. — same URL, accessed 2026-12-23 [confidence: high]
- Tasks left the core protocol and became the extension `io.modelcontextprotocol/tasks` (see A4). — same URL, accessed 2026-12-23 [confidence: high]
- Authorization is optional; protected HTTP servers are OAuth 2.1 resource servers with RFC 9728 metadata and RFC 8707 resource indicators, and Client ID Metadata Documents supersede Dynamic Client Registration. — https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization, accessed 2026-12-23 [confidence: high]
- Elicitation has form and URL modes and accept/decline/cancel answers, and form mode must not request passwords, API keys, tokens or payment credentials. — https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation, accessed 2026-12-23 [confidence: high]
- The tools page says a human able to deny calls should be in the loop, annotations from untrusted servers are untrusted, servers must validate, control access and rate-limit, and clients should confirm sensitive operations and log usage. — https://modelcontextprotocol.io/specification/2026-07-28/server/tools, accessed 2026-12-23 [confidence: high]
- Security guidance covers confused deputy, forbidden token passthrough, SSRF, state-handle hijacking (possession of a handle is not authentication), local server compromise and scope minimisation. — https://modelcontextprotocol.io/docs/tutorials/security/security_best_practices, accessed 2026-12-23 [confidence: high]
- OWASP's separate MCP Top 10 is in beta. — https://owasp.github.io/www-project-mcp-top-10/, accessed 2026-12-23 [confidence: medium]
- MCP is an LF Projects series with lead maintainers holding final authority, core maintainers, and a Specification Enhancement Proposal process. — https://modelcontextprotocol.io/community/governance, accessed 2026-12-23 [confidence: high]
- The 2026-08-22 roadmap lists events and triggers, moving Tasks toward the specification, agent identity (DPoP, workload identity) and progressive tool discovery. — https://blog.modelcontextprotocol.io/posts/mcp-roadmap/, accessed 2026-12-23 [confidence: high]
- The official registry is still in preview, holds `server.json` metadata, verifies namespaces by GitHub, DNS or HTTP challenge, excludes private servers and delegates code scanning to package registries and aggregators. — https://modelcontextprotocol.io/registry/about, accessed 2026-12-23 [confidence: high]
- Server Cards (SEP-2127, final, optional) publish pre-connection metadata, recommended at `<server-url>/server-card`, without tool lists. — https://modelcontextprotocol.io/seps/2127-mcp-server-cards, accessed 2026-12-23 [confidence: high]

## A2 Agent-to-agent protocols
- A2A 1.0.0 was released 2026-03-12 and 1.0.1 on 2026-05-28. — https://github.com/a2aproject/A2A/releases, accessed 2026-12-23 [confidence: high]
- A2A's move into the Linux Foundation's Agentic AI Foundation (the foundation that also lists MCP) was announced 2026-08-17. — https://aaif.io/blog/a2a-joins-aaif, accessed 2026-12-23 [confidence: high]
- The same announcement reports about 150 backing organisations and support in Google Cloud, Azure AI Foundry and Amazon Bedrock AgentCore (vendor-reported). — same URL, accessed 2026-12-23 [confidence: medium]
- IBM's Agent Communication Protocol merged into A2A in August 2025 and its repository is archived. — https://github.com/i-am-bee/acp and https://aaif.io/blog/a2a-joins-aaif, accessed 2026-12-23 [confidence: high]
- A2A describes itself as complementary to MCP: A2A links agents to agents, MCP links an agent to tools. — https://a2a-protocol.org/latest/topics/a2a-and-mcp/, accessed 2026-12-23 [confidence: high]
- AGNTCY is a separate Linux Foundation project (agent directory, schema framework, SLIM messaging, SLIM 1.0 in February 2026) that says it works with A2A and MCP. — https://slim.agntcy.org/latest/community/, accessed 2026-12-23 [confidence: medium]

## A3 Pipeline tools with agent faces
- Dagster: an official hosted Dagster+ server (beta, US and EU endpoints) can launch, re-execute and terminate runs under the user's own permissions; the page lists no tool names and no approval step. — https://dagster.io/docs/getting-started/ai-tools/dagster-mcp, accessed 2026-12-23 [confidence: high]
- Prefect: the official server is labelled experimental and its hosted form is read-only (`get_identity`, `get_dashboard`, `get_deployments`, `get_flows`, `get_flow_runs`, `get_flow_run_logs`, `get_task_runs`, `get_work_pools`, `read_events`, `get_automations`, `get_object_schema`, `review_rate_limits`, plus a docs proxy). — https://github.com/PrefectHQ/prefect-mcp-server, accessed 2026-12-23 [confidence: high]
- Prefect's source also registers an experimental, off-by-default `execution_plans_publish` tool annotated as destructive. — same URL, `src/prefect_mcp_server/server.py`, accessed 2026-12-23 [confidence: high]
- Airflow: no official Apache server was found; AIP-91 (read-only phase 1) was still "under discussion" when last updated 2026-11-13. — https://cwiki.apache.org/confluence/pages/viewpage.action?pageId=364349979, accessed 2026-12-23 [confidence: high]
- Airflow's human-in-the-loop operators hold a task in `awaiting_input` and record choice, responder and time. — https://airflow.apache.org/docs/apache-airflow-providers-standard/stable/operators/hitl.html, accessed 2026-12-23 [confidence: high]
- Astronomer's `astro-airflow-mcp` exposes `trigger_dag`, `trigger_dag_and_wait`, `clear_dag_run`, `clear_task_instances`, `delete_dag_run`, `pause_dag`, `unpause_dag` and list/get/diagnose tools, with `AF_READ_ONLY` and a tool allowlist but no documented per-call approval. — https://github.com/astronomer/agents/tree/main/astro-airflow-mcp, accessed 2026-12-23 [confidence: high]
- Astronomer's hosted Astro server can trigger, clear and delete runs under the user's role. — https://github.com/astronomer/agents, accessed 2026-12-23 [confidence: high]
- dbt: the official server includes `trigger_job_run`, `retry_job_run`, `cancel_job_run`, `build`, `run`, `test`, `execute_sql` and discovery tools. — https://github.com/dbt-labs/dbt-mcp, accessed 2026-12-23 [confidence: high]
- dbt's overview page describes no per-call approval; self-hosted users can disable tools by environment variable. — https://docs.getdbt.com/docs/dbt-ai/about-mcp, accessed 2026-12-23 [confidence: medium]
- Databricks: `system.ai` servers (`genie_one_mcp` generally available; `dbsql`, `web_search`, `sandbox` beta) and workspace endpoints (Genie, AI Search, SQL, Unity Catalog functions; preview) rely on permissions and policies, with no per-call prompt or job-launch server described. — https://docs.databricks.com/aws/en/agents/mcp-tools/managed-mcp, accessed 2026-12-23 [confidence: high]
- Snowflake: the managed server's tool types are `CORTEX_AGENT_RUN`, `CODING_AGENT`, `CORTEX_SEARCH_SERVICE_QUERY`, `CORTEX_ANALYST_MESSAGE`, `SYSTEM_EXECUTE_SQL` (read-only by default) and `GENERIC`. — https://docs.snowflake.com/en/user-guide/snowflake-cortex/cortex-agents-mcp, accessed 2026-12-23 [confidence: high]
- Snowflake's coding-agent tools default to `always_ask` approval, other tool types rely on role grants, and the server implements MCP revision 2025-11-25, not the current one. — same URL, accessed 2026-12-23 [confidence: high]
- Kestra: 2.1 builds the server into the platform (off by default; 50 tools in open source, 79 in Enterprise), with `execute_flow` annotated destructive and confirmation left to the client. — https://kestra.io/docs/develop-with-ai/kestra-mcp-server, accessed 2026-12-23 [confidence: high]
- Kestra's `resume_execution` refuses to resume a run waiting on an Approval task. — https://kestra.io/blogs/mcp-server-infrastructure-sandbox, accessed 2026-12-23 [confidence: high]
- ZenML: the official server's default profile has 17 tools (`zenml_describe_resources`, `zenml_list_resources`, `zenml_get_resource`, create/update/delete/action resource tools, `trigger_pipeline`, log tools and others), and a `read_only` write policy removes mutations and `trigger_pipeline`. — https://github.com/zenml-io/mcp-zenml, accessed 2026-12-23 [confidence: high]
- MLflow: the server is experimental, lists trace tools (`search_traces`, `get_trace`, `log_trace_feedback`, `delete_traces` and others) plus experiment, run and model groups, names no run-launch tool, and has an off-by-default read-only switch. — https://mlflow.org/docs/latest/genai/mcp/, accessed 2026-12-23 [confidence: high]
- Kedro: the official `kedro-mcp` (0.1.2, 2025-11-06) serves guidance only, through `kedro_general_instructions`, `notebook_to_kedro`, `project_migration` and three prompts, with no pipeline inspection or run launch. — https://github.com/kedro-org/kedro-mcp, accessed 2026-12-23 [confidence: high]

## A4 Long-running work for agents
- MCP Tasks: a server returns a durably created task (`taskId`, `ttlMs`, `pollIntervalMs`) with states `working`, `input_required`, `completed`, `failed`, `cancelled`, handled by `tasks/get`, `tasks/update` and cooperative `tasks/cancel`, with optional notifications. — https://modelcontextprotocol.io/extensions/tasks/overview, accessed 2026-12-23 [confidence: high]
- In the Tasks specification `failed` is reserved for JSON-RPC errors, and a tool-level failure (`isError: true`) ends as `completed`. — https://github.com/modelcontextprotocol/ext-tasks, accessed 2026-12-23 [confidence: high]
- The extension's latest repository release is v0.2.3 (2026-11-04). — https://github.com/modelcontextprotocol/ext-tasks/releases, accessed 2026-12-23 [confidence: high]
- A2A tasks have states `submitted`, `working`, `input-required`, `auth-required`, `completed`, `failed`, `canceled`, `rejected`, with polling, streaming, resubscription and webhook push. — https://a2a-protocol.org/latest/specification/, accessed 2026-12-23 [confidence: high]
- OpenAI background mode returns a response id to poll or cancel, supports stream resumption by sequence number, and sends webhooks. — https://developers.openai.com/api/docs/guides/background, accessed 2026-12-23 [confidence: high]
- Gemini background interactions use `in_progress`, `requires_action`, `completed`, `failed`, `cancelled`, resume by `last_event_id`, require stored state, and are retained 55 days by default on paid tiers. — https://aistudio.google.com/docs/background-execution, accessed 2026-12-23 [confidence: high]
- Claude Managed Agents (beta) models long work as sessions with replayable event history, `requires_action` idle states, `user.tool_confirmation` allow/deny events and webhooks. — https://platform.claude.com/docs/en/managed-agents/events-and-streaming, accessed 2026-12-23 [confidence: high]

## B1 EU AI Act
- Regulation (EU) 2026/1744 (Digital Omnibus on AI), published 2026-07-24 and in force three days later, amends Regulation (EU) 2024/1689. — https://publications.europa.eu/resource/celex/32026R1744, accessed 2026-12-23 [confidence: high]
- Dates: prohibitions and AI literacy 2025-02-02; general-purpose model, governance and penalty chapters 2025-08-02; general application 2026-08-02. — https://publications.europa.eu/resource/celex/32024R1689, accessed 2026-12-23 [confidence: high]
- Added prohibitions, and Article 50(2) marking for generative systems marketed before 2026-08-02, apply from 2026-12-02. — https://publications.europa.eu/resource/celex/32026R1744, accessed 2026-12-23 [confidence: high]
- High-risk requirements and obligations (Chapter III Sections 1–3, except Article 6(5)) now apply from 2027-12-02 for Annex III systems and 2028-08-02 for Annex I product systems. — same URL, accessed 2026-12-23 [confidence: high]
- High-risk systems already on the market before those dates are caught only on significant design change, while those intended for public authorities must comply by 2030-08-02. — same URL, accessed 2026-12-23 [confidence: high]
- Article 12: high-risk systems must allow automatic lifetime event logging that supports risk and substantial-modification detection and monitoring. — https://publications.europa.eu/resource/celex/32024R1689, accessed 2026-12-23 [confidence: high]
- Articles 19 and 26(6): providers and deployers keep logs under their control for a period appropriate to purpose, at least six months unless other law provides otherwise. — same URL, accessed 2026-12-23 [confidence: high]
- Article 18: providers keep technical and quality-management documentation for ten years after market placement. — same URL, accessed 2026-12-23 [confidence: high]
- Article 10: training, validation and testing data need governance covering origin, collection, preparation (annotation, cleaning, enrichment and so on), assumptions, bias and gaps; the Omnibus moved the special-category bias clause to a new Article 4a. — https://publications.europa.eu/resource/celex/32024R1689 and https://publications.europa.eu/resource/celex/32026R1744, accessed 2026-12-23 [confidence: high]
- Article 11 with Annex IV: documentation includes system version relative to earlier ones, hardware, computational resources, data provenance and cleaning, validation data and metrics, dated and signed test logs, and lifecycle changes. — https://publications.europa.eu/resource/celex/32024R1689, accessed 2026-12-23 [confidence: high]
- Article 13(3)(f): instructions for use describe, where relevant, how deployers collect, store and interpret the logs. — same URL, accessed 2026-12-23 [confidence: high]
- Article 53: general-purpose model providers keep documentation of training and testing and publish a training-content summary. — same URL, accessed 2026-12-23 [confidence: high]
- EN 18286:2026 (quality management system) was cited in the Official Journal on 2026-10-14 by Implementing Decision (EU) 2026/2274, giving presumption of conformity. — https://publications.europa.eu/resource/celex/32026D2274, accessed 2026-12-23 [confidence: high]
- The logging draft prEN 18229-1 is listed with voting closed 2026-08-20 and no harmonised status. — https://www.dinmedia.de/en/draft-standard/din-en-18229-1/402825863, accessed 2026-12-23 [confidence: medium]
- No citation was found for the risk-management, cybersecurity, bias or dataset drafts (prEN 18228, 18282, 18283, 18284). — https://docs.modulos.ai/frameworks/eu-ai-act/harmonized-standards, accessed 2026-12-23 [confidence: low]

## B2 Other frameworks (evidence to retain)
- ISO/IEC 42001:2023 Annex A includes event-log recording (A.6.2.8), technical documentation (A.6.2.7) and data provenance (A.7.5). — https://cloudsecurityalliance.org/articles/ai-data-considerations-and-how-iso-42001-and-iso-9001-can-help, accessed 2026-12-23 [confidence: medium]
- Executive Order 14434 (2026-09-29) directs the US executive branch to say "Super Intelligence" or "SI" instead of "AI" in non-statutory documents. — https://www.federalregister.gov/documents/2026/10/02/2026-20321/inaugurating-the-era-of-super-intelligence, accessed 2026-12-23 [confidence: high]
- NIST AI RMF 1.0 is still the final version; the SI RMF 2.0 initial public draft (SP 2400-101, 2026-12-09) is open for comment until 2027-02-08. — https://www.nist.gov/itl/ai-risk-management-framework, accessed 2026-12-23 [confidence: high]
- The draft includes a system inventory (GOVERN 1.6), recorded test sets, metrics and tools (MEASURE 2.1), data provenance, and traceable logging for agents. — https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.2400-101.ipd.pdf, accessed 2026-12-23 [confidence: high]
- Colorado SB26-189 (signed 2026-05-14) requires from 2027-01-01 developer documentation (purposes, training-data types, limitations, human review, updates) and three-year compliance records for developers and deployers. — https://leg.colorado.gov/bills/sb26-189, accessed 2026-12-23 [confidence: high]
- That law repealed and replaced the 2024 Colorado AI Act, dropping its impact-assessment and risk-programme duties. — https://www.goodwinlaw.com/en/insights/publications/2026/06/alerts-technology-fs-colorado-enacts-law-repealing-replacing-landmark-ai-act, accessed 2026-12-23 [confidence: medium]
- California's CCPA automated decision, risk assessment and audit regulations took effect 2026-01-01. — https://cppa.ca.gov/regulations/ccpa_updates.html, accessed 2026-12-23 [confidence: high]
- Their automated-decision duties are reported to apply from 2027-01-01, and California's AB 2013 (generative training-data documentation) and SB 53 (frontier developers) are reported in force since 2026-01-01. — https://regulome.io/regulations/ccpa-admt, accessed 2026-12-23 [confidence: medium]
- A December 2025 executive order targets state AI laws but cannot repeal them, and no federal preemption statute was found. — https://www.ropesgray.com/en/insights/alerts/2026/03/examining-the-landscape-and-limitations-of-the-federal-push-to-override-state-ai-regulation, accessed 2026-12-23 [confidence: medium]
- US banking: SR 26-2 (2026-04-17) supersedes SR 11-7 and SR 21-8. — https://www.federalreserve.gov/supervisionreg/srletters/SR2602.htm, accessed 2026-12-23 [confidence: high]
- The revised guidance excludes generative and agentic AI, covers traditional and other machine-learning models, and describes model inventory and documentation in general terms. — https://www.federalreserve.gov/supervisionreg/srletters/SR2602a1.pdf, accessed 2026-12-23 [confidence: high]
- UK banks: PRA SS1/23 (April 2026 version) requires development documentation detailed enough for an independent expert to replicate parameter estimation and results, and an inventory covering purpose, data limitations, validation findings and responsible people. — https://www.bankofengland.co.uk/-/media/boe/files/prudential-regulation/supervisory-statement/2026/liaf0126app5.pdf, accessed 2026-12-23 [confidence: high]
- The UK has regulations requiring an ICO code of practice on AI and automated decision-making (SI 2026/425). — https://www.legislation.gov.uk/uksi/2026/425/contents/made, accessed 2026-12-23 [confidence: high]
- The UK had no government AI bill as of early December 2026. — https://bratby.law/uk-ai-regulation-what-the-law-says/, accessed 2026-12-23 [confidence: low]
- Canada has no replacement for AIDA; privacy Bill C-36 would add automated-decision transparency. — https://artificialintelligenceregulations.com/jurisdictions/canada.html, accessed 2026-12-23 [confidence: low]
- Canada's OSFI E-23 (effective 2027-05-01) requires an inventory with version, deployment date, data sources, dependencies, approver and limitations, plus documented data lineage and provenance. — https://www.osfi-bsif.gc.ca/en/guidance/guidance-library/guideline-e-23-model-risk-management-2027, accessed 2026-12-23 [confidence: high]
- DORA standard 2024/1774 requires logging (change events, set retention, tamper protection, clock sync) and change records with purpose, scope, outcomes, independent approval and fall-back. — https://publications.europa.eu/resource/celex/32024R1774, accessed 2026-12-23 [confidence: high]
- FDA's predetermined change control plan guidance for AI-enabled devices is final (August 2025). — https://www.fda.gov/regulatory-information/search-fda-guidance-documents/marketing-submission-recommendations-predetermined-change-control-plan-artificial-intelligence, accessed 2026-12-23 [confidence: high]
- FDA's lifecycle guidance (January 2025) is still draft and asks for dataset version control, data-split descriptions and sequestration of test data. — https://www.fda.gov/media/184856/download, accessed 2026-12-23 [confidence: high]
- EU GMP Annex 22 on AI was not found published as final, and its draft excluded generative, probabilistic and adaptive models from critical manufacturing use. — https://www.ema.europa.eu/en/documents/minutes/summary-notes-meeting-hma-ema-group-focused-ai-industry-stakeholders-february-2026_en.pdf, accessed 2026-12-23 [confidence: medium]

## B3 Lineage and metadata standards
- OpenLineage's latest release is 1.56.0 (2026-12-10) on spec schema 2-0-2, with facets for source-code location, processing engine, environment variables, execution parameters, dataset version, column lineage and data-quality assertions. — https://github.com/OpenLineage/OpenLineage/tree/main/spec/facets, accessed 2026-12-23 [confidence: high]
- Emitters include Airflow's provider, Spark, Flink, dbt and, new and experimental in 1.56.0, Prefect. — https://openlineage.io/docs/releases/1_56_0/ and https://github.com/OpenLineage/OpenLineage/tree/main/integration, accessed 2026-12-23 [confidence: high]
- Dagster has a separate `dagster-openlineage` package (0.2.1, 2026-05-22). — https://pypi.org/project/dagster-openlineage/, accessed 2026-12-23 [confidence: high]
- Kedro has no official OpenLineage integration; a community proof of concept (last pushed 2025-05) is not on PyPI. — https://github.com/astrojuanlu/kedro-openlineage, accessed 2026-12-23 [confidence: high]
- Kedro's repository holds a tech-design proposal (amended August 2026) to emit OpenLineage events from an official plugin built on that proof of concept. — https://github.com/kedro-org/kedro/pull/5727, accessed 2026-12-23 [confidence: high]
- OpenTelemetry's generative-AI and MCP conventions moved to a separate repository (v0.1.0, 2026-11-21) and are still "Development". — https://github.com/open-telemetry/semantic-conventions-genai, accessed 2026-12-23 [confidence: high]
- OpenTelemetry CI/CD pipeline spans are "Release Candidate". — https://github.com/open-telemetry/semantic-conventions/blob/main/docs/cicd/cicd-spans.md, accessed 2026-12-23 [confidence: high]
- MLflow (3.19.0, 2026-12-21) `log_input` records dataset name, digest, schema, profile and source. — https://mlflow.org/docs/latest/ml/dataset/, accessed 2026-12-23 [confidence: high]
- MLflow 3 LoggedModel links a version to git commit, configuration, traces and evaluations, and registry versions link back to the producing run. — https://mlflow.org/docs/latest/genai/mlflow-3/, accessed 2026-12-23 [confidence: medium]
- NIST AI 300-1 (initial draft, July 2026) gives dataset and model documentation templates with version identifiers and an optional signed hash manifest. — https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.300-1.ipd.pdf, accessed 2026-12-23 [confidence: high]
- CycloneDX 1.7 (latest tag 1.7.2) carries `modelCard`, data components and `formulation` workflows with inputs, outputs, times and runtime topology. — https://github.com/CycloneDX/specification, accessed 2026-12-23 [confidence: high]
- SPDX 3.0.1 has AI and Dataset profiles (training information, hyperparameters, preprocessing, collection process, known bias), and 3.1 is at release candidate. — https://github.com/spdx/spdx-3-model, accessed 2026-12-23 [confidence: high]
- The Open Data Contract Standard is at v3.2.0 (2026-09-08). — https://github.com/bitol-io/open-data-contract-standard/releases, accessed 2026-12-23 [confidence: high]
- The W3C PROV family was published 2013-04-30. — https://www.w3.org/TR/prov-overview/, accessed 2026-12-23 [confidence: high]

## B4 Governance products
- ValidMind connects to MLflow, SageMaker, Bedrock, Databricks, GitLab and custom sources, and offers a Python library for tests and documentation plus a REST API. — https://docs.validmind.com/faq/faq-integrations.html, accessed 2026-12-23 [confidence: medium]
- Credo AI describes MLflow and Databricks model intake and document-evidence upload. — https://www.credo.ai/blog/connect-to-the-responsible-ai-ecosystem-through-the-credo-ai-integrations-hub, accessed 2026-12-23 [confidence: medium]
- IBM watsonx.governance lists model management from $0.64 (unit unstated), Risk and Compliance from $3,500 or $6,450 a month, and an AWS plan from $42,000 (term unstated). — https://www.ibm.com/products/watsonx-governance/pricing, accessed 2026-12-23 [confidence: high]
- Collibra ingests MLflow and Vertex AI model metadata through its Edge component under an AI Governance licence. — https://productresources.collibra.com/docs/collibra/2026.02/Content/AIGovernance/co_integrating-ai-models.htm, accessed 2026-12-23 [confidence: medium]
- Databricks Unity Catalog takes external lineage through its UI, API and SDK; no native OpenLineage ingestion was found. — https://docs.databricks.com/aws/data-governance/unity-catalog/external-lineage, accessed 2026-12-23 [confidence: medium]
- Dataiku imports MLflow models and registers external SageMaker or Databricks models that Govern can view. — https://doc.dataiku.com/dss/latest/mlops/mlflow-models/importing.html, accessed 2026-12-23 [confidence: medium]
- Fiddler is reported to price a developer tier at $0.002 per trace and to have agreed (2026-11-03) to be acquired by CrowdStrike. — https://markaicode.com/pricing/fiddler-pricing/, accessed 2026-12-23 [confidence: low]
- No public list price was found for Credo AI, ValidMind, Holistic AI or Monitaur. — https://insuranceaitools.com/tools/validmind-alternatives/, accessed 2026-12-23 [confidence: low]

## B5 Reproducibility as evidence
- SLSA 1.2 provenance records build type, external and internal parameters, resolved dependencies, builder identity and version, invocation id and start and finish times. — https://slsa.dev/spec/v1.2/build-provenance, accessed 2026-12-23 [confidence: high]
- The in-toto attestation framework (v1.2.0) has predicates for provenance, test results, SBOMs, runtime traces and others, with none specific to model training in its directory. — https://github.com/in-toto/attestation/tree/main/spec/predicates, accessed 2026-12-23 [confidence: high]
- OpenSSF Model Signing uses Sigstore bundles so one detached signature can cover weights, configuration and datasets. — https://openssf.org/blog/2025/06/25/an-introduction-to-the-openssf-model-signing-oms-specification/, accessed 2026-12-23 [confidence: high]
- The NeurIPS checklist asks for the exact command and environment, data splits, hyperparameters, compute type, memory and amount of compute, and does not name random seeds. — https://neurips.cc/public/guides/PaperChecklist, accessed 2026-12-23 [confidence: medium]
- No standard was found that names code revision, environment, parameters, input-data versions, seeds and hardware together as required reproduction elements; the nearest are Annex IV, PRA SS1/23 and SLSA. — https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.800-2.ipd.pdf, accessed 2026-12-23 [confidence: low]

## Contradictions between sources
- The A2A specification page names 1.0.0 as latest; GitHub shows 1.0.1.
- Prefect's README calls the server read-only; its source registers a flag-gated write tool.
- A Kestra blog says 78 tools; its documentation says 50 (open source) and 79 (Enterprise).
- The Bank of England web page dates the revised SS1/23 to 2026-04-23; the PDF is dated 2026-04-16.
- dbt's page calls access read-only in its data-retention text while the tool list includes job triggering.
- Secondary sources disagree on whether FDA's lifecycle guidance is scheduled for finalisation in fiscal 2027.

## Open questions
- EU high-risk status and provider or deployer role depend on intended use; that is a legal call.
- Which jurisdictions and sectors are targeted determines which B2 rows matter.
- Final EU GMP Annex 22 and SI RMF 2.0 are pending.

## Could not verify
- From memory only: ISO/IEC 23894:2023 has a "recording and reporting" clause; NIST AI 600-1 (generative AI profile) dates from July 2024; Texas TRAIGA and Illinois HB 3773 took effect 2026-01-01; New York's RAISE Act was signed in late 2025.
- ISO/IEC 24970 (AI system logging) publication status: the ISO page refused the fetch; a search summary said "under publication" at mid-2026.
- ISO/IEC 42001 control text was read only through third parties.
- Colorado Attorney General rule status; Canada's federal automated decision directive.
- Per-tool names for Dagster and Databricks.
- Ingestion interfaces for Holistic AI, Monitaur and watsonx.governance.
- Medium and low bullets citing third parties mostly rest on search summaries.
