-- ============================================================
-- Agent Asset Manager — schema
-- Runs first (01- prefix) so seed data in 02- has tables ready.
-- ============================================================

CREATE EXTENSION IF NOT EXISTS pgcrypto;

CREATE TABLE model_endpoint (
    id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    provider        VARCHAR(40)  NOT NULL,           -- github_models | nvidia_nim | ollama | foundry
    name            VARCHAR(120) NOT NULL,
    endpoint_url    VARCHAR(300) NOT NULL,
    default_model   VARCHAR(120) NOT NULL,
    notes           TEXT,
    created_at      TIMESTAMPTZ  NOT NULL DEFAULT NOW()
);

CREATE TABLE reference_source (
    id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    kind            VARCHAR(40)  NOT NULL,           -- repo | slide_deck | article | doc
    title           VARCHAR(300) NOT NULL,
    url             VARCHAR(500),
    local_path      VARCHAR(500),
    summary         TEXT,
    created_at      TIMESTAMPTZ  NOT NULL DEFAULT NOW()
);

CREATE TABLE agent_asset (
    id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    asset_type      VARCHAR(30)  NOT NULL,           -- instruction | prompt | skill | hook | workflow | plugin
    name            VARCHAR(200) NOT NULL,
    topic           VARCHAR(80)  NOT NULL,
    description     TEXT         NOT NULL,
    content         TEXT         NOT NULL,
    source_id       UUID REFERENCES reference_source(id) ON DELETE SET NULL,
    tags            TEXT[]       NOT NULL DEFAULT '{}',
    quality_score   NUMERIC(3,2) NOT NULL DEFAULT 0.80,
    created_at      TIMESTAMPTZ  NOT NULL DEFAULT NOW()
);

CREATE INDEX idx_agent_asset_type  ON agent_asset(asset_type);
CREATE INDEX idx_agent_asset_topic ON agent_asset(topic);
CREATE INDEX idx_agent_asset_tags  ON agent_asset USING GIN(tags);

CREATE TABLE generated_agent (
    id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    request_topic   VARCHAR(200) NOT NULL,
    request_prompt  TEXT         NOT NULL,
    model_endpoint_id UUID REFERENCES model_endpoint(id) ON DELETE SET NULL,
    generated_md    TEXT         NOT NULL,
    asset_ids_used  UUID[]       NOT NULL DEFAULT '{}',
    created_at      TIMESTAMPTZ  NOT NULL DEFAULT NOW()
);

CREATE TABLE evaluation_run (
    id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    generated_agent_id UUID NOT NULL REFERENCES generated_agent(id) ON DELETE CASCADE,
    suite           VARCHAR(60)  NOT NULL,           -- safety | quality | cost | latency
    score           NUMERIC(4,3) NOT NULL,
    passed          BOOLEAN      NOT NULL,
    details         TEXT,
    ran_at          TIMESTAMPTZ  NOT NULL DEFAULT NOW()
);
