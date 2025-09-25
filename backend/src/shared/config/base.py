"""Base configuration classes for all services"""

from __future__ import annotations

from pydantic_settings import BaseSettings


class BaseServiceConfig(BaseSettings):
    """Base configuration for all services"""

    # Environment
    environment: str = "development"
    debug: bool = False
    log_level: str = "INFO"

    # Service
    service_name: str = "unknown"
    service_version: str = "0.1.0"

    # Database
    database_url: str = "postgresql://videogen:password@localhost:5432/videogen"
    database_pool_size: int = 10
    database_max_overflow: int = 20

    # Redis
    redis_url: str = "redis://localhost:6379"
    redis_db: int = 0
    redis_pool_size: int = 10

    # Storage
    storage_backend: str = "local"
    storage_path: str = "/tmp/videogen"
    storage_base_url: str = "http://localhost:8000/downloads"

    # Security
    secret_key: str = "dev-secret-key-change-in-production"
    jwt_algorithm: str = "HS256"
    jwt_expiration: int = 3600

    # API
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    api_workers: int = 1
    api_reload: bool = True

    # Rate limiting
    rate_limit_enabled: bool = True
    rate_limit_requests: int = 100
    rate_limit_window: int = 60  # seconds

    # CORS
    cors_origins: list[str] = ["*"]
    cors_allow_credentials: bool = True
    cors_allow_methods: list[str] = ["*"]
    cors_allow_headers: list[str] = ["*"]

    # Logging
    log_format: str = "json"
    log_file: str | None = None
    log_max_size: int = 100 * 1024 * 1024  # 100MB
    log_backup_count: int = 5

    # Health checks
    health_check_interval: int = 30
    health_check_timeout: int = 10

    # Task management
    task_timeout: int = 300  # 5 minutes
    max_concurrent_tasks: int = 5
    task_cleanup_interval: int = 3600  # 1 hour

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False
        extra = "ignore"


class DatabaseConfig(BaseSettings):
    """Database-specific configuration"""

    url: str = "postgresql+asyncpg://videogen:password@localhost:5432/videogen"
    pool_size: int = 10
    max_overflow: int = 20
    pool_timeout: int = 30
    pool_recycle: int = 3600
    echo: bool = False

    class Config:
        env_prefix = "DATABASE_"
        case_sensitive = False


class RedisConfig(BaseSettings):
    """Redis-specific configuration"""

    url: str = "redis://localhost:6379"
    db: int = 0
    pool_size: int = 10
    socket_timeout: int = 5
    socket_connect_timeout: int = 5
    retry_on_timeout: bool = True
    max_connections: int = 50

    class Config:
        env_prefix = "REDIS_"
        case_sensitive = False


class StorageConfig(BaseSettings):
    """Storage-specific configuration"""

    backend: str = "local"
    path: str = "/tmp/videogen"
    base_url: str = "http://localhost:8000/downloads"
    max_file_size: int = 100 * 1024 * 1024  # 100MB
    allowed_extensions: list[str] = [
        ".mp4",
        ".webm",
        ".mov",
        ".avi",  # Video
        ".wav",
        ".mp3",
        ".ogg",
        ".flac",  # Audio
        ".jpg",
        ".jpeg",
        ".png",
        ".webp",
        ".bmp",  # Images
    ]
    cleanup_interval: int = 86400  # 24 hours
    retention_days: int = 7

    # S3/MinIO configuration (if backend is "s3")
    s3_bucket: str | None = None
    s3_region: str | None = None
    s3_access_key: str | None = None
    s3_secret_key: str | None = None
    s3_endpoint_url: str | None = None

    class Config:
        env_prefix = "STORAGE_"
        case_sensitive = False


class SecurityConfig(BaseSettings):
    """Security-specific configuration"""

    secret_key: str = "dev-secret-key-change-in-production"
    jwt_algorithm: str = "HS256"
    jwt_expiration: int = 3600
    password_min_length: int = 8
    max_login_attempts: int = 5
    lockout_duration: int = 900  # 15 minutes

    # API keys
    api_key_header: str = "X-API-Key"
    api_key_enabled: bool = False

    class Config:
        env_prefix = "SECURITY_"
        case_sensitive = False
