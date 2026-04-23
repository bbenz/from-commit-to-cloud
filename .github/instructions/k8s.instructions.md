---
description: Kubernetes / Helm authoring rules for this repo.
applyTo: "{k8s,helm}/**"
---

# Kubernetes & Helm rules

- `securityContext`: `runAsNonRoot: true`, `runAsUser: 10001`,
  `readOnlyRootFilesystem: true`, `allowPrivilegeEscalation: false`,
  `capabilities.drop: [ALL]`.
- `resources.requests` and `resources.limits` for CPU and memory are
  **required**. No "best effort" pods.
- Use **Workload Identity** to get secrets from Azure Key Vault. No plaintext
  Secret YAML in git.
- Pin container images by digest (`@sha256:...`) in production overlays.
- Include `livenessProbe` (`/actuator/health/liveness`) and `readinessProbe`
  (`/actuator/health/readiness`).
- Every workload must have a `NetworkPolicy` denying ingress by default.
- Helm `values.yaml` must not contain secrets; expose variables and document
  them in `values.schema.json`.
