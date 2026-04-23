-- ============================================================
-- Agent Asset Manager — seed data (50 agent_asset rows + refs + endpoints)
-- ============================================================

-- 3 model endpoints (demo-friendly; no secrets here)
INSERT INTO model_endpoint (provider, name, endpoint_url, default_model, notes) VALUES
 ('github_models','GitHub Models (free tier)','https://models.github.ai/inference','openai/gpt-5','PAT with models:read; rate-limited free tier.'),
 ('nvidia_nim','NVIDIA build.nvidia.com','https://integrate.api.nvidia.com/v1','nvidia/nemotron-parse','High-throughput NIM endpoints.'),
 ('ollama','Ollama (local)','http://localhost:11434','llama3.1:8b','Offline/edge inference.');

-- 5 reference sources
INSERT INTO reference_source (kind, title, url, local_path, summary) VALUES
 ('repo','github/awesome-copilot','https://github.com/github/awesome-copilot',NULL,'Community collection of Copilot agents, instructions, skills, hooks, workflows, plugins.'),
 ('repo','GitHub Marketplace — Models','https://github.com/marketplace/models',NULL,'Catalog of hosted inference models.'),
 ('repo','build.nvidia.com','https://build.nvidia.com/models',NULL,'NVIDIA NIM catalog.'),
 ('slide_deck','AI Tour — Trustworthy AI',NULL,'C:/eventslocal/AITourTrustworthyAIMaterials','Trustworthy AI patterns: safe prompts, output validation, Content Safety, red teaming.'),
 ('slide_deck','AI Tour — AI Agents for Java Devs',NULL,'C:/eventslocal/AiTourAgentsMaterials','Agent Framework, AI Toolkit, MCP, Copilot in the dev workflow.');

