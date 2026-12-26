# T6 market and competitors — digest

Confidence: high = primary page read; medium = secondary page or search summary; low = aggregator or hearsay. Table sources were accessed 2026-12-23.

## Q1 The field

| Product | Licence; offers | Price model; public points | Target / positioning | 2025–26 events | Sources [confidence] |
|---|---|---|---|---|---|
| Dagster / Dagster+ | Apache-2.0; OSS, Serverless, Hybrid | Credits. Solo $10/mo + $0.040/credit; Starter $100/mo + $0.035; serverless $0.010/min; Pro by quote | Data-asset orchestration | May 2026 move to pay-as-you-go; being acquired by Prefect (announced 2026-07-13) | https://dagster.io/pricing https://dagster.io/prefect https://support.dagster.io/articles/3171123463-dagster-solo-and-starter-pricing-updates-may-2026 [high] |
| Prefect / Cloud | Apache-2.0; OSS server, Cloud | Seats and tiers. Hobby free (2 users); Starter $100/mo; Team $100/user/mo; Enterprise by quote | Failure-prone workflows; "agentic" orchestration | Buying Dagster Labs; bought ThruWire (2026-11-30) | https://www.prefect.io/pricing https://www.prefect.io/prefect-acquires-dagster https://www.prefect.io/blog [high] |
| Airflow 3 / Astronomer | Apache-2.0 (ASF); self-run, Astro, Astro Private Cloud, AWS MWAA | Hourly. Astro from $0.35/h per deployment (Developer), $0.42/h (Team); MWAA small $0.49/h | "Orchestration for data and AI" | Airflow 3.0 on 2025-04-22, 3.4.1 on 2026-12-14; Astronomer $93M Series D (May 2025) | https://www.astronomer.io/pricing/ https://www.astronomer.io/ https://aws.amazon.com/managed-workflows-for-apache-airflow/pricing/ https://pitchbook.com/profiles/company/120275-56 [high; funding medium] |
| Kestra | Apache-2.0; Core, Cloud, Enterprise | Core free; Cloud usage-based; Enterprise per instance; no public prices | Large enterprises; "control plane" for data, infrastructure, business and agent workflows | $25M Series A (2026-03-31) | https://kestra.io/pricing https://kestra.io/blogs/kestra-series-a https://tech.eu/2026/03/31/kestra-raises-25m-series-a-to-build-the-enterprise-orchestration-standard [high] |
| Mage / Mage Pro | Apache-2.0; OSS, hosted, hybrid, on-prem | Starter $29/mo, Team $100/mo, each plus $0.0167/execution minute; Enterprise by quote | Small teams to governed domain teams; AI assistant | Product updates through Sep 2026; no shutdown or sale found | https://www.mage.ai/pricing https://www.mage.ai/updates [high; negative medium] |
| ZenML | Apache-2.0; OSS, Pro SaaS, your cloud or on-prem | Pro Starter $39/mo; Enterprise by quote | "Unified infrastructure layer for AI in production" | Now ZenML Labs; added agent product Kitaru | https://www.zenml.io/pricing https://www.zenml.io/blog/introducing-zenml-labs [high; events medium] |
| Metaflow / Outerbounds | Apache-2.0; OSS; Outerbounds bring-your-own-cloud inside Anaconda Platform | Contact sales | Enterprise AI teams, including regulated | Anaconda acquired Outerbounds (2026-04-29), terms undisclosed | https://www.anaconda.com/blog/anaconda-acquires-outerbounds https://anaconda.com/pricing [high] |
| Flyte / Union | Apache-2.0; OSS, Team (BYOC), Enterprise | Usage. Team $950/mo minimum; actions from $0.0030; vCPU-hour from $0.023 | Teams moving AI to production | Flyte 2; Series A total $38.1M (2026-02-25) | https://www.union.ai/pricing https://finance.yahoo.com/news/union-ai-completes-38-1-140000054.html [high; funding medium] |
| Windmill | AGPLv3, Apache-2.0 and proprietary parts; self-host, cloud | Free self-host; Enterprise from $120/mo; builder $20, operator $10; per worker compute | Code-first "workflows, apps and AI agents"; names itself an alternative to Retool, n8n, Lovable | No 2025–26 funding found | https://www.windmill.dev/pricing https://raw.githubusercontent.com/windmill-labs/windmill/main/LICENSE https://github.com/windmill-labs/windmill [high] |
| Argo Workflows / Pipekit | Apache-2.0 (CNCF); self-run; Pipekit control plane | OSS free; Pipekit from $799/cluster/mo; Enterprise by quote | Kubernetes teams | v4.1.8 (2026-12-18) | https://github.com/argoproj/argo-workflows https://pipekit.io/pricing [high] |
| Databricks Lakeflow Jobs | Proprietary; hosted only | Per DBU; current Premium rates did not load; legacy Standard $0.10 (AWS, GCP), $0.15 (Azure) | Databricks users; managed ETL, analytics, AI orchestration | Standard tier retiring | https://www.databricks.com/product/pricing/lakeflow-jobs https://www.databricks.com/product/data-engineering/lakeflow-jobs [high; rates partial] |
| Orchestra | Proprietary SaaS; hybrid at Enterprise | $1/credit. Free; Scale-up $100–500/mo; Enterprise by quote | Mid-size to large data and AI teams; "agentic control plane" | $3.3M seed (2026-09-01), $4.6M total | https://www.getorchestra.io/pricing https://app.dealroom.co/news/note/orchestra-raises-3-3m-seed-as-platform-usage-grows-10x [high; funding medium] |
| Temporal | MIT; self-host, Cloud | Actions. Pay-as-you-go $0 base; Business from $500/mo; first 5M actions $50/M | Durable execution, now led by AI; also used for ETL | $300M Series D (Feb 2026); $550M Series E at $12.55B (2026-09-14) | https://temporal.io/pricing https://temporal.io/blog/temporal-raises-usd550m-series-e-at-usd12-55b-valuation-ai https://temporal.io/blog/the-foundation-why-temporal-for-a-data-pipeline [high] |
| Tower (new) | Python-native hosted platform: orchestrator, compute, Iceberg storage | Not checked | Data engineers using AI-written code | $6.4M pre-seed and seed (2026-03-13) | https://tech.eu/2026/03/13/tower-secures-eur55m-to-support-data-engineers-in-the-ai-era/ [medium] |

