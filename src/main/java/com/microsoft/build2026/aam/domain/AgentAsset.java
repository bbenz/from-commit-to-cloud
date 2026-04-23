package com.microsoft.build2026.aam.domain;

import jakarta.persistence.*;
import org.hibernate.annotations.JdbcTypeCode;
import org.hibernate.type.SqlTypes;

import java.math.BigDecimal;
import java.time.OffsetDateTime;
import java.util.UUID;

@Entity
@Table(name = "agent_asset")
public class AgentAsset {

    @Id
    @GeneratedValue
    private UUID id;

    @Column(name = "asset_type", nullable = false, length = 30)
    private String assetType;

    @Column(nullable = false, length = 200)
    private String name;

    @Column(nullable = false, length = 80)
    private String topic;

    @Column(nullable = false, columnDefinition = "text")
    private String description;

    @Column(nullable = false, columnDefinition = "text")
    private String content;

    @Column(name = "source_id")
    private UUID sourceId;

    @JdbcTypeCode(SqlTypes.ARRAY)
    @Column(name = "tags", columnDefinition = "text[]")
    private String[] tags;

    @Column(name = "quality_score", precision = 3, scale = 2)
    private BigDecimal qualityScore;

    @Column(name = "created_at")
    private OffsetDateTime createdAt;

    public UUID getId() { return id; }
    public String getAssetType() { return assetType; }
    public String getName() { return name; }
    public String getTopic() { return topic; }
    public String getDescription() { return description; }
    public String getContent() { return content; }
    public UUID getSourceId() { return sourceId; }
    public String[] getTags() { return tags; }
    public BigDecimal getQualityScore() { return qualityScore; }
    public OffsetDateTime getCreatedAt() { return createdAt; }
}
