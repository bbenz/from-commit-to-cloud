# DEMO 3 — Self-healing Kubernetes manifests

**Goal:** Show Copilot generating correct, hardened K8s manifests from the
repo's instructions, then auto-tuning Helm values from Azure Monitor.

**Time budget:** 7 min

## Setup

- AKS cluster pre-provisioned with Argo Rollouts + Azure Monitor.
- `k8s/` and `helm/agent-asset-manager/` open in VS Code.
- Terminal with `kubectl` context set to the demo cluster.

## Script

### Part A — generate (3 min)

1. Open Copilot chat and ask:
   > Create K8s manifests for Agent Asset Manager in a new namespace `aam`.
   > Use Workload Identity for Key Vault. Follow the repo K8s rules.

2. Copilot picks up `.github/instructions/k8s.instructions.md` and emits:
   - `runAsNonRoot: true`, `readOnlyRootFilesystem: true`, dropped caps
   - explicit requests + limits
   - NetworkPolicy denying ingress by default
   - SecretProviderClass for Key Vault CSI

3. `kubectl apply -k k8s/base` and hit the ingress.

### Part B — auto-tune (3 min)

1. Run synthetic load for 60s (`hey -z 60s -c 50
   https://aam.example.com/`).
2. Azure Monitor shows CPU at 92% and p95 latency breaching 400 ms SLO.
3. Trigger the auto-tune prompt:
   ```bash
   gh copilot suggest \
     --prompt-file .github/prompts/auto-tune-helm.prompt.md \
     --input-file <(az monitor metrics list ... -o json)
   ```
4. Copilot emits a **unified diff** bumping `requests.cpu`,
   `autoscaling.maxReplicas`, with one-line rationale per field.
5. Apply via `helm upgrade` and re-run the load generator — CPU settles at
   62%, p95 at 290 ms.

### Part C — rollback safety net (1 min)

- Show the one-line rollback at the end of the AI output:
  ```
  Rollback: helm rollback aam <prev-revision>
  ```
- Emphasize: **the AI produced the rollback instruction alongside the
  change**. Reversibility is the guardrail.

## Links

- `.github/instructions/k8s.instructions.md`
- `.github/prompts/auto-tune-helm.prompt.md`
- https://argoproj.github.io/argo-rollouts/
- https://learn.microsoft.com/azure/aks/workload-identity-overview