- Prefect states pricing and both products are unchanged by the deal, and Dagster states there are no plans to merge or discontinue Dagster — https://dagster.io/dagster-customer-faq, accessed 2026-12-23 [high]
- Other 2025–26 consolidation nearby: Fivetran bought Tobiko (SQLMesh, Sep 2025) and completed its merger with dbt Labs on 2026-06-01 — https://www.businesswire.com/news/home/20260601514374/en/Fivetran-dbt-Labs-Complete, accessed 2026-12-23 [medium]
- Bauplan, a Python-first serverless data platform, announced a $7.5M seed (announcement date unclear) — https://www.devopsdigest.com/bauplan-launches-with-75-million-in-seed-funding, accessed 2026-12-23 [low]
- I found no 2025–26 licence change for these products; licence histories not diffed [low]

## Q2 Kedro-specific offers

- I found no vendor that sells or hosts a control plane, console or cloud specifically for Kedro projects; this is a negative result from web and GitHub searches — https://github.com/search?q=kedro+server&type=repositories, accessed 2026-12-23 [medium]
- Kedro core now ships an HTTP server (`kedro server start`; `POST /run`, `GET /health`, `GET /snapshot`) with a multi-run `KedroServiceSession`, announced 2026-06-29 — https://kedro.org/blog/kedro-as-a-service, accessed 2026-12-23 [high]
- Its guide says it "does not include authentication, authorisation, request queuing, async job execution, run history, or per-request session isolation", and that concurrent `/run` requests share one session — https://raw.githubusercontent.com/kedro-org/kedro/main/docs/extend/serving.md, accessed 2026-12-23 [high]
- Release 1.8.0 (2026-11-09) marked the server and service session experimental; 1.9.0 is current (2026-12-07) — https://raw.githubusercontent.com/kedro-org/kedro/main/RELEASE.md, accessed 2026-12-23 [high]
- Kedro-Viz's Workflow view shows only the most recent run, supports only full `kedro run`, and supports only `SequentialRunner` — https://raw.githubusercontent.com/kedro-org/kedro-viz/main/docs/workflow-view.md, accessed 2026-12-23 [high]
- Kedro-Viz 11.0.0 removed experiment tracking; it can publish static builds to AWS, Azure or GCP — https://raw.githubusercontent.com/kedro-org/kedro-viz/main/RELEASE.md , https://github.com/kedro-org/kedro-viz/tree/main/docs, accessed 2026-12-23 [high]
- QuantumBlack placed Kedro at the centre of its Horizon product suite in 2023 — https://kedro.org/blog/kedro-celebrates-4-years-open-source, accessed 2026-12-23 [medium]
- QuantumBlack's internal Brix platform shares reusable assets up to whole pipelines and is internal — https://www.mckinsey.com/capabilities/quantumblack/labs/our-products, accessed 2026-12-23 [low]
- Kedro's January 2026 design meeting refers to a "historical internal 'Kedro Server', current internal products" — https://github.com/kedro-org/kedro/issues/5262#issuecomment-3755044250, accessed 2026-12-23 [high]
- GetInData (part of Xebia) maintains translator plugins, not a control plane: last pushes Vertex AI 2026-12-08, Kubeflow 2026-11-12, Azure ML 2025-11-24, Airflow-k8s 2025-03, SageMaker 2025-02, Snowflake 2024-07 — https://github.com/getindata, accessed 2026-12-23 [high]
- I found no named consultancy accelerator built on Kedro beyond GetInData's platform use — https://xebia.com/blog/running-kedro-everywhere-machine-learning-pipelines-on-kubeflow-vertex-ai-azure-and-airflow/, accessed 2026-12-23 [low]
- `kedro-dagster` translates projects to Dagster to get its UI and scheduling; 24 stars, 858 PyPI downloads last month, active 2026-12-23 — https://github.com/stateful-y/kedro-dagster, accessed 2026-12-23 [high]
- `kedro-boot` (44 stars, 232 downloads last month, last push 2025-11) and `kedro-serving` (last push 2023-06) are the older serving plugins — https://github.com/takikadiri/kedro-boot , https://github.com/Galileo-Galilei/kedro-serving, accessed 2026-12-23 [high]
- A user built the Django-based `django-flow-forge` after finding Kedro lacked a server and task logging; 5 stars, last push 2024-12 — https://github.com/eddyojb88/django-flow-forge, accessed 2026-12-23 [high]
- Kedro's docs split production into single machine (Docker, package, CLI) and distributed (Airflow, SageMaker, EMR Serverless, Step Functions, Azure, Dagster, Dask, Databricks, Kubeflow, Prefect, Vertex AI); Argo and AWS Batch pages are untested legacy — https://raw.githubusercontent.com/kedro-org/kedro/main/docs/deploy/index.md, accessed 2026-12-23 [high]

