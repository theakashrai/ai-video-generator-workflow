"""
Lip-sync animation and facial expression generation service
"""
from __future__ import annotations

from ai_video_shared.app_factory import create_microservice_app
from .routers import health

# Import service-specific routers here
# from .routers import service_router

def create_app():
    """Create and configure the animation-service FastAPI application."""
    
    # List of routers to include
    routers = [
        health.router,
        # Add service-specific routers here
        # service_router.router,
    ]
    
    # Create the application using shared factory
    app = create_microservice_app(
        service_name="animation-service",
        version="1.0.0",
        description="Lip-sync animation and facial expression generation service",
        routers=routers
    )
    
    return app

# Create the app instance
app = create_app()

# For development server
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
