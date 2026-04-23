# DEMO 4 — Incident auto-triage

**Goal:** Show an Azure Monitor alert turning into a triaged GitHub issue
with a rollback suggestion — without a human in the loop *yet*.

**Time budget:** 6 min

## Setup

- Azure Monitor alert rule configured to call a GitHub `repository_dispatch`
  webhook of type `azure-monitor-alert`.
- `incident-triage` agent + workflow already present.
- Second terminal ready to hit `/slow` (a deliberately slow endpoint added
  for the demo).

## Script

1. **Framing (30s).** "Pages at 3am are a team morale tax. Let's make the
   agent do the boring 80%."

2. **Cause an alert (60s).**
   ```bash
   hey -z 30s -c 200 https://aam.example.com/slow
   ```
   Azure Monitor p95 latency alert fires within ~60s.

3. **Alert → webhook → workflow (60s).** Show the Action Group config (in
   the Azure portal) calling GitHub's `repository_dispatch` API. Show
   `.github/workflows/incident-triage.yml` triggered by
   `azure-monitor-alert`.

4. **Triage card materializes (2 min).** A new GitHub issue appears:
   ```
   Title: Incident: P95LatencyHigh_aam_prod
   Labels: incident, sev-Sev2

   ## Triage card
   - **Likely cause:** Revision 0f2a shipped with a DB fetch size regression.
   - **Blast radius:** aam namespace, prod, ~1% users affected.
   - **Suggested next step:** rollback
   - **Rollback command (do NOT execute from this agent):**
     kubectl argo rollouts abort aam -n aam
   ```

5. **Human in the loop (60s).** On-call clicks "Run rollback" — a separate
   workflow requires approval from the `oncall` team. Approval fires
   `kubectl argo rollouts abort` and traffic shifts back.

6. **Close the loop (30s).** "The agent handles triage; humans approve the
   action. That's the bright line."

## Links

- `.github/agents/incident-triage.agent.md`
- `.github/workflows/incident-triage.yml`
- https://learn.microsoft.com/azure/azure-monitor/alerts/action-groups
