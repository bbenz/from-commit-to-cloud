# Slides — From Commit to Cloud

Build the deck locally:

```bash
pip install python-pptx
python slides/create_presentation.py
```

Output: `slides/build-2026-from-commit-to-cloud.pptx`

The deck is **dark-themed** (palette matches `src/main/resources/static/css/app.css`)
and uses the Segoe UI / Cascadia Code pairing from the Microsoft Build website.

Slide order (14 slides, ~60 minutes total):

1. Title
2. Why this matters right now
3. The pipeline at a glance
4. Meet the Agent Asset Manager
5. DEMO 1 · AI-assisted PR
6. Guardrails
7. DEMO 2 · AI review blocks a bad change
8. DEMO 3 · Self-healing Kubernetes
9. DEMO 4 · Incident auto-triage
10. DEMO 5 · Progressive rollout (AKS + ACA)
11. Maturity model
12. Adoption playbook
13. Resources & links
14. Thanks / Q&A (with Duke ASCII)

Demo scripts referenced on slides live in [../demo-scripts/](../demo-scripts/).
