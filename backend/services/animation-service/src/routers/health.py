"""
Health check endpoints for the animation-service.
"""
from __future__ import annotations

from ai_video_shared.routers.health import create_health_router

# Create service-specific health router
router = create_health_router("animation-service", "1.0.0")
