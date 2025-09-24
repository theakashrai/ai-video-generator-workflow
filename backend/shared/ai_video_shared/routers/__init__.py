"""
Shared routers for all microservices.
"""
from __future__ import annotations

# Import health router components
from .health import DetailedHealthResponse, HealthResponse, create_health_router

__all__ = ["create_health_router", "HealthResponse", "DetailedHealthResponse"]