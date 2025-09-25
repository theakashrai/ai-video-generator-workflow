# AI Video Generator - Modular Microservices Architecture

## Executive Summary

This document outlines the modular microservices architecture for the AI Video Generation Workflow, utilizing a single Poetry-managed virtual environment with multiple Python service modules. This approach enables code reuse, simplified dependency management, and streamlined development while maintaining service independence through containerization and docker-compose orchestration.

## Architecture Principles

### Design Philosophy

- **Service Independence**: Each service is a separate Python module that can be deployed independently
- **Shared Foundation**: Common utilities, models, and patterns shared across all services
- **API-First**: All communication through well-defined REST APIs and async messaging
- **Model-Driven**: Every service leverages specialized AI models rather than raw implementations
- **Container-Native**: Individual Dockerfiles per service with shared base layers
- **Production-Ready**: No mocking - full implementation using real models and services
- **DRY Principle**: Eliminate code duplication through shared modules and utilities

### Service Boundaries

Services are bounded by functional domains following the video generation pipeline:

```text
Script Generation → Text-to-Speech → Image Generation → Lip-Sync Animation → Video Assembly
```

### Project Structure

The new modular architecture organizes all services within a single Poetry workspace:

```text
VideoGeneratorWorkflow/
├── pyproject.toml                    # Single Poetry configuration for all dependencies
├── src/
│   ├── shared/                       # Common utilities and models
│   │   ├── __init__.py
│   │   ├── models/                   # Shared Pydantic models
│   │   ├── utils/                    # Common utilities
│   │   ├── config/                   # Shared configuration
│   │   ├── health/                   # Health check utilities
│   │   └── app_factory.py           # FastAPI app factory pattern
│   ├── api_gateway/                  # API Gateway service module
│   │   ├── __init__.py
│   │   ├── main.py
│   │   ├── routes/
│   │   └── middleware/
│   ├── script_service/               # Script Generation service module
│   ├── tts_service/                  # Text-to-Speech service module
│   ├── image_service/                # Image Generation service module
│   ├── animation_service/            # Animation service module
│   └── video_service/                # Video Assembly service module
├── docker/
│   ├── docker-compose.yml           # Development environment
│   ├── docker-compose.prod.yml     # Production environment
│   └── dockerfiles/                 # Individual service Dockerfiles
│       ├── api-gateway.Dockerfile
│       ├── script-service.Dockerfile
│       └── ...
└── tests/                           # Comprehensive test suite
    ├── unit/
    ├── integration/
    └── shared/
```

## Microservices Breakdown

### 1. API Gateway Service (`api-gateway`)

**Purpose**: Request routing, authentication, rate limiting, and workflow orchestration

**Key Responsibilities**:

- Route requests to appropriate microservices
- Handle authentication and authorization
- Implement rate limiting and request validation
- Orchestrate complex multi-service workflows
- Provide unified API documentation

**Technology Stack**:

- FastAPI with async support
- Redis for session management
- Nginx for load balancing

### 2. Script Generation Service (`script-service`)

**Purpose**: AI-powered content script generation using LLMs

**Key Responsibilities**:

- Generate video scripts from prompts using Ollama/Llama models
- Apply content templates and personality frameworks
- Handle multi-language script generation
- Validate script length and content appropriateness

**Models Used**:

- Llama 3.1-8B-Instruct for script generation
- Mistral-Nemo-12B for complex reasoning
- Custom fine-tuned models for viral content patterns

### 3. Text-to-Speech Service (`tts-service`)

**Purpose**: Convert scripts to high-quality audio using advanced TTS models

**Key Responsibilities**:

- Generate speech from text using MeloTTS/FishSpeech
- Implement voice cloning from audio samples
- Apply emotional intonation and character voices
- Handle multiple languages and accents

**Models Used**:

- MeloTTS for natural speech synthesis
- FishSpeech for voice cloning capabilities
- F5-TTS for real-time generation

### 4. Image Generation Service (`image-service`)

**Purpose**: Create characters and backgrounds using Stable Diffusion models

**Key Responsibilities**:

- Generate character avatars from text descriptions
- Create consistent character appearances across frames
- Generate backgrounds and scene elements
- Apply style transfers and artistic effects

**Models Used**:

- Stable Diffusion XL for high-quality image generation
- ComfyUI workflows for complex image processing
- Custom LoRAs for character consistency

### 5. Lip-Sync Animation Service (`animation-service`)

