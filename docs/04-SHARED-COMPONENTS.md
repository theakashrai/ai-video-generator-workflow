# AI Video Generator - Shared Components Guide

> **🔧 Utility Reference**: Comprehensive guide to shared components, utilities, and patterns. Use these to build consistent, DRY services.

## Overview

The shared components eliminate code duplication across all services by providing common utilities, models, configuration patterns, and FastAPI factory functions. Every service should use these shared components.

## Shared Models (`src/shared/models/`)

### Base Models (`src/shared/models/base.py`)

#### ServiceResponse

Standard response format for all service endpoints:

```python
from src.shared.models.base import ServiceResponse, TaskStatus
from uuid import uuid4
from datetime import datetime

# Usage in service endpoints
response = ServiceResponse(
    task_id=uuid4(),
    status=TaskStatus.COMPLETED,
    result_url=f"/api/v1/results/{task_id}",
    created_at=datetime.utcnow(),
    metadata={
        "processing_time": 12.5,
        "model_used": "llama3.1:8b"
    }
)
```

#### HealthCheckResponse

Standard health check format:

```python
from src.shared.models.base import HealthCheckResponse
from datetime import datetime

health = HealthCheckResponse(
    status="healthy",
    checks={
        "database": {"status": "healthy", "latency_ms": 10},
        "redis": {"status": "healthy", "latency_ms": 5}
    },
    timestamp=datetime.utcnow()
)
```

### Pipeline Models (`src/shared/models/pipeline.py`)

Data structures passed between services in the video generation pipeline:

#### ScriptOutput

```python
from src.shared.models.pipeline import ScriptOutput
from uuid import uuid4
from datetime import datetime

script_data = ScriptOutput(
    task_id=uuid4(),
    stage="script_generation",
    timestamp=datetime.utcnow(),
    text="Generated script content...",
    character_type="baby_politician",
    voice_style="angry_baby",
    estimated_duration=28.5
)
```

#### AudioOutput

```python
from src.shared.models.pipeline import AudioOutput

audio_data = AudioOutput(
    task_id=task_id,
    stage="tts_generation",
    timestamp=datetime.utcnow(),
    audio_url="/downloads/audio/uuid.wav",
    duration=28.5,
    sample_rate=44100,
    voice_profile="angry_baby"
)
```

### Video Models (`src/shared/models/video.py`)

Complete video generation request and response models:

```python
from src.shared.models.video import VideoGenerationRequest, VideoQuality

request = VideoGenerationRequest(
    prompt="Baby rants about taxes",
    character_type="baby_politician",
    voice_style="angry",
    duration=30,
    quality=VideoQuality.HD
)
```

## Configuration Management (`src/shared/config/`)

### Base Configuration (`src/shared/config/base.py`)

All services extend the base configuration:

```python
from src.shared.config.base import BaseServiceConfig

# Service-specific configuration
class ScriptServiceConfig(BaseServiceConfig):
    ollama_url: str = "http://localhost:11434"
    model_name: str = "llama3.1:8b-instruct"
    max_tokens: int = 500
    temperature: float = 0.7

# Usage
config = ScriptServiceConfig()
print(config.database_url)  # From base config
print(config.ollama_url)    # Service-specific
```

### Environment Variable Handling

Configuration automatically loads from environment variables:

```bash
# .env file
DATABASE_URL=postgresql://user:pass@localhost:5432/db
REDIS_URL=redis://localhost:6379
OLLAMA_URL=http://localhost:11434
DEBUG=true
LOG_LEVEL=DEBUG
```

## FastAPI App Factory (`src/shared/app_factory.py`)

Creates consistent FastAPI applications with shared middleware and patterns:

### Basic Usage

```python
from src.shared.app_factory import create_app
from src.shared.config.base import BaseServiceConfig

config = BaseServiceConfig()
app = create_app(
    title="My Service",
    description="Service description",
    version="1.0.0",
    config=config
)

# App comes pre-configured with:
# - CORS middleware
# - Logging middleware
# - Health check endpoints
# - Shared lifespan management
```

### Adding Service-Specific Routes

