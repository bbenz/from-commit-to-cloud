---
description: Secure-coding rules for Java source in this repo.
applyTo: "**/*.java"
---

# Java secure coding rules

- Read secrets only from env vars (`System.getenv(...)`) or Spring
  `@Value("${...}")` bindings that resolve from env vars. Never hard-code.
- No `Runtime.exec` with concatenated user input. Use `ProcessBuilder` with a
  list of arguments and an allowlist.
- SQL: parameterized queries via JPA or `JdbcTemplate`. No string
  concatenation.
- Deserialization: never deserialize untrusted data with `ObjectInputStream`.
- Logging: never log `GITHUB_TOKEN`, `SPRING_DATASOURCE_PASSWORD`, or any
  request/response that may contain Authorization headers.
- Exceptions surfaced to HTTP clients must not leak stack traces. The app's
  `server.error.include-stacktrace` is set to `never`.
- Prefer `java.net.http.HttpClient` for outbound calls and set explicit
  timeouts.