## Q3 Voiced unmet needs

- 2019-10-25, status and triggering: users struggle with "Determining the status of Kedro runs beyond looking at logs" and "triggering pipeline runs from a front-end" (21 upvotes; maintainer later called it one of the most upvoted) — https://github.com/kedro-org/kedro/issues/143, accessed 2026-12-23 [high]
- 2021-06-22, deployment: "it is not clear to me that how should I deploy and distribute the pipelines." — https://github.com/kedro-org/kedro/discussions/795, accessed 2026-12-23 [high]
- 2021-10-05, API: "Is there any way to integrate kedro pipeline with flask Rest API?" — https://github.com/kedro-org/kedro/discussions/933, accessed 2026-12-23 [high]
- 2022-08-03, run status: "All we really need for now is to know the pipeline currently running and / or if kedro is even running." — https://github.com/kedro-org/kedro/discussions/1755, accessed 2026-12-23 [high]
- 2022-10-04, non-technical access: "there is no other way to open up Kedro-Viz to non-technical users" without a technical user (filed by a maintainer) — https://github.com/kedro-org/kedro-viz/issues/1116, accessed 2026-12-23 [high]
- 2023-10-09, multi-project: dependency limits are "a blocker for us to move to a mono-repository. The result: overhead of maintaining multiple Kedro repositories." — https://github.com/kedro-org/kedro/issues/3094#issuecomment-1753303864, accessed 2026-12-23 [high]
- 2023-11-30, remote triggering: wants to host Kedro on one machine and call pipelines from another "through REST calls" — https://github.com/kedro-org/kedro/discussions/3368, accessed 2026-12-23 [high]
- 2024-02-13, server and logging: "I am looking for this feature too. This and a logging feature seems crucial" — https://github.com/kedro-org/kedro/issues/143#issuecomment-1941266537, accessed 2026-12-23 [high]
- 2024-02-14, parameter forms: maintainer proposal to edit parameters in Kedro-Viz; running them would put Viz "in the orchestrator group, which is not the current product vision" — https://github.com/kedro-org/kedro-viz/issues/1753, accessed 2026-12-23 [high]
- 2024-11-11, deployment research: users need environment promotion, secrets and environment variables, and "Production systems for LLM to trigger Kedro pipelines via API" — https://github.com/kedro-org/kedro/issues/4325, accessed 2026-12-23 [high]
- 2025-09-13, run console (open): launch and monitor runs, live logs, parameter editing, persistent run history, cancel, stakeholder view — https://github.com/kedro-org/kedro-viz/issues/2483, accessed 2026-12-23 [high]
- 2025-09-15, governance reply: a feature that large needs user research and a Technical Steering Committee vote — https://github.com/kedro-org/kedro-viz/issues/2483#issuecomment-3292094088, accessed 2026-12-23 [high]
- 2025-12-16, security: a contributor notes it is "hard to understand how big orgs will integrate within their own security constraints when building API" — https://github.com/kedro-org/kedro/issues/5262#issuecomment-3662563192, accessed 2026-12-23 [high]
- 2026-01-14, concurrency: maintainers flagged overlapping runs, shared outputs and telling users apart as open risks — https://github.com/kedro-org/kedro/issues/5262#issuecomment-3755044250, accessed 2026-12-23 [high]
- Undated Slack: a Dash app user hit a runtime error triggering a second session — https://linen-slack.kedro.org/t/15740407/hi-everyone-can-we-initiate-multiple-sessions-in-kedro-if-ye, accessed 2026-12-23 [low]
- Kedro's own issue counted 51 demand signals for a service in December 2025; it remains open — https://github.com/kedro-org/kedro/issues/5262, accessed 2026-12-23 [high]

