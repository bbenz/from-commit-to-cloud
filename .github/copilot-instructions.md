# Repository-wide Copilot instructions

These rules apply to **all** Copilot interactions in this repository.

## Project

**Agent Asset Manager** — the demo application for the Microsoft Build 2026
session *From Commit to Cloud: Building AI-Accelerated CI/CD Pipelines on
Azure*. Spring Boot 3.5, Java 25, Maven, PostgreSQL 16, Docker, deployed to
AKS and Azure Container Apps.

## Hard rules

1. **Never** hard-code secrets — tokens, API keys, endpoints tied to a tenant,
   connection strings, subscription IDs. Secrets come from `${{ secrets.* }}`
   in GitHub Actions or from environment variables locally. Never echo them in
   logs, code, YAML, Dockerfiles, Helm charts, or Kubernetes manifests.
2. The `.env` file is **read-only context**. Never copy values from it into
   any committed file. Only `.env.example` with placeholders is committed.
3. Use Java 25 language features where they improve clarity (records, pattern
   matching, virtual threads). Do not lower the target to pre-21.
4. Prefer editing existing files over creating new ones. Do not add
   docstrings, comments, or annotations to code you did not change.
5. Ask before destructive actions (`rm -rf`, `git push --force`, dropping
   tables, force-pushing to shared branches).

## Style

- Spring Boot: constructor injection; `@Transactional` at service layer only;
  records for DTOs; no field injection.
- Thymeleaf: use `th:utext` only for HTML that is known-safe (e.g. the
  commonmark-rendered AI output). Use `th:text` everywhere else.
- Tests: JUnit 5 + AssertJ + Mockito. Testcontainers Postgres for integration.
- SQL: parameterized queries only. No string concatenation.
- Docker: multi-stage, non-root user, healthcheck, pinned base images.
- Kubernetes: `runAsNonRoot: true`, `readOnlyRootFilesystem: true`, CPU and
  memory requests + limits always set.

## AI-accelerated delivery

When generating code that itself runs in CI/CD:

- Prefer `gh copilot suggest` via the GitHub Actions integration documented at
  <https://docs.github.com/en/copilot/how-tos/copilot-cli/automate-copilot-cli/automate-with-actions>.
- All AI suggestions that change code must go through a **PR with human review**.
- Evaluation gates (safety + quality) must pass before a generated agent is
  promoted to prod.

## Branding

- Session: **From Commit to Cloud** (BRK-FC2C, Microsoft Build 2026).
- App name: **Agent Asset Manager** — use consistently; no placeholders.
- Mascot: **Duke** (OpenJDK) — appears in the deck and README ASCII art.
- Tone: informal-but-precise, in the voice of <https://jamesward.com/>.
- Theme: Microsoft Build dark (see `src/main/resources/static/css/app.css`).
