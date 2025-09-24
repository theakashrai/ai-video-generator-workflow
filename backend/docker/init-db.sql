-- Initialize database for AI Video Generation system
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- Create tables for video projects
CREATE TABLE IF NOT EXISTS video_projects (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    title VARCHAR(255) NOT NULL,
    description TEXT,
    prompt TEXT NOT NULL,
    character_type VARCHAR(50) NOT NULL,
    voice_style VARCHAR(50) NOT NULL,
    status VARCHAR(50) NOT NULL DEFAULT 'pending',
    workflow_id UUID NOT NULL,
    final_video_url TEXT,
    user_id VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create tables for generated assets
CREATE TABLE IF NOT EXISTS generation_assets (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    asset_type VARCHAR(50) NOT NULL,
    file_url TEXT NOT NULL,
    file_size BIGINT NOT NULL,
    mime_type VARCHAR(100) NOT NULL,
    workflow_id UUID NOT NULL,
    step_name VARCHAR(100) NOT NULL,
    metadata JSONB DEFAULT '{}',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create indexes for performance
CREATE INDEX IF NOT EXISTS idx_video_projects_status ON video_projects(status);
CREATE INDEX IF NOT EXISTS idx_video_projects_workflow_id ON video_projects(workflow_id);
CREATE INDEX IF NOT EXISTS idx_generation_assets_workflow_id ON generation_assets(workflow_id);
CREATE INDEX IF NOT EXISTS idx_generation_assets_type ON generation_assets(asset_type);

-- Create updated_at trigger function
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = CURRENT_TIMESTAMP;
    RETURN NEW;
END;
$$ language 'plpgsql';

-- Create triggers for updated_at
DROP TRIGGER IF EXISTS update_video_projects_updated_at ON video_projects;
CREATE TRIGGER update_video_projects_updated_at
    BEFORE UPDATE ON video_projects
    FOR EACH ROW
    EXECUTE FUNCTION update_updated_at_column();

DROP TRIGGER IF EXISTS update_generation_assets_updated_at ON generation_assets;
CREATE TRIGGER update_generation_assets_updated_at
    BEFORE UPDATE ON generation_assets
    FOR EACH ROW
    EXECUTE FUNCTION update_updated_at_column();