## Q4 Size and adoption

Market estimates (paid reports, methods unread):

- MLOps 2026: $4.39B (Fortune Business Insights) — https://www.fortunebusinessinsights.com/index.php/mlops-market-108986 ; $5.33B (Global Market Insights) — https://www.gminsights.com/industry-analysis/mlops-market ; $5.83B, to $32.01B by 2031 (Mordor) — https://www.mordorintelligence.com/industry-reports/machine-learning-operations-mlops-market, accessed 2026-12-23 [low]
- MLOps 2027: $5.9B, forecast made December 2022 (MarketsandMarkets) — https://www.marketsandmarkets.com/Market-Reports/MLOps-market-248805643.html, accessed 2026-12-23 [low]
- Data orchestration: $2.60B in 2026 and $3.60B in 2027 (TrendX Insights) — https://trendxinsights.com/syndicated-market-research-reports/data-orchestration-market/ ; $14.6B in 2026 (MarketIntelo) — https://marketintelo.com/report/data-orchestration-platform-market, accessed 2026-12-23 [low]

Kedro adoption:

- 11,092 GitHub stars, 1,113 forks — https://api.github.com/repos/kedro-org/kedro, accessed 2026-12-23 [high]
- PyPI downloads last month: kedro 1.55M, kedro-viz 1.22M, kedro-datasets 1.49M (includes CI and mirrors) — https://pypistats.org/packages/kedro, accessed 2026-12-23 [high]
- Named production users: Telkomsel and Beamery — https://kedro.org/, accessed 2026-12-23 [high]; recent community showcases: Every Cure and OptimusKG — https://lfaidata.foundation/blog/2026/09/17/kedro-evolves-pipelines-as-reusable-and-callable-services-data-validation-and-ai-assisted-development/, accessed 2026-12-23 [high]
- Deployment targets in a 40-response Kedro survey (2024): Databricks 17, Docker 14, Vertex AI 3, Airflow 3, SageMaker 2, others 1 each — https://github.com/kedro-org/kedro/issues/4325, accessed 2026-12-23 [high]

