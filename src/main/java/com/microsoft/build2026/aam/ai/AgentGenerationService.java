package com.microsoft.build2026.aam.ai;

import com.azure.ai.inference.ChatCompletionsClient;
import com.azure.ai.inference.ChatCompletionsClientBuilder;
import com.azure.ai.inference.models.ChatCompletions;
import com.azure.ai.inference.models.ChatCompletionsOptions;
import com.azure.ai.inference.models.ChatRequestMessage;
import com.azure.ai.inference.models.ChatRequestSystemMessage;
import com.azure.ai.inference.models.ChatRequestUserMessage;
import com.azure.core.credential.AzureKeyCredential;
import com.microsoft.build2026.aam.domain.AgentAsset;
import com.microsoft.build2026.aam.domain.AgentAssetRepository;
import org.commonmark.parser.Parser;
import org.commonmark.renderer.html.HtmlRenderer;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Service;

import java.util.Arrays;
import java.util.List;
import java.util.stream.Collectors;

@Service
public class AgentGenerationService {

    private static final Logger log = LoggerFactory.getLogger(AgentGenerationService.class);

    private final AgentAssetRepository assetRepo;
    private final String endpoint;
    private final String model;
    private final String token;
    private final Parser markdownParser = Parser.builder().build();
    private final HtmlRenderer htmlRenderer = HtmlRenderer.builder().build();

    public AgentGenerationService(
            AgentAssetRepository assetRepo,
            @Value("${models.endpoint}") String endpoint,
            @Value("${models.model}") String model,
            @Value("${models.token:}") String token) {
        this.assetRepo = assetRepo;
        this.endpoint = endpoint;
        this.model = model;
        this.token = token;
    }

    public GenerationResult generate(String topic, String userPrompt) {
        List<AgentAsset> assets = pickAssets(topic);
        String systemPrompt = buildSystemPrompt(assets);

        if (token == null || token.isBlank()) {
            log.warn("GITHUB_TOKEN not set — returning deterministic stub so the demo still runs offline.");
            String stub = stubAgent(topic, assets);
            return new GenerationResult(assets, stub, render(stub));
        }

        ChatCompletionsClient client = new ChatCompletionsClientBuilder()
                .credential(new AzureKeyCredential(token))
                .endpoint(endpoint)
                .buildClient();

        List<ChatRequestMessage> chatMessages = Arrays.asList(
                new ChatRequestSystemMessage(systemPrompt),
                new ChatRequestUserMessage(userPrompt));

        ChatCompletionsOptions options = new ChatCompletionsOptions(chatMessages);
        options.setModel(model);

        ChatCompletions completions = client.complete(options);
        String markdown = completions.getChoice().getMessage().getContent();
        return new GenerationResult(assets, markdown, render(markdown));
    }

    private List<AgentAsset> pickAssets(String topic) {
        List<AgentAsset> byTopic = assetRepo.findTop8ByTopicOrderByQualityScoreDesc(topic);
        return byTopic.isEmpty() ? assetRepo.findTop20ByOrderByQualityScoreDesc() : byTopic;
    }

    private String buildSystemPrompt(List<AgentAsset> assets) {
        String assetBullets = assets.stream()
                .map(a -> "- [%s] %s (topic=%s): %s".formatted(
                        a.getAssetType(), a.getName(), a.getTopic(), a.getDescription()))
                .collect(Collectors.joining("\n"));
        return """
                You are an expert AI agent architect.
                Use ONLY the assets below to compose a new agent. Do not invent tools.
                Output: valid markdown with these sections: Purpose, Instructions, Skills, Prompts, Guardrails.

                Available assets:
                %s
                """.formatted(assetBullets);
    }

    private String render(String markdown) {
        return htmlRenderer.render(markdownParser.parse(markdown));
    }

    private String stubAgent(String topic, List<AgentAsset> assets) {
        String bullets = assets.stream()
                .map(a -> "- **%s** — %s".formatted(a.getName(), a.getDescription()))
                .collect(Collectors.joining("\n"));
        return """
                # Agent: %s

                ## Purpose
                Demonstrate offline-mode generation without a model token.

                ## Instructions
                Follow repo conventions and the guardrails in docs/guardrails.md.

                ## Skills
                %s

                ## Prompts
                Reuse the curated prompts in the Agent Asset Manager.

                ## Guardrails
                - Human approval before any destructive action
                - No secrets in output
                - Evaluation gate >= 0.9 before promotion
                """.formatted(topic, bullets);
    }

    public record GenerationResult(List<AgentAsset> assetsUsed, String markdown, String html) {}
}