**Purpose**: Create facial animations synchronized with audio

**Key Responsibilities**:

- Generate lip-sync animations from audio and character images
- Apply facial expressions matching emotional content
- Create head movements and eye animations
- Handle multi-character scene animations

**Models Used**:

- ComfyUI-LatentSync for precise lip synchronization
- HunyuanVideo-Avatar for full facial animation
- Custom models for expression mapping

### 6. Video Assembly Service (`video-service`)

**Purpose**: Compose final videos from all generated assets

**Key Responsibilities**:

- Combine audio, images, and animations into final video
- Apply transitions, effects, and background music
- Handle multiple output formats and resolutions
- Implement batch processing for variations

**Models Used**:

- FFmpeg with AI-enhanced processing
- Video upscaling models for quality enhancement
- Custom composition algorithms

### 7. Model Management Service (`model-service`)

**Purpose**: Centralized AI model lifecycle management

**Key Responsibilities**:

- Download and manage AI model files
- Handle model versioning and updates
- Provide model serving capabilities
- Monitor model performance and usage

### 8. Storage Service (`storage-service`)

**Purpose**: Unified file and asset management

**Key Responsibilities**:

- Store and retrieve generated assets
- Handle temporary file cleanup
- Provide asset versioning and backup
- Implement storage quotas and optimization

## Service Communication

### Synchronous Communication (REST APIs)

- **Client → API Gateway**: All external requests
- **API Gateway → Services**: Direct service calls for real-time operations
- **Service → Service**: For immediate data requirements

### Asynchronous Communication (Message Queues)

- **Workflow Orchestration**: Redis/RabbitMQ for pipeline coordination
- **Background Tasks**: Long-running generation processes
- **Event Notifications**: Status updates and completion events

### Data Flow Architecture

```
1. Client Request → API Gateway
2. API Gateway → Script Service (generate script)
3. Script Service → TTS Service (convert to audio)
4. TTS Service → Image Service (create character)
5. Image Service → Animation Service (create lip-sync)
6. Animation Service → Video Service (final assembly)
7. Video Service → Client (return completed video)
```

## Docker Compose Structure

### Development Environment

Each service has its own Dockerfile but shares the Poetry workspace:

```yaml
version: '3.8'
services:
  # Core Infrastructure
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

  nginx:
    image: nginx:alpine
    ports:
      - "80:80"

  # AI Model Services
  ollama:
    image: ollama/ollama:latest
    ports:
      - "11434:11434"
    volumes:
      - ollama_models:/root/.ollama

  # Microservices (each uses individual Dockerfile but shared Poetry workspace)
  api-gateway:
    build:
      context: .
      dockerfile: docker/dockerfiles/api-gateway.Dockerfile
    ports:
      - "8000:8000"
    environment:
      - MODULE_NAME=api_gateway
    volumes:
      - ./src:/app/src

  script-service:
    build:
      context: .
      dockerfile: docker/dockerfiles/script-service.Dockerfile
    environment:
      - MODULE_NAME=script_service
    depends_on: [ollama, redis]
    volumes:
      - ./src:/app/src

  tts-service:
    build:
      context: .
      dockerfile: docker/dockerfiles/tts-service.Dockerfile
    environment:
      - MODULE_NAME=tts_service
    depends_on: [redis]
    volumes:
      - ./src:/app/src

  image-service:
    build:
      context: .
      dockerfile: docker/dockerfiles/image-service.Dockerfile
    environment:
      - MODULE_NAME=image_service
    depends_on: [redis]
    volumes:
      - ./src:/app/src

  animation-service:
    build:
      context: .
      dockerfile: docker/dockerfiles/animation-service.Dockerfile
    environment:
      - MODULE_NAME=animation_service
    depends_on: [redis]
    volumes:
      - ./src:/app/src

  video-service:
    build:
      context: .
      dockerfile: docker/dockerfiles/video-service.Dockerfile
    environment:
      - MODULE_NAME=video_service
    depends_on: [redis]
    volumes:
      - ./src:/app/src

volumes:
  ollama_models:
```

### Individual Dockerfile Pattern

Each service uses a similar Dockerfile that leverages the shared Poetry workspace:

