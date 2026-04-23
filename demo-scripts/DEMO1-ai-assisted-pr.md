# DEMO 1 — AI-assisted pull request

**Goal:** Show a developer adding a feature to Agent Asset Manager with
GitHub Copilot in VS Code, landing a PR where the AI review fires before a
human sees it.

**Time budget:** 7 min

## Setup

- VS Code open at `src/main/java/com/microsoft/build2026/aam/`.
- Terminal with `docker compose up` already running.
- Browser tab at `http://localhost:8080`.
- Second browser tab ready on the repo's Pull requests page.

## Script

1. **Framing (30s).** "The app knows which assets it has. It can't yet tell
   me which **topics** are trending. Let me ask Copilot to add a
   `/api/topics` endpoint that returns top topics by asset count."

2. **Invoke Copilot agent mode (90s).**
   - Open Copilot chat in agent mode.
   - Paste:
     > Add a `GET /api/topics` endpoint returning `[{"topic": "...",
     > "count": n, "avgScore": n}]` for the top 10 topics. Follow the
     > repo's Spring Boot style instructions and add a JUnit test.
   - Watch it read `.github/copilot-instructions.md` and
     `.github/instructions/java-security.instructions.md` — call this out.

3. **Review the diff (60s).** Note:
   - Constructor injection (✅ matches repo style)
   - Parameterized JPQL (✅ matches secure-coding instruction)
   - New JUnit test added automatically

4. **Commit + push.**
   ```bash
   git checkout -b feat/topics-endpoint
   git add -A && git commit -m "feat(api): top topics endpoint"
   git push -u origin HEAD
   gh pr create --fill
   ```

5. **Show the AI review running (90s).** In the PR page point out:
   - `ai-review` check running — it's `gh copilot suggest` from the
     [automate-with-actions](https://docs.github.com/en/copilot/how-tos/copilot-cli/automate-copilot-cli/automate-with-actions) docs.
   - Review comment appears on the PR: STRIDE table + recommendation.
   - Link to `.github/workflows/ai-review.yml` so attendees know it's just a
     small YAML file.

6. **Close the loop (30s).** "Human reviewer still approves. The AI caught
   a missing `@Validated` annotation on the request DTO before I did."

## Links to drop on screen

- https://github.com/features/copilot
- https://docs.github.com/en/copilot/how-tos/copilot-cli/automate-copilot-cli/automate-with-actions
- `.github/copilot-instructions.md`
- `.github/workflows/ai-review.yml`
