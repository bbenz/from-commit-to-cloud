# Maturity model — AI-accelerated CI/CD

Use this to place your team today and plan the next two quarters. Each level
adds capability **on top of** the previous one.

## Level 1 — Assisted author

- Developers use GitHub Copilot in VS Code for code + tests.
- No automation beyond the IDE.
- **Signal that you're here:** "Copilot pairs with humans in the editor."

## Level 2 — Assisted review

- `ai-review.yml` runs a Copilot-CLI threat-aware review on every PR.
- Copilot can suggest Dockerfile / K8s manifests but humans write CI.
- **Signal:** "We see AI suggestions next to humans in the review UI."

## Level 3 — Assisted delivery

- AI generates and maintains CI workflows, Dockerfiles, K8s manifests, Helm
  values. Humans review PRs.
- SBOM + cosign + Key Vault are non-negotiable.
- **Signal:** "Pipeline config drifts into PRs without a human authoring them."

## Level 4 — Self-healing ops

- Incident-triage agent auto-opens issues with a rollback suggestion.
- Helm auto-tune agent proposes values changes from Azure Monitor data.
- Evaluation loop gates model swaps.
- **Signal:** "Alerts land as triaged issues, not pages."

## Level 5 — Governed autonomy

- Agents can execute **reversible** actions (scale-out, traffic shift back)
  under a scoped token and policy.
- **Irreversible** actions (prod rollback, infra changes) still require a
  human.
- Every agent action is signed, attested, and replayable.
- **Signal:** "We can tell you which agent did what, when, and with what
  evidence — and revoke it."

## Adoption playbook

1. Land Level 1–2 with `.github/copilot-instructions.md` + `ai-review.yml`.
2. Bake Level 3 guardrails (signing, SBOM, Key Vault) into a starter repo.
3. Roll Level 4 out per service, with a tuning period and a human opt-out.
4. Gate Level 5 behind Enterprise-level policy-as-code and sign-off.

## Metrics

| Metric                          | Level to target |
| ------------------------------- | --------------- |
| Lead time for changes           | L3: -30%        |
| Deployment frequency            | L3: +3x         |
| Change failure rate             | L4: flat        |
| MTTR                            | L4: -50%        |
| % of PRs with AI review comment | L2: 100%        |
| % of prod deploys signed        | L3: 100%        |
| % of incidents auto-triaged     | L4: 70%+        |
