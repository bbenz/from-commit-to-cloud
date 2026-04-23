# DEMO 5 — Progressive rollout to AKS and ACA

**Goal:** Ship the same image to both AKS (canary via Argo Rollouts) and
ACA (revision traffic-split), gated by Azure Monitor burn-rate.

**Time budget:** 8 min

## Setup

- AKS cluster + ACA environment provisioned with azd (`azure.yaml`).
- ACR with previous image tag live.
- Repo has a tag about to be pushed (`v1.2.0`).

## Script

1. **Cut the release (30s).**
   ```bash
   git tag v1.2.0 && git push --tags
   ```
   This triggers both `cd-aks.yml` and `cd-aca.yml`.

2. **AKS canary (3 min).** In `cd-aks.yml`:
   - `azure/login` via Workload Identity Federation (no client secret).
   - `docker build` + `docker push` to ACR.
   - `cosign sign` + `cosign attest --type cyclonedx` — open the image in
     ACR and show the signature + SBOM attestation.
   - `kubectl argo rollouts set image` steps through 10%→30%→60%→100%, with
     an AnalysisTemplate running a Prometheus fast-burn query at the 30%
     pause.
   - Show `kubectl argo rollouts get rollout aam -n aam --watch`.

3. **ACA revision split (3 min).** In `cd-aca.yml`:
   - `azd deploy` creates revision `aam--v120`.
   - Final step splits traffic 50/50 between the new and previous revision.
   - Open the ACA **Revisions** blade and show the live traffic slider.
   - After 5 min stable, a follow-up workflow flips to 100% (manual for the
     demo).

4. **Burn-rate gate fires (60s).** Toggle an artificial 5xx in a second
   shell:
   ```bash
   curl -X POST https://aam.example.com/_admin/inject-errors?rate=0.05
   ```
   The AnalysisTemplate fails, `kubectl argo rollouts abort` runs from the
   workflow's `if: failure()` step. Traffic returns to stable.

5. **Close the loop (30s).** "One image, two runtimes, same guardrails.
   Rollback is automatic because rollback is a first-class step, not an
   afterthought."

## Links

- `.github/workflows/cd-aks.yml`
- `.github/workflows/cd-aca.yml`
- https://learn.microsoft.com/azure/container-apps/revisions
- https://argoproj.github.io/argo-rollouts/features/analysis/
- https://docs.sigstore.dev/cosign/overview/
