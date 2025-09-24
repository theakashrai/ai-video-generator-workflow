"""
Shared routers for all microservices.
"""
from __future__ import annotations

# Import health router components
from .health import create_health_router, HealthResponse, DetailedHealthResponse

__all__ = ["create_health_router", "HealthResponse", "DetailedHealthResponse"]
from __future__ import annotations

from typing import Dict, Any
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


@router.get("/health", response_model=HealthResponse)
async def health_check() -> HealthResponse:
    """Basic health check endpoint."""
    from datetime import datetime
    import platform
    
    return HealthResponse(
        status="healthy",
        service="microservice",  # This will be overridden by each service
        version="1.0.0",
        timestamp=datetime.utcnow().isoformat()
    )


@router.get("/health/detailed", response_model=DetailedHealthResponse)
async def detailed_health_check() -> DetailedHealthResponse:
    """Detailed health check with system information."""
    from datetime import datetime
    import platform
    import psutil
    
    return DetailedHealthResponse(
        status="healthy",
        service="microservice",  # This will be overridden by each service
        version="1.0.0",
        timestamp=datetime.utcnow().isoformat(),
        dependencies={
            # Each service can override this
        },
        system_info={
            "python_version": platform.python_version(),
            "platform": platform.platform(),
            "cpu_count": psutil.cpu_count(),
            "memory_total": psutil.virtual_memory().total,
            "memory_available": psutil.virtual_memory().available,
        }
    )