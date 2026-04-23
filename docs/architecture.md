# Architecture — From Commit to Cloud

```
 Developer ──► GitHub (repo) ──► Actions Runner ──► ACR ──► AKS / ACA
     │               │                 │              │        │
     │ VS Code +     │ Copilot CLI     │ cosign      │ Azure  │
     │ GitHub        │ in Actions      │ + SBOM      │ Monitor│
     │ Copilot       │                 │             │        │
     └──► GitHub Models / Microsoft Foundry ◄────────────────┘
                     (eval gate)         (auto-triage + auto-tune)
```

## Components

| Layer      | Service                                   | Notes                                                |
| ---------- | ----------------------------------------- | ---------------------------------------------------- |
| Source     | GitHub                                    | Custom Copilot instructions / prompts / agents in `.github/` |
| Inner loop | VS Code + GitHub Copilot                  | Inline chat, agent mode, MCP                         |
| CI         | GitHub Actions (`ci.yml`)                 | Build, test, SBOM, dep scan                          |
| AI review  | GitHub Actions (`ai-review.yml`)          | `gh copilot suggest` threat-aware review             |
| Registry   | Azure Container Registry                  | Signed images (cosign), SBOM attested                |
| Runtime A  | Azure Kubernetes Service                  | Argo Rollouts canary with burn-rate analysis         |
| Runtime B  | Azure Container Apps                      | `azd` blue/green with revision traffic split         |
| Secrets    | Azure Key Vault                           | CSI driver on AKS, Key Vault refs on ACA             |
| Identity   | Microsoft Entra Workload Identity         | No client secrets                                    |
| Observ.    | Azure Monitor + Application Insights      | OTLP, custom burn-rate queries                       |
| Policy     | Azure Policy + OPA/Conftest               | PR gate on config changes                            |
| Eval       | Microsoft Foundry evaluations             | Safety + quality gate before agent promotion         |
| Models     | GitHub Models (dev) → Foundry (prod)      | Swap via env vars, no rebuild                        |

## Node SKU budget (AKS)

The demo cluster uses `Standard_D4ds_v5` (4 vCPU, 16 GiB). Helm `values.yaml`
limits **must never exceed** 2 vCPU / 4 GiB per pod on this SKU.

## Data flow — "generate a new agent"

1. User submits topic + prompt at `/`.
2. `AgentGenerationService` picks top 8 assets per topic from Postgres.
3. Calls GitHub Models (`openai/gpt-5`) with a system prompt that includes
   only curated assets.
4. Response (markdown) is rendered with commonmark → HTML in Thymeleaf.
5. Foundry evaluation job runs (`workflow_dispatch` in `eval.yml`).
6. If scores ≥ 0.9, the agent definition is committed to `/generated-agents/`
   via PR for human review.
