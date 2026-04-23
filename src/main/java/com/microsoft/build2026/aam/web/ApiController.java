package com.microsoft.build2026.aam.web;

import com.microsoft.build2026.aam.ai.AgentGenerationService;
import com.microsoft.build2026.aam.domain.AgentAsset;
import com.microsoft.build2026.aam.domain.AgentAssetRepository;
import org.springframework.web.bind.annotation.*;

import java.util.List;
import java.util.Map;

@RestController
@RequestMapping("/api")
public class ApiController {

    private final AgentAssetRepository assetRepo;
    private final AgentGenerationService generator;

    public ApiController(AgentAssetRepository assetRepo, AgentGenerationService generator) {
        this.assetRepo = assetRepo;
        this.generator = generator;
    }

    @GetMapping("/assets")
    public List<AgentAsset> assets() {
        return assetRepo.findTop20ByOrderByQualityScoreDesc();
    }

    @PostMapping("/generate")
    public Map<String, Object> generate(@RequestBody GenerateRequest request) {
        var result = generator.generate(request.topic(), request.userPrompt());
        return Map.of(
                "topic", request.topic(),
                "assetsUsed", result.assetsUsed().stream().map(AgentAsset::getName).toList(),
                "markdown", result.markdown());
    }

    public record GenerateRequest(String topic, String userPrompt) {}
}
