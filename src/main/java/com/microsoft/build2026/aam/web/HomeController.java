package com.microsoft.build2026.aam.web;

import com.microsoft.build2026.aam.ai.AgentGenerationService;
import com.microsoft.build2026.aam.domain.AgentAssetRepository;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestParam;

@Controller
public class HomeController {

    private final AgentAssetRepository assetRepo;
    private final AgentGenerationService generator;

    public HomeController(AgentAssetRepository assetRepo, AgentGenerationService generator) {
        this.assetRepo = assetRepo;
        this.generator = generator;
    }

    @GetMapping("/")
    public String home(Model model) {
        model.addAttribute("assets", assetRepo.findTop20ByOrderByQualityScoreDesc());
        return "home";
    }

    @PostMapping("/generate")
    public String generate(@RequestParam String topic,
                           @RequestParam String userPrompt,
                           Model model) {
        var result = generator.generate(topic, userPrompt);
        model.addAttribute("topic", topic);
        model.addAttribute("userPrompt", userPrompt);
        model.addAttribute("assetsUsed", result.assetsUsed());
        model.addAttribute("html", result.html());
        return "result";
    }
}
