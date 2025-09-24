"""Health check router for API Gateway."""
from __future__ import annotations

import time
from datetime import datetime

from fastapi import APIRouter, Depends

# Import shared components with fallback
try:
    from ai_video_shared import HealthResponse, ServiceHealth, get_settings
except ImportError:
    import os
    import sys
    sys.path.append(os.path.join(os.path.dirname(__file__), "../../../../shared/src"))
    from config import get_settings
    from models import HealthResponse, ServiceHealth

router = APIRouter()

# Store service start time
START_TIME = time.time()


@router.get("/", response_model=HealthResponse)
async def health_check():
    """Main health check endpoint."""
    uptime = time.time() - START_TIME
    
    return HealthResponse(
        service="api-gateway",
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
        service="api-gateway", 
        status=ServiceHealth.HEALTHY,
        version="1.0.0",
        uptime_seconds=uptime
    )


@router.get("/live", response_model=HealthResponse)
async def liveness_check():
    """Liveness check endpoint."""
    uptime = time.time() - START_TIME
    
    return HealthResponse(
        service="api-gateway",
        status=ServiceHealth.HEALTHY,
        version="1.0.0",
        uptime_seconds=uptime
    )