Orchestrator shares:

- Practical Data survey (1,101 responses, report February 2026; single-select): cloud-native such as Composer or MWAA 24.4%, self-managed Airflow 22.9%, none or ad hoc 20.5%, Dagster 6.2%, Prefect 1.3%, other 24.7% — https://joereis.github.io/practical_data_data_eng_survey/, accessed 2026-12-23 [high; self-selected sample]
- Astronomer's State of Airflow 2026 (5,800+ respondents, Airflow users only): 26% on Airflow 3; 32% run GenAI or MLOps workloads — https://www.astronomer.io/blog/state-of-airflow-2026/, accessed 2026-12-23 [medium; vendor survey]
- GitHub stars: Airflow 48,058; Kestra 30,580; Temporal 25,247; Prefect 24,376; Windmill 19,230; Argo 17,174; Dagster 16,582; Metaflow 10,420; Mage 8,863; Flyte 7,814; ZenML 5,673 — https://github.com/apache/airflow and sibling repositories via the GitHub API, accessed 2026-12-23 [high]

## Q5 Regulated and air-gapped buyers

| Product | Markets to regulated | Air-gapped | Attestations | SSO / RBAC / audit: where they sit | Sources [confidence] |
|---|---|---|---|---|---|
| Dagster | Yes (HIPAA path) | Not offered that I found | SOC 2 Type II all tiers; HIPAA BAA | SSO, SAML, SCIM, audit: Pro. RBAC: Starter (per deployment), Pro (fine). OSS: none | https://dagster.io/pricing https://dagster.io/docs/deployment/dagster-plus/serverless/hipaa https://github.com/dagster-io/dagster/issues/2219 [high] |
| Prefect | Yes | Contested, see Contradictions | SOC 2 Type II; "HIPAA ready" | SSO, RBAC, SCIM: Enterprise. Audit: Team (24 h), Enterprise (custom). OSS: one shared basic-auth login | https://www.prefect.io/pricing https://www.prefect.io/security https://raw.githubusercontent.com/PrefectHQ/prefect/main/docs/v3/advanced/security-settings.mdx [high] |
| Astronomer | Yes (health, finance) | Astro Private Cloud | SOC 2, PCI DSS; HIPAA BAA (Business+ with dedicated cluster); not presented as FedRAMP | SSO enforcement: Business. Custom RBAC: Enterprise. Audit: 7 days Team, 90 days Business. Airflow OSS: auth managers via FAB or Keycloak providers | https://www.astronomer.io/pricing/ https://llms.astronomer.io/astro-regulated-industries-healthcare-financial-services https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/auth-manager/index.html [medium] |
| Kestra | Yes (public sector) | Enterprise; offline plugin delivery | SOC 2 Type 2; GDPR claim | SSO, RBAC, audit: Cloud and Enterprise; LDAP: Enterprise; OSS: basic auth | https://kestra.io/enterprise https://kestra.io/pricing [high] |
| Union | Not explicit | Enterprise | SOC 2 Type II; HIPAA on request | Google/Microsoft login and RBAC: Team; SAML and custom RBAC: Enterprise; audit: Team up | https://www.union.ai/pricing [medium: table cells inferred] |
| ZenML | Yes (finance, insurance pages) | Enterprise | SOC 2 Type II, ISO 27001 | SSO, RBAC, audit, SCIM: Enterprise | https://www.zenml.io/pricing https://www.zenml.io/pro [high] |
| Outerbounds/Anaconda | Yes (finance, health) | Anaconda claims air-gapped platform | SOC 2, HIPAA | Tier for orchestration not published | https://www.anaconda.com/blog/anaconda-acquires-outerbounds https://www.anaconda.com/blog/architecture-explained [medium] |
| Temporal | Yes (HIPAA) | Self-host OSS | HIPAA (since Feb 2024); FedRAMP unverified | SSO: offered on all Cloud plans; audit: all; SCIM: Business +$500/mo, Enterprise included | https://temporal.io/pricing https://temporal.io/blog/temporal-cloud-is-now-hipaa-compliant [high] |
| Databricks | Yes (public sector) | No (hosted) | FedRAMP High on AWS GovCloud and Azure Government | Tier placement not verified | https://docs.databricks.com/aws/en/security/privacy/fedramp-high [medium] |
| Windmill | Little | Docs FAQ: runs offline with valid licence key | None stated on pricing page | Free: SSO to 10 users, 4 groups, no audit logs. Enterprise: SAML, SCIM, audit | https://www.windmill.dev/pricing [high] |
| Mage | Some | Not stated; on-prem offered | SOC 2 Type II | RBAC and audit logs listed; tier unclear | https://www.mage.ai/pricing https://www.mage.ai/enterprise [medium] |
| Orchestra | Some | No; hybrid at Enterprise | SOC 2 Type 2, ISO 27001, HIPAA, GDPR claims | SSO and RBAC listed; tier unclear | https://docs.getorchestra.io/docs/deployment-options/security.md https://www.getorchestra.io/pricing [medium] |
| Argo / Pipekit | Enterprise buyers | Pipekit Enterprise | SOC 2 badge | SSO with RBAC in OSS Argo; Pipekit: SSO, RBAC from $799 tier, audit at Enterprise | https://argo-workflows.readthedocs.io/en/latest/argo-server-sso/ https://pipekit.io/pricing [high] |

