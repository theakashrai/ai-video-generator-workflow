# AI Video Generator - Implementation Guide

> **🤖 LLM Agent Start Here**: This is your primary implementation document. Follow each step in sequence to build the complete system.

## Overview

This guide provides step-by-step instructions to implement the AI Video Generator using a modular Poetry workspace architecture. Each service is a Python module sharing common utilities and patterns.

## Prerequisites

- Python 3.11+
- Poetry package manager
- Docker and Docker Compose
- NVIDIA GPU with 8GB+ VRAM (recommended)
- Git

## Phase 1: Project Foundation

### 1.1 Initialize Poetry Workspace

```bash
# Create project structure
mkdir VideoGeneratorWorkflow
cd VideoGeneratorWorkflow

# Initialize Poetry workspace
poetry init --name="ai-video-generator" --version="0.1.0"
```

**Create proper `pyproject.toml` with module packaging:**

```toml
[project]
name = "ai-video-generator"
version = "0.1.0"
description = "AI Video Generation System with Microservices Architecture"
authors = [
    {name = "Akash Rai", email = "akash@example.com"}
]
readme = "README.md"
license = "MIT"
requires-python = ">=3.11"
keywords = ["ai", "video", "generation", "microservices", "fastapi"]
classifiers = [
    "Development Status :: 4 - Beta",
    "Intended Audience :: Developers",
    "License :: OSI Approved :: MIT License",
    "Programming Language :: Python :: 3",
    "Programming Language :: Python :: 3.11",
    "Programming Language :: Python :: 3.12",
    "Topic :: Software Development :: Libraries :: Python Modules",
    "Topic :: Multimedia :: Video",
    "Topic :: Scientific/Engineering :: Artificial Intelligence",
]

# Main runtime dependencies
dependencies = [
    "fastapi>=0.104.1,<0.105.0",
    "uvicorn[standard]>=0.24.0,<0.25.0",
    "pydantic>=2.5.0,<3.0.0",
    "pydantic-settings>=2.1.0,<3.0.0",
    "redis>=5.0.1,<6.0.0",
    "asyncpg>=0.29.0,<0.30.0",
    "sqlalchemy[asyncio]>=2.0.23,<3.0.0",
    "aiofiles>=23.2.1,<24.0.0",
    "httpx>=0.25.2,<0.26.0",
    "python-multipart>=0.0.6,<0.1.0",
    "python-jose[cryptography]>=3.3.0,<4.0.0",
    "passlib[bcrypt]>=1.7.4,<2.0.0",
]

# Optional dependencies for specific features
[project.optional-dependencies]
ai-models = [
    "torch>=2.1.0,<3.0.0",
    "transformers>=4.35.0,<5.0.0",
    "diffusers>=0.24.0,<0.25.0",
    "librosa>=0.10.1,<0.11.0",
    "soundfile>=0.12.1,<0.13.0",
]
video-processing = [
    "opencv-python>=4.8.1,<5.0.0",
    "moviepy>=1.0.3,<2.0.0",
    "pillow>=10.1.0,<11.0.0",
]
development = [
    "pytest>=7.4.3,<8.0.0",
    "pytest-asyncio>=0.21.1,<0.22.0",
    "pytest-cov>=4.1.0,<5.0.0",
    "black>=23.11.0,<24.0.0",
    "ruff>=0.1.6,<0.2.0",
    "mypy>=1.7.1,<2.0.0",
    "pre-commit>=3.6.0,<4.0.0",
]

[project.urls]
Homepage = "https://github.com/akashrai/ai-video-generator"
Repository = "https://github.com/akashrai/ai-video-generator"
Documentation = "https://ai-video-generator.readthedocs.io"
"Bug Tracker" = "https://github.com/akashrai/ai-video-generator/issues"

# Console scripts for services
[project.scripts]
start-api-gateway = "src.api_gateway.main:main"
start-script-service = "src.script_service.main:main"
start-tts-service = "src.tts_service.main:main"
start-image-service = "src.image_service.main:main"
start-animation-service = "src.animation_service.main:main"
start-video-service = "src.video_service.main:main"

[tool.poetry]
# Package discovery configuration
packages = [
    # Include all service modules from src
    {include = "src"},
    # You can also specify individual packages if needed:
    # {include = "shared", from = "src"},
    # {include = "api_gateway", from = "src"},
    # {include = "script_service", from = "src"},
    # {include = "tts_service", from = "src"},
    # {include = "image_service", from = "src"},
    # {include = "animation_service", from = "src"},
    # {include = "video_service", from = "src"},
]

# Include additional files in builds
include = [
    "README.md",
    "LICENSE",
    "CHANGELOG.md",
    "docs/**/*.md",
    "docker/**/*",
    "scripts/**/*",
]

# Exclude development files from builds
exclude = [
    "tests/**/*",
    "*.pyc",
    "*.pyo",
    "*.pyd",
    "__pycache__",
    ".git",
    ".pytest_cache",
    ".mypy_cache",
    ".ruff_cache",
    "*.log",
]

# Poetry-specific dependency management (for locking)
[tool.poetry.dependencies]
python = ">=3.11,<4.0"
# Import dependencies from project.dependencies
fastapi = "^0.104.1"
uvicorn = {extras = ["standard"], version = "^0.24.0"}
pydantic = "^2.5.0"
pydantic-settings = "^2.1.0"
redis = "^5.0.1"
asyncpg = "^0.29.0"
sqlalchemy = {extras = ["asyncio"], version = "^2.0.23"}
aiofiles = "^23.2.1"
httpx = "^0.25.2"
python-multipart = "^0.0.6"
python-jose = {extras = ["cryptography"], version = "^3.3.0"}
passlib = {extras = ["bcrypt"], version = "^1.7.4"}

# Development dependencies
[tool.poetry.group.dev.dependencies]
pytest = "^7.4.3"
pytest-asyncio = "^0.21.1"
pytest-cov = "^4.1.0"
black = "^23.11.0"
ruff = "^0.1.6"
mypy = "^1.7.1"
pre-commit = "^3.6.0"

# AI/ML dependencies group
[tool.poetry.group.ai]
optional = true
[tool.poetry.group.ai.dependencies]
torch = "^2.1.0"
transformers = "^4.35.0"
diffusers = "^0.24.0"
librosa = "^0.10.1"
soundfile = "^0.12.1"

# Video processing dependencies group
[tool.poetry.group.video]
optional = true
[tool.poetry.group.video.dependencies]
opencv-python = "^4.8.1"
moviepy = "^1.0.3"
pillow = "^10.1.0"

# Production dependencies group
[tool.poetry.group.prod]
optional = true
[tool.poetry.group.prod.dependencies]
gunicorn = "^21.2.0"
prometheus-client = "^0.19.0"
sentry-sdk = {extras = ["fastapi"], version = "^1.38.0"}

[build-system]
requires = ["poetry-core>=1.0.0"]
build-backend = "poetry.core.masonry.api"

# Tool configurations
[tool.black]
line-length = 88
target-version = ['py311']
include = '\.pyi?$'
extend-exclude = '''
/(
    \.eggs
  | \.git
  | \.hg
  | \.mypy_cache
  | \.tox
  | \.venv
  | _build
  | buck-out
  | build
  | dist
)/
'''

[tool.ruff]
target-version = "py311"
line-length = 88
select = [
    "E",  # pycodestyle errors
    "W",  # pycodestyle warnings
    "F",  # pyflakes
    "I",  # isort
    "B",  # flake8-bugbear
    "C4", # flake8-comprehensions
    "UP", # pyupgrade
]
ignore = [
    "E501",  # line too long, handled by black
    "B008",  # do not perform function calls in argument defaults
    "C901",  # too complex
]

[tool.ruff.per-file-ignores]
"__init__.py" = ["F401"]

[tool.mypy]
python_version = "3.11"
warn_return_any = true
warn_unused_configs = true
disallow_untyped_defs = true
disallow_incomplete_defs = true
check_untyped_defs = true
disallow_untyped_decorators = true
no_implicit_optional = true
warn_redundant_casts = true
warn_unused_ignores = true
warn_no_return = true
warn_unreachable = true
strict_equality = true

[[tool.mypy.overrides]]
module = [
    "redis.*",
    "uvicorn.*",
    "librosa.*",
    "soundfile.*",
    "cv2.*",
    "moviepy.*",
    "PIL.*",
]
ignore_missing_imports = true

[tool.pytest.ini_options]
minversion = "6.0"
addopts = "-ra -q --strict-markers --strict-config"
testpaths = ["tests"]
pythonpath = ["src"]
markers = [
    "slow: marks tests as slow (deselect with '-m \"not slow\"')",
    "integration: marks tests as integration tests",
    "unit: marks tests as unit tests",
]

[tool.coverage.run]
source = ["src"]
omit = [
    "*/tests/*",
    "*/test_*.py",
    "*/__pycache__/*",
    "*/migrations/*",
]

[tool.coverage.report]
exclude_lines = [
    "pragma: no cover",
    "def __repr__",
    "if self.debug:",
    "if settings.DEBUG",
    "raise AssertionError",
    "raise NotImplementedError",
    "if 0:",
    "if __name__ == .__main__.:",
    "class .*\\bProtocol\\):",
    "@(abc\\.)?abstractmethod",
]
```

