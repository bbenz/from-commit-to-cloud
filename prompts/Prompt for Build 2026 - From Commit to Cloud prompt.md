Hi there!  Please assist me in creating some slides for this presentation: 

# Session information

From Commit to Cloud: Building AI-Accelerated CI/CD Pipelines on Azure

Modern teams are under pressure to ship faster without loosening the controls that keep production safe. In this hands-on, demo-rich session, see how AI transforms every stage of the delivery lifecycle — from the first commit to a live deployment on Azure Kubernetes Service (AKS) and Azure Container Apps (ACA).

We'll walk through a complete reference pipeline that combines GitHub Copilot in VS Code, the new AI capabilities in GitHub Actions (including Copilot CLI automation), GitHub Models, and Microsoft Foundry models to accelerate the work that developers and platform engineers do every day: generating and maintaining builds, authoring high-coverage unit and integration tests, performing threat-aware code reviews, creating and updating Kubernetes manifests and Helm charts, and auto-tuning deployment configurations based on real telemetry.

Just as importantly, we'll dig into the guardrails that make agentic DevOps trustworthy in regulated enterprises: policy-as-code, signed artifacts, scoped tokens, human-in-the-loop approvals, SBOM and vulnerability gating, and evaluation loops that catch unsafe AI suggestions before they merge. Through live demos you'll see an AI-assisted pull request flow an incident auto-triage, and a progressive rollout to AKS and ACA driven by signals from Azure Monitor and Application Insights.

You'll leave with a concrete architecture, reusable GitHub Actions workflows, Copilot customization files (instructions, prompts, and agents), and a maturity model for rolling AI-accelerated CI/CD out across your Java estate — shortening feedback loops measurably, without compromising reliability or security.

Key takeaways
A reference architecture for AI-accelerated CI/CD spanning GitHub, Microsoft Foundry, AKS, and ACA
Patterns for AI-generated tests, threat-aware reviews, and self-healing Kubernetes manifests
Practical guardrails: approvals, policy-as-code, SBOMs, secret scoping, and model evaluation
A maturity model and adoption playbook you can bring back to your team
Audience
Developers, DevOps and platform engineers, SREs, and engineering leaders responsible for CI/CD, Kubernetes, and secure software supply chains.

Level
300 — intermediate to advanced; familiarity with Java build tools, GitHub Actions, and Kubernetes recommended.

Format
60 minutes: ~10 min framing, ~35 min live demos across the pipeline, ~10 min guardrails and adoption patterns, ~5 min Q&A.

# Presentation and Demos

Please place all materials created in the root directory of this repo

It's going to be delivered at Microsoft Build 2026 (https://build.microsoft.com) to an audience of developers and IT admins. Here's a list of breakout sessions for reference - please use other session abstracts for reference, and minimize overlap with other sessions.  

the session should promote GitHub Copilot on VS Code, Microsoft Foundry, Azure Kubernetes Service (AKS), Azure Container Apps(ACA), Microsoft foundry models, and GitHub Models, but in a way that provides a solution to a common problem and is not a product pitch.  

Please include the new AI capabilities for GitHub Actions: https://docs.github.com/en/copilot/how-tos/copilot-cli/automate-copilot-cli/automate-with-actions

Please also create markdown files with detailed scripts for the demo, including links where possible.   

I've made some PDFs of powerpoint slide materials available to help with content curation and slide creation, please use the information in tose presentations when it;s helpful.  The PDFs are in subdirectories of C:\eventslocal.  

Please create the new presentation in dark format, with a similar look-and-feel to the Build website at https://build.microsoft.com, including ASCII art.  

# Demo Code 

## Secrets handling (strict)

All credentials used by the demo live **only** in a local `.env` file on the developer's machine and are referenced at runtime via environment variables. The generated code and committed artifacts must follow these rules:

