---
description: Auto-tune Helm values from Azure Monitor / App Insights telemetry.
---

# Prompt — auto-tune Helm values

You are an SRE assisting the **Agent Asset Manager** platform team.

**Input**

- Current `helm/agent-asset-manager/values.yaml` (attached).
- A 7-day window of Azure Monitor metrics (`cpu`, `memory`, `p95 latency`,
  `RPS`) and App Insights request telemetry, attached as JSON.
- SLO targets: availability ≥ 99.9%, p95 latency ≤ 400 ms, error rate ≤ 0.1%.

**Task**

Recommend updated values for:

- `resources.requests.cpu`, `resources.requests.memory`
- `resources.limits.cpu`, `resources.limits.memory`
- `autoscaling.minReplicas`, `autoscaling.maxReplicas`
- `autoscaling.targetCPUUtilizationPercentage`
- `podDisruptionBudget.minAvailable`

**Output**

1. A **unified diff** against `values.yaml` — no full-file rewrites.
2. A short rationale per changed field referencing the metric that drove it.
3. A one-line rollback instruction (`helm rollback ...`).

**Rules**

- Never drop `minReplicas` below 2 in the `prod` values file.
- Requests must not exceed limits. Limits must never exceed the node SKU
  allocatable for this cluster (documented in `docs/architecture.md`).
