# From Commit to Cloud

**Building AI-Accelerated CI/CD Pipelines on Azure**
Microsoft Build 2026 — Session BRK-FC2C

```
 ┌─────────────────────────────────────────────────────────────────────┐
 │   F R O M   C O M M I T   ─►   T O   C L O U D                      │
 │   ░▒▓█  AI-ACCELERATED  CI/CD  ON  AZURE  █▓▒░                      │
 └─────────────────────────────────────────────────────────────────────┘
    GitHub Copilot  ·  GitHub Actions  ·  Microsoft Foundry
    Azure Kubernetes Service  ·  Azure Container Apps
```

This repository is the complete reference implementation for the Microsoft Build
2026 session *From Commit to Cloud: Building AI-Accelerated CI/CD Pipelines on
Azure*. It contains the **Agent Asset Manager** demo application, a full
AI-accelerated CI/CD pipeline, Kubernetes and Azure Container Apps deployments,
Copilot customization files, the full slide deck, and every demo script.

---

## What is the Agent Asset Manager?

An asset-management system for **agents**. It stores the reusable building
blocks an AI coding agent needs to produce a great new agent on any topic:
curated instructions, prompts, skills, hooks, workflows, and plugins — plus
references to model endpoints on GitHub Models, NVIDIA `build.nvidia.com`, and
Ollama. When a user asks for a new agent, the app pulls the right assets and
uses a Microsoft Foundry / GitHub Models call to scaffold the new agent. That
new agent is then built, tested, reviewed, and deployed by the same pipeline
this session demonstrates — *the pipeline ships agents the way it was shipped
itself*.

Data model highlights (see [db/init](db/init/)):

| Entity              | Purpose                                                        |
| ------------------- | -------------------------------------------------------------- |
| `agent_asset`       | Instructions, prompts, skills, hooks, workflows, plugins       |
| `model_endpoint`    | Inference providers (GitHub Models, NVIDIA NIM, Ollama)        |
| `reference_source`  | PDFs/decks/repos harvested for future demo generation          |
| `generated_agent`   | Output: new agents synthesized from the assets                 |
| `evaluation_run`    | Eval loop results gating promotion to prod                     |

50 sample rows ship in [db/init/02-seed.sql](db/init/02-seed.sql).

---

## Repository tour

```
.
├── src/                         Spring Boot 3.5 / Java 25 app (Agent Asset Manager)
├── db/init/                     Postgres 16 init scripts (01-schema, 02-seed)
├── Dockerfile                   Multi-stage Java 25 build
├── docker-compose.yml           `docker compose up` — everything the demo needs
├── .github/
│   ├── copilot-instructions.md  Repo-wide Copilot rules
│   ├── instructions/            Scoped .instructions.md files
│   ├── prompts/                 Reusable .prompt.md files
│   ├── agents/                  Custom .agent.md definitions
│   └── workflows/               AI-accelerated CI/CD pipelines
├── k8s/                         AKS manifests (Kustomize base + overlays)
├── helm/agent-asset-manager/    Production Helm chart (auto-tuned via AI)
├── aca/                         Azure Container Apps Bicep + azd infra
├── slides/                      Build-2026-dark-theme deck + python-pptx builder
├── demo-scripts/                Step-by-step demo runbooks (markdown)
└── docs/                        Architecture, guardrails, maturity model
```

---

## Quick start (5 minutes, no Azure subscription needed)

```bash
cp .env.example .env
# edit .env — set GITHUB_TOKEN to a PAT with `models:read` scope
docker compose build --no-cache
docker compose up
open http://localhost:8080
```

That's the whole "inner loop" demo. The pipeline demos (GitHub Actions, AKS,
ACA) are covered in [demo-scripts/](demo-scripts/).

---

## Session materials

- [slides/build-2026-from-commit-to-cloud.pdf](slides/) — 60-minute deck
- [demo-scripts/DEMO1-ai-assisted-pr.md](demo-scripts/DEMO1-ai-assisted-pr.md)
- [demo-scripts/DEMO2-threat-aware-review.md](demo-scripts/DEMO2-threat-aware-review.md)
- [demo-scripts/DEMO3-self-healing-k8s.md](demo-scripts/DEMO3-self-healing-k8s.md)
- [demo-scripts/DEMO4-incident-auto-triage.md](demo-scripts/DEMO4-incident-auto-triage.md)
- [demo-scripts/DEMO5-progressive-rollout.md](demo-scripts/DEMO5-progressive-rollout.md)
- [docs/architecture.md](docs/architecture.md)
- [docs/guardrails.md](docs/guardrails.md)
- [docs/maturity-model.md](docs/maturity-model.md)

---

## Secrets policy (strict)

All credentials live **only** in your local `.env`. Nothing in this repo
contains a real secret. See [docs/guardrails.md](docs/guardrails.md#secrets)
for the full rules.

---

## Session

**From Commit to Cloud: Building AI-Accelerated CI/CD Pipelines on Azure**
60 min · Level 300 · Audience: Developers, DevOps, SREs, engineering leaders
Microsoft Build 2026 — https://build.microsoft.com

Presenter tone/voice inspiration: [jamesward.com](https://jamesward.com/).
Mascot: [Duke](https://wiki.openjdk.org/spaces/duke/pages/51282071/Gallery).

```
           ▄▄
         ▄█▓▓█▄       Duke says:
        ██▓▓▓▓██      "Ship faster. Ship safer.
        ██▓▓▓▓██       Let the agents do the toil —
         █▓▓▓▓█        keep the judgment for humans."
          ▀██▀
           ██
          ▐██▌
```