## Q6 Templates and developer platforms

- GitHub template repositories copy files into a new repository with a single commit and unrelated history; the docs describe no update path from the template — https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-repository-from-a-template, accessed 2026-12-23 [high]
- Cookiecutter (latest 2.7.1, 2026-03-04) generates projects; cruft adds `check` (exit 1 when stale) and reviewed updates tracked in `.cruft.json`, with no release since 2024-12-25 — https://cruft.github.io/cruft/ , https://github.com/cruft/cruft, accessed 2026-12-23 [high]
- Copier (9.19.2, 2026-12-22) updates by regenerating the old template version, diffing against the project, applying the new template and reapplying the diff — https://copier.readthedocs.io/en/stable/updating/, accessed 2026-12-23 [high]
- Backstage (v1.58.0, 2026-12-15) templates chain fetch actions (`fetch:template`, or a cookiecutter module) with publish actions, including one that opens a GitHub pull request — https://backstage.io/docs/reference/plugin-scaffolder-backend-module-github.createpublishgithubpullrequestaction, accessed 2026-12-23 [medium]
- Port sells self-service actions per seat: free to 5 seats, from $30 Basic, $48 Standard (adds SSO), custom Enterprise — https://www.port.io/pricing, accessed 2026-12-23 [medium: page inconsistent]
- Roadie (hosted Backstage) lists Teams at $24 per developer, sign-up limited to existing subscribers — https://roadie.io/pricing/, accessed 2026-12-23 [high]
- Cortex prices by quote — https://developerportalcost.com/platforms, accessed 2026-12-23 [low]
- Dagster+ Serverless sign-up creates a GitHub or GitLab repository with starter code and a CI/CD workflow — https://docs.dagster.io/dagster-plus/features/ci-cd, accessed 2026-12-23 [medium]
- Kedro offers `kedro new` with starters; 1.9.0 changed the template to `pyproject.toml`-only dependencies and states existing projects are not migrated — https://raw.githubusercontent.com/kedro-org/kedro/main/RELEASE.md, accessed 2026-12-23 [high]
- I found no product sold specifically as template-to-pull-request for data teams [low]

## Q7 Business models

