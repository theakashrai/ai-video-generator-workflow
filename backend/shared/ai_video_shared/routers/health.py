"""
Shared health check router for all microservices.
"""
from __future__ import annotations

import platform
from datetime import datetime
from typing import Any, Dict

import psutil
from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()


class HealthResponse(BaseModel):
    """Health check response model."""
    status: str
    service: str
    version: str
    timestamp: str


class DetailedHealthResponse(BaseModel):
    """Detailed health check response model."""
    status: str
    service: str
    version: str
    timestamp: str
    dependencies: Dict[str, Any]
    system_info: Dict[str, Any]


def create_health_router(service_name: str, version: str = "1.0.0") -> APIRouter:
    """Create a health check router for a specific service."""
    health_router = APIRouter()
    
    @health_router.get("/health", response_model=HealthResponse)
    async def health_check() -> HealthResponse:
        """Basic health check endpoint."""
        return HealthResponse(
            status="healthy",
            service=service_name,
            version=version,
            timestamp=datetime.utcnow().isoformat()
        )

    @health_router.get("/health/detailed", response_model=DetailedHealthResponse)
    async def detailed_health_check() -> DetailedHealthResponse:
        """Detailed health check with system information."""
        return DetailedHealthResponse(
            status="healthy",
            service=service_name,
            version=version,
            timestamp=datetime.utcnow().isoformat(),
            dependencies={
                # Service-specific dependencies can be added here
            },
            system_info={
                "python_version": platform.python_version(),
                "platform": platform.platform(),
                "cpu_count": psutil.cpu_count(),
                "memory_total": psutil.virtual_memory().total,
                "memory_available": psutil.virtual_memory().available,
            }
        )
    
    return health_router