# DEMO 2 — Threat-aware review catches a bad change

**Goal:** Show the AI review *blocking* a risky PR — no human
review required to stop it.

**Time budget:** 6 min

## Setup

- Branch `demo/unsafe-utext` prepared ahead of time containing a deliberate
  `th:utext` on untrusted user input (not the AI-rendered markdown).
- `ai-review.yml` + prompt file visible in a VS Code split.

## The planted change

`src/main/resources/templates/result.html` is modified to render the raw
`userPrompt` with `th:utext`:

```html
<section class="panel">
  <h2>Your prompt</h2>
  <div th:utext="${userPrompt}"></div>   <!-- 🚨 unsafe -->
</section>
```

## Script

1. **Framing (30s).** "Looks innocent. But `th:utext` bypasses Thymeleaf's
   HTML escaping — and `userPrompt` is user-controlled. Stored XSS waiting
   to happen."

2. **Open the PR (45s).** `gh pr create --fill` from the pre-built branch.

3. **Watch AI review run (2 min).** On the PR, the `ai-review` job runs
   `gh copilot suggest` with
   [`.github/prompts/threat-aware-review.prompt.md`](../.github/prompts/threat-aware-review.prompt.md).
   The prompt explicitly flags **"Unsafe Thymeleaf `th:utext` usage"**.

4. **Read the sticky comment (60s).**
   ```
   ## 🤖 AI threat-aware review
   ### I. Information disclosure / XSS — CWE-79 — High
   result.html:L22 renders userPrompt via th:utext; replace with th:text
   or sanitize with OWASP Java HTML Sanitizer.

   Recommendation: 🛑 block
   ```

5. **Show the required check failing.** The `Gate on hard-block` step in
   `ai-review.yml` greps for `🛑 block` and exits 1. The PR cannot merge.

6. **Fix + re-run (60s).** Push a commit that reverts to `th:text`. The AI
   review returns ✅ `approve`. Merge.

7. **Close the loop (30s).** "The AI didn't replace the human reviewer — it
   made sure the human reviewer never wastes time on an obvious mistake."

## Links to drop on screen

- CWE-79: https://cwe.mitre.org/data/definitions/79.html
- OWASP Thymeleaf cheat sheet
- `.github/prompts/threat-aware-review.prompt.md`