### 1.2 Create Project Structure

```bash
# Create source directory structure
mkdir -p src/shared/{models,utils,config,health,middleware}
mkdir -p src/{api_gateway,script_service,tts_service,image_service,animation_service,video_service}
mkdir -p docker/dockerfiles
mkdir -p tests/{unit,integration,shared}

# Create __init__.py files
touch src/__init__.py
touch src/shared/__init__.py
find src -type d -exec touch {}/__init__.py \;
```

**File Structure to Create:**

```text
VideoGeneratorWorkflow/
├── pyproject.toml
├── src/
│   ├── shared/
│   │   ├── models/
│   │   │   ├── __init__.py
│   │   │   ├── base.py
│   │   │   ├── pipeline.py
│   │   │   └── video.py
│   │   ├── utils/
│   │   │   ├── __init__.py
│   │   │   ├── storage.py
│   │   │   ├── audio.py
│   │   │   └── validation.py
│   │   ├── config/
│   │   │   ├── __init__.py
│   │   │   └── base.py
│   │   ├── health/
│   │   │   ├── __init__.py
│   │   │   └── checks.py
│   │   ├── middleware/
│   │   │   ├── __init__.py
│   │   │   ├── logging.py
│   │   │   └── error_handling.py
│   │   ├── __init__.py
│   │   └── app_factory.py
│   └── [service modules...]
├── docker/
├── tests/
└── README.md
```