- Hosted cloud over a permissive core: Dagster, Prefect, Kestra, ZenML, Union, Temporal, Astronomer, Mage; see Q1 pricing pages [high]
- Copyleft open core: Windmill's community edition is AGPLv3 with proprietary parts and bars resale or managed service of the distributed build — https://raw.githubusercontent.com/windmill-labs/windmill/main/LICENSE, accessed 2026-12-23 [high]
- Third-party control plane over a foundation project: Pipekit on Argo, at $799 per cluster — https://pipekit.io/pricing, accessed 2026-12-23 [high]
- Billing units in use: seats (Prefect, Port), credits (Dagster, Orchestra), actions (Temporal, Union), hours (Astro, MWAA), instances (Kestra), clusters (Pipekit), compute units (Windmill); see Q1 [high]
- Usually paid: SSO/SAML, SCIM, fine RBAC, audit retention, air-gap, multi-tenancy, SLA; see Q5 [high]
- LF Research's 2026 commercial open source survey (225 leaders): four in five companies convert users within 12 months, combine several revenue models, and open their core about twice as often as they lock it down when adapting — https://www.linuxfoundation.org/research/2026-state-of-commercial-open-source, accessed 2026-12-23 [high]
- Search summaries of it rank support, managed cloud, open core; enterprise sales is the top hurdle (47%) — https://www.linuxfoundation.org/press/new-linux-foundation-research-at-web-summit-72-of-commercial-open-source-companies-report-net-positive-ai-impact-brand-and-trust-not-code-ranks-as-top-comp-1793987251744, accessed 2026-12-23 [medium]
- Worked: Temporal reports over 4,300 paying customers and run rate up more than 200% year on year — https://temporal.io/blog/temporal-raises-usd550m-series-e-at-usd12-55b-valuation-ai, accessed 2026-12-23 [high; self-reported]
- Struggled: a podcast reports hearsay that Dagster's growth had flattened before the sale — https://www.corrdyn.com/podcasts/eventual-consistency/ep-27-prefect-dagster-orchestration/, accessed 2026-12-23 [low]
- Friction: a July 2026 commentary reports teams rejecting Dagster+ and Prefect Cloud managed tiers on cost — https://talkdatatomelol.substack.com/p/two-orchestrators-walk-into-a-room, accessed 2026-12-23 [low]
- Dagster says bills may rise under its May 2026 change; a competitor estimates a 200-model dbt project run twice daily adds $420–480 monthly — https://www.getorchestra.io/blog/blog-workflow-orchestration-tools-pricing, accessed 2026-12-23 [low: competitor]
- In 2026 many vendors repositioned around AI agents (Prefect/FastMCP, Temporal, Kestra, ZenML, Windmill, Orchestra, Anaconda); see Q1 sources [medium]

## Contradictions between sources

- Prefect air-gap and FedRAMP: a search summary of the customer-managed page reports zero-egress and FedRAMP claims; a direct fetch of https://www.prefect.io/prefect/customer-managed found neither, and https://www.prefect.io/security shows a cloud control plane with no air-gap claim.
- Dagster deal status: the customer FAQ says closing is expected "in the coming weeks" (undated); the pricing page footer already says "Part of" Prefect.
- Orchestrator share: the Practical Data survey puts Dagster at 6.2% and Prefect at 1.3%; Ramp spend data, seen only in search summaries, gives 44% and 36% of orgs with a vendor in that category.
- Temporal revenue: secondary pages state a run rate above $250M; the company post gives only percentage growth.
- Temporal and Astronomer FedRAMP: third-party trust listings claim it; vendor material I saw does not (Astronomer says it is not publicly certified).
- Kedro server version: blog and aggregators place it at 1.3 to 1.6; the guide text does not call it experimental while release 1.8.0 and the API page do.
- Port and Orchestra pricing pages contradict themselves.
- Market sizes differ by more than five times for the same year.

## Open questions

- Did the Prefect–Dagster transaction close, and on what date?
- What do QuantumBlack's "current internal products" for Kedro serving include?
- Is authentication, run history or queuing on Kedro's roadmap? None found.
- How many Kedro teams run more than one project from one place? No figure found.
- Which SSO and RBAC features do Databricks, Mage and Orchestra gate by tier?

## Could not verify

- Astronomer's full State of Airflow report and every paid market report: not opened.
- Databricks current DBU rates: the page did not render; the Azure page exceeded the fetch size limit.
- Slack items: archive pages returned HTTP 429, so they rest on undated search summaries.
- Reddit and Stack Overflow: the search tool cannot access them.
- Mage's Series A date; Windmill funding; FedRAMP for Union, Prefect Cloud, Temporal.
- `astro dev init`, Databricks bundle templates and ZenML project templates exist from memory only; not checked live.
- No other claim rests on memory alone.
