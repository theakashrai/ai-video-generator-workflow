"""API Gateway main application."""
from __future__ import annotations

import time
from contextlib import asynccontextmanager
from typing import Any, Dict

from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

# Import shared components
try:
    from ai_video_shared import (
        HealthResponse,
        ServiceHealth,
        get_settings,
        setup_logging,
    )
    from ai_video_shared.utils import ServiceClient
except ImportError:
    # Fallback for development
    import os
    import sys
    sys.path.append(os.path.join(os.path.dirname(__file__), "../../../shared/src"))
    
    from config import get_settings
    from models import HealthResponse, ServiceHealth
    from utils import ServiceClient, setup_logging

# Import local modules
from .routers import generation, health, services


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan manager."""
    # Startup
    settings = get_settings()
    setup_logging("api-gateway", settings.logging.level)
    
    # Initialize service clients
    app.state.service_clients = {
        "script-service": ServiceClient(settings.services.script_service_url),
        "tts-service": ServiceClient(settings.services.tts_service_url),
        "image-service": ServiceClient(settings.services.image_service_url),
        "animation-service": ServiceClient(settings.services.animation_service_url),
        "video-service": ServiceClient(settings.services.video_service_url),
        "model-service": ServiceClient(settings.services.model_service_url),
        "storage-service": ServiceClient(settings.services.storage_service_url),
    }
    
    yield
    
    # Shutdown
    pass


def create_app() -> FastAPI:
    """Create and configure FastAPI application."""
    settings = get_settings()
    
    app = FastAPI(
        title="AI Video Generation - API Gateway",
        description="Central API Gateway for AI Video Generation microservices",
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
    app.include_router(services.router, prefix="/services", tags=["services"])
    app.include_router(generation.router, prefix="/api/v1/generate", tags=["generation"])
    
    return app


if __name__ == "__main__":
    import uvicorn
    
    settings = get_settings()
    uvicorn.run(
        "main:create_app",
        host=settings.host,
        port=settings.port,
        reload=settings.debug,
        factory=True
    )