```python
from fastapi import APIRouter

router = APIRouter()

@router.post("/generate")
async def generate_content():
    return {"message": "Generated"}

# Include router
app.include_router(router, prefix="/api/v1")
```

## Health Check Utilities (`src/shared/health/`)

### Standard Health Checks (`src/shared/health/checks.py`)

Pre-built health check functions:

```python
from src.shared.health.checks import check_database_health, check_redis_health

# Usage in custom health checks
async def custom_health_check():
    db_health = await check_database_health(config.database_url)
    redis_health = await check_redis_health(config.redis_url)

    return {
        "database": db_health,
        "redis": redis_health,
        "custom_check": {"status": "healthy"}
    }
```

### Setting Up Health Checks

Health checks are automatically added by the app factory:

```python
# Automatic setup - no code needed
app = create_app(title="Service", config=config)

# Available endpoints:
# GET /health - Complete health check
# GET /health/ready - Readiness probe
# GET /health/live - Liveness probe
```

## Middleware (`src/shared/middleware/`)

### Logging Middleware (`src/shared/middleware/logging.py`)

Automatic request/response logging with correlation IDs:

```python
# Automatically included in all apps created with app factory
# No additional setup needed

# Provides:
# - Correlation ID generation
# - Request/response logging
# - Performance timing
# - Error context logging
```

### Custom Middleware

Add service-specific middleware:

```python
from src.shared.app_factory import create_app
from fastapi import Request

class CustomMiddleware:
    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        # Custom middleware logic
        await self.app(scope, receive, send)

# Add to app
app = create_app(title="Service", config=config)
app.add_middleware(CustomMiddleware)
```

## Utility Functions (`src/shared/utils/`)

### Storage Utilities (`src/shared/utils/storage.py`)

Unified storage management:

```python
from src.shared.utils.storage import StorageManager

# Initialize storage
storage = StorageManager(
    backend="local",  # or "s3", "minio"
    config={"path": "/tmp/videogen"}
)

# Store file
result = await storage.store_asset(
    asset_data=file_bytes,
    asset_type="image",
    metadata={"task_id": task_id, "format": "png"}
)

# Retrieve file
file_data = await storage.retrieve_asset(asset_id)
```

### Audio Utilities (`src/shared/utils/audio.py`)

Common audio processing functions:

```python
from src.shared.utils.audio import AudioProcessor

processor = AudioProcessor()

# Validate audio file
is_valid = await processor.validate_audio(audio_path)

# Get audio metadata
metadata = await processor.get_metadata(audio_path)

# Convert audio format
converted_path = await processor.convert_format(
    input_path=audio_path,
    output_format="wav",
    sample_rate=44100
)
```

### Validation Utilities (`src/shared/utils/validation.py`)

Common validation functions:

```python
from src.shared.utils.validation import validate_prompt, validate_duration

# Validate user input
is_valid, error_message = validate_prompt(
    prompt="User input text",
    max_length=500,
    check_inappropriate=True
)

# Validate duration
is_valid_duration = validate_duration(
    duration=30,
    min_duration=10,
    max_duration=300
)
```

## Error Handling Patterns

### Standard Exception Classes

```python
from src.shared.exceptions import (
    ValidationError,
    ModelUnavailableError,
    ProcessingError,
    ResourceNotFoundError
)

# Usage in service code
if not valid_input:
    raise ValidationError("Invalid prompt format", error_code="INVALID_PROMPT")

if model_not_loaded:
    raise ModelUnavailableError("Ollama model not available", model_name="llama3.1")
```

### Error Response Format

```python
from src.shared.error_handlers import create_error_response

# Automatic error formatting
try:
    result = await process_request()
except ValidationError as e:
    return create_error_response(e, correlation_id=request.state.correlation_id)
```

## Testing Utilities (`src/shared/testing/`)

### Test Fixtures

```python
# tests/conftest.py
from src.shared.testing.fixtures import test_config, test_app, mock_redis

@pytest.fixture
def app():
    return test_app()

@pytest.fixture
def config():
    return test_config()

# Usage in tests
def test_endpoint(app, config):
    with TestClient(app) as client:
        response = client.post("/api/v1/generate", json={"prompt": "test"})
        assert response.status_code == 200
```

