"""Service management router for API Gateway."""
from __future__ import annotations

from typing import Any, Dict

from fastapi import APIRouter, HTTPException, Request

# Import shared components with fallback
try:
    from ai_video_shared import HealthResponse, ServiceHealth
except ImportError:
    import os
    import sys
    sys.path.append(os.path.join(os.path.dirname(__file__), "../../../../shared/src"))
    from models import HealthResponse, ServiceHealth

router = APIRouter()


@router.get("/status", response_model=Dict[str, Any])
async def get_all_services_status(request: Request):
    """Get health status of all microservices."""
    service_clients = getattr(request.app.state, 'service_clients', {})
    
    service_status = {}
    
    for service_name, client in service_clients.items():
        try:
            is_healthy = await client.health_check()
            service_status[service_name] = {
                "status": ServiceHealth.HEALTHY if is_healthy else ServiceHealth.UNHEALTHY,
                "url": client.base_url,
                "healthy": is_healthy
            }
        except Exception as e:
            service_status[service_name] = {
                "status": ServiceHealth.UNHEALTHY,
                "url": client.base_url,
                "healthy": False,
                "error": str(e)
            }
    
    return {
        "services": service_status,
        "total_services": len(service_clients),
        "healthy_services": sum(1 for s in service_status.values() if s.get("healthy", False))
    }


@router.get("/{service_name}/health", response_model=HealthResponse)
async def get_service_health(service_name: str, request: Request):
    """Get health status of a specific service."""
    service_clients = getattr(request.app.state, 'service_clients', {})
    
    if service_name not in service_clients:
        raise HTTPException(
            status_code=404,
            detail=f"Service '{service_name}' not found"
        )
    
    client = service_clients[service_name]
    
    try:
        # Try to get detailed health info
        health_data = await client.get("/health")
        return HealthResponse(**health_data)
    except Exception as e:
        raise HTTPException(
            status_code=503,
            detail=f"Service '{service_name}' is unhealthy: {str(e)}"
        )


@router.post("/{service_name}/restart")
async def restart_service(service_name: str, request: Request):
    """Restart a specific service (placeholder for future implementation)."""
    # This would integrate with container orchestration in production
    raise HTTPException(
        status_code=501,
        detail="Service restart not implemented in Phase 1"
    )