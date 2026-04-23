# Guardrails for Agentic DevOps

Agentic DevOps doesn't relax the rules — it changes **who** has to apply
them. The rules below are enforced in code, not in a PDF nobody reads.

## Secrets

- Local dev: `.env` on the developer's machine, injected by Docker Compose.
- CI: `${{ secrets.* }}` only — never echoed, never passed on the command
  line (logs capture it).
- Runtime: Azure Key Vault via CSI driver (AKS) or Key Vault refs (ACA),
  bound with Microsoft Entra **Workload Identity** — no client secrets.
- Images: no tokens, keys, or connection strings baked in layers.

## Scoped tokens

Every workflow declares `permissions:` explicitly. Default is
`contents: read`; writes (issues, PRs, packages, id-token) are opt-in.

## Policy as code

- **OPA / Conftest** runs in `policy.yml` on every PR touching K8s/Helm/ACA.
- **Azure Policy** is the runtime enforcer; PR job surfaces existing
  non-compliant resources.

## Signed artifacts

`cd-aks.yml` and `cd-aca.yml` sign images with **cosign** (keyless OIDC) and
attach a **CycloneDX SBOM** as a cosign attestation.

## Human-in-the-loop approvals

GitHub **Environments** `production` and `production-aca` require reviewers.
The AI review job can fail the PR check, but it cannot merge.

## SBOM & CVE gating

- SBOM on every CI build (`cyclonedx-maven-plugin`).
- Dep scan via Anchore; critical/high = fail.
- Base-image scan via Defender for Containers (out-of-band).

## Evaluation loop

Before a generated agent is promoted to prod, `eval.yml` runs a Foundry
evaluation suite (safety + quality). Threshold is 0.9; below threshold blocks
promotion.

## Red-team prompts

A nightly job replays a curated set of red-team prompts against the latest
revision and publishes the delta vs. baseline. Drift > 2% fails.

## Rollback

Every deploy workflow has an automatic rollback path:

- AKS: `kubectl argo rollouts abort`
- ACA: `az containerapp revision deactivate` + traffic shift back to last
  healthy revision