### Mock Utilities

```python
from src.shared.testing.mocks import mock_ollama_response, mock_redis_client

@pytest.mark.asyncio
async def test_script_generation():
    with mock_ollama_response("mocked script content"):
        result = await generate_script("test prompt")
        assert "mocked script content" in result.text
```

## Database Utilities (`src/shared/database/`)

### Connection Management

```python
from src.shared.database.connection import get_db_session

# Usage in service endpoints
async def store_result(task_id: str, result_data: dict):
    async with get_db_session() as session:
        # Database operations
        pass
```

### Models and Schemas

```python
from src.shared.database.models import Task, GenerationResult
from sqlalchemy.orm import Session

# Usage
async def save_task(session: Session, task_data: dict):
    task = Task(**task_data)
    session.add(task)
    await session.commit()
```

## Logging Utilities (`src/shared/logging/`)

### Structured Logging

```python
from src.shared.logging import get_logger

logger = get_logger(__name__)

# Usage with correlation ID
async def process_request(request: Request):
    correlation_id = request.state.correlation_id

    logger.info(
        "Processing started",
        extra={
            "correlation_id": correlation_id,
            "user_id": request.user.id,
            "operation": "script_generation"
        }
    )
```

## Service Integration Patterns

### Inter-Service Communication

```python
from src.shared.http_client import ServiceClient

# Create service client
client = ServiceClient(base_url="http://localhost:8001")

# Make authenticated request
response = await client.post("/api/v1/generate", {
    "prompt": "test",
    "correlation_id": correlation_id
})
```

### Pipeline Coordination

```python
from src.shared.pipeline import PipelineOrchestrator

orchestrator = PipelineOrchestrator()

# Define pipeline steps
pipeline = orchestrator.create_pipeline([
    ("script", "http://localhost:8001"),
    ("tts", "http://localhost:8002"),
    ("image", "http://localhost:8003"),
    ("animation", "http://localhost:8004"),
    ("video", "http://localhost:8005")
])

# Execute pipeline
result = await pipeline.execute(initial_data)
```

## Best Practices

### Always Use Shared Components

```python
# ✅ Good - uses shared components
from src.shared.app_factory import create_app
from src.shared.models.base import ServiceResponse
from src.shared.config.base import BaseServiceConfig

# ❌ Bad - reimplementing shared functionality
from fastapi import FastAPI
app = FastAPI()  # Missing shared middleware, health checks, etc.
```

### Configuration Management

```python
# ✅ Good - extends base config
class MyServiceConfig(BaseServiceConfig):
    service_specific_setting: str = "default"

# ❌ Bad - separate config class
class MyConfig(BaseSettings):
    database_url: str  # Duplicates base config
```

### Error Handling

```python
# ✅ Good - uses shared error types
from src.shared.exceptions import ValidationError
raise ValidationError("Invalid input", error_code="INVALID_PROMPT")

# ❌ Bad - generic exceptions
raise ValueError("Invalid input")  # No standardization
```

### Model Usage

```python
# ✅ Good - uses shared models
from src.shared.models.pipeline import ScriptOutput
return ScriptOutput(task_id=task_id, ...)

# ❌ Bad - custom response format
return {"task_id": task_id, ...}  # Inconsistent with other services
```

## Development Workflow

### Setting Up New Services

1. **Create service module**: `src/new_service/`
2. **Use app factory**: Import and use `create_app()`
3. **Extend base config**: Create service-specific configuration
4. **Use shared models**: Import from `src.shared.models`
5. **Add health checks**: Automatic with app factory
6. **Implement endpoints**: Use shared patterns and utilities

### Testing Services

1. **Use shared fixtures**: Import from `src.shared.testing`
2. **Mock external dependencies**: Use shared mock utilities
3. **Test integration**: Use shared integration test patterns
4. **Validate responses**: Test against shared models

---

**🔧 Usage Note**: These shared components are the foundation of the system. Always import and use them rather than implementing similar functionality. This ensures consistency, reduces bugs, and makes maintenance easier.