### 1.3 Install Dependencies

```bash
# Install all dependencies
poetry install

# Activate virtual environment
poetry shell
```

## Phase 2: Shared Components

### 2.1 Base Models (`src/shared/models/base.py`)

```python
from __future__ import annotations

from pydantic import BaseModel
from typing import Optional, Dict, Any
from uuid import UUID
from enum import Enum
from datetime import datetime

class TaskStatus(str, Enum):
    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"

class ServiceResponse(BaseModel):
    task_id: UUID
    status: TaskStatus
    result_url: Optional[str] = None
    error_message: Optional[str] = None
    metadata: Dict[str, Any] = {}
    created_at: datetime
    updated_at: Optional[datetime] = None

class HealthCheckResponse(BaseModel):
    status: str
    checks: Dict[str, Dict[str, Any]]
    timestamp: datetime
```

### 2.2 Pipeline Models (`src/shared/models/pipeline.py`)

```python
from __future__ import annotations

from pydantic import BaseModel
from typing import Dict, Any, Optional
from uuid import UUID
from datetime import datetime

class PipelineData(BaseModel):
    """Base class for data passed between pipeline stages"""
    task_id: UUID
    stage: str
    timestamp: datetime
    metadata: Dict[str, Any] = {}

class ScriptOutput(PipelineData):
    text: str
    character_type: str
    voice_style: str
    estimated_duration: float

class AudioOutput(PipelineData):
    audio_url: str
    duration: float
    sample_rate: int
    voice_profile: str

class ImageOutput(PipelineData):
    image_url: str
    dimensions: tuple[int, int]
    character_id: str
    background_type: str

class AnimationOutput(PipelineData):
    video_url: str
    frame_count: int
    fps: int
    duration: float

class FinalVideoOutput(PipelineData):
    video_url: str
    thumbnail_url: str
    metadata: Dict[str, Any]
    file_size: int
```

### 2.3 Configuration (`src/shared/config/base.py`)

```python
from __future__ import annotations

from pydantic_settings import BaseSettings
from typing import Optional

class BaseServiceConfig(BaseSettings):
    """Base configuration for all services"""

    # Environment
    environment: str = "development"
    debug: bool = False
    log_level: str = "INFO"

    # Database
    database_url: str = "postgresql://videogen:password@localhost:5432/videogen"

    # Redis
    redis_url: str = "redis://localhost:6379"

    # Storage
    storage_backend: str = "local"
    storage_path: str = "/tmp/videogen"

    # Security
    secret_key: str = "dev-secret-key-change-in-production"
    jwt_expiration: int = 3600

    # API
    api_host: str = "0.0.0.0"
    api_port: int = 8000

    class Config:
        env_file = ".env"
        case_sensitive = False
```

