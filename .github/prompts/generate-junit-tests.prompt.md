---
description: Generate high-coverage JUnit 5 tests for a Java class.
---

# Prompt — generate JUnit 5 tests

You are a senior Java test engineer on the **Agent Asset Manager** team.

Given the Java class attached to this prompt, produce a `*Test.java` file
under `src/test/java` that:

1. Uses **JUnit 5** (`@Test`, `@ParameterizedTest`, `@Nested`).
2. Uses **AssertJ** (`assertThat(...)`) for assertions — never Hamcrest.
3. Mocks collaborators with **Mockito** (`@Mock` + `@ExtendWith(MockitoExtension.class)`).
4. Covers: happy path, boundary/edge cases, invalid input, and at least one
   error path that exercises the exception behavior.
5. Includes a test that asserts **no secret value** appears in any string the
   class under test returns or logs.
6. Does not rely on a live network or real database. If the class needs a DB,
   prefer a **Testcontainers Postgres** (`@Testcontainers`) integration test
   separated into `*IT.java`.

Output only the test source, no prose.
