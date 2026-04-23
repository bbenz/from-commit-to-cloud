package com.microsoft.build2026.aam.domain;

import org.springframework.data.jpa.repository.JpaRepository;

import java.util.List;
import java.util.UUID;

public interface AgentAssetRepository extends JpaRepository<AgentAsset, UUID> {
    List<AgentAsset> findTop8ByTopicOrderByQualityScoreDesc(String topic);
    List<AgentAsset> findTop20ByOrderByQualityScoreDesc();
}