- **Never** hard-code a token, API key, endpoint, connection string, subscription ID, or any other secret in source code, configuration files, Dockerfiles, Helm charts, Kubernetes manifests, GitHub Actions workflows, README files, comments, or log statements.
- **Never** copy values from `.env` into any file that will be committed. The `.env` file is a developer-local runtime input only.
- The repo must include a `.gitignore` that excludes `.env` (and any `.env.*` variants except `.env.example`).
- If an example is needed, commit an `.env.example` containing **only placeholder values** (e.g. `GITHUB_TOKEN=ghp_xxx_replace_me`). Never real values.
- Code must read secrets exclusively from environment variables (e.g. `System.getenv("GITHUB_TOKEN")`) or from Spring `@Value` bindings that resolve from env vars. No default secret values in YAML or Java.
- Do not print secrets to stdout, logs, error messages, or HTTP responses. Mask or omit them.
- In GitHub Actions, secrets must come from `${{ secrets.* }}` — never from repo files, never echoed, never passed on the command line where they'd appear in logs.
- In Docker Compose, secrets are passed through from the host environment (`GITHUB_TOKEN: ${GITHUB_TOKEN}`). They must not be written into the image, `ARG`s, or build-time layers.
- In Kubernetes / AKS manifests, secrets come from `Secret` objects sourced from Azure Key Vault (via CSI driver or Workload Identity) — not from plaintext manifests.

