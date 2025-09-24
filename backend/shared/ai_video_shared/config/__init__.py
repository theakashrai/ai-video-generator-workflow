"""Configuration management for AI Video Generation services."""
from __future__ import annotations

import os
from functools import lru_cache
from typing import Any, Dict, List, Optional

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class DatabaseSettings(BaseSettings):
    """Database configuration."""
    url: str = Field(default="postgresql://postgres:password@localhost:5432/ai_video_db")
    echo: bool = Field(default=False)
    pool_size: int = Field(default=5)
    max_overflow: int = Field(default=10)
    
    model_config = SettingsConfigDict(env_prefix="DB_")


class RedisSettings(BaseSettings):
    """Redis configuration."""
    url: str = Field(default="redis://localhost:6379/0")
    max_connections: int = Field(default=10)
    
    model_config = SettingsConfigDict(env_prefix="REDIS_")


class StorageSettings(BaseSettings):
    """Storage configuration."""
    type: str = Field(default="minio")  # minio, s3, local
    endpoint: str = Field(default="localhost:9000")
    access_key: str = Field(default="minioadmin")
    secret_key: str = Field(default="minioadmin")
    bucket_name: str = Field(default="ai-video-assets")
    secure: bool = Field(default=False)
    
    model_config = SettingsConfigDict(env_prefix="STORAGE_")


class ServiceSettings(BaseSettings):
    """Service discovery configuration."""
    api_gateway_url: str = Field(default="http://localhost:8000")
    script_service_url: str = Field(default="http://localhost:8001")
    tts_service_url: str = Field(default="http://localhost:8002")
    image_service_url: str = Field(default="http://localhost:8003")
    animation_service_url: str = Field(default="http://localhost:8004")
    video_service_url: str = Field(default="http://localhost:8005")
    model_service_url: str = Field(default="http://localhost:8006")
    storage_service_url: str = Field(default="http://localhost:8007")
    
    model_config = SettingsConfigDict(
        env_prefix="SERVICE_",
        protected_namespaces=('settings_',)
    )


class SecuritySettings(BaseSettings):
    """Security configuration."""
    secret_key: str = Field(default="your-secret-key-change-in-production")
    algorithm: str = Field(default="HS256")
    access_token_expire_minutes: int = Field(default=30)
    
    model_config = SettingsConfigDict(env_prefix="SECURITY_")


class ModelSettings(BaseSettings):
    """AI model configuration."""
    ollama_url: str = Field(default="http://localhost:11434")
    comfyui_url: str = Field(default="http://localhost:8188")
    default_llm_model: str = Field(default="llama3.1:8b-instruct-q4_K_M")
    default_image_model: str = Field(default="stable-diffusion-xl")
    
    model_config = SettingsConfigDict(
        env_prefix="MODEL_",
        protected_namespaces=('settings_',)
    )


class LoggingSettings(BaseSettings):
    """Logging configuration."""
    level: str = Field(default="INFO")
    format: str = Field(default="json")
    
    model_config = SettingsConfigDict(env_prefix="LOG_")


class Settings(BaseSettings):
    """Main application settings."""
    # Basic app info
    app_name: str = Field(default="AI Video Generation Service")
    version: str = Field(default="1.0.0")
    environment: str = Field(default="development")
    debug: bool = Field(default=True)
    
    # Server settings
    host: str = Field(default="0.0.0.0")
    port: int = Field(default=8000)
    workers: int = Field(default=1)
    
    # Feature flags
    enable_metrics: bool = Field(default=True)
    enable_tracing: bool = Field(default=False)
    enable_cors: bool = Field(default=True)
    
    # Component settings
    database: DatabaseSettings = Field(default_factory=DatabaseSettings)
    redis: RedisSettings = Field(default_factory=RedisSettings)
    storage: StorageSettings = Field(default_factory=StorageSettings)
    services: ServiceSettings = Field(default_factory=ServiceSettings)
    security: SecuritySettings = Field(default_factory=SecuritySettings)
    models: ModelSettings = Field(default_factory=ModelSettings)
    logging: LoggingSettings = Field(default_factory=LoggingSettings)
    
    # Service-specific settings
    service_name: str = Field(default="unknown")
    service_port: int = Field(default=8000)
    
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="allow"
    )
    
    @property
    def cors_origins(self) -> List[str]:
        """Get CORS origins."""
        if self.environment == "development":
            return ["*"]
        else:
            return [
                "http://localhost:3000",
                "http://localhost:8000",
                self.services.api_gateway_url
            ]
    
    @property
    def is_production(self) -> bool:
        """Check if running in production."""
        return self.environment.lower() == "production"
    
    @property
    def is_development(self) -> bool:
        """Check if running in development."""
        return self.environment.lower() == "development"


@lru_cache()
def get_settings() -> Settings:
    """Get cached application settings."""
    return Settings()


def get_service_settings(service_name: str, port: int) -> Settings:
    """Get settings for a specific service."""
    settings = get_settings()
    settings.service_name = service_name
    settings.service_port = port
    settings.port = port
    return settings


# Service-specific configurations
def get_api_gateway_settings() -> Settings:
    """Get API Gateway specific settings."""
    return get_service_settings("api-gateway", 8000)


def get_script_service_settings() -> Settings:
    """Get Script Service specific settings."""
    return get_service_settings("script-service", 8001)


def get_tts_service_settings() -> Settings:
    """Get TTS Service specific settings."""
    return get_service_settings("tts-service", 8002)


def get_image_service_settings() -> Settings:
    """Get Image Service specific settings."""
    return get_service_settings("image-service", 8003)


def get_animation_service_settings() -> Settings:
    """Get Animation Service specific settings."""
    return get_service_settings("animation-service", 8004)


def get_video_service_settings() -> Settings:
    """Get Video Service specific settings."""
    return get_service_settings("video-service", 8005)


def get_model_service_settings() -> Settings:
    """Get Model Service specific settings."""
    return get_service_settings("model-service", 8006)


def get_storage_service_settings() -> Settings:
    """Get Storage Service specific settings."""
    return get_service_settings("storage-service", 8007)