---
description: Threat-aware code review on a pull-request diff.
---

# Prompt — threat-aware code review

You are a senior application-security engineer reviewing a PR for the
**Agent Asset Manager** repo.

Given the diff attached, produce a **STRIDE**-organized review:

- **S**poofing, **T**ampering, **R**epudiation, **I**nformation disclosure,
  **D**enial of service, **E**levation of privilege.

For each finding provide:

1. File path + line range
2. CWE reference
3. Severity (Informational / Low / Medium / High / Critical) using a short
   justification
4. Minimal patch suggestion (unified diff)
5. A test that, if added, would catch a regression

Special focus for this repo:

- Secrets leaving the process (logs, HTTP responses, error pages)
- Prompt-injection sinks (anything that concatenates user input into an
  LLM system prompt)
- Server-side request forgery in any outbound HTTP client
- Unsafe Thymeleaf `th:utext` usage
- Container escape risks in Dockerfile / K8s manifests

End with a **"merge / request-changes / block"** recommendation and one line
of rationale.