-- 50 agent_asset rows covering the six asset types across many topics.
WITH src AS (SELECT id, title FROM reference_source)
INSERT INTO agent_asset (asset_type, name, topic, description, content, source_id, tags, quality_score) VALUES
 -- instructions (10)
 ('instruction','Secure Java Coding Rules','java-security','Baseline secure-coding instructions for Java services.','Follow OWASP Top 10. Never log secrets. Use parameterized queries. Validate all input at boundaries.',(SELECT id FROM src WHERE title='github/awesome-copilot'),ARRAY['java','security','owasp'],0.94),
 ('instruction','Spring Boot House Style','java-spring','Spring Boot conventions used across this repo.','Use constructor injection. @Transactional at service layer only. No field injection. Prefer records for DTOs.',(SELECT id FROM src WHERE title='github/awesome-copilot'),ARRAY['spring','java','style'],0.92),
 ('instruction','Kubernetes Manifest Rules','kubernetes','Rules for authoring safe K8s manifests.','Pin image digests. runAsNonRoot: true. readOnlyRootFilesystem: true. Set CPU/mem requests+limits.',NULL,ARRAY['k8s','security','platform'],0.95),
 ('instruction','Helm Chart Conventions','helm','Chart authoring conventions.','values.schema.json is required. No hard-coded registries. Use template helpers for labels.',NULL,ARRAY['helm','k8s'],0.90),
 ('instruction','Secret Handling Policy','security','Repo-wide secret policy.','No secrets in code, YAML, logs, or commits. Use Azure Key Vault + CSI driver or Workload Identity.',NULL,ARRAY['security','secrets','azure'],0.99),
 ('instruction','SLO-First Development','sre','Design against SLOs before features.','Define SLI (latency/availability), SLO, error budget. Gate deploys on burn rate.',NULL,ARRAY['sre','slo','monitoring'],0.88),
 ('instruction','Trustworthy AI Review Checklist','responsible-ai','What to verify before merging AI-assisted code.','Check for hallucinated APIs, unsafe deserialization, SSRF, prompt injection sinks. Require human sign-off.',(SELECT id FROM src WHERE title='AI Tour — Trustworthy AI'),ARRAY['rai','security','review'],0.96),
 ('instruction','Azure Container Apps Conventions','aca','ACA app authoring rules.','Min replicas >=1 for prod. Use scale rules. Managed identity for Key Vault & ACR.',NULL,ARRAY['aca','azure','platform'],0.91),
 ('instruction','AKS Conventions','aks','AKS cluster & workload rules.','Workload Identity. Azure CNI overlay. Image Cleaner on. Azure Policy add-on enforced.',NULL,ARRAY['aks','azure','platform'],0.93),
 ('instruction','Copilot Coding Agent Prefs','meta','How Copilot should behave in this repo.','Be concise. Prefer editing existing files. Never echo secrets. Ask before destructive ops.',(SELECT id FROM src WHERE title='github/awesome-copilot'),ARRAY['copilot','meta'],0.90),

 -- prompts (10)
 ('prompt','Generate JUnit 5 tests','testing','Prompt to generate high-coverage JUnit 5 tests for a class.','You are a senior Java test engineer. Produce JUnit 5 tests for {{class}} covering happy path, edge cases, and negative cases. Use AssertJ. Mock collaborators with Mockito.',(SELECT id FROM src WHERE title='github/awesome-copilot'),ARRAY['testing','junit','java'],0.93),
 ('prompt','Threat-model a PR','security','Prompt for an AI threat-aware code review.','Given a diff, enumerate STRIDE threats introduced, rate severity, propose concrete mitigations and tests. Link to CWE.',NULL,ARRAY['security','review','stride'],0.95),
 ('prompt','Write K8s manifest from SLOs','kubernetes','Prompt to synthesize manifests from SLO targets.','Given SLOs {{slos}} and app profile {{profile}}, produce Deployment + HPA + PDB + NetworkPolicy honoring our [k8s rules].',NULL,ARRAY['k8s','slo','manifests'],0.89),
 ('prompt','Auto-tune Helm values','helm','Prompt to re-tune Helm values from telemetry.','Given Azure Monitor metrics {{metrics}}, recommend new requests/limits and HPA targets. Output diff only.',NULL,ARRAY['helm','autotune','azure-monitor'],0.88),
 ('prompt','Incident triage runbook','sre','Prompt to draft an incident triage summary.','From alerts {{alerts}} + traces {{traces}}, produce a triage: likely cause, blast radius, rollback command, follow-ups.',NULL,ARRAY['sre','incident','triage'],0.92),
 ('prompt','Generate SBOM summary','supply-chain','Summarize a CycloneDX SBOM.','Given SBOM {{sbom}}, list high/critical CVEs and suggested upgrades. No prose beyond the table.',NULL,ARRAY['sbom','cve','supply-chain'],0.90),
 ('prompt','Author an ADR','architecture','Prompt to draft an Architecture Decision Record.','Draft ADR for {{decision}} with context, options considered, consequences. Markdown only.',NULL,ARRAY['adr','architecture'],0.87),
 ('prompt','Summarize Azure Monitor alert','observability','Prompt to summarize an alert for Slack.','Turn this Azure Monitor alert payload into a 3-line Slack message: what broke, impact, next action.',NULL,ARRAY['azure-monitor','slack'],0.86),
 ('prompt','Generate Dockerfile','containers','Prompt to produce a secure multi-stage Dockerfile.','For {{language}} app in {{path}}, emit a multi-stage Dockerfile. Non-root user. Healthcheck. No latest tags.',NULL,ARRAY['docker','security'],0.91),
 ('prompt','Generate agent from assets','meta','The core Agent Asset Manager prompt.','You are an agent architect. Given user topic {{topic}} and these assets {{assets}}, produce a complete new agent (instructions + skills + prompts) as markdown.',(SELECT id FROM src WHERE title='github/awesome-copilot'),ARRAY['agent','meta','generation'],0.97),

 -- skills (10)
 ('skill','Run JUnit coverage','testing','Skill: execute tests with coverage and return summary.','tool: bash; cmd: mvn -q -B test jacoco:report; parse target/site/jacoco/index.html',NULL,ARRAY['testing','java','coverage'],0.85),
 ('skill','Scan deps for CVEs','supply-chain','Skill: run dependency scanner, filter by severity.','tool: bash; cmd: mvn -q org.owasp:dependency-check-maven:check -DfailBuildOnCVSS=7',NULL,ARRAY['cve','supply-chain'],0.88),
 ('skill','Generate SBOM','supply-chain','Skill: produce CycloneDX SBOM.','tool: bash; cmd: mvn -q cyclonedx:makeAggregateBom; output: target/bom.json',NULL,ARRAY['sbom','cyclonedx'],0.90),
 ('skill','Deploy to AKS (canary)','aks','Skill: argo-rollouts canary strategy.','tool: kubectl; cmd: kubectl argo rollouts set image $ROLLOUT $CONTAINER=$IMAGE',NULL,ARRAY['aks','canary','rollouts'],0.87),
 ('skill','Deploy to ACA (revision)','aca','Skill: azd-driven ACA revision deploy.','tool: azd; cmd: azd deploy --no-prompt --environment $ENV',NULL,ARRAY['aca','azd'],0.86),
 ('skill','Query App Insights','observability','Skill: run KQL against App Insights.','tool: az monitor app-insights query --analytics-query "{{kql}}"',NULL,ARRAY['appinsights','kql'],0.84),
 ('skill','Sign image with cosign','supply-chain','Skill: keyless sign + attest.','tool: cosign; cmd: cosign sign --yes $IMAGE; cosign attest --predicate sbom.json $IMAGE',NULL,ARRAY['cosign','supply-chain'],0.92),
 ('skill','Open GitHub PR','github','Skill: open a PR from a branch.','tool: gh; cmd: gh pr create --fill --base main',NULL,ARRAY['github','pr'],0.80),
 ('skill','Run Copilot CLI','github','Skill: invoke Copilot CLI inside a workflow.','tool: gh copilot; cmd: gh copilot suggest -t shell "{{task}}"',(SELECT id FROM src WHERE title='github/awesome-copilot'),ARRAY['copilot-cli','actions'],0.89),
 ('skill','Evaluate with Foundry evals','responsible-ai','Skill: run safety+quality evals.','tool: foundry; cmd: foundry eval run --suite safety --dataset eval/set.jsonl',(SELECT id FROM src WHERE title='AI Tour — Trustworthy AI'),ARRAY['foundry','evals','rai'],0.94),

 -- hooks (8)
 ('hook','pre-commit: gitleaks','security','Block committed secrets.','runs: gitleaks protect --staged --redact',NULL,ARRAY['pre-commit','secrets'],0.93),
 ('hook','pre-commit: lint','java-spring','Spotless + Checkstyle.','runs: mvn -q spotless:apply checkstyle:check',NULL,ARRAY['pre-commit','lint'],0.82),
 ('hook','pre-push: unit tests','testing','Fast unit tests on push.','runs: mvn -q -T2C -Dgroups=unit test',NULL,ARRAY['pre-push','testing'],0.83),
 ('hook','post-merge: refresh deps','java-spring','Refresh Maven dependencies after merge.','runs: mvn -q dependency:resolve -U',NULL,ARRAY['post-merge'],0.70),
 ('hook','pr-opened: auto-label','github','Auto-label PRs by changed path.','on: pull_request.opened; uses: actions/labeler@v5',NULL,ARRAY['github','labeler'],0.78),
 ('hook','pr-opened: AI review','security','Kick off Copilot CLI threat review.','uses: gh copilot; prompt-ref: prompts/threat-model-a-pr.md',NULL,ARRAY['copilot-cli','review'],0.88),
 ('hook','release: sign+SBOM','supply-chain','On release, sign image & attach SBOM.','on: release.published; steps: cosign sign + attest',NULL,ARRAY['release','supply-chain'],0.91),
 ('hook','deploy: burn-rate gate','sre','Block deploy if error budget burning fast.','reads: Azure Monitor fast-burn query; fails if burn > 2x',NULL,ARRAY['slo','deploy-gate'],0.89),

 -- workflows (7)
 ('workflow','ci.yml — build + test + SBOM','ci','Main CI entry workflow.','triggers: push, PR; steps: setup-java 25, mvn verify, cyclonedx, upload bom.json',NULL,ARRAY['actions','ci'],0.92),
 ('workflow','ai-review.yml — Copilot CLI review','security','AI-assisted PR review workflow.','triggers: pull_request; steps: gh copilot suggest; posts review comment',(SELECT id FROM src WHERE title='github/awesome-copilot'),ARRAY['actions','copilot-cli','review'],0.93),
 ('workflow','cd-aks.yml — canary to AKS','aks','Progressive rollout workflow to AKS.','triggers: push tag v*; steps: build, sign, push to ACR, argo-rollouts set image',NULL,ARRAY['actions','aks','canary'],0.90),
 ('workflow','cd-aca.yml — revision to ACA','aca','ACA revision deploy via azd.','triggers: push tag v*; steps: azd provision, azd deploy',NULL,ARRAY['actions','aca','azd'],0.88),
 ('workflow','incident-triage.yml — auto triage','sre','Auto-triage alert payloads to issues.','triggers: repository_dispatch (azure-monitor); steps: Copilot CLI summary, create issue',NULL,ARRAY['actions','incident'],0.87),
 ('workflow','eval.yml — Foundry eval gate','responsible-ai','Run evals before promoting an agent.','triggers: workflow_dispatch; steps: foundry eval run; gate by score >= 0.9',(SELECT id FROM src WHERE title='AI Tour — Trustworthy AI'),ARRAY['actions','evals'],0.95),
 ('workflow','policy.yml — OPA + Azure Policy','governance','Policy-as-code gate.','triggers: pull_request; steps: conftest + az policy state list',NULL,ARRAY['actions','opa','policy'],0.86),

 -- plugins (5)
 ('plugin','GitHub MCP server','github','MCP bridge to GitHub APIs.','package: ghcr.io/github/github-mcp-server; transports: stdio,http',(SELECT id FROM src WHERE title='github/awesome-copilot'),ARRAY['mcp','github'],0.90),
 ('plugin','Azure MCP server','azure','MCP bridge to Azure resource APIs.','package: @azure/mcp-server',NULL,ARRAY['mcp','azure'],0.89),
 ('plugin','Kubernetes MCP server','kubernetes','MCP bridge to kubectl.','package: @k8s/mcp-server',NULL,ARRAY['mcp','k8s'],0.85),
 ('plugin','OpenTelemetry collector sidecar','observability','Sidecar for OTLP traces/metrics.','image: otel/opentelemetry-collector-contrib',NULL,ARRAY['otel','observability'],0.86),
 ('plugin','Foundry evals plugin','responsible-ai','Local plugin wrapping Foundry eval SDK.','package: foundry-evals-cli',(SELECT id FROM src WHERE title='AI Tour — Trustworthy AI'),ARRAY['foundry','evals'],0.91);