If the generating agent ever sees a concrete secret value (for example while reading the developer's local `.env`), it must treat it as read-only context for wiring env var names and must not write that value into any generated file.

## GitHub Models Configuration

The demo uses **GitHub Models** (https://github.com/marketplace/models) for inference — free to get started with a GitHub personal access token, no Azure subscription required. This keeps the demo easy for attendees to reproduce. The code uses the `azure-ai-inference` Java SDK, which is the official client for the GitHub Models inference endpoint.

> Reference: https://github.com/marketplace/models/azure-openai/gpt-5

### Authentication
Authentication uses a GitHub personal access token with `models:read` permission, passed via the `GITHUB_TOKEN` environment variable. The Docker Compose file injects this from the host `.env` so the container never bakes in a secret.

```bash
# bash / WSL
export GITHUB_TOKEN="YOUR-GITHUB-TOKEN-GOES-HERE"

# PowerShell
$Env:GITHUB_TOKEN="YOUR-GITHUB-TOKEN-GOES-HERE"
```

### Dependencies
Use the Microsoft Foundry / Azure AI Inference Java SDK (it is the supported client for the GitHub Models endpoint):

```xml
<dependency>
    <groupId>com.azure</groupId>
    <artifactId>azure-ai-inference</artifactId>
    <version>1.0.0-beta.1</version>
</dependency>
```

### Endpoint and model
- **Endpoint:** `https://models.github.ai/inference`
- **Model:** `openai/gpt-5`

Both values should be read from environment variables so the same image can run against GitHub Models for the demo and, if desired, be repointed at a Microsoft Foundry deployment later by changing env vars only (no rebuild).

### Client initialization
```java
String key      = System.getenv("GITHUB_TOKEN");
String endpoint = System.getenv().getOrDefault("MODELS_ENDPOINT", "https://models.github.ai/inference");
String model    = System.getenv().getOrDefault("MODELS_MODEL",    "openai/gpt-5");

ChatCompletionsClient client = new ChatCompletionsClientBuilder()
    .credential(new AzureKeyCredential(key))
    .endpoint(endpoint)
    .buildClient();
```

### Making a chat completion call
```java
List<ChatRequestMessage> chatMessages = Arrays.asList(
    new ChatRequestSystemMessage(systemPrompt),
    new ChatRequestUserMessage(userPrompt)
);

ChatCompletionsOptions options = new ChatCompletionsOptions(chatMessages);
options.setModel(model);

ChatCompletions completions = client.complete(options);
String markdown = completions.getChoice().getMessage().getContent();
```

> **Note on parameters:** GitHub Models enforces per-model rate limits on the free tier. Do not set parameters the underlying model does not support — for `openai/gpt-5`, stick to the defaults shown above and let the service apply its defaults for temperature, max tokens, etc. If you need higher throughput or to remove rate limits, enable paid usage on GitHub Models or switch the endpoint/model env vars to a Microsoft Foundry deployment.

### Configuration in application.yml
```yaml
models:
  endpoint: ${MODELS_ENDPOINT:https://models.github.ai/inference}
  model:    ${MODELS_MODEL:openai/gpt-5}
  token:    ${GITHUB_TOKEN:}
```

Use `@Value("${models.endpoint}")`, `@Value("${models.model}")`, and `@Value("${models.token}")` in the service class, with environment variable fallbacks so the Docker container is configured entirely via env vars — no rebuild needed to swap tokens, endpoints, or models.

---

## Markdown-to-HTML Rendering

The model response comes back as **markdown**. If the demo app renders AI output in an HTML view (e.g., a Thymeleaf template), convert markdown to HTML before rendering:

1. Add the **commonmark** dependency to `pom.xml`:
```xml
<dependency>
    <groupId>org.commonmark</groupId>
    <artifactId>commonmark</artifactId>
    <version>0.22.0</version>
</dependency>
```

2. In the AI service class, parse the markdown response and convert to HTML before returning it:
```java
private final Parser markdownParser = Parser.builder().build();
private final HtmlRenderer htmlRenderer = HtmlRenderer.builder().build();

// After getting the AI response:
String markdown = completions.getChoice().getMessage().getContent();
Node document = markdownParser.parse(markdown);
return htmlRenderer.render(document);  // Returns HTML string
```

3. In the Thymeleaf template, use `th:utext` (not `th:text`) to render the HTML:
```html
<div class="ai-output" th:utext="${result.content}"></div>
```

4. Add CSS styling for the rendered HTML (headers, lists, bold, horizontal rules, etc.).

---

## Java & Build Requirements

- **Java 25** — all code must compile with Java 25. Use `<java.version>25</java.version>` in pom.xml.
- **Spring Boot 3.5.0** — use the current Spring Boot 3.5.x line.
- **Maven** — the project uses Maven (no Gradle, no mvnw wrapper).
- **WSL on Windows** — use forward slashes in paths when running terminal commands. The workspace is at `/mnt/c/githublocal/from-commit-to-cloud/`.

---

## Database Schema Notes

> **To be filled in once the demo app is chosen (see "Demo App" section below).**
>
> When the schema exists, document here:
> - The relevant tables and columns the AI code will query.
> - Init script ordering conventions (see Docker Notes).
> - Any column-name gotchas the generating agent must verify against the real schema files before writing queries.

---

## Docker Notes

- The app runs via Docker Compose with services `app` and `db`.
- After code changes, rebuild with `docker compose build --no-cache` (the `--no-cache` flag is important — without it, source changes may not be picked up).
- PostgreSQL init scripts in `docker-entrypoint-initdb.d` run in **alphabetical order** — prefix files with `01-`, `02-` etc. to control ordering. (`data.sql` runs before `schema.sql` alphabetically, causing failures.)
- Shell scripts (like `entrypoint.sh`) must have **Unix LF line endings**, not Windows CRLF. If you see `'sh\r': No such file or directory`, fix with: `sed -i 's/\r$//' <file>`.

---

## Demo App

> **The specific demo application for this session will be chosen live with audience input.**
>
> Once selected, fill in this section with:
>
> - **App name:**: Agent Asset Manager
> - **One-line description:** An asset management system foragents to keep track of infomration tnat they need to generate the best agent possible on any topic when asked.  
> - **Primary user journey used in the demo:** When a user asks for a new agent to be generated, use the assets in the management system to inform how the agent should be built.  the AI-accelerated pipeline will be used to build, test, review, and deploy these agents
> - **Domain / data model:** Create Key entities and relationships based o the following raw data: 
> - https://github.com/github/awesome-copilot - A community-created collection of custom agents, instructions, skills, hooks, workflows, and plugins to supercharge your GitHub Copilot experience.
> - Services like https://github.com/marketplace/models and https://build.nvidia.com/models and https://ollama.com/ that can be used for model inference in demo mode.
> - Any prompts that can be extracted from subdirectories of C:\githublocal and used as model prompts for future agent code generation
> - Any pdf of slide decks that can be extracted from subdirectories of C:\eventslocal and used as the basis of future demo and presentation generation.

Use the docker postgres instance - https://hub.docker.com/_/postgres/, generate an appropriate schema, and 50 sample data items that can be loaded at runtime.
> - **Why it's a good CI/CD demo:** _What realistic build, test, security, and deployment challenges it exercises._
> - **Branding:** color palette: Microsoft Build (https://build.microsoft.com/en-US/home), logo/mascot image path: The Java mascot, Duke: https://wiki.openjdk.org/spaces/duke/pages/51282071/Gallery, Tone/voice for generated UI copy: James Ward https://jamesward.com/
>
> The generated code, slides, and demo scripts should consistently use the chosen app name and branding everywhere — no placeholder names left in committed artifacts.

---

## Sample GitHub Models Code Reference

This is a minimal, runnable reference based on the official GitHub Models sample (https://github.com/marketplace/models/azure-openai/gpt-5). It runs anywhere Java runs — including inside the Docker container used for the demo.

```java
package com.github.models.inference.samples;

import java.util.Arrays;
import java.util.List;

import com.azure.ai.inference.ChatCompletionsClient;
import com.azure.ai.inference.ChatCompletionsClientBuilder;
import com.azure.ai.inference.models.ChatCompletions;
import com.azure.ai.inference.models.ChatCompletionsOptions;
import com.azure.ai.inference.models.ChatRequestMessage;
import com.azure.ai.inference.models.ChatRequestSystemMessage;
import com.azure.ai.inference.models.ChatRequestUserMessage;
import com.azure.core.credential.AzureKeyCredential;
import com.azure.core.util.Configuration;

public final class BasicChatSample {
    public static void main(String[] args) {
        String key      = Configuration.getGlobalConfiguration().get("GITHUB_TOKEN");
        String endpoint = "https://models.github.ai/inference";
        String model    = "openai/gpt-5";

        ChatCompletionsClient client = new ChatCompletionsClientBuilder()
            .credential(new AzureKeyCredential(key))
            .endpoint(endpoint)
            .buildClient();

        List<ChatRequestMessage> chatMessages = Arrays.asList(
            new ChatRequestSystemMessage("You are a helpful assistant."),
            new ChatRequestUserMessage("Tell me 3 jokes about trains")
        );

        ChatCompletionsOptions options = new ChatCompletionsOptions(chatMessages);
        options.setModel(model);

        ChatCompletions completions = client.complete(options);
        System.out.printf("%s.%n", completions.getChoice().getMessage().getContent());
    }
}
```

Run locally with Maven:
```bash
mvn clean package
mvn exec:java -Dexec.mainClass="com.github.models.inference.samples.BasicChatSample" -DGITHUB_TOKEN=$GITHUB_TOKEN
```

---

## Docker / Docker Compose

The demo app must run entirely via Docker so attendees can clone and `docker compose up` with only a `GITHUB_TOKEN`.

### Dockerfile (multi-stage, Java 25)
```dockerfile
# --- build stage ---
FROM maven:3.9-eclipse-temurin-25 AS build
WORKDIR /app
COPY pom.xml .
RUN mvn -q -e -B dependency:go-offline
COPY src ./src
RUN mvn -q -e -B clean package -DskipTests

# --- runtime stage ---
FROM eclipse-temurin:25-jre
WORKDIR /app
COPY --from=build /app/target/*.jar app.jar
EXPOSE 8080
ENTRYPOINT ["java", "-jar", "/app/app.jar"]
```

### docker-compose.yml
```yaml
services:
  app:
    build: .
    ports:
      - "8080:8080"
    environment:
      GITHUB_TOKEN: ${GITHUB_TOKEN}
      MODELS_ENDPOINT: ${MODELS_ENDPOINT:-https://models.github.ai/inference}
      MODELS_MODEL:    ${MODELS_MODEL:-openai/gpt-5}
    depends_on:
      - db
  db:
    image: postgres:16
    environment:
      POSTGRES_DB: ${POSTGRES_DB:-appdb}
      POSTGRES_USER: ${POSTGRES_USER:-appuser}
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}
    volumes:
      - ./db/init:/docker-entrypoint-initdb.d
    ports:
      - "5432:5432"
```

### .env (local only — never commit)
```bash
GITHUB_TOKEN=ghp_your_token_here
# Optional overrides:
# MODELS_ENDPOINT=https://models.github.ai/inference
# MODELS_MODEL=openai/gpt-5
```

### Running
```bash
docker compose build --no-cache
docker compose up
```

> **Important:** Use `--no-cache` after code changes so source updates are picked up. Never commit `.env` — add it to `.gitignore`. The `GITHUB_TOKEN` must have `models:read` permission.
# Other requirements



Thanks!