```dockerfile
# docker/dockerfiles/api-gateway.Dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install Poetry
RUN pip install poetry

# Copy Poetry configuration
COPY pyproject.toml poetry.lock ./

# Configure Poetry to not create virtual environment
RUN poetry config virtualenvs.create false

# Install all dependencies (shared across services)
RUN poetry install --no-dev

# Copy source code
COPY src/ ./src/

# Set environment variables
ENV PYTHONPATH=/app/src
ENV MODULE_NAME=api_gateway

# Health check using shared utilities
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
  CMD python -c "from src.shared.health import check_health; check_health('${MODULE_NAME}')"

# Start the specific service
CMD python -m src.${MODULE_NAME}.main
```

## Technology Stack

### Core Technologies

- **Backend Framework**: FastAPI with shared app factory pattern
- **Dependency Management**: Single Poetry workspace for all services
- **Message Queue**: Redis for task coordination
- **Database**: PostgreSQL for metadata, Redis for caching
- **Containerization**: Docker + Docker Compose with individual service images
- **API Documentation**: OpenAPI/Swagger auto-generation

### AI/ML Stack

- **LLM Runtime**: Ollama for local model serving
- **Computer Vision**: ComfyUI for image processing workflows
- **Audio Processing**: Specialized TTS model implementations
- **Video Processing**: FFmpeg with AI model integration

### Development Tools

- **Language**: Python 3.11+ with type hints
- **Dependency Management**: Poetry workspace with shared dependencies
- **Code Quality**: Black, Ruff, mypy across all services with shared configuration
- **Testing**: pytest with shared test utilities and fixtures
- **Monitoring**: Structured logging with correlation IDs using shared utilities

### Shared Components

- **FastAPI App Factory**: Common application factory pattern for consistent service setup
- **Health Check Utilities**: Standardized health check endpoints across all services
- **Configuration Management**: Centralized configuration patterns using Pydantic Settings
- **Common Models**: Shared Pydantic models for inter-service communication
- **Utility Functions**: Common helpers for logging, validation, and error handling
- **Middleware**: Shared middleware for authentication, CORS, and request tracking

## Data Models and Shared Components

### Shared Schemas (Pydantic)

All services share common Pydantic models defined in `src/shared/models/`:

```python
# src/shared/models/base.py
from pydantic import BaseModel
from typing import Optional, Dict, Any
from uuid import UUID
from enum import Enum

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

# src/shared/models/video.py
class VideoGenerationRequest(BaseModel):
    prompt: str
    character_type: CharacterType
    voice_style: VoiceStyle
    duration: int = 30
    quality: VideoQuality = VideoQuality.HD

# Pipeline Data Models in src/shared/models/pipeline.py
class ScriptOutput(BaseModel):
    text: str
    metadata: Dict[str, Any]

class AudioOutput(BaseModel):
    audio_url: str
    duration: float
    sample_rate: int

class ImageOutput(BaseModel):
    image_url: str
    dimensions: Tuple[int, int]
    character_id: str

class AnimationOutput(BaseModel):
    video_url: str
    frame_count: int
    fps: int

class FinalVideoOutput(BaseModel):
    video_url: str
    metadata: VideoMetadata
    thumbnail_url: str
```

### FastAPI App Factory Pattern

All services use a shared app factory pattern from `src/shared/app_factory.py`:

```python
# src/shared/app_factory.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from src.shared.middleware import LoggingMiddleware, ErrorHandlingMiddleware
from src.shared.health import setup_health_checks

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup logic
    yield
    # Shutdown logic

def create_app(
    title: str,
    description: str,
    version: str = "1.0.0",
    additional_middleware: list = None
) -> FastAPI:
    """Factory function to create FastAPI applications with common configuration"""

    app = FastAPI(
        title=title,
        description=description,
        version=version,
        lifespan=lifespan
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
    app.add_middleware(ErrorHandlingMiddleware)

    # Add any service-specific middleware
    if additional_middleware:
        for middleware in additional_middleware:
            app.add_middleware(middleware)

    # Setup health checks
    setup_health_checks(app)

    return app
```

### Shared Configuration

Common configuration patterns in `src/shared/config/`:

```python
# src/shared/config/base.py
from pydantic_settings import BaseSettings
from typing import Optional

class BaseServiceConfig(BaseSettings):
    """Base configuration for all services"""

    # Common settings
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
    secret_key: str = "dev-secret-key"
    jwt_expiration: int = 3600

    class Config:
        env_file = ".env"
        case_sensitive = False

# Service-specific configs inherit from base
class ScriptServiceConfig(BaseServiceConfig):
    ollama_url: str = "http://localhost:11434"
    model_name: str = "llama3.1:8b-instruct"
```