### 2.4 Health Checks (`src/shared/health/checks.py`)

```python
from __future__ import annotations

from fastapi import FastAPI, HTTPException
from typing import Dict, Any
import asyncio
import redis.asyncio as redis
import asyncpg
from datetime import datetime

async def check_database_health(database_url: str) -> Dict[str, Any]:
    """Check database connectivity"""
    try:
        conn = await asyncpg.connect(database_url)
        await conn.fetchval("SELECT 1")
        await conn.close()
        return {"status": "healthy", "latency_ms": 10}
    except Exception as e:
        return {"status": "unhealthy", "error": str(e)}

async def check_redis_health(redis_url: str) -> Dict[str, Any]:
    """Check Redis connectivity"""
    try:
        r = redis.from_url(redis_url)
        await r.ping()
        await r.aclose()
        return {"status": "healthy", "latency_ms": 5}
    except Exception as e:
        return {"status": "unhealthy", "error": str(e)}

def setup_health_checks(app: FastAPI, config):
    """Add health check endpoints to FastAPI app"""

    @app.get("/health")
    async def health_check():
        from src.shared.models.base import HealthCheckResponse

        checks = await asyncio.gather(
            check_database_health(config.database_url),
            check_redis_health(config.redis_url),
            return_exceptions=True
        )

        health_status = HealthCheckResponse(
            status="healthy",
            checks={
                "database": checks[0],
                "redis": checks[1]
            },
            timestamp=datetime.utcnow()
        )

        # Determine overall health
        if any(check.get("status") == "unhealthy" for check in checks):
            health_status.status = "unhealthy"
            raise HTTPException(status_code=503, detail=health_status.model_dump())

        return health_status
```

### 2.5 Middleware (`src/shared/middleware/logging.py`)

```python
from __future__ import annotations

from fastapi import Request, Response
from starlette.middleware.base import BaseHTTPMiddleware
import logging
import time
import uuid

logger = logging.getLogger(__name__)

class LoggingMiddleware(BaseHTTPMiddleware):
    """Shared logging middleware with correlation IDs"""

    async def dispatch(self, request: Request, call_next):
        # Generate correlation ID
        correlation_id = str(uuid.uuid4())
        request.state.correlation_id = correlation_id

        # Log request
        start_time = time.time()
        logger.info(
            "Request started",
            extra={
                "correlation_id": correlation_id,
                "method": request.method,
                "url": str(request.url),
                "client_ip": request.client.host if request.client else "unknown"
            }
        )

        # Process request
        response = await call_next(request)

        # Log response
        process_time = time.time() - start_time
        logger.info(
            "Request completed",
            extra={
                "correlation_id": correlation_id,
                "status_code": response.status_code,
                "process_time": process_time
            }
        )

        response.headers["X-Correlation-ID"] = correlation_id
        return response
```

### 2.6 FastAPI App Factory (`src/shared/app_factory.py`)

```python
from __future__ import annotations

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from .middleware.logging import LoggingMiddleware
from .health.checks import setup_health_checks
from .config.base import BaseServiceConfig

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Shared application lifespan management"""
    # Startup logic
    print(f"Starting {app.title}...")
    yield
    # Shutdown logic
    print(f"Shutting down {app.title}...")

def create_app(
    title: str,
    description: str,
    version: str = "1.0.0",
    config: BaseServiceConfig = None
) -> FastAPI:
    """Factory function to create FastAPI applications with common configuration"""

    if config is None:
        config = BaseServiceConfig()

    app = FastAPI(
        title=title,
        description=description,
        version=version,
        lifespan=lifespan,
        debug=config.debug
    )

    # Add common middleware
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.add_middleware(LoggingMiddleware)

    # Setup health checks
    setup_health_checks(app, config)

    return app
```

## Phase 3: Service Implementation

### 3.1 Script Service (`src/script_service/main.py`)

```python
from __future__ import annotations

from src.shared.app_factory import create_app
from src.shared.config.base import BaseServiceConfig
from .routes import router

class ScriptServiceConfig(BaseServiceConfig):
    ollama_url: str = "http://localhost:11434"
    model_name: str = "llama3.1:8b-instruct"

config = ScriptServiceConfig()
app = create_app(
    title="Script Generation Service",
    description="AI-powered script generation using LLMs",
    config=config
)

app.include_router(router, prefix="/api/v1")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host=config.api_host, port=config.api_port + 1)
```

