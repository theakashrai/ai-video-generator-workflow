#!/bin/bash

# Script to generate basic microservice structure
# Usage: ./create_service.sh <service-name> <port>

set -e

SERVICE_NAME=$1
SERVICE_PORT=$2

if [ -z "$SERVICE_NAME" ] || [ -z "$SERVICE_PORT" ]; then
    echo "Usage: $0 <service-name> <port>"
    echo "Example: $0 script-service 8001"
    exit 1
fi

SERVICE_DIR="backend/services/$SERVICE_NAME"

echo "Creating service: $SERVICE_NAME on port $SERVICE_PORT"

# Create pyproject.toml
cat > "$SERVICE_DIR/pyproject.toml" << EOF
[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[project]
name = "ai-video-$SERVICE_NAME"
version = "1.0.0"
description = "$SERVICE_NAME for AI Video Generation microservices"
authors = [
    {name = "AI Video Generation Team"}
]
license = {text = "MIT"}
readme = "README.md"
requires-python = ">=3.11,<3.13"

dependencies = [
    # Core FastAPI
    "fastapi>=0.104.0",
    "uvicorn[standard]>=0.24.0",
    
    # Shared components
    "ai-video-shared @ file:///app/shared",
]

[project.optional-dependencies]
dev = [
    "pytest>=7.4.0",
    "pytest-asyncio>=0.21.0",
    "pytest-cov>=4.1.0",
    "black>=23.11.0",
    "ruff>=0.1.6",
    "mypy>=1.7.0",
    "isort>=5.12.0",
]

# Tool configurations
[tool.black]
line-length = 88
target-version = ['py311', 'py312']

[tool.ruff]
target-version = "py311"
line-length = 88
select = ["E", "W", "F", "I", "C", "B", "UP"]
ignore = ["E501", "B008", "C901"]

[tool.mypy]
python_version = "3.11"
check_untyped_defs = true
disallow_any_generics = true
disallow_incomplete_defs = true
disallow_untyped_decorators = true
disallow_untyped_defs = true
ignore_missing_imports = true
no_implicit_optional = true
show_error_codes = true
strict_equality = true
warn_redundant_casts = true
warn_return_any = true
warn_unreachable = true

[tool.isort]
profile = "black"
multi_line_output = 3
include_trailing_comma = true
force_grid_wrap = 0
use_parentheses = true
ensure_newline_before_comments = true
line_length = 88

# Package build configuration
[tool.hatch.build.targets.wheel]
packages = ["src"]
EOF

# Create main.py
cat > "$SERVICE_DIR/src/main.py" << EOF
"""$SERVICE_NAME main application."""
from __future__ import annotations

import time
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

# Import shared components
try:
    from ai_video_shared import get_settings, setup_logging
except ImportError:
    # Fallback for development
    import sys
    import os
    sys.path.append(os.path.join(os.path.dirname(__file__), "../../../shared/src"))
    
    from config import get_settings
    from utils import setup_logging

# Import local modules
from .routers import health


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan manager."""
    # Startup
    settings = get_settings()
    setup_logging("$SERVICE_NAME", settings.logging.level)
    
    yield
    
    # Shutdown
    pass


def create_app() -> FastAPI:
    """Create and configure FastAPI application."""
    settings = get_settings()
    
    app = FastAPI(
        title="AI Video Generation - $SERVICE_NAME",
        description="$SERVICE_NAME for AI Video Generation microservices",
        version="1.0.0",
        lifespan=lifespan,
        docs_url="/docs" if not settings.is_production else None,
        redoc_url="/redoc" if not settings.is_production else None,
    )
    
    # CORS middleware
    if settings.enable_cors:
        app.add_middleware(
            CORSMiddleware,
            allow_origins=settings.cors_origins,
            allow_credentials=True,
            allow_methods=["*"],
            allow_headers=["*"],
        )
    
    # Request timing middleware
    @app.middleware("http")
    async def add_process_time_header(request: Request, call_next):
        start_time = time.time()
        response = await call_next(request)
        process_time = time.time() - start_time
        response.headers["X-Process-Time"] = str(process_time)
        return response
    
    # Exception handler
    @app.exception_handler(HTTPException)
    async def http_exception_handler(request: Request, exc: HTTPException):
        return JSONResponse(
            status_code=exc.status_code,
            content={
                "success": False,
                "message": exc.detail,
                "error_code": f"HTTP_{exc.status_code}",
                "timestamp": time.time()
            }
        )
    
    # Include routers
    app.include_router(health.router, prefix="/health", tags=["health"])
    
    return app


if __name__ == "__main__":
    import uvicorn
    
    settings = get_settings()
    uvicorn.run(
        "main:create_app",
        host=settings.host,
        port=$SERVICE_PORT,
        reload=settings.debug,
        factory=True
    )
EOF

# Create health router
mkdir -p "$SERVICE_DIR/src/routers"

cat > "$SERVICE_DIR/src/routers/__init__.py" << EOF
"""Router package initialization."""

from . import health

__all__ = ["health"]
EOF

cat > "$SERVICE_DIR/src/routers/health.py" << EOF
"""Health check router for $SERVICE_NAME."""
from __future__ import annotations

import time

from fastapi import APIRouter

# Import shared components with fallback
try:
    from ai_video_shared import HealthResponse, ServiceHealth
except ImportError:
    import sys
    import os
    sys.path.append(os.path.join(os.path.dirname(__file__), "../../../../shared/src"))
    from models import HealthResponse, ServiceHealth

router = APIRouter()

# Store service start time
START_TIME = time.time()


@router.get("/", response_model=HealthResponse)
async def health_check():
    """Main health check endpoint."""
    uptime = time.time() - START_TIME
    
    return HealthResponse(
        service="$SERVICE_NAME",
        status=ServiceHealth.HEALTHY,
        version="1.0.0",
        uptime_seconds=uptime,
        dependencies={}
    )


@router.get("/ready", response_model=HealthResponse)
async def readiness_check():
    """Readiness check endpoint."""
    uptime = time.time() - START_TIME
    
    return HealthResponse(
        service="$SERVICE_NAME", 
        status=ServiceHealth.HEALTHY,
        version="1.0.0",
        uptime_seconds=uptime
    )


@router.get("/live", response_model=HealthResponse)
async def liveness_check():
    """Liveness check endpoint."""
    uptime = time.time() - START_TIME
    
    return HealthResponse(
        service="$SERVICE_NAME",
        status=ServiceHealth.HEALTHY,
        version="1.0.0",
        uptime_seconds=uptime
    )
EOF

# Create Dockerfile
cat > "$SERVICE_DIR/Dockerfile" << EOF
FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \\
    curl \\
    && rm -rf /var/lib/apt/lists/*

# Install uv
RUN pip install uv

# Copy shared components first
COPY ../shared /app/shared

# Copy service code
COPY . /app/service

# Set working directory to service
WORKDIR /app/service

# Install dependencies
RUN uv sync --no-dev

# Create non-root user
RUN useradd --create-home --shell /bin/bash appuser
RUN chown -R appuser:appuser /app
USER appuser

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \\
    CMD curl -f http://localhost:$SERVICE_PORT/health/ || exit 1

# Expose port
EXPOSE $SERVICE_PORT

# Run the application
CMD ["uv", "run", "uvicorn", "src.main:create_app", "--host", "0.0.0.0", "--port", "$SERVICE_PORT", "--factory"]
EOF

# Create README
cat > "$SERVICE_DIR/README.md" << EOF
# $SERVICE_NAME

$SERVICE_NAME for the AI Video Generation microservices system.

## Features

- Health monitoring
- Basic service structure
- Ready for Phase 2+ implementation

## Development

\`\`\`bash
cd backend/services/$SERVICE_NAME
uv sync
uv run uvicorn src.main:create_app --host 0.0.0.0 --port $SERVICE_PORT --factory --reload
\`\`\`

## API Endpoints

- \`GET /health/\` - Health check
- \`GET /health/ready\` - Readiness check
- \`GET /health/live\` - Liveness check

## Environment Variables

- \`SERVICE_NAME\` - Service name (default: $SERVICE_NAME)
- \`SERVICE_PORT\` - Service port (default: $SERVICE_PORT)
- \`REDIS_URL\` - Redis connection URL
EOF

echo "Service $SERVICE_NAME created successfully in $SERVICE_DIR"