## API Specifications

### API Gateway Endpoints

```
POST /api/v1/generate/video          # Start full video generation
GET  /api/v1/generate/status/{id}    # Check generation status
GET  /api/v1/generate/result/{id}    # Retrieve completed video
DELETE /api/v1/generate/{id}         # Cancel generation

# Service Health
GET  /api/v1/health                  # Overall system health
GET  /api/v1/services/status         # Individual service status
```

### Service-Specific Endpoints

Each service exposes:

```
POST /generate        # Primary generation endpoint
GET  /health          # Health check
GET  /models          # Available models
POST /models/load     # Load specific model
GET  /status/{id}     # Task status
GET  /result/{id}     # Generation result
```

## Security & Privacy

### Data Security

- **Encryption**: TLS for all inter-service communication
- **Authentication**: JWT tokens for service-to-service auth
- **Authorization**: Role-based access control (RBAC)
- **Data Privacy**: All processing remains local to infrastructure

### Network Security

- **Service Mesh**: Isolated network segments for each service
- **API Rate Limiting**: Prevent abuse and resource exhaustion
- **Input Validation**: Comprehensive request validation at gateway
- **CORS**: Proper cross-origin resource sharing configuration

## Deployment Strategy

### Development Deployment

- **Single Machine**: All services on developer workstation
- **Hot Reload**: Code changes reflected immediately
- **Shared Resources**: Common Redis/PostgreSQL instances
- **Debug Mode**: Enhanced logging and error reporting

### Production Deployment

- **Multi-Host**: Services distributed across multiple nodes
- **Load Balancing**: Nginx for request distribution
- **Service Discovery**: Automatic service registration
- **Health Monitoring**: Automated health checks and recovery

## Monitoring & Observability

### Logging Strategy

- **Structured Logging**: JSON format with correlation IDs
- **Centralized Logs**: All services log to central aggregator
- **Log Levels**: Appropriate verbosity for dev/staging/prod
- **Sensitive Data**: No PII or secrets in logs

### Metrics Collection

- **Service Metrics**: Request latency, error rates, throughput
- **Business Metrics**: Generation success rates, quality scores
- **Infrastructure Metrics**: CPU, memory, GPU utilization
- **Custom Metrics**: Model performance, queue depths

### Error Handling

- **Circuit Breakers**: Prevent cascade failures
- **Retry Logic**: Automatic retry with exponential backoff
- **Graceful Degradation**: Fallback behaviors for service failures
- **Error Propagation**: Consistent error response formats

## Scalability Considerations

### Horizontal Scaling

- **Stateless Services**: All services designed for horizontal scaling
- **Load Distribution**: Intelligent request routing
- **Auto-scaling**: Container orchestration for demand-based scaling
- **Resource Isolation**: GPU allocation per service type

### Performance Optimization

- **Caching Strategy**: Multi-level caching for common operations
- **Async Processing**: Non-blocking operations where possible
- **Batch Processing**: Efficient bulk operations
- **Resource Pooling**: Shared model instances and connections

## Development Workflow

### Service Development

1. **Modular Development**: Each service is a Python module within the shared workspace
2. **Shared Dependencies**: All services use the same Poetry-managed virtual environment
3. **Common Patterns**: Shared FastAPI app factory, health checks, and utilities
4. **API Contract First**: Define OpenAPI specs before implementation using shared models
5. **Integration Testing**: Docker Compose for local integration testing with shared test utilities

### Quality Assurance

- **Unit Testing**: Comprehensive test coverage using shared test utilities and fixtures
- **Integration Testing**: Cross-service workflow validation with shared test models
- **Performance Testing**: Load testing individual services using common benchmarking tools
- **End-to-End Testing**: Full pipeline validation with shared test scenarios
- **Code Quality**: Unified linting, formatting, and type checking across all modules

### Benefits of Modular Architecture

- **Code Reuse**: Eliminate duplication through shared utilities and patterns
- **Simplified Dependencies**: Single Poetry workspace for all service dependencies
- **Consistent Patterns**: Shared FastAPI factory, middleware, and configuration patterns
- **Easier Development**: Single virtual environment and consistent development workflow
- **Better Maintainability**: Common code changes benefit all services automatically
- **Faster Development**: Leverage existing patterns and utilities for new services

This modular architecture ensures each service component can be developed independently while maximizing code reuse and maintaining strong integration points and production readiness from day one.