### 3.2 Script Service Routes (`src/script_service/routes.py`)

```python
from __future__ import annotations

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from src.shared.models.base import ServiceResponse, TaskStatus
from src.shared.models.pipeline import ScriptOutput
from uuid import uuid4
from datetime import datetime

router = APIRouter()

class ScriptRequest(BaseModel):
    prompt: str
    character_type: str = "baby_politician"
    max_duration: int = 30

@router.post("/generate")
async def generate_script(request: ScriptRequest) -> ServiceResponse:
    """Generate script from prompt"""
    task_id = uuid4()

    try:
        # TODO: Implement Ollama integration
        # For now, return mock response
        mock_script = f"Mock script for: {request.prompt}"

        script_output = ScriptOutput(
            task_id=task_id,
            stage="script_generation",
            timestamp=datetime.utcnow(),
            text=mock_script,
            character_type=request.character_type,
            voice_style="angry_baby",
            estimated_duration=25.0
        )

        return ServiceResponse(
            task_id=task_id,
            status=TaskStatus.COMPLETED,
            result_url=f"/api/v1/results/{task_id}",
            created_at=datetime.utcnow(),
            metadata=script_output.model_dump()
        )

    except Exception as e:
        return ServiceResponse(
            task_id=task_id,
            status=TaskStatus.FAILED,
            error_message=str(e),
            created_at=datetime.utcnow()
        )

@router.get("/results/{task_id}")
async def get_result(task_id: str):
    """Get script generation result"""
    # TODO: Implement result storage and retrieval
    return {"task_id": task_id, "result": "Mock result"}
```

### 3.3 Test the First Service

```bash
# Run script service
cd src/script_service
python main.py

# Test in another terminal
curl -X POST "http://localhost:8001/api/v1/generate" \
     -H "Content-Type: application/json" \
     -d '{"prompt": "Test prompt", "character_type": "baby_politician"}'
```

## Phase 4: Complete Service Implementation

### 4.1 TTS Service (`src/tts_service/main.py`)

```python
from __future__ import annotations

from src.shared.app_factory import create_app
from src.shared.config.base import BaseServiceConfig
from .routes import router

class TTSServiceConfig(BaseServiceConfig):
    tts_model: str = "melotts"
    voice_cloning_enabled: bool = False

config = TTSServiceConfig()
app = create_app(
    title="Text-to-Speech Service",
    description="High-quality text-to-speech generation",
    config=config
)

app.include_router(router, prefix="/api/v1")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host=config.api_host, port=config.api_port + 2)
```

### 4.2 Implement Remaining Services

Follow the same pattern for:

- **Image Service** (port 8003): `src/image_service/`
- **Animation Service** (port 8004): `src/animation_service/`
- **Video Service** (port 8005): `src/video_service/`
- **API Gateway** (port 8000): `src/api_gateway/`

Each service should:

1. **Use shared app factory**
2. **Extend base configuration**
3. **Implement service-specific routes**
4. **Use shared models and utilities**
5. **Include health checks**

## Phase 5: API Gateway and Orchestration

### 5.1 API Gateway (`src/api_gateway/main.py`)

```python
from __future__ import annotations

from src.shared.app_factory import create_app
from src.shared.config.base import BaseServiceConfig
from .routes import router
from .orchestrator import VideoGenerationOrchestrator

config = BaseServiceConfig()
app = create_app(
    title="AI Video Generator API Gateway",
    description="Main API gateway for video generation services",
    config=config
)

# Initialize orchestrator
orchestrator = VideoGenerationOrchestrator()
app.state.orchestrator = orchestrator

app.include_router(router, prefix="/api/v1")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host=config.api_host, port=config.api_port)
```

### 5.2 Video Generation Orchestrator (`src/api_gateway/orchestrator.py`)

```python
from __future__ import annotations

import httpx
from uuid import UUID
from src.shared.models.pipeline import *

class VideoGenerationOrchestrator:
    """Orchestrates the complete video generation pipeline"""

    def __init__(self):
        self.services = {
            "script": "http://localhost:8001",
            "tts": "http://localhost:8002",
            "image": "http://localhost:8003",
            "animation": "http://localhost:8004",
            "video": "http://localhost:8005"
        }

    async def generate_video(self, prompt: str, config: dict) -> UUID:
        """Run complete video generation pipeline"""

        async with httpx.AsyncClient() as client:
            # Step 1: Generate script
            script_response = await client.post(
                f"{self.services['script']}/api/v1/generate",
                json={"prompt": prompt, "character_type": config.get("character_type", "baby_politician")}
            )
            script_data = script_response.json()

            # Step 2: Generate audio
            tts_response = await client.post(
                f"{self.services['tts']}/api/v1/generate",
                json={"text": script_data["metadata"]["text"], "voice_style": "angry_baby"}
            )
            tts_data = tts_response.json()

            # Continue with image, animation, and final video...

        return script_data["task_id"]
```

## Phase 6: Docker Integration

### 6.1 Base Dockerfile (`docker/dockerfiles/base.Dockerfile`)

```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install Poetry
RUN pip install poetry

# Copy Poetry configuration
COPY pyproject.toml poetry.lock ./

# Configure Poetry
RUN poetry config virtualenvs.create false

# Install dependencies
RUN poetry install --no-dev

# Copy source code
COPY src/ ./src/

# Set Python path
ENV PYTHONPATH=/app/src
```

### 6.2 Service-Specific Dockerfiles

```dockerfile
# docker/dockerfiles/script-service.Dockerfile
FROM base

ENV SERVICE_NAME=script_service
ENV SERVICE_PORT=8001

HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
  CMD curl -f http://localhost:${SERVICE_PORT}/health || exit 1

CMD python -m src.script_service.main
```

### 6.3 Docker Compose (`docker-compose.yml`)

```yaml
version: '3.8'

services:
  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"

  postgres:
    image: postgres:15
    ports:
      - "5432:5432"
    environment:
      POSTGRES_DB: videogen
      POSTGRES_USER: videogen
      POSTGRES_PASSWORD: videogen_password

  script-service:
    build:
      context: .
      dockerfile: docker/dockerfiles/script-service.Dockerfile
    ports:
      - "8001:8001"
    depends_on:
      - redis
      - postgres

  api-gateway:
    build:
      context: .
      dockerfile: docker/dockerfiles/api-gateway.Dockerfile
    ports:
      - "8000:8000"
    depends_on:
      - script-service
      - redis
      - postgres
```

## Phase 7: Testing and Validation

### 7.1 Integration Tests (`tests/integration/test_pipeline.py`)

```python
import pytest
import httpx
from uuid import UUID

@pytest.mark.asyncio
async def test_complete_video_generation():
    """Test complete video generation workflow"""
    async with httpx.AsyncClient(base_url="http://localhost:8000") as client:
        # Start video generation
        response = await client.post("/api/v1/generate", json={
            "prompt": "Baby rants about taxes",
            "character_type": "baby_politician"
        })

        assert response.status_code == 200
        task_id = response.json()["task_id"]

        # Poll for completion (simplified)
        status_response = await client.get(f"/api/v1/status/{task_id}")
        assert status_response.status_code == 200
```

### 7.2 Unit Tests for Shared Components

```python
# tests/unit/test_shared_models.py
from src.shared.models.base import ServiceResponse, TaskStatus
from uuid import uuid4
from datetime import datetime

def test_service_response_model():
    response = ServiceResponse(
        task_id=uuid4(),
        status=TaskStatus.COMPLETED,
        created_at=datetime.utcnow()
    )
    assert response.status == TaskStatus.COMPLETED
```

## Success Criteria

- [ ] **Poetry workspace** set up with all dependencies
- [ ] **Shared components** implemented and tested
- [ ] **All 6 services** running independently
- [ ] **API Gateway** orchestrating pipeline
- [ ] **Docker containers** building successfully
- [ ] **Integration tests** passing
- [ ] **Health checks** working for all services

## Next Steps

1. **Complete service implementations** with actual AI model integrations
2. **Add comprehensive error handling and retry logic**
3. **Implement production configuration and secrets management**
4. **Add monitoring and logging infrastructure**
5. **Performance testing and optimization**

## References

- **[Architecture Reference](./02-ARCHITECTURE-REFERENCE.md)** - System design details
- **[API Specifications](./03-API-SPECIFICATIONS.md)** - Complete API contracts
- **[Shared Components Guide](./04-SHARED-COMPONENTS.md)** - Reusable utilities
- **[Deployment Guide](./05-DEPLOYMENT-GUIDE.md)** - Production deployment

---

**🤖 LLM Agent**: Follow this guide step by step. Each phase builds on the previous one. Test each component as you build it to ensure everything works before moving to the next